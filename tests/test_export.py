"""Regression tests for export.py and chains.py. They test script mechanics, not extraction quality."""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from rdflib import Graph, Literal, Namespace, RDF, RDFS

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = REPO / 'skills/knowledge-space-builder/scripts'
EXAMPLE = REPO / 'examples/lab-hotplate/2-knowledge-space/knowledge.json'
sys.path.insert(0, str(SCRIPTS))
from export import META, TBX, export, load, validate  # noqa: E402
from chains import find_chains, summarise  # noqa: E402


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.d = load(EXAMPLE)
        self.st = {x['id']: x for x in self.d['statements']}

    def run_export(self, mode):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        out = Path(tmp.name) / 'out'
        return export(self.d, mode, out), out

    def test_both_views(self):
        stats, out = self.run_export('both')
        n = Namespace(self.d['base_iri'])
        owl = Graph().parse(out / 'ontology.owl')
        claims = Graph().parse(out / 'claims.ttl')
        self.assertEqual(stats['owl_native_statements'], 6)
        self.assertEqual(len(set(claims.subjects(RDF.type, META.Claim))), 12)
        self.assertIn((n.HeatingSurface, RDFS.subClassOf, n.Component), owl)
        # Possible consequences never become OWL facts.
        self.assertNotIn((n.ResidualHeat, n.canCause, n.Burn), owl)
        self.assertNotIn((n.FlammableLiquid, n.canCause, n.Fire), owl)
        self.assertEqual(len(ET.parse(out / 'terminology.tbx').findall(f'.//{{{TBX}}}conceptEntry')), 10)

    def test_consequence_and_area_in_claims(self):
        _, out = self.run_export('terminology')
        claims = Graph().parse(out / 'claims.ttl')
        a8 = Namespace(self.d['base_iri'] + 'claim/')['A8']
        self.assertIn((a8, META.consequence_severity, Literal('major')), claims)
        self.assertIn((Namespace(self.d['base_iri']).Burn, META.area, Literal('consequence')), claims)

    def test_modes(self):
        for mode, expected, absent in [('terminology', 'concepts.ttl', 'ontology.owl'),
                                       ('ontology', 'ontology.owl', 'concepts.ttl')]:
            _, out = self.run_export(mode)
            self.assertTrue((out / expected).exists())
            self.assertFalse((out / absent).exists())

    def test_decimal_round_trip(self):
        stats, out = self.run_export('ontology')
        n = Namespace(self.d['base_iri'])
        values = set(Graph().parse(out / 'ontology.ttl').objects(n.DemoHotplate, n.ratedVoltage_V))
        self.assertEqual({str(v) for v in values}, {'230.0'})

    def test_conditional_statement_must_be_claim(self):
        self.st['A1']['conditions'] = ['only in the laboratory']
        self.assertRaises(ValueError, validate, self.d)

    def test_potential_predicate_must_be_claim(self):
        self.st['A8']['form'] = 'some'
        self.st['A8']['modality'] = 'factual'
        self.assertRaises(ValueError, validate, self.d)

    def test_causal_predicates_must_be_claims(self):
        for predicate in ('enables', 'invalidates', 'triggersRequirement'):
            with self.subTest(predicate=predicate):
                d = copy.deepcopy(self.d)
                d['properties'].append({'id': predicate, 'kind': 'object', 'definition': 'test'})
                st = {x['id']: x for x in d['statements']}
                validate(d)  # A8 is a claim: accepted
                st['A8'].update(predicate=predicate, form='some', modality='factual')
                self.assertRaises(ValueError, validate, d)

    def test_wrong_direction_type(self):
        self.st['A4']['subject'] = 'Component'
        self.assertRaises(ValueError, validate, self.d)

    def test_duplicate_preferred(self):
        entity = self.d['entities'][0]
        extra = copy.deepcopy(entity['terms'][0])
        extra['text'] = 'Other'
        entity['terms'].append(extra)
        self.assertRaises(ValueError, validate, self.d)

    def test_candidate_not_active(self):
        self.st['A1']['status'] = 'candidate'
        stats, _ = self.run_export('ontology')
        self.assertEqual(stats['owl_native_statements'], 5)

    def test_invalid_literal(self):
        self.st['A5']['object']['value'] = 'two hundred thirty'
        self.assertRaises(Exception, validate, self.d)

    def test_unknown_source(self):
        self.st['A1']['refs'][0]['source'] = 'missing'
        self.assertRaises(ValueError, validate, self.d)

    def test_undeclared_predicates_listed_together(self):
        self.st['A1']['predicate'] = 'isAdjacentTo'
        with self.assertRaisesRegex(ValueError, "Unknown predicate isAdjacentTo: declare each in 'properties'"):
            validate(self.d)

    def test_existing_output_folder_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertRaises(SystemExit, export, self.d, 'terminology', tmp)

    def test_input_not_copied_to_output(self):
        _, out = self.run_export('terminology')
        self.assertFalse((out / 'knowledge.json').exists())


