#!/usr/bin/env python3
"""Prüft knowledge.json und erzeugt daraus Terminologie-, Ontologie- und Claims-Dateien.

Was das Skript tut
------------------
1. Es liest eine oder mehrere Dateien im Format ``knowledge.json`` (z. B. eine
   projektübergreifende Kernschicht und eine Projektschicht) und führt sie zusammen.
2. Es prüft sie gegen ``assets/knowledge.schema.json`` und gegen fachliche Regeln,
   die ein JSON-Schema nicht ausdrücken kann (z. B. höchstens eine Vorzugsbenennung
   je Sprache, bedingte Aussagen müssen Claims sein).
3. Es schreibt in einen **neuen** Ausgabeordner:

   * ``claims.ttl``         alle Aussagen mit Status, Bedingungen, Konsequenzen, Quellen
   * ``review.csv``         Prüfliste aller Aussagen (öffnet in Tabellenkalkulationen)
   * ``export-report.json`` Zählwerte und Warnungen
   * Modus ``terminology``: ``terminology.tbx`` (TBX-Basic) und ``concepts.ttl`` (SKOS)
   * Modus ``ontology``:    ``ontology.owl`` (RDF/XML, z. B. für Protégé) und ``ontology.ttl``
   * Modus ``both``:        beides

Nur freigegebene (``approved``) Einträge erscheinen in TBX, SKOS und OWL. Claims
(bedingte, mögliche oder kontextabhängige Aussagen) werden nie zu OWL-Axiomen.

Das Skript arbeitet deterministisch: kein Sprachmodell, kein Netzzugriff, kein Reasoner.

Aufruf
------
    python scripts/export.py knowledge.json --mode terminology --out NEUER_ORDNER
    python scripts/export.py core.json projekt.json --mode both --out NEUER_ORDNER

Benötigt Python 3.10+ sowie ``rdflib`` und ``jsonschema`` (siehe requirements.txt).
"""
from __future__ import annotations

import argparse
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from jsonschema import Draft202012Validator
from rdflib import BNode, Graph, Literal, Namespace, OWL, RDF, RDFS, SKOS, URIRef, XSD
from rdflib.compare import isomorphic

SKILL_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = SKILL_ROOT / 'assets' / 'knowledge.schema.json'

#: Namensraum für Metadaten (Status, Evidenz, Quellenverweise) in den RDF-Ausgaben.
META = Namespace('https://example.org/consequence-aware-skills/meta#')
#: XML-Namensraum von TBX (ISO 30042:2019).
TBX = 'urn:iso:std:iso:30042:ed-2'
XML_NS = 'http://www.w3.org/XML/1998/namespace'

#: Prädikate, die auf Standardvokabular abgebildet werden statt auf eigene Properties.
BUILTIN = {'subClassOf': RDFS.subClassOf, 'instanceOf': RDF.type, 'related': SKOS.related}
#: Prädikate, die nur Möglichkeiten ausdrücken und deshalb immer Claims sein müssen.
POTENTIAL = {'canCause', 'canPrevent', 'promotes', 'enables', 'invalidates', 'triggersRequirement',
             'notAutomaticallyEquivalentTo'}
#: Benennungsrollen, die in TBX, SKOS und OWL ausgegeben werden.
EXPORTED_TERM_ROLES = ('preferred', 'alternative', 'do_not_translate')


# --------------------------------------------------------------------------- Laden

def load(*paths: str | Path) -> dict:
    """Liest eine oder mehrere knowledge.json-Dateien, prüft das Schema und führt sie zusammen.

    Mehrere Dateien sind Schichten desselben Wissensraums (z. B. Kern und Projekt).
    Sie müssen denselben ``base_iri`` haben. Jede ID darf nur in einer Schicht
    definiert sein; Eigenschaften dürfen doppelt vorkommen, wenn sie identisch sind.
    """
    validator = Draft202012Validator(json.loads(SCHEMA_PATH.read_text(encoding='utf-8')))
    layers = []
    for path in paths:
        data = json.loads(Path(path).read_text(encoding='utf-8'))
        validator.validate(data)
        layers.append(data)
    return layers[0] if len(layers) == 1 else merge_layers(layers)


