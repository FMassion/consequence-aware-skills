#!/usr/bin/env python3
"""Prüfliste aus knowledge.json erzeugen und Entscheidungen zurückübertragen.

Fachleute sollen Statuswerte nicht in JSON bearbeiten müssen. Dieses Skript

* ``make``  erzeugt aus ``knowledge.json`` eine Prüfliste: ``approval-list.md`` zum Lesen
  (gruppiert je Begriff, mit Beleg und Fundstelle) und ``approval-list.csv`` zum Ausfüllen
  in einer Tabellenkalkulation (Spalte „Entscheidung“: OK, Verwerfen, Offen, Ändern: …);
* ``make --compact`` fasst je Begriff Begriff, Benennungen und Definitionen zu einer Zeile
  zusammen (für lange Listen); Aussagen bleiben einzelne Zeilen;
* ``terms`` erzeugt eine lesbare Terminologietabelle (``terminology-table.md``/``.csv``, eine
  Zeile je Begriff, Sprachen als Spalten) mit allen Benennungen und ihrem Status, auch vor jeder Bestätigung (Arbeitsstand, keine Freigabe);
* ``apply`` überträgt (Entscheidungen: OK, Verwerfen, Offen, Rückfrage, Ändern: …) die Entscheidungen zurück: setzt den Prüfstatus (``approved`` /
  ``rejected``), ändert nie den Evidenzgrad, protokolliert jede Änderung in ``changes``
  und gibt eine Zeile für ``decisions.md`` aus (oder hängt sie an).

Entscheidungen aus dem Gespräch („Nr. 1–5 OK, Nr. 7 verwerfen“) lassen sich mit
``--decide`` übergeben, ohne die CSV-Datei zu bearbeiten. „Ändern: …“ wird nicht
automatisch umgesetzt, sondern als Auftrag gemeldet.

Nur Python-Standardbibliothek. Ist ``export.py`` mit seinen Paketen nutzbar, prüft
``apply`` das Ergebnis zusätzlich mit dessen Schema- und Fachregeln.

Aufruf
------
    python scripts/review_list.py make knowledge.json --out pruefung-1
    python scripts/review_list.py make knowledge.json --ids HeatingSurface,Burn --out pruefung-1
    python scripts/review_list.py make knowledge.json --compact --out pruefung-1
    python scripts/review_list.py terms knowledge.json --out terminologie
    python scripts/review_list.py apply knowledge.json pruefung-1/approval-list.csv \\
        --by "Name" --role "Terminologin" --decision-id D3 --decisions decisions.md
    python scripts/review_list.py apply knowledge.json pruefung-1/approval-list.csv \\
        --decide "1-5=ok" --decide "7=verwerfen" --by "Name" --role "Technik" --decision-id D4
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path

STATUS_DE = {'candidate': 'Vorschlag', 'approved': 'bestätigt', 'rejected': 'verworfen'}
STATUS_CODE = {v: k for k, v in STATUS_DE.items()}
EVIDENCE_DE = {'explicit': 'belegt', 'derived': 'abgeleitet', 'hypothesis': 'Annahme',
               'synthetic': 'künstliche Beispieldaten'}
ROLE_DE = {'preferred': 'Vorzugsbenennung', 'alternative': 'zulässige Benennung',
           'deprecated': 'abgelehnte Benennung', 'do_not_translate': 'nicht übersetzen'}
KIND_DE = {'entity': 'Begriff', 'term': 'Benennung', 'definition': 'Definition', 'statement': 'Aussage',
           'concept': 'Begriff mit Benennungen'}
MODALITY_DE = {'factual': '', 'possible': 'möglich', 'required': 'erforderlich', 'prohibited': 'verboten',
               'recommended': 'empfohlen', 'unknown': 'unklar'}
KIND_ENTITY_DE = {'class': 'allgemeiner Begriff', 'individual': 'Einzelgegenstand'}
SEVERITY_RANK = {'critical': 0, 'major': 1, 'minor': 2}
SEVERITY_DE = {'critical': 'kritisch', 'major': 'wesentlich', 'minor': 'gering'}

DECISIONS = {
    'approved': {'ok', 'ja', 'yes', 'bestätigt', 'bestätigen', 'freigeben', 'freigegeben', 'approve', 'approved', '✓'},
    'rejected': {'verwerfen', 'verworfen', 'nein', 'no', 'reject', 'rejected', 'ablehnen', 'abgelehnt'},
    'open': {'', 'offen', 'open'},
    'query': {'rückfrage', 'rueckfrage', 'nachfragen', 'unklar', '?'},
}
CHANGE_PREFIXES = ('ändern', 'aendern', 'change', 'korrigieren', 'korrektur')
#: Ab dieser Zeilenzahl empfiehlt ``make`` die kompakte Liste.
LONG_LIST = 40
CSV_FIELDS = ['Nr', 'Gruppe', 'Art', 'Sprache', 'Inhalt', 'Beleg', 'Fundstelle', 'Status', 'Kritikalität',
              'Entscheidung', 'Anmerkung', 'Schlüssel']


# ------------------------------------------------------------------------ Lesen

def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding='utf-8'))


def label(entity: dict, lang: str = 'de') -> str:
    """Lesbare Bezeichnung einer Entität: Vorzugsbenennung in ``lang``, sonst die erste, sonst die ID."""
    preferred = [t for t in entity['terms'] if t['role'] == 'preferred' and t['status'] != 'rejected']
    for term in preferred:
        if term['lang'].lower().startswith(lang):
            return term['text']
    return preferred[0]['text'] if preferred else entity['id']


def refs_text(item: dict, sources: dict) -> tuple[str, str]:
    """Beleg (Evidenzgrad, Quelle, Anmerkung) und Fundstelle eines Eintrags."""
    titles = sorted({f"{r['source']} {sources.get(r['source'], {}).get('title', '')}".strip() for r in item['refs']})
    notes = [r['note'] for r in item['refs'] if r.get('note')]
    if item['evidence'] == 'hypothesis':
        # Ein Quellenverweis zeigt hier nur, woher der Vorschlag stammt; er belegt ihn nicht.
        text = f"kein Beleg (Annahme); Bezug: {', '.join(titles)}" + (f"; Hinweis: {' / '.join(notes)}" if notes else '')
    else:
        evidence = EVIDENCE_DE.get(item['evidence'], item['evidence'])
        text = f"{evidence}; {', '.join(titles)}" + (f"; „{' / '.join(notes)}“" if notes else '')
    return text, '; '.join(r['locator'] for r in item['refs'])


def object_text(obj, entities: dict, properties: dict, predicate: str) -> str:
    if isinstance(obj, str):
        return label(entities[obj]) if obj in entities else obj
    unit = properties.get(predicate, {}).get('unit', '')
    return f"{obj['value']} {unit}".strip()


def group_severity(d: dict) -> dict[str, int]:
    """Rang je Begriff für die Reihenfolge (0 = kritisch).

    Quellen: Schweregrad von Konsequenzaussagen (für ihr Subjekt und, einen Schritt zurück,
    für Subjekte von Aussagen, deren Objekt eine Konsequenz auslöst) sowie offene Fragen in
    ``issues``, die als kritisch oder wesentlich markiert sind und IDs nennen.
    """
    rank: dict[str, int] = {}

    def lift(entity_id: str, value: int) -> None:
        rank[entity_id] = min(rank.get(entity_id, 9), value)

    for s in d['statements']:
        sev = (s.get('consequence') or {}).get('severity')
        if sev and s['status'] != 'rejected':
            lift(s['subject'], SEVERITY_RANK[sev])
    for s in d['statements']:
        if isinstance(s['object'], str) and s['object'] in rank and s['status'] != 'rejected':
            lift(s['subject'], rank[s['object']])
    subjects = {s['id']: s['subject'] for s in d['statements']}
    entity_ids = {e['id'] for e in d['entities']}
    for issue in d.get('issues', []):
        low = issue.casefold()
        value = 0 if ('kritisch' in low or 'critical' in low) else 1 if ('wesentlich' in low or 'major' in low) else None
        if value is None:
            continue
        for token in re.findall(r'[A-Za-z][A-Za-z0-9_-]*', issue):
            if token in subjects:
                lift(subjects[token], value)
            elif token in entity_ids:
                lift(token, value)
    return rank


def linked_consequences(d: dict, ids: set[str]) -> set[str]:
    """Subjekte kritischer oder wesentlicher Konsequenzaussagen, die eine Aussage der Auswahl auslöst.

    Beispiel: Auswahl enthält „Startsignal causes Anlauf“; „Anlauf canCause Quetschung“ (kritisch)
    gehört dann in dieselbe Prüfliste, auch wenn „Anlauf“ kein Fachbegriff des Auftrags ist.
    """
    triggered = {s['object'] for s in d['statements']
                 if s['subject'] in ids and isinstance(s['object'], str) and s['status'] != 'rejected'}
    return {s['subject'] for s in d['statements']
            if s['subject'] in triggered and (s.get('consequence') or {}).get('severity') in ('critical', 'major')}


def concept_parts(entity: dict, include_final: bool = False) -> list[tuple[str, dict]]:
    """Begriff, Benennungen und Definitionen einer Entität als (Schlüssel, Eintrag), nur offene Vorschläge."""
    parts = [(f"entity:{entity['id']}", entity)]
    parts += [(f"term:{entity['id']}:{t['lang']}:{t['text']}", t) for t in entity['terms']]
    parts += [(f"definition:{entity['id']}:{df['lang']}:{i}", df) for i, df in enumerate(entity['definitions'])]
    return [(k, x) for k, x in parts if include_final or x['status'] == 'candidate']


def items(d: dict, ids: set[str] | None = None, include_final: bool = False, compact: bool = False) -> list[dict]:
    """Alle prüfbaren Einträge als flache Liste, gruppiert je Begriff und nach Kritikalität sortiert.

    ``compact`` fasst Begriff, Benennungen und Definitionen je Begriff zu einer Zeile zusammen.
    """
    entities = {e['id']: e for e in d['entities']}
    properties = {p['id']: p for p in d['properties']}
    sources = {s['id']: s for s in d['sources']}
    groups: dict[str, list[dict]] = {}
    severity = group_severity(d)

    def add(group: str, row: dict, item: dict) -> None:
        if not include_final and item['status'] != 'candidate':
            return
        beleg, fundstelle = refs_text(item, sources)
        row.update(Beleg=beleg, Fundstelle=fundstelle, Status=STATUS_DE[item['status']])
        groups.setdefault(group, []).append(row)

    for e in d['entities']:
        if ids and e['id'] not in ids:
            continue
        name = label(e)
        if compact:
            parts = concept_parts(e, include_final)
            if not parts:
                continue
            texts = []
            for key, x in parts:
                mark = ' [kein Beleg]' if x['evidence'] == 'hypothesis' else ''
                if key.startswith('term:'):
                    texts.append(f"{x['lang']}: {x['text']} ({ROLE_DE.get(x['role'], x['role'])}){mark}")
                elif key.startswith('definition:'):
                    texts.append(f"Definition {x['lang']}: {x['text']}{mark}")
            # Beleg des Begriffs selbst; unbelegte Teile sind im Inhalt einzeln markiert.
            beleg, fundstelle = refs_text(e, sources)
            status = 'candidate' if any(x['status'] == 'candidate' for _, x in parts) else e['status']
            groups.setdefault(e['id'], []).append({
                'Gruppe': name, 'Art': KIND_DE['concept'], 'Sprache': '',
                'Inhalt': f"{name} ({e['id']}; {KIND_ENTITY_DE.get(e['kind'], e['kind'])})"
                          + (': ' + '; '.join(texts) if texts else ''),
                'Beleg': beleg, 'Fundstelle': fundstelle, 'Status': STATUS_DE[status],
                'Kritikalität': '', 'Schlüssel': f"concept:{e['id']}"})
            continue
        add(e['id'], {'Gruppe': name, 'Art': KIND_DE['entity'], 'Sprache': '',
                      'Inhalt': f"{name} ({e['id']}; {KIND_ENTITY_DE.get(e['kind'], e['kind'])})",
                      'Kritikalität': '', 'Schlüssel': f"entity:{e['id']}"}, e)
        for t in e['terms']:
            note = f" – {t['note']}" if t.get('note') else ''
            add(e['id'], {'Gruppe': name, 'Art': KIND_DE['term'], 'Sprache': t['lang'],
                          'Inhalt': f"{t['text']} ({ROLE_DE.get(t['role'], t['role'])}){note}",
                          'Kritikalität': '', 'Schlüssel': f"term:{e['id']}:{t['lang']}:{t['text']}"}, t)
        for i, df in enumerate(e['definitions']):
            add(e['id'], {'Gruppe': name, 'Art': KIND_DE['definition'], 'Sprache': df['lang'],
                          'Inhalt': df['text'], 'Kritikalität': '',
                          'Schlüssel': f"definition:{e['id']}:{df['lang']}:{i}"}, df)
    if ids:
        ids = ids | linked_consequences(d, ids)
    for s in d['statements']:
        involved = {s['subject']} | ({s['object']} if isinstance(s['object'], str) else set())
        if ids and not involved & ids:
            continue
        subject = entities.get(s['subject'])
        name = label(subject) if subject else s['subject']
        text = f"{name} – {s['predicate']} – {object_text(s['object'], entities, properties, s['predicate'])}"
        extras = [MODALITY_DE.get(s['modality'], s['modality'])] + [f'wenn {c}' for c in s['conditions']]
        extras += [f'{k}: {v}' for k, v in s['scope'].items()]
        extras = [x for x in extras if x]
        if extras:
            text += f" ({'; '.join(extras)})"
        sev = (s.get('consequence') or {}).get('severity', '')
        add(s['subject'], {'Gruppe': name, 'Art': KIND_DE['statement'], 'Sprache': '',
                           'Inhalt': f"{s['id']}: {text}", 'Kritikalität': SEVERITY_DE.get(sev, ''),
                           'Schlüssel': f"statement:{s['id']}"}, s)

    ordered = sorted(groups, key=lambda g: (severity.get(g, 9), g.casefold()))
    rows = [row for g in ordered for row in groups[g]]
    for n, row in enumerate(rows, 1):
        row.update(Nr=n, Entscheidung='', Anmerkung='')
    return rows


# ------------------------------------------------------------------------ make

def write_list(rows: list[dict], out: Path, title: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    # Semikolon und BOM: öffnet in deutschsprachigen Tabellenkalkulationen ohne Importdialog.
    with (out / 'approval-list.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS, delimiter=';')
        writer.writeheader()
        writer.writerows(rows)
    lines = [f'# Prüfliste: {title}', '',
             'Bitte je Zeile entscheiden: **OK** (bestätigen), **Verwerfen**, **Offen** oder **Ändern: …** '
             '(mit gewünschter Änderung). Antworten können auch im Gespräch erfolgen, z. B. '
             '„Nr. 1–5 OK, Nr. 7 verwerfen“. Ausfüllbare Fassung: `approval-list.csv`.', '']
    if any(r['Art'] == KIND_DE['concept'] for r in rows):
        lines += ['Eine Zeile „Begriff mit Benennungen“ gilt für den Begriff und alle darin genannten Benennungen '
                  'und Definitionen. Soll nur ein Teil gelten: **Ändern: …** und angeben, was. '
                  '„[kein Beleg]“ markiert Vorschläge ohne Quelle.', '']
    if not rows:
        lines.append('Keine offenen Einträge.')
    group = None
    for row in rows:
        if row['Gruppe'] != group:
            group = row['Gruppe']
            lines += ['', f'## {group}', '', '| Nr | Art | Sprache | Inhalt | Beleg | Fundstelle | Status | Kritikalität | Entscheidung |',
                      '|---|---|---|---|---|---|---|---|---|']
        cells = [str(row[k]).replace('|', '\\|') for k in
                 ('Nr', 'Art', 'Sprache', 'Inhalt', 'Beleg', 'Fundstelle', 'Status', 'Kritikalität', 'Entscheidung')]
        lines.append('| ' + ' | '.join(cells) + ' |')
    (out / 'approval-list.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')


ROLE_PREFIX = {'preferred': '', 'alternative': 'zulässig: ', 'deprecated': 'nicht verwenden: ',
               'do_not_translate': 'nicht übersetzen: '}


def term_cell(term: dict) -> str:
    """Eine Benennung mit Rolle und, falls nicht bestätigt, Status in Klammern."""
    marks = [] if term['status'] == 'approved' else [STATUS_DE[term['status']]]
    if term['evidence'] == 'hypothesis':
        marks.append('kein Beleg')
    return ROLE_PREFIX.get(term['role'], '') + term['text'] + (f" ({', '.join(marks)})" if marks else '')


def term_rows(d: dict, ids: set[str] | None = None) -> tuple[list[str], list[dict]]:
    """Terminologietabelle: eine Zeile je terminologischem Begriff, Sprachen als Spalten.

    Enthält alle nicht verworfenen Benennungen unabhängig von der Bestätigung (Arbeitsstand).
    """
    entities = [e for e in d['entities'] if e['terminological'] and (not ids or e['id'] in ids)]
    langs = sorted({t['lang'] for e in entities for t in e['terms']})
    order = {'preferred': 0, 'alternative': 1, 'do_not_translate': 2, 'deprecated': 3}
    rows = []
    for e in sorted(entities, key=lambda e: label(e).casefold()):
        row = {'Begriff': label(e), 'ID': e['id'], 'Status Begriff': STATUS_DE[e['status']]}
        for lang in langs:
            terms = sorted((t for t in e['terms'] if t['lang'] == lang and t['status'] != 'rejected'),
                           key=lambda t: (order.get(t['role'], 9), t['text'].casefold()))
            row[lang] = '; '.join(term_cell(t) for t in terms)
        definitions = [df for df in e['definitions'] if df['status'] != 'rejected']
        row['Definition'] = ' / '.join(f"{df['lang']}: {df['text']}" for df in definitions)
        row['Anmerkung'] = '; '.join(f"{t['lang']}: {t['note']}" for t in e['terms'] if t.get('note'))
        rows.append(row)
    return ['Begriff', 'ID', 'Status Begriff', *langs, 'Definition', 'Anmerkung'], rows


def write_terms(fields: list[str], rows: list[dict], out: Path, title: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    with (out / 'terminology-table.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter=';')
        writer.writeheader()
        writer.writerows(rows)
    lines = [f'# Terminologietabelle (Arbeitsstand): {title}', '',
             'Eine Zeile je Begriff, Sprachen als Spalten. Benennungen ohne Zusatz sind bestätigt; '
             '„Vorschlag“ ist nicht bestätigt, „kein Beleg“ heißt ohne Quelle. Verworfene Benennungen fehlen. '
             'TBX- und SKOS-Exporte enthalten nur bestätigte Einträge; bestätigt wird über die Prüfliste.', '',
             '| ' + ' | '.join(fields) + ' |', '|' + '---|' * len(fields)]
    lines += ['| ' + ' | '.join(str(r[k]).replace('|', '\\|') for k in fields) + ' |' for r in rows]
    if not rows:
        lines.append('Keine Begriffe.')
    (out / 'terminology-table.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')


# ------------------------------------------------------------------------ apply

def read_list(path: Path) -> list[dict]:
    text = path.read_text(encoding='utf-8-sig')
    dialect = csv.Sniffer().sniff(text.splitlines()[0], delimiters=';,\t')
    return list(csv.DictReader(text.splitlines(), dialect=dialect))


def parse_numbers(spec: str) -> list[int]:
    numbers = []
    for part in re.split(r'[,\s]+', spec.strip()):
        if not part:
            continue
        m = re.fullmatch(r'(\d+)\s*[-–]\s*(\d+)', part)
        numbers += list(range(int(m[1]), int(m[2]) + 1)) if m else [int(part)]
    return numbers


def classify(value: str) -> str:
    v = value.strip().casefold()
    if v.startswith(CHANGE_PREFIXES):
        return 'change'
    for kind, words in DECISIONS.items():
        if v in words:
            return kind
    raise ValueError(f'Unbekannte Entscheidung: {value!r} (erlaubt: OK, Verwerfen, Offen, Rückfrage, Ändern: …)')


def locate(d: dict, key: str) -> dict:
    kind, _, rest = key.partition(':')
    entities = {e['id']: e for e in d['entities']}
    if kind == 'statement':
        for s in d['statements']:
            if s['id'] == rest:
                return s
    elif kind in ('entity', 'concept') and rest in entities:
        return entities[rest]
    elif kind == 'term':
        eid, lang, text = rest.split(':', 2)
        for t in entities.get(eid, {}).get('terms', []):
            if t['lang'] == lang and t['text'] == text:
                return t
    elif kind == 'definition':
        eid, lang, idx = rest.split(':', 2)
        defs = entities.get(eid, {}).get('definitions', [])
        if int(idx) < len(defs) and defs[int(idx)]['lang'] == lang:
            return defs[int(idx)]
    raise KeyError(f'Eintrag nicht gefunden: {key}')


def check(d: dict) -> list[str]:
    """Regeln, die nach einer Statusänderung verletzt sein können; zusätzlich export.py, falls verfügbar."""
    problems = []
    for e in d['entities']:
        if e['terminological'] and e['status'] == 'approved' and not any(
                t['status'] == 'approved' and t['role'] == 'preferred' for t in e['terms']):
            problems.append(f"Begriff {e['id']} ist bestätigt, hat aber keine bestätigte Vorzugsbenennung.")
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from export import SCHEMA_PATH, validate  # noqa: WPS433
        from jsonschema import Draft202012Validator
    except ImportError:
        return problems
    try:
        Draft202012Validator(json.loads(SCHEMA_PATH.read_text(encoding='utf-8'))).validate(d)
        validate(d)
    except Exception as exc:  # noqa: BLE001 - Meldung an Nutzer weitergeben
        problems.append(f'Prüfung mit export.py: {exc}')
    return problems


def apply(d: dict, rows: list[dict], overrides: dict[int, str], who: str, role: str, day: str,
          decision_id: str) -> dict:
    """Überträgt Entscheidungen. Gibt eine Zusammenfassung zurück; ändert ``d`` an Ort und Stelle."""
    result = {'approved': [], 'rejected': [], 'open': [], 'change': [], 'change_nrs': [], 'query': [],
              'unknown': [], 'skipped': [], 'decided': []}
    known = {int(row['Nr']) for row in rows}
    # Nicht vorhandene Nummern werden nicht übertragen, sondern als Rückfrage gemeldet.
    result['unknown'] = sorted(set(overrides) - known)
    for row in rows:
        nr = int(row['Nr'])
        value = overrides.get(nr, row.get('Entscheidung', ''))
        kind = classify(value)
        if kind in ('approved', 'rejected'):
            result['decided'].append(f"Nr. {nr} {STATUS_DE[kind]}: {row['Inhalt'][:120]}")
        if row['Schlüssel'].startswith('concept:') and kind in ('approved', 'rejected'):
            entity = locate(d, row['Schlüssel'])
            parts = concept_parts(entity)
            if not parts:
                result['skipped'].append(f"Nr. {nr}: keine offenen Vorschläge mehr; nicht übertragen.")
                continue
            for key, item in parts:
                d['changes'].append(f"{decision_id} {day}: {key} {item['status']} -> {kind} ({who}, {role})"
                                    + (f"; {row['Anmerkung']}" if row.get('Anmerkung') else ''))
                item['status'] = kind
            result[kind].append(nr)
            continue
        item = locate(d, row['Schlüssel'])
        listed = STATUS_CODE.get(row.get('Status', ''), row.get('Status', ''))
        if kind in ('approved', 'rejected') and listed and listed != item['status']:
            result['skipped'].append(f"Nr. {nr}: Status hat sich seit der Prüfliste geändert "
                                     f"({STATUS_DE.get(listed, listed)} → {STATUS_DE[item['status']]}); nicht übertragen.")
            continue
        if kind in ('approved', 'rejected'):
            if item['status'] != kind:
                before = item['status']
                item['status'] = kind
                d['changes'].append(f"{decision_id} {day}: {row['Schlüssel']} {before} -> {kind} "
                                    f"({who}, {role})" + (f"; {row['Anmerkung']}" if row.get('Anmerkung') else ''))
            result[kind].append(nr)
        elif kind == 'change':
            result['change'].append(f"Nr. {nr} ({row['Schlüssel']}): {value.strip()}")
            result['change_nrs'].append(nr)
        elif kind == 'query':
            result['query'].append(nr)
        else:
            result['open'].append(nr)
    return result


def ranges(numbers: list[int]) -> str:
    numbers, out = sorted(numbers), []
    for n in numbers:
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ', '.join(f'{a}' if a == b else f'{a}–{b}' for a, b in out) or '–'


def decision_row(result: dict, args, day: str) -> str:
    gegenstand = f"Prüfliste {Path(args.list).parent.name}/{Path(args.list).name}: bestätigt Nr. {ranges(result['approved'])}; " \
                 f"verworfen Nr. {ranges(result['rejected'])}" + \
                 (f"; Änderungsauftrag Nr. {ranges(result['change_nrs'])}" if result['change_nrs'] else '') + \
                 (f"; Rückfrage Nr. {ranges(result['query'] + result['unknown'])}"
                  if result['query'] or result['unknown'] else '') + \
                 (f"; offen Nr. {ranges(result['open'])}" if result['open'] else '')
    begr = 'Prüfliste mit Belegen und Fundstellen; Einzeländerungen in knowledge.json, Feld changes'
    return f"| {args.decision_id} | {day} | {gegenstand} | {args.version or Path(args.knowledge).name} | " \
           f"Prüfstatus übertragen | {begr} | {args.by}, {args.role} | decided |"


# ------------------------------------------------------------------------ CLI

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='cmd', required=True)
    mk = sub.add_parser('make', help='Prüfliste erzeugen')
    mk.add_argument('knowledge')
    mk.add_argument('--out', required=True, help='Ausgabeordner für approval-list.md und approval-list.csv')
    mk.add_argument('--ids', help='nur diese Entitäts-IDs (kommagetrennt), z. B. die für den Auftrag benötigten')
    mk.add_argument('--all', action='store_true', help='auch bereits bestätigte oder verworfene Einträge')
    mk.add_argument('--compact', action='store_true',
                    help='eine Zeile je Begriff (Begriff, Benennungen, Definitionen); Aussagen einzeln')
    tm = sub.add_parser('terms', help='Terminologietabelle (Arbeitsstand) erzeugen')
    tm.add_argument('knowledge')
    tm.add_argument('--out', required=True, help='Ausgabeordner für terminology-table.md und .csv')
    tm.add_argument('--ids', help='nur diese Entitäts-IDs (kommagetrennt)')
    ap = sub.add_parser('apply', help='Entscheidungen zurückübertragen')
    ap.add_argument('knowledge')
    ap.add_argument('list', help='approval-list.csv')
    ap.add_argument('--by', required=True, help='Name der entscheidenden Person')
    ap.add_argument('--role', required=True, help='Rolle, z. B. Terminologin, Technik')
    ap.add_argument('--decision-id', required=True, help='Kennung in decisions.md, z. B. D3')
    ap.add_argument('--date', default=date.today().isoformat())
    ap.add_argument('--version', help='geprüfte Fassung (Standard: Dateiname)')
    ap.add_argument('--decide', action='append', default=[], metavar='NR=ENTSCHEIDUNG',
                    help='Entscheidung aus dem Gespräch, z. B. "1-5,8=ok" oder "7=verwerfen"')
    ap.add_argument('--decisions', help='decisions.md, an die die Entscheidungszeile angehängt wird')
    ap.add_argument('--dry-run', action='store_true', help='nur anzeigen, nichts schreiben')
    args = parser.parse_args()

    path = Path(args.knowledge)
    d = load(path)
    if args.cmd == 'make':
        ids = set(args.ids.split(',')) if args.ids else None
        rows = items(d, ids, args.all, args.compact)
        write_list(rows, Path(args.out), path.name)
        print(f'{len(rows)} Einträge in {Path(args.out) / "approval-list.md"} und approval-list.csv')
        if len(rows) > LONG_LIST and not args.compact:
            print(f'Hinweis: mehr als {LONG_LIST} Zeilen. Kürzer: --compact oder --ids mit den benötigten Begriffen.')
        return
    if args.cmd == 'terms':
        ids = set(args.ids.split(',')) if args.ids else None
        fields, rows = term_rows(d, ids)
        write_terms(fields, rows, Path(args.out), path.name)
        print(f'{len(rows)} Begriffe in {Path(args.out) / "terminology-table.md"} und terminology-table.csv')
        return

    overrides: dict[int, str] = {}
    for spec in args.decide:
        numbers, _, value = spec.partition('=')
        for n in parse_numbers(numbers):
            overrides[n] = value
    result = apply(d, read_list(Path(args.list)), overrides, args.by, args.role, args.date, args.decision_id)
    problems = check(d)
    for line in result['decided']:
        print(line)
    print(f"Bestätigt: Nr. {ranges(result['approved'])}")
    print(f"Verworfen: Nr. {ranges(result['rejected'])}")
    print(f"Offen: Nr. {ranges(result['open'])}")
    for line in result['change']:
        print(f'Änderungsauftrag (nicht automatisch umgesetzt): {line}')
    for line in result['skipped']:
        print(f'Übersprungen: {line}')
    if result['query']:
        print(f"Rückfrage, nicht übertragen: Nr. {ranges(result['query'])}")
    if result['unknown']:
        print(f"Nicht in der Prüfliste, nicht übertragen: Nr. {ranges(result['unknown'])} – bitte nachfragen")
    if problems:
        for p in problems:
            print(f'FEHLER: {p}')
        print('Nichts geschrieben.')
        sys.exit(1)
    row = decision_row(result, args, args.date)
    print('Zeile für decisions.md:')
    print(row)
    if args.dry_run:
        print('Probelauf: nichts geschrieben.')
        return
    path.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    if args.decisions and (result['approved'] or result['rejected'] or result['change_nrs']):
        dec = Path(args.decisions)
        if not dec.exists():
            dec.write_text('# Entscheidungsprotokoll\n\n| ID | Datum | Gegenstand (IDs) | Fassung / Version | Entscheidung | '
                           'Begründung / Evidenz | Entschieden von (Name, Rolle) | Status |\n'
                           '|---|---|---|---|---|---|---|---|\n', encoding='utf-8')
        with dec.open('a', encoding='utf-8') as f:
            f.write(row + '\n')
    print(f'Geschrieben: {path}' + (f' und {args.decisions}' if args.decisions else ''))
    if result['approved'] or result['rejected']:
        print('Nächster Schritt: Terminologietabelle (terms) und Exporte (export.py, neuer Ordner) neu erzeugen.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError) as exc:
        print(f'FEHLER: {exc}. Nichts geschrieben.')
        sys.exit(2)