class LayerTests(unittest.TestCase):
    """A core layer and a project layer are merged; duplicate IDs are rejected."""

    def split_layers(self):
        d = json.loads(EXAMPLE.read_text(encoding='utf-8'))
        core = copy.deepcopy(d)
        project = copy.deepcopy(d)
        core['layer'] = {'id': 'core', 'kind': 'core'}
        project['layer'] = {'id': 'demo-en-US', 'kind': 'project', 'locales': ['en-US']}
        market_ids = {'MarketUS', 'ISO13732_1'}
        core['entities'] = [e for e in d['entities'] if e['id'] not in market_ids]
        project['entities'] = [e for e in d['entities'] if e['id'] in market_ids]
        core['statements'] = [s for s in d['statements'] if s['id'] != 'A11']
        project['statements'] = [s for s in d['statements'] if s['id'] == 'A11']
        project['sources'] = []
        project['issues'], project['changes'] = [], []
        return core, project

    def write(self, tmp, name, data):
        path = Path(tmp) / name
        path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
        return path

    def test_merge(self):
        core, project = self.split_layers()
        with tempfile.TemporaryDirectory() as tmp:
            # The schema requires at least one source per file.
            project['sources'] = [{'id': 'S9', 'title': 'Beispiel: Marktvorgaben (fiktiv)', 'type': 'synthetic',
                                   'version': '1', 'access': 'complete'}]
            merged = load(self.write(tmp, 'core.json', core), self.write(tmp, 'project.json', project))
            stats = export(merged, 'both', Path(tmp) / 'out')
        self.assertEqual(stats['layers'], ['core', 'demo-en-US'])
        self.assertEqual(stats['statements'], 12)

    def test_merge_core_area_project(self):
        core, project = self.split_layers()
        area = copy.deepcopy(project)
        area['layer'] = {'id': 'standards', 'kind': 'area', 'description': 'Normen (fiktiv)'}
        area['entities'] = [e for e in project['entities'] if e['id'] == 'ISO13732_1']
        project['entities'] = [e for e in project['entities'] if e['id'] != 'ISO13732_1']
        project['statements'] = []
        area['sources'] = [{'id': 'AREA-S1', 'title': 'Beispiel: Normenliste (fiktiv)', 'type': 'synthetic',
                            'version': '1', 'access': 'complete'}]
        project['sources'] = [{'id': 'S9', 'title': 'Beispiel: Marktvorgaben (fiktiv)', 'type': 'synthetic',
                               'version': '1', 'access': 'complete'}]
        with tempfile.TemporaryDirectory() as tmp:
            merged = load(*(self.write(tmp, f'{n}.json', x) for n, x in
                            (('core', core), ('area', area), ('project', project))))
            stats = export(merged, 'both', Path(tmp) / 'out')
        self.assertEqual(stats['layers'], ['core', 'standards', 'demo-en-US'])
        self.assertEqual(stats['statements'], 12)

    def test_duplicate_id_rejected(self):
        core, project = self.split_layers()
        project['sources'] = [{'id': 'S9', 'title': 'x', 'type': 'synthetic', 'version': '1', 'access': 'complete'}]
        project['entities'].append(core['entities'][0])
        with tempfile.TemporaryDirectory() as tmp:
            self.assertRaises(ValueError, load, self.write(tmp, 'core.json', core), self.write(tmp, 'project.json', project))


class ChainTests(unittest.TestCase):
    def test_hotplate_chain(self):
        d = load(EXAMPLE)
        entities = {e['id']: e for e in d['entities']}
        chains = [summarise(c, entities) for c in find_chains(d, 'Hotplate')]
        self.assertEqual([c['statements'] for c in chains], [['A2', 'A12', 'A8']])
        self.assertEqual(chains[0]['consequence'], 'Burn')

    def test_rejected_statements_skipped(self):
        d = load(EXAMPLE)
        for s in d['statements']:
            if s['id'] == 'A12':
                s['status'] = 'rejected'
        self.assertEqual(find_chains(d, 'Hotplate'), [])


    def test_chain_follows_invalidates(self):
        d = load(EXAMPLE)
        d['properties'].append({'id': 'invalidates', 'kind': 'object', 'definition': 'test'})
        ref = d['statements'][0]['refs']
        d['entities'].append({'id': 'ApprovalLost', 'kind': 'class', 'category': 'event', 'area': 'consequence',
                              'terminological': False, 'terms': [{'lang': 'de', 'text': 'Zulassung erloschen', 'role': 'preferred',
                              'status': 'candidate', 'evidence': 'synthetic', 'refs': ref}], 'definitions': [],
                              'status': 'candidate', 'evidence': 'synthetic', 'refs': ref})
        d['statements'].append({'id': 'T1', 'subject': 'Hotplate', 'predicate': 'invalidates', 'object': 'ApprovalLost',
                                'form': 'claim', 'modality': 'possible', 'context': [], 'conditions': ['Gerät wird verändert'],
                                'scope': {}, 'status': 'candidate', 'evidence': 'synthetic', 'refs': ref})
        validate(d)
        chains = [[s['id'] for s in c] for c in find_chains(d, 'Hotplate')]
        self.assertIn(['T1'], chains)


@unittest.skipUnless(shutil.which('java') and os.environ.get('ROBOT_JAR'), 'Set ROBOT_JAR to a ROBOT jar to test loading with the OWL API')
class OwlApiTests(unittest.TestCase):
    """Loads ontology.owl with the OWL API (the library Protégé uses) via ROBOT."""

    def test_owl_api_loads_classes(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'out'
            export(load(EXAMPLE), 'ontology', out)
            report = Path(tmp) / 'metrics.tsv'
            subprocess.run(['java', '-jar', os.environ['ROBOT_JAR'], 'measure', '--input', str(out / 'ontology.owl'),
                            '--metrics', 'essential', '-o', str(report)], check=True, capture_output=True)
            metrics = dict(line.split('\t')[:2] for line in report.read_text().splitlines() if '\t' in line)
        self.assertEqual(metrics['class_count'], '10')


if __name__ == '__main__':
    unittest.main()