def merge_layers(layers: list[dict]) -> dict:
    """Führt mehrere Schichten zu einem Datenbestand zusammen und meldet ID-Konflikte."""
    base_iris = {layer['base_iri'] for layer in layers}
    if len(base_iris) != 1:
        raise ValueError(f'Layers use different base_iri values: {sorted(base_iris)}')
    merged = {'base_iri': base_iris.pop(), 'sources': [], 'entities': [], 'properties': [],
              'statements': [], 'issues': [], 'changes': [],
              'layers': [layer.get('layer', {'id': f'layer{i + 1}', 'kind': 'project'})
                         for i, layer in enumerate(layers)]}
    for key in ('sources', 'entities', 'properties', 'statements'):
        seen: dict[str, dict] = {}
        for layer in layers:
            for item in layer[key]:
                previous = seen.get(item['id'])
                if previous is None:
                    seen[item['id']] = item
                    merged[key].append(item)
                elif not (key == 'properties' and previous == item):
                    raise ValueError(f'ID {item["id"]!r} is defined in more than one layer ({key})')
    for layer in layers:
        merged['issues'] += layer['issues']
        merged['changes'] += layer['changes']
    return merged


# ------------------------------------------------------------------- Fachliche Prüfung

def index_by_id(rows: list[dict]) -> dict[str, dict]:
    """Gibt ein Wörterbuch ID → Eintrag zurück und bricht bei doppelten IDs ab."""
    out = {row['id']: row for row in rows}
    if len(out) != len(rows):
        raise ValueError('Duplicate IDs')
    return out


def validate(d: dict):
    """Prüft fachliche Regeln, die das JSON-Schema nicht abdeckt.

    Gibt ``(entities, properties, statements, sources, warnings)`` als Wörterbücher
    nach ID zurück. Harte Fehler lösen ``ValueError`` aus; Hinweise, die eine
    menschliche Prüfung brauchen (z. B. mögliche Homonymie), stehen in ``warnings``.
    """
    entities, properties, statements, sources = (
        index_by_id(d[key]) for key in ('entities', 'properties', 'statements', 'sources'))
    if set(entities) & set(properties) or set(properties) & set(BUILTIN):
        raise ValueError('IRI or built-in property collision')
    warnings: list[str] = []

    def check_refs(item: dict) -> None:
        for ref in item['refs']:
            if ref['source'] not in sources:
                raise ValueError(f"Unknown source {ref['source']}")

    for entity in entities.values():
        _validate_entity(entity, check_refs)
    warnings += _homonym_warnings(entities)

    for prop in properties.values():
        if (prop['kind'] == 'data') != ('datatype' in prop):
            raise ValueError(f"Data property datatype missing or unexpected: {prop['id']}")

    undeclared = sorted({s['predicate'] for s in statements.values()} - set(properties) - set(BUILTIN))
    if undeclared:
        raise ValueError(
            f"Unknown predicate {', '.join(undeclared)}: declare each in 'properties' "
            "(id, kind, definition; see references/relations.md and references/data-model.md)")
    for statement in statements.values():
        check_refs(statement)
        _validate_statement(statement, entities, properties)
    return entities, properties, statements, sources, warnings


def _validate_entity(entity: dict, check_refs) -> None:
    """Eine Entität: Quellen vorhanden, keine doppelten Benennungen, höchstens eine Vorzugsbenennung je Sprache."""
    check_refs(entity)
    seen, preferred = set(), set()
    for term in entity['terms']:
        check_refs(term)
        key = (term['lang'].lower(), term['text'].casefold().strip())
        if key in seen:
            raise ValueError(f"Duplicate term {entity['id']}: {key}")
        seen.add(key)
        if term['role'] == 'preferred' and term['status'] != 'rejected':
            if key[0] in preferred:
                raise ValueError(f"Multiple preferred labels {entity['id']} {key[0]}")
            preferred.add(key[0])
    for definition in entity['definitions']:
        check_refs(definition)
    if (entity['terminological'] and entity['status'] == 'approved'
            and not any(t['status'] == 'approved' and t['role'] == 'preferred' for t in entity['terms'])):
        raise ValueError(f"No approved preferred term: {entity['id']}")


