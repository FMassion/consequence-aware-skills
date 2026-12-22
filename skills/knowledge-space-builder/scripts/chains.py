#!/usr/bin/env python3
"""Findet Logikketten von Begriffen zu möglichen Konsequenzen in knowledge.json.

Wozu
----
Einzelne Aussagen (Tripel) sind oft harmlos; erst ihre Verkettung zeigt ein Risiko:
``Stuhl madeOf Holz`` · ``Holz hasProperty Brennbarkeit`` · ``Brennbarkeit canCause Brand``.
Das Skript sucht solche Ketten von einem oder allen Begriffen zu Begriffen im
Wissensbereich ``consequence`` und gibt sie mit den verwendeten Aussagen-IDs aus.

Was es nicht tut
----------------
Es zieht keine Schlüsse und schreibt nichts in knowledge.json. Jede gefundene Kette
ist ein Prüfauftrag: Treffen die Bedingungen der beteiligten Claims im konkreten
Kontext zu? Gibt es eine belegte Schutzmaßnahme? Eine übernommene Konsequenz hat
höchstens den Evidenzgrad ``derived`` und nennt die Kette als Ableitung.

Aufruf
------
    python scripts/chains.py knowledge.json                     # Ketten von allen Begriffen
    python scripts/chains.py knowledge.json --from Hotplate     # Ketten ab einem Begriff
    python scripts/chains.py core.json projekt.json --max-depth 4 --json

Verwendet nur die Python-Standardbibliothek und, falls installiert, das Schema aus
``export.py``; ohne ``jsonschema`` wird die Datei ungeprüft gelesen.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

#: Prädikate, entlang derer gesucht wird, und ihre Leserichtung.
#: ``forward``: vom Subjekt zum Objekt. Taxonomie wird nach oben verfolgt
#: (eine Verbrennung ist eine Verletzung), Teile werden vom Ganzen zum Teil verfolgt.
CHAIN_PREDICATES = {
    'hasPart', 'madeOf', 'contains', 'hasProperty', 'hasState',
    'canCause', 'promotes', 'causes', 'subClassOf', 'isIncompatibleWith',
    'enables', 'invalidates',
}
#: Reihenfolge der Evidenzgrade von stark nach schwach.
EVIDENCE_ORDER = ['explicit', 'derived', 'hypothesis', 'synthetic']


def load_layers(paths: list[str]) -> dict:
    """Liest eine oder mehrere Schichten. Nutzt die Schemaprüfung von export.py, wenn verfügbar."""
    try:
        from export import load  # type: ignore
        return load(*paths)
    except ImportError:
        merged = {'entities': [], 'statements': []}
        for path in paths:
            data = json.loads(Path(path).read_text(encoding='utf-8'))
            merged['entities'] += data['entities']
            merged['statements'] += data['statements']
        return merged


def find_chains(d: dict, start: str | None = None, max_depth: int = 5, include_rejected: bool = False):
    """Gibt alle einfachen Pfade (ohne Zyklen) zu Entitäten mit ``area == "consequence"`` zurück.

    Jeder Pfad ist eine Liste von Aussagen (dicts). Verworfene Aussagen
    (``status == "rejected"``) werden übersprungen, außer ``include_rejected`` ist gesetzt.
    """
    entities = {e['id']: e for e in d['entities']}
    targets = {i for i, e in entities.items() if e.get('area') == 'consequence'}
    edges: dict[str, list[dict]] = {}
    for s in d['statements']:
        if s['predicate'] not in CHAIN_PREDICATES or not isinstance(s['object'], str):
            continue
        if s['status'] == 'rejected' and not include_rejected:
            continue
        edges.setdefault(s['subject'], []).append(s)

    starts = [start] if start else sorted(i for i in entities if i not in targets)
    chains = []

    def walk(node: str, path: list[dict], visited: set[str]) -> None:
        if path and node in targets:
            chains.append(list(path))
        if len(path) >= max_depth:
            return
        for s in edges.get(node, []):
            nxt = s['object']
            if nxt not in visited:
                walk(nxt, path + [s], visited | {nxt})

    for node in starts:
        if node not in entities:
            raise SystemExit(f'Unknown entity: {node}')
        walk(node, [], {node})
    return chains


def summarise(chain: list[dict], entities: dict) -> dict:
    """Fasst eine Kette zusammen: Text, Aussagen-IDs, schwächste Evidenz, Bedingungen, offene Prüfstatus."""
    def label(entity_id: str) -> str:
        for term in entities[entity_id]['terms']:
            if term['role'] == 'preferred':
                return term['text']
        return entity_id
    text = label(chain[0]['subject']) + ''.join(f" —{s['predicate']}→ {label(s['object'])}" for s in chain)
    weakest = max((s['evidence'] for s in chain), key=EVIDENCE_ORDER.index)
    return {
        'chain': text,
        'statements': [s['id'] for s in chain],
        'consequence': chain[-1]['object'],
        'weakest_evidence': weakest,
        'not_approved': [s['id'] for s in chain if s['status'] != 'approved'],
        'conditions': [c for s in chain for c in s['conditions']],
        'consequence_data': next((s['consequence'] for s in reversed(chain) if 'consequence' in s), None),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('inputs', nargs='+', help='eine oder mehrere knowledge.json-Dateien')
    parser.add_argument('--from', dest='start', help='nur Ketten ab dieser Entitäts-ID')
    parser.add_argument('--max-depth', type=int, default=5, help='höchstens so viele Aussagen je Kette (Standard 5)')
    parser.add_argument('--include-rejected', action='store_true', help='auch verworfene Aussagen verwenden')
    parser.add_argument('--json', action='store_true', help='Ausgabe als JSON')
    args = parser.parse_args()

    d = load_layers(args.inputs)
    entities = {e['id']: e for e in d['entities']}
    results = [summarise(c, entities) for c in find_chains(d, args.start, args.max_depth, args.include_rejected)]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return
    if not results:
        print('Keine Ketten zu Konsequenzen gefunden.')
    for r in results:
        print(r['chain'])
        print(f"  Aussagen: {', '.join(r['statements'])} · schwächste Evidenz: {r['weakest_evidence']}"
              + (f" · nicht freigegeben: {', '.join(r['not_approved'])}" if r['not_approved'] else ''))
        for c in r['conditions']:
            print(f'  Bedingung: {c}')


if __name__ == '__main__':
    main()
