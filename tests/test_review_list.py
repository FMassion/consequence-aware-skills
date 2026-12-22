"""Regression tests for review_list.py (approval list and transfer of decisions). Mechanics only."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / 'skills/knowledge-space-builder/scripts/review_list.py'
EXAMPLE = REPO / 'examples/lab-hotplate/2-knowledge-space/knowledge.json'
COMMITTED = REPO / 'examples/lab-hotplate/4-review'
sys.path.insert(0, str(SCRIPT.parent))
from review_list import (apply, check, classify, items, locate, parse_numbers, read_list, term_rows,  # noqa: E402
                         write_list)  # noqa: E402


class ReviewListTests(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(EXAMPLE.read_text(encoding='utf-8'))
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)

    def rows(self, **kw):
        return items(self.d, **kw)

    def test_only_candidates_by_default(self):
        rows = self.rows()
        self.assertTrue(rows)
        self.assertTrue(all(r['Status'] == 'Vorschlag' for r in rows))
        self.assertGreater(len(self.rows(include_final=True)), len(rows))

    def test_critical_group_first_and_numbered(self):
        rows = self.rows()
        self.assertEqual([r['Nr'] for r in rows], list(range(1, len(rows) + 1)))
        self.assertIn('kritisch', {r['Kritikalität'] for r in rows if r['Gruppe'] == rows[0]['Gruppe']})

    def test_filter_by_ids(self):
        rows = self.rows(ids={'MarketUS'})
        self.assertTrue(rows)
        self.assertTrue(all(r['Gruppe'] == 'US-Markt' for r in rows))

    def test_keys_resolve(self):
        for row in self.rows(include_final=True):
            locate(self.d, row['Schlüssel'])

    def test_roundtrip_csv_and_apply(self):
        write_list(self.rows(), self.tmp, 'test')
        listed = read_list(self.tmp / 'approval-list.csv')
        evidence_before = [s['evidence'] for s in self.d['statements']]
        result = apply(self.d, listed, {1: 'OK', 2: 'Verwerfen', 3: 'Ändern: Definition ergänzen'},
                       'Maria Beispiel', 'Terminologin', '2026-12-21', 'D9')
        self.assertEqual(result['approved'], [1])
        self.assertEqual(result['rejected'], [2])
        self.assertEqual(len(result['change']), 1)
        self.assertEqual(locate(self.d, listed[0]['Schlüssel'])['status'], 'approved')
        self.assertEqual(locate(self.d, listed[1]['Schlüssel'])['status'], 'rejected')
        self.assertEqual(locate(self.d, listed[2]['Schlüssel'])['status'], 'candidate')
        self.assertEqual([s['evidence'] for s in self.d['statements']], evidence_before)
        self.assertEqual(len([c for c in self.d['changes'] if c.startswith('D9 ')]), 2)
        self.assertEqual(check(self.d), [])

    def test_stale_list_is_not_applied(self):
        listed = [dict(r, Schlüssel=r['Schlüssel']) for r in self.rows()]
        locate(self.d, listed[0]['Schlüssel'])['status'] = 'rejected'
        result = apply(self.d, listed, {1: 'ok'}, 'X', 'Y', '2026-12-21', 'D1')
        self.assertEqual(result['approved'], [])
        self.assertEqual(len(result['skipped']), 1)
        self.assertEqual(locate(self.d, listed[0]['Schlüssel'])['status'], 'rejected')

    def test_approved_concept_needs_approved_preferred_term(self):
        d = copy.deepcopy(self.d)
        entity = next(e for e in d['entities'] if e['id'] == 'MarketUS')
        entity['terminological'] = True
        self.d = d
        rows = self.rows(ids={'MarketUS'})
        entity_nr = next(r['Nr'] for r in rows if r['Art'] == 'Begriff')
        apply(d, rows, {entity_nr: 'ok'}, 'X', 'Y', '2026-12-21', 'D1')
        self.assertTrue(check(d))

    def test_decision_words_and_numbers(self):
        self.assertEqual(classify(' OK '), 'approved')
        self.assertEqual(classify('verwerfen'), 'rejected')
        self.assertEqual(classify(''), 'open')
        self.assertEqual(classify('Ändern: x'), 'change')
        with self.assertRaises(ValueError):
            classify('vielleicht')
        self.assertEqual(parse_numbers('1-3, 7'), [1, 2, 3, 7])
        self.assertEqual(parse_numbers('4–5'), [4, 5])

    def test_cli_writes_decisions(self):
        knowledge = self.tmp / 'knowledge.json'
        knowledge.write_text(EXAMPLE.read_text(encoding='utf-8'), encoding='utf-8')
        run = lambda *a: subprocess.run([sys.executable, str(SCRIPT), *a], capture_output=True, text=True, cwd=self.tmp)  # noqa: E731
        self.assertEqual(run('make', 'knowledge.json', '--out', 'p1').returncode, 0)
        r = run('apply', 'knowledge.json', 'p1/approval-list.csv', '--decide', '1=ok', '--by', 'X', '--role', 'Y',
                '--decision-id', 'D1', '--decisions', 'decisions.md', '--date', '2026-12-21')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('| D1 | 2026-12-21 |', (self.tmp / 'decisions.md').read_text(encoding='utf-8'))
        r = run('apply', 'knowledge.json', 'p1/approval-list.csv', '--decide', '2=vielleicht', '--by', 'X',
                '--role', 'Y', '--decision-id', 'D2')
        self.assertEqual(r.returncode, 2)

    def test_compact_list_one_row_per_concept(self):
        rows = self.rows(compact=True)
        self.assertLess(len(rows), len(self.rows()))
        concept = next(r for r in rows if r['Schlüssel'] == 'concept:MarketUS')
        result = apply(self.d, rows, {concept['Nr']: 'ok'}, 'X', 'Y', '2026-12-21', 'D1')
        self.assertEqual(result['approved'], [concept['Nr']])
        entity = locate(self.d, 'entity:MarketUS')
        self.assertEqual(entity['status'], 'approved')
        self.assertTrue(all(t['status'] == 'approved' for t in entity['terms']))
        self.assertEqual(check(self.d), [])

    def test_hypothesis_is_shown_as_no_evidence(self):
        row = next(r for r in self.rows() if r['Schlüssel'] == 'entity:MarketUS')
        self.assertTrue(row['Beleg'].startswith('kein Beleg'))

    def test_unknown_number_and_query_not_transferred(self):
        rows = self.rows()
        result = apply(self.d, rows, {1: 'ok', 2: 'Rückfrage', 999: 'ok'}, 'X', 'Y', '2026-12-21', 'D1')
        self.assertEqual(result['approved'], [1])
        self.assertEqual(result['query'], [2])
        self.assertEqual(result['unknown'], [999])
        self.assertEqual(locate(self.d, rows[1]['Schlüssel'])['status'], 'candidate')

    def test_compact_evidence_follows_concept(self):
        entity = next(e for e in self.d['entities'] if e['id'] == 'FlammableLiquid')
        row = next(r for r in self.rows(compact=True) if r['Schlüssel'] == 'concept:FlammableLiquid')
        self.assertEqual(row['Beleg'].startswith('kein Beleg'), entity['evidence'] == 'hypothesis')

    def test_critical_chain_ranks_first_and_is_included(self):
        d = self.d
        d['entities'] += [
            {**copy.deepcopy(next(e for e in d['entities'] if e['id'] == 'MarketUS')), 'id': x, 'terms': []}
            for x in ('Trigger', 'Start', 'Injury')]
        base = next(s for s in d['statements'] if s['form'] == 'claim' and s['predicate'] == 'canCause')
        d['statements'] += [
            {**copy.deepcopy(base), 'id': 'A90', 'subject': 'Trigger', 'predicate': base['predicate'],
             'object': 'Start', 'consequence': None},
            {**copy.deepcopy(base), 'id': 'A91', 'subject': 'Start', 'object': 'Injury',
             'consequence': {'class': 'physical', 'category': 'health', 'severity': 'critical'}}]
        for s in d['statements'][-2:]:
            s['status'] = 'candidate'
            if s['consequence'] is None:
                del s['consequence']
        rows = items(d, ids={'Trigger', 'MarketUS'})
        self.assertIn('statement:A91', {r['Schlüssel'] for r in rows})
        self.assertIn(rows[0]['Schlüssel'].split(':')[1], {'A90', 'A91', 'Trigger', 'Start'})

    def test_terminology_table_contains_candidates(self):
        fields, rows = term_rows(self.d)
        self.assertIn('de', fields)
        self.assertIn('en', fields)
        cells = ' '.join(r['de'] for r in rows)
        self.assertIn('(Vorschlag', cells)
        self.assertEqual(len({r['ID'] for r in rows}), len(rows))

    def test_example_list_up_to_date(self):
        write_list(self.rows(), self.tmp, 'knowledge.json')
        for name in ('approval-list.md', 'approval-list.csv'):
            with self.subTest(file=name):
                self.assertEqual((self.tmp / name).read_bytes(), (COMMITTED / name).read_bytes(),
                                 'examples/lab-hotplate/4-review neu erzeugen')


if __name__ == '__main__':
    unittest.main()