def _homonym_warnings(entities: dict[str, dict]) -> list[str]:
    """Warnt, wenn verschiedene Begriffe dieselbe Vorzugsbenennung in derselben Sprache tragen."""
    labels: dict[tuple[str, str], set[str]] = defaultdict(set)
    for entity in entities.values():
        for term in entity['terms']:
            if term['role'] == 'preferred' and term['status'] != 'rejected':
                labels[(term['lang'].lower(), term['text'].casefold())].add(entity['id'])
    return [f'Same label, distinct IDs (review homonymy): {key}: {sorted(ids)}'
            for key, ids in labels.items() if len(ids) > 1]


def _validate_statement(s: dict, entities: dict, properties: dict) -> None:
    """Eine Aussage: Referenzen existieren und die gewählte Form passt zu Subjekt, Prädikat und Objekt."""
    subject, predicate, obj, form = s['subject'], s['predicate'], s['object'], s['form']
    if subject not in entities or any(c not in entities for c in s['context']):
        raise ValueError(f"Unknown entity: {s['id']}")
    if predicate not in properties and predicate not in BUILTIN:
        raise ValueError(f'Unknown predicate {predicate}')
    prop = properties.get(predicate)
    if isinstance(obj, str):
        if obj not in entities:
            raise ValueError(f'Unknown object {obj}')
        if prop and prop['kind'] != 'object':
            raise ValueError('Data property requires literal')
    else:
        if not prop or prop['kind'] != 'data' or prop['datatype'] != obj['datatype']:
            raise ValueError('Literal/property datatype mismatch')
        to_literal(obj)

    kind = lambda i: entities[i]['kind']  # noqa: E731
    is_entity = isinstance(obj, str)
    rules = {
        'subclass': predicate == 'subClassOf' and is_entity and kind(subject) == kind(obj) == 'class',
        'instance': predicate == 'instanceOf' and is_entity and kind(subject) == 'individual' and kind(obj) == 'class',
        'some': bool(prop) and prop['kind'] == 'object' and is_entity and kind(subject) == kind(obj) == 'class',
        'assertion': bool(prop) and kind(subject) == 'individual' and (not is_entity or kind(obj) == 'individual'),
        'claim': True,
    }
    if not rules[form]:
        raise ValueError(f"Invalid {form}: {s['id']}")
    conditional = s['context'] or s['conditions'] or s['scope'] or s['modality'] != 'factual'
    if form != 'claim' and (conditional or predicate in POTENTIAL):
        raise ValueError(f"Contextual/modal statement must be a claim: {s['id']}")


def to_literal(value: dict) -> Literal:
    """Wandelt ein typisiertes JSON-Literal ``{"value": ..., "datatype": ...}`` in ein RDF-Literal um.

    Dezimalzahlen erhalten immer einen Dezimalpunkt (``230`` → ``230.0``), damit
    RDF/XML und Turtle identische Graphen ergeben.
    """
    v, datatype = value['value'], value['datatype']
    if datatype == 'boolean' and type(v) is not bool:
        raise ValueError('Expected boolean')
    if datatype == 'integer' and type(v) is not int:
        raise ValueError('Expected integer')
    if datatype == 'decimal':
        if isinstance(v, bool) or not isinstance(v, (int, float, str)):
            raise ValueError('Expected decimal')
        number = Decimal(str(v))
        if not number.is_finite():
            raise ValueError('Non-finite decimal')
        text = format(number, 'f')
        v = text if '.' in text else text + '.0'
    if datatype in ('string', 'dateTime') and not isinstance(v, str):
        raise ValueError('Expected string')
    if datatype == 'dateTime':
        if 'T' not in v:
            raise ValueError('Expected dateTime with T')
        datetime.fromisoformat(v.replace('Z', '+00:00'))
    return Literal(v, datatype=XSD[datatype])


# ---------------------------------------------------------------------- Export

