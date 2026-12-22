# Validierungsstand

Stand: Dezember 2026.

## Automatische Prüfungen in diesem Repository

| Prüfung | Ort | Umfang |
|---|---|---|
| Repository-Tests | `tests/test_repository.py` | Kopfdaten gemäß Agent-Skills-Spezifikation (Namensformat und -länge, Name gleich Ordnername, Länge der Beschreibung, Metadatenwerte als Zeichenketten), Länge der `SKILL.md`, relative Markdown-Links im Repository und in den gebauten Paketen, keine Kopien gemeinsamer Dateien in den Skill-Ordnern, vollständige Pakete nach dem Build, gültiges JSON-Schema und Beispieldaten, aktuelle Beispielexporte, Prüfaufträge verweisen auf vorhandene Eingaben, keine privaten Pfade oder E-Mail-Adressen in Textdateien |
| Skripttests | `tests/test_export.py` | Beide Exportmodi, Kern-, Bereichs- und Projektschicht, Trennung von Claims und Axiomen, Konsequenz- und Bereichsdaten im Claims-Graphen, Rundlauf von Dezimalwerten, Laden der OWL-Datei mit der OWL API (nur wenn Java und ROBOT verfügbar), Logikketten, Zurückweisung ungültiger Eingaben, gesammelte Meldung nicht deklarierter Prädikate |
| Prüflistentests | `tests/test_review_list.py` | Prüfliste nur mit Vorschlägen, Gruppierung und Reihenfolge nach Kritikalität, Rundlauf über CSV, Rückübertrag ohne Änderung des Evidenzgrads, kompakte Liste je Begriff (Beleg des Begriffs), „kein Beleg“ bei Annahmen, unbekannte Nummern und Rückfragen nicht übertragen, kritische Folgeaussagen aufgenommen und zuerst, Terminologietabelle, keine Übertragung bei zwischenzeitlich geändertem Status, Regelprüfung (bestätigter Begriff braucht bestätigte Vorzugsbenennung), Protokoll in `decisions.md`, aktuelle Beispiel-Prüfliste |
| Continuous Integration | `.github/workflows/tests.yml` | Führt die Tests mit Python 3.10 und 3.13 aus |
| Release | `.github/workflows/release.yml` | Baut bei einem Versions-Tag die drei ZIP-Dateien und hängt sie an das GitHub-Release |

Diese Prüfungen betreffen Dateistruktur und Exportmechanik. Sie sagen nichts über die Qualität dessen, was ein Sprachmodell mit den Skills erzeugt.

## Vorbereitet, noch nicht ausgeführt

Jeder Skill enthält Prüfaufträge (Redaktion 6, Übersetzung 7, Wissensraum 10) mit erwarteter Ausgabe und Assertions in `evals/evals.json` (Status `prepared_not_run`), im auf [agentskills.io](https://agentskills.io/skill-creation/evaluating-skills) beschriebenen Format. Bisher fanden kein Modellvergleich, kein Lauf mit und ohne Skills und kein Test mit realen Anwendern statt. Ergebnisse werden hier ergänzt, sobald sie vorliegen.

## Nicht abgedeckt

- Technische Richtigkeit realer Anweisungen, Rechtskonformität, beobachtete Verständlichkeit.
- TBX-Validierung gegen ein Zielsystem, OWL-Reasoning, SHACL-Validierung.
- Vollständigkeit der Fachgebietsprofile. Die Rechtsangaben darin wurden im Dezember 2026 auf Existenz und Geltungsdaten geprüft und sind je Projekt erneut zu prüfen.
