# knowledge-space-builder

Baut aus Quellen einen Wissensraum für die technische Kommunikation auf: Begriffe, mehrsprachige Benennungen, Relationen, Bedingungen, regulatorischer Kontext und mögliche Konsequenzen, jeweils mit Evidenz und offenen Fragen. Ausgabe als wissensbasierte Terminologie (TBX, SKOS), Ontologie (OWL) oder beides. Die Anweisungen für den Agenten stehen in [SKILL.md](SKILL.md).

Diese README beschreibt den Ordner im Repository. Gemeinsame Dateien (`references/foundations.md`, `domain-profiles.md`, `multimedia.md`, `workflow.md`, `assets/templates/`, `LICENSE`) liegen nur einmal unter `shared/` und werden beim Bauen der Pakete eingefügt (`python scripts/build_skills.py` im Wurzelordner).

## Optionale Skripte

Das Sprachmodell extrahiert und modelliert. Die Skripte prüfen und formatieren nur; sie brauchen weder Modell noch Netzzugang.

| Skript | Zweck |
|---|---|
| `scripts/export.py` | Prüft `knowledge.json` (eine oder mehrere Schichten) und erzeugt TBX, SKOS, OWL, Claims-Graph und Prüfliste |
| `scripts/chains.py` | Listet Logikketten von Begriffen zu möglichen Konsequenzen auf (z. B. Werkstoff → Eigenschaft → Brand) |
| `scripts/review_list.py` | Erzeugt eine Prüfliste für Fachleute (`approval-list.md`, `approval-list.csv`, optional kompakt je Begriff) und eine Terminologietabelle (`terminology-table.md`, `.csv`) und überträgt deren Entscheidungen zurück in `knowledge.json` und `decisions.md`; nur Standardbibliothek |

Voraussetzungen: Python 3.10 oder neuer; für `export.py` die Pakete aus `requirements.txt`. Aus dem Wurzelordner des Repositorys:

```bash
python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
python -m pip install -r skills/knowledge-space-builder/requirements.txt
python skills/knowledge-space-builder/scripts/export.py examples/lab-hotplate/2-knowledge-space/knowledge.json --mode both --out demo-export
python skills/knowledge-space-builder/scripts/chains.py examples/lab-hotplate/2-knowledge-space/knowledge.json
python skills/knowledge-space-builder/scripts/review_list.py make examples/lab-hotplate/2-knowledge-space/knowledge.json --out demo-review
python skills/knowledge-space-builder/scripts/review_list.py terms examples/lab-hotplate/2-knowledge-space/knowledge.json --out demo-terms
```

Jeder Ausgabeordner muss neu sein. Ohne `--mode` gilt `terminology`. Für reale Projekte einen eigenen dauerhaften `base_iri` festlegen und etablierte IDs beibehalten. `python scripts/export.py --help` zeigt alle Optionen.

## OWL-Datei in Protégé öffnen

`ontology.owl` ist RDF/XML und lässt sich in Protégé über *File → Open* laden. Nach dem Laden zeigt der Reiter *Active ontology* unter *Ontology metrics* die Zahl der Klassen und Axiome (Beispiel: 10 Klassen). Die Klassen stehen im Reiter *Entities → Classes* unterhalb von `owl:Thing`; den Baum gegebenenfalls aufklappen. Es erscheinen nur freigegebene (`approved`) Einträge; bedingte Aussagen und Konsequenzen stehen bewusst nicht in der Ontologie, sondern in `claims.ttl`.

## Was der Export prüft und was nicht

Geprüft: JSON-Schema, eindeutige IDs, Verweise, Datentypen, eine Vorzugsbenennung je Sprache, Trennung unbedingter Axiome von kontextabhängigen Claims, Graphgleichheit der Ontologiedateien in RDF/XML und Turtle.

Nicht enthalten: OWL-Reasoning, SHACL-Validierung, vollständige SKOS-Integritätsprüfung, TBX-Basic-Validierung mit RelaxNG/Schematron (siehe [TBX-Ressourcen](https://www.tbxinfo.net/developer-resources/)). Die Tests (`tests/` im Wurzelordner) prüfen die Mechanik der Skripte, nicht die Qualität einer Extraktion durch ein Sprachmodell.

## Dateien in diesem Ordner

| Pfad | Inhalt |
|---|---|
| `SKILL.md` | Anweisungen für den Agenten |
| `references/methodology.md`, `relations.md`, `data-model.md` | Modellierungsregeln, Relationsinventar, Datenmodell |
| `assets/knowledge.schema.json` | JSON-Schema von `knowledge.json` |
| `scripts/` | `export.py`, `chains.py`, `review_list.py` |
| `examples/requests.md` | Zwei Beispielaufträge (Beispieldaten: `examples/lab-hotplate/` im Wurzelordner) |
| `evals/evals.json` | Vorbereitete Prüfaufträge mit Assertions (nicht im Paket enthalten) |