class Exporter:
    """Erzeugt die Ausgabedateien aus einem geprüften Datenbestand."""

    def __init__(self, d: dict):
        self.d = d
        self.entities, self.properties, self.statements, self.sources, self.warnings = validate(d)
        self.ns = Namespace(d['base_iri'])

    # -- kleine Helfer
    def iri(self, local_id: str) -> URIRef:
        """IRI einer Entität oder Eigenschaft."""
        return self.ns[local_id]

    def record_iri(self, kind: str, local_id: str) -> URIRef:
        """IRI eines Quellen- oder Claim-Datensatzes (``…source/S1``, ``…claim/A1``)."""
        return URIRef(f"{self.d['base_iri']}{kind}/{local_id}")

    def predicate(self, name: str) -> URIRef:
        return BUILTIN.get(name, self.iri(name))

    def object_node(self, obj):
        return self.iri(obj) if isinstance(obj, str) else to_literal(obj)

    def new_graph(self) -> Graph:
        g = Graph()
        for prefix, ns in (('f', self.ns), ('meta', META), ('skos', SKOS), ('owl', OWL)):
            g.bind(prefix, ns)
        return g

    @staticmethod
    def approved(item: dict) -> bool:
        return item['status'] == 'approved'

    def owl_eligible(self, s: dict) -> bool:
        """True, wenn eine Aussage als OWL-Axiom exportiert wird (freigegeben, kein Claim, Entitäten freigegeben)."""
        obj = s['object']
        return (self.approved(s) and s['form'] != 'claim' and self.approved(self.entities[s['subject']])
                and (not isinstance(obj, str) or self.approved(self.entities[obj])))

    # -- Ausgaben
    def write_claims(self, out: Path) -> None:
        """Schreibt alle Quellen und Aussagen (auch Kandidaten und verworfene) als Arbeitsgraph."""
        g = self.new_graph()
        for src in self.sources.values():
            node = self.record_iri('source', src['id'])
            g.add((node, RDF.type, META.Source))
            for key, value in src.items():
                if key != 'id':
                    g.add((node, META[key], Literal(value)))
        for s in self.statements.values():
            node = self.record_iri('claim', s['id'])
            g.add((node, RDF.type, META.Claim))
            g.add((node, META.subject, self.iri(s['subject'])))
            g.add((node, META.predicate, self.predicate(s['predicate'])))
            g.add((node, META.object, self.object_node(s['object'])))
            self._add_provenance(g, node, s)
            for key in ('form', 'modality'):
                g.add((node, META[key], Literal(s[key])))
            for c in s['context']:
                g.add((node, META.context, self.iri(c)))
            for c in s['conditions']:
                g.add((node, META.condition, Literal(c)))
            for key, value in s['scope'].items():
                g.add((node, META.scope, Literal(f'{key}: {value}')))
            for key, value in s.get('consequence', {}).items():
                g.add((node, META['consequence_' + key], Literal(value)))
        for entity in self.entities.values():
            if 'area' in entity:
                g.add((self.iri(entity['id']), META.area, Literal(entity['area'])))
        g.serialize(out / 'claims.ttl', format='turtle')

    def _add_provenance(self, g: Graph, node, item: dict) -> None:
        """Hängt Status, Evidenzgrad und Quellenverweise an einen Knoten."""
        for key in ('status', 'evidence'):
            g.add((node, META[key], Literal(item[key])))
        for ref in item['refs']:
            record = BNode()
            g.add((node, META.evidenceRecord, record))
            g.add((record, META.source, self.record_iri('source', ref['source'])))
            g.add((record, META.locator, Literal(ref['locator'])))
            if 'note' in ref:
                g.add((record, META.note, Literal(ref['note'])))

    def write_terminology(self, out: Path) -> int:
        """Schreibt TBX-Basic (``terminology.tbx``) und SKOS (``concepts.ttl``); gibt die Zahl der Begriffe zurück."""
        g = self.new_graph()
        scheme = URIRef(self.d['base_iri'] + 'scheme')
        g.add((scheme, RDF.type, SKOS.ConceptScheme))
        eligible = {i: e for i, e in self.entities.items() if self.approved(e) and e['terminological']}

        ET.register_namespace('', TBX)
        q = lambda name: f'{{{TBX}}}{name}'  # noqa: E731

        def element(parent, name, text=None, **attrs):
            el = ET.SubElement(parent, q(name), attrs)
            el.text = text
            return el

        root = ET.Element(q('tbx'), {'type': 'TBX-Basic', 'style': 'dca', f'{{{XML_NS}}}lang': 'en'})
        source_desc = element(element(element(root, 'tbxHeader'), 'fileDesc'), 'sourceDesc')
        element(source_desc, 'p', 'Approved terminology subset; provenance and relations in accompanying knowledge.json.')
        body = element(element(root, 'text'), 'body')

        for entity_id, entity in sorted(eligible.items()):
            node = self.iri(entity_id)
            g.add((node, RDF.type, SKOS.Concept))
            g.add((node, SKOS.inScheme, scheme))
            entry = element(body, 'conceptEntry', id=entity_id)
            terms_by_lang = defaultdict(list)
            for term in entity['terms']:
                if self.approved(term) and term['role'] in EXPORTED_TERM_ROLES:
                    terms_by_lang[term['lang'].lower()].append(term)
                    label = SKOS.prefLabel if term['role'] == 'preferred' else SKOS.altLabel
                    g.add((node, label, Literal(term['text'], lang=term['lang'])))
            for definition in entity['definitions']:
                if self.approved(definition):
                    g.add((node, SKOS.definition, Literal(definition['text'], lang=definition['lang'])))
            for lang, terms in sorted(terms_by_lang.items()):
                lang_sec = element(entry, 'langSec', **{f'{{{XML_NS}}}lang': lang})
                for definition in entity['definitions']:
                    if self.approved(definition) and definition['lang'].lower() == lang:
                        element(lang_sec, 'descrip', definition['text'], type='definition')
                for term in terms:
                    term_sec = element(lang_sec, 'termSec')
                    element(term_sec, 'term', term['text'])
                    if 'note' in term:
                        element(term_sec, 'note', term['note'])

        for s in self.statements.values():
            self._add_skos_relation(g, s, eligible)

        g.serialize(out / 'concepts.ttl', format='turtle')
        ET.indent(root)
        ET.ElementTree(root).write(out / 'terminology.tbx', encoding='utf-8', xml_declaration=True)
        return len(eligible)

    def _add_skos_relation(self, g: Graph, s: dict, eligible: dict) -> None:
        """Übernimmt eine freigegebene, unbedingte Begriffsbeziehung in SKOS.

        Nur ``subClassOf`` wird ``skos:broader``. Andere Relationen erscheinen als
        Begriffsverknüpfung in einem eigenen Namensraum, damit sie nicht als
        OWL-Aussagen über Instanzen missverstanden werden.
        """
        subject, obj = s['subject'], s['object']
        if subject not in eligible or not isinstance(obj, str) or obj not in eligible:
            return
        if not self.approved(s) or s['context'] or s['conditions'] or s['scope'] or s['modality'] != 'factual':
            return
        if s['form'] == 'subclass':
            g.add((self.iri(subject), SKOS.broader, self.iri(obj)))
        elif s['predicate'] == 'related':
            g.add((self.iri(subject), SKOS.related, self.iri(obj)))
        elif s['form'] in ('some', 'assertion') or (
                s['form'] == 'claim' and s['predicate'] not in POTENTIAL and s['predicate'] in self.properties):
            relation = URIRef(f"{META}conceptRelation/{s['predicate']}")
            g.add((relation, RDF.type, RDF.Property))
            comment = self.properties[s['predicate']]['definition'] + \
                ' (concept-level link; consult claim record for original semantics)'
            g.add((relation, RDFS.comment, Literal(comment)))
            g.add((self.iri(subject), relation, self.iri(obj)))

    def write_ontology(self, out: Path) -> int:
        """Schreibt die OWL-Ontologie als RDF/XML (``ontology.owl``) und Turtle (``ontology.ttl``).

        Gibt die Zahl der exportierten Axiome zurück. Jedes Axiom ist mit
        ``meta:claimRef`` auf seinen Datensatz in ``claims.ttl`` annotiert.
        """
        g = self.new_graph()
        ontology = URIRef(self.d['base_iri'].rstrip('#/'))
        g.add((ontology, RDF.type, OWL.Ontology))
        g.add((ontology, RDFS.comment, Literal('Exported by knowledge-space-builder (consequence-aware-skills).')))
        for annotation in (SKOS.definition, SKOS.altLabel, META.claimRef, META.unit):
            g.add((annotation, RDF.type, OWL.AnnotationProperty))

        for prop_id, prop in self.properties.items():
            node = self.iri(prop_id)
            g.add((node, RDF.type, OWL.ObjectProperty if prop['kind'] == 'object' else OWL.DatatypeProperty))
            g.add((node, RDFS.label, Literal(prop_id)))
            g.add((node, RDFS.comment, Literal(prop['definition'])))
            if prop['kind'] == 'data':
                g.add((node, RDFS.range, XSD[prop['datatype']]))
            if 'unit' in prop:
                g.add((node, META.unit, Literal(prop['unit'])))
        if all(p in self.properties and self.properties[p]['kind'] == 'object' for p in ('partOf', 'hasPart')):
            g.add((self.iri('partOf'), OWL.inverseOf, self.iri('hasPart')))

        for entity_id, entity in self.entities.items():
            if not self.approved(entity):
                continue
            node = self.iri(entity_id)
            g.add((node, RDF.type, OWL.Class if entity['kind'] == 'class' else OWL.NamedIndividual))
            for term in entity['terms']:
                if self.approved(term) and term['role'] in EXPORTED_TERM_ROLES:
                    label = RDFS.label if term['role'] == 'preferred' else SKOS.altLabel
                    g.add((node, label, Literal(term['text'], lang=term['lang'])))
            for definition in entity['definitions']:
                if self.approved(definition):
                    g.add((node, SKOS.definition, Literal(definition['text'], lang=definition['lang'])))

        count = 0
        for s in self.statements.values():
            if not self.owl_eligible(s):
                continue
            subject, predicate, obj = self.iri(s['subject']), self.predicate(s['predicate']), self.object_node(s['object'])
            if s['form'] == 'some':
                restriction = BNode()
                g.add((restriction, RDF.type, OWL.Restriction))
                g.add((restriction, OWL.onProperty, predicate))
                g.add((restriction, OWL.someValuesFrom, obj))
                predicate, obj = RDFS.subClassOf, restriction
            g.add((subject, predicate, obj))
            axiom = BNode()
            g.add((axiom, RDF.type, OWL.Axiom))
            g.add((axiom, OWL.annotatedSource, subject))
            g.add((axiom, OWL.annotatedProperty, predicate))
            g.add((axiom, OWL.annotatedTarget, obj))
            g.add((axiom, META.claimRef, self.record_iri('claim', s['id'])))
            count += 1

        g.serialize(out / 'ontology.owl', format='pretty-xml')
        g.serialize(out / 'ontology.ttl', format='turtle')
        if not isomorphic(Graph().parse(out / 'ontology.owl'), Graph().parse(out / 'ontology.ttl')):
            raise AssertionError('RDF/XML and Turtle serialisations differ')
        return count

    def write_review_csv(self, out: Path) -> None:
        """Schreibt eine Prüfliste aller Aussagen (UTF-8 mit BOM, damit Excel Umlaute korrekt zeigt)."""
        with (out / 'review.csv').open('w', encoding='utf-8-sig', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['id', 'subject', 'predicate', 'object', 'status', 'modality', 'native_eligible'])
            for s in self.statements.values():
                writer.writerow([s['id'], s['subject'], s['predicate'], json.dumps(s['object'], ensure_ascii=False),
                                 s['status'], s['modality'], self.owl_eligible(s)])


def export(d: dict, mode: str, out: str | Path) -> dict:
    """Prüft den Datenbestand ``d`` und schreibt die Ausgaben für ``mode`` in den neuen Ordner ``out``.

    ``mode`` ist ``terminology``, ``ontology`` oder ``both``. Existiert ``out``
    bereits, bricht die Funktion ab, damit keine früheren Ergebnisse überschrieben
    werden. Gibt die Zählwerte zurück, die auch in ``export-report.json`` stehen.
    """
    exporter = Exporter(d)
    out = Path(out)
    if out.exists():
        raise SystemExit(f'Output folder {out} already exists; choose a new folder.')
    out.mkdir(parents=True)

    exporter.write_claims(out)
    stats = {'entities': len(exporter.entities), 'statements': len(exporter.statements),
             'claims_exported': len(exporter.statements), 'warnings': exporter.warnings}
    if 'layers' in d:
        stats['layers'] = [layer['id'] for layer in d['layers']]
    if mode in ('terminology', 'both'):
        stats['skos_concepts'] = exporter.write_terminology(out)
    if mode in ('ontology', 'both'):
        stats['owl_native_statements'] = exporter.write_ontology(out)
    exporter.write_review_csv(out)
    (out / 'export-report.json').write_text(json.dumps(stats, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('inputs', nargs='+', help='eine oder mehrere knowledge.json-Dateien (z. B. Kern, dann Projekt)')
    parser.add_argument('--mode', choices=['terminology', 'ontology', 'both'], default='terminology')
    parser.add_argument('--out', required=True, help='neuer Ausgabeordner (darf noch nicht existieren)')
    args = parser.parse_args()
    print(json.dumps(export(load(*args.inputs), args.mode, args.out), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
