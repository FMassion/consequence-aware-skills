---
name: knowledge-space-builder
description: Baut aus Quellen einen Wissensraum für die technische Kommunikation auf. Extrahiert Begriffe, mehrsprachige Benennungen, Relationen, Bedingungen, regulatorischen Kontext und mögliche Konsequenzen und dokumentiert Evidenz und Lücken. Exportiert wissensbasierte Terminologie (TBX, SKOS), eine Ontologie (OWL) oder beides. Verwenden zur Vorbereitung von Redaktions- und Übersetzungsprojekten, zum Aufbau oder zur Prüfung von Termbank, Glossar, Begriffssystem, Ontologie oder Wissensgraph, oder wenn gefragt wird, was vor dem Schreiben oder Übersetzen bekannt sein muss.
license: MIT
compatibility: Funktioniert ohne Werkzeuge. Die optionalen Skripte benötigen Python 3.10+; das Exportskript zusätzlich rdflib und jsonschema. Das Prüflistenskript braucht nur die Standardbibliothek.
metadata:
  version: "1.0.0"
  collection: consequence-aware-skills
---

# Knowledge-Space Builder – Wissensraum aufbauen

Baue die Wissensgrundlage auf, auf die sich Redaktion und Übersetzung stützen. Der Wissensraum umfasst den Gegenstand selbst und alles, was beeinflusst, wie er kommuniziert werden muss: Nutzung, Nutzer, Umgebung, Regulierung, Markt und Kultur, Organisation sowie die Folgen falscher oder missverstandener Informationen.

Der Skill extrahiert, strukturiert und dokumentiert. Er gibt keine Fakten frei, entscheidet nicht über rechtliche Anwendbarkeit und gibt keine Inhalte frei. Lies zuerst [references/foundations.md](references/foundations.md); dort sind Statuscodes, Kennungen, Konsequenzmodell, Schichten des Wissensraums und Übergaben festgelegt. [references/workflow.md](references/workflow.md) beschreibt Projektordner, Dateien und Freigabe von Quellen.

## Projektstart

Nutzerinnen und Nutzer müssen nichts vorbereiten außer ihren Unterlagen und einem Auftrag in normaler Sprache. Lege fehlende Projektdateien selbst an, fasse in höchstens acht Zeilen zusammen, was du erkannt hast, suche nach Wissen aus früheren Projekten (oder frage danach), stelle höchstens drei Rückfragen mit Vorschlag und recherchiere ergänzende Quellen, sofern der Auftrag es nicht ausschließt. Ablauf und Ordnerstruktur: [references/workflow.md](references/workflow.md), Abschnitte 1 und 3; Prüfliste und Rückübertrag von Entscheidungen: dort Abschnitt 2 (Vorlage `assets/templates/approval-list.md`); Recherche: Grundlagen, Abschnitt 9; Wissen aus früheren Projekten holen, prüfen und zurückgeben: workflow.md, Abschnitt 6.

## Eingaben

- Quellen (Dateien, Ordner, URLs) und gegebenenfalls Einschränkungen der Recherche, möglichst auch die Gefährdungsanalyse oder Risikobeurteilung; Projektprofil `project.md` im Projektordner (Vorlage `assets/templates/project.md`). Fehlt es, lege es aus dem Auftrag an und kennzeichne unbekannte Felder.
- Optional: ein vorhandener Wissensraum (`wissensraum/index.md` mit Kern und Bereichen). Dann nur die Projektschicht neu anlegen, freigegebenes Wissen aus den passenden Bereichen nutzen und Vorschläge für Kern oder Bereich getrennt in `knowledge-updates.md` ausweisen. Nach einer Bestätigung überträgst du sie in die Zielschicht und aktualisierst `index.md` (Vorlage `assets/templates/knowledge-index.md`).
- Optional: vorhandene Termbank, Ontologie, Relationsinventar, Fachgebietsprofil aus [references/domain-profiles.md](references/domain-profiles.md).
- Ausgabemodus: `terminology` (Voreinstellung), `ontology` oder `both`. Nenne den gewählten Modus und den Grund.

| Modus | Geeignet, wenn | Ergebnis |
|---|---|---|
| `terminology` | Benennungen, Definitionen und Begriffsbeziehungen für Redaktion oder Übersetzung gebraucht werden | TBX und SKOS; kontextabhängige Aussagen im JSON und im Claims-Graphen |
| `ontology` | Klassen, Individuen und formale Axiome für Modellierung oder automatische Prüfungen gebraucht werden | OWL (RDF/XML und Turtle); kontextabhängige Aussagen getrennt |
| `both` | Beide Verwendungen aus einem Datenbestand | Getrennte Sichten; nicht ungeprüft zu einer OWL-DL-Ontologie zusammenführen |

Wissensbasierte Terminologie umfasst auch Relationen und Geltungsbedingungen. Verlange keine komplexen Axiome, wenn Benennungen und dokumentierte Zusammenhänge genügen.

## Ablauf

1. **Rahmen klären.** Auftrag, Kommunikationsziel, Sprachen, Märkte, Stichtag und Rechercheumfang festhalten (ohne Einschränkung: öffentliche Recherche, Grundlagen, Abschnitt 9). Relevante Wissensbereiche auswählen (Grundlagen, Abschnitt 3) und ausgeschlossene begründen. Festlegen, ob ein allgemeiner Kern, eine Projektschicht oder beides entsteht. Eine Sprache bestimmt nie einen Markt.
2. **Quellen inventarisieren.** Je Quelle ID, Titel, Ausgabe, Sprache, Herkunft, Geltungsbereich, Zugang und untersuchte Teile in `sources.md` (Vorlage `assets/templates/sources.md`), Prüfstatus `candidate`. Tabellen, Abbildungen, Videos und Bedienoberflächen sind Wissensquellen: Sie zeigen Handgriffe, Lage und Zustände ([references/multimedia.md](references/multimedia.md)). Nicht Interpretierbares melden. Teilweise gelesene Quellen nicht als vollständig geprüft kennzeichnen.
3. **Wissensbedarf ermitteln.** Je Wissensbereich die Fragen auflisten, die Redaktion, Übersetzung oder Nutzer beantworten können müssen. Unbeantwortete Fragen werden `Q`-Einträge mit Priorität (kritisch, wesentlich, gering). Lücken mit bereitgestellten Quellen und eigener Recherche schließen; ist beides nicht möglich, Beschaffungsauftrag notieren.
4. **Extrahieren.** Fachbegriffe, Prozess- und Ereignisbegriffe, Zustände, Eigenschaften, Abkürzungen, Varianten und Mehrwortbenennungen mit Sprache und genauer Fundstelle erfassen. Seltene, aber sicherheitsrelevante Begriffe unabhängig von ihrer Häufigkeit aufnehmen. Relationen, Bedingungen, Ausnahmen, Werte mit Einheit und Bezugsgröße sowie Aussagen über mögliche Folgen erfassen. Beliebige Adjektiv-Nomen-Verbindungen nicht automatisch zu Begriffen machen.
   **Kausaldurchgang je Quelle:** Jede Quelle zusätzlich nach Kausalmarkern durchsuchen (z. B. verursacht, führt zu, bewirkt, dadurch, deshalb, folglich, wenn … dann, schützt vor, verhindert, löst aus, erlischt, begünstigt, ermöglicht) und jede Fundstelle als Aussage erfassen, auch wenn kein Schaden folgt: Bauart → Eigenschaft, Zustand → Schutzfunktion, Merkmal → Anforderung, Handlung → erloschene Zulassung. Zwischenglieder (z. B. verschlechterter Wärmeübergang) als eigene Entitäten anlegen, damit Ketten geschlossen werden können. Die Kausalstärke nach [references/methodology.md](references/methodology.md) wählen, nicht pauschal `causes`. Die Zahl der Kausalaussagen je Quelle in `review.md` angeben.
5. **Begriffe konsolidieren.** Eine stabile ID je Begriff, nicht je Zeichenfolge. Synonyme zusammenführen, Homonyme trennen, Teiläquivalenz und Benennungslücken dokumentieren. Höchstens eine Vorzugsbenennung je Sprachvariante. Nicht belegte Übersetzungen sind Vorschläge (`candidate`, Evidenz `hypothesis`). Vorhandene IDs nie ohne dokumentierte Zuordnung löschen, zusammenführen oder umbenennen.
6. **Definieren.** Knappe, nicht zirkuläre Definitionen nach festem Muster (Oberbegriff + unterscheidende Merkmale) in der Leitsprache entwerfen, wo sinnvoll; Regeln in [references/methodology.md](references/methodology.md). Teiläquivalenz in anderen Sprachen als Anmerkung an der Benennung festhalten. Produktmodell, konkretes Exemplar, Klasse, Eigenschaft, Prozess, Ereignis, Zustand, Anforderung und Kontext unterscheiden.
7. **Relationen modellieren.** Prädikate aus [references/relations.md](references/relations.md) verwenden; neue nur bei echter semantischer Lücke. Neben Hierarchie und Teil-Ganzes auch die Relationen erfassen, die Inhaltsprüfungen brauchen: Werkstoff und Eigenschaft (`madeOf`, `hasProperty`), räumliche Lage mit Blickrichtung (`isLeftOf`, `isAbove` …), Funktion und Eignung (`isIntendedFor`, `isIncompatibleWith` …), Reihenfolge, Normen und Geltung. Richtung, Verneinung, Modalität, Quantifizierung, Bedingungen und Ausnahmen erhalten. Jedes verwendete Prädikat außer `subClassOf`, `instanceOf` und `related` in `properties` deklarieren (ID, `kind`, Definition aus dem Inventar); sonst bricht der Export ab.
8. **Konsequenzen modellieren.** Gefährdungen, Schutzmaßnahmen und Restrisiken aus der Risikobeurteilung übernehmen. Weitere mögliche Folgen über Logikketten finden (z. B. `madeOf` → `hasProperty` → `canCause`); sind Werkzeuge verfügbar, `python scripts/chains.py knowledge.json` ausführen. Folgen als Claims (`canCause`, `canPrevent`, `promotes`, `mitigates`) mit Konsequenzklasse, Kategorie und Schweregrad erfassen; aus Ketten abgeleitete Folgen mit Evidenz `derived` und den verwendeten Aussagen-IDs. Ketten nicht ungeprüft transitiv schließen.
9. **Regulatorischer und Marktkontext.** Rechtsraum, Markt, Produktbereich, Ausgabe, Stichtag, Verbindlichkeit und Ausnahmen getrennt erfassen. Herstellerangabe, Empfehlung, Norm und Gesetz unterscheiden. Eine Normnummer ohne Volltext ist ein Rechercheeinstieg (`hypothesis`), kein Beleg für Inhalt oder Anwendbarkeit. Für einen Zielmarkt aktiv Quellen aus dessen Rechtsraum suchen (Vorschriften, Normen, amtliche Terminologie), als `S`-Einträge mit URL und Abrufdatum erfassen und Gebietsschemaabhängiges (Formate, Einheiten, Symbole, Farben) im Bereich `market` erfassen.
10. **Qualität prüfen.** Begriffs- und Relationsdubletten, vertauschte Richtungen, Verwechslung von Klasse und Individuum, Einheiten, widersprüchliche Grenzwerte, fehlende Belege und zwischen Sichten verlorene Relationen prüfen. Bei Aktualisierungen alte und neue IDs und Aussagen vergleichen und eine Änderungsliste führen.
11. **Ausgeben.** `knowledge.json` gemäß `assets/knowledge.schema.json` schreiben (siehe [references/data-model.md](references/data-model.md)) und `review.md` mit Abdeckung, offenen Fragen, Konflikten, Befunden, Änderungen und Zählwerten. Sind Werkzeuge verfügbar, `python scripts/export.py knowledge.json --mode terminology --out <neuer-ordner>` ausführen (Modus anpassen); sonst JSON liefern und angeben, dass kein Export lief. Nie Tests oder Exporte melden, die nicht ausgeführt wurden.
12. **Prüfen lassen.** Für die Einträge, die der Auftrag braucht, eine Prüfliste vorlegen und die Entscheidungen zurückübertragen ([references/workflow.md](references/workflow.md), Abschnitt 2). Sind Werkzeuge verfügbar, `python scripts/review_list.py make knowledge.json --out review/approval-<n> --ids <benötigte IDs>` (bei mehr als etwa 40 Zeilen zusätzlich `--compact`) und nach der Entscheidung `python scripts/review_list.py apply …` ausführen; sonst die Vorlage `assets/templates/approval-list.md` verwenden und die Statuswerte nach denselben Regeln selbst setzen. Bei Antworten im Gespräch Nummer und Inhalt abgleichen. Bei einer reinen Terminologieanfrage die IDs der terminologischen Begriffe übergeben; das Skript nimmt die davon ausgelösten kritischen Folgeaussagen selbst auf. Nach dem Übertragen Terminologietabelle und Export neu erzeugen.

Methodische Grundlagen und Modellierungsregeln stehen in [references/methodology.md](references/methodology.md).

## Ausgabedateien

- `project.md`, `sources.md`, `knowledge.json` (maßgeblich), `review.md`, `decisions.md` (nur dokumentierte Entscheidungen).
- Für die fachliche Prüfung: `review/approval-<n>/approval-list.md` und `.csv` (Prüfliste), danach Einträge in `decisions.md` und im Feld `changes`.
- Wird die Terminologie „als Tabelle“ verlangt: `output/terminology-table.md` und `.csv` (eine Zeile je Begriff, Sprachen als Spalten, Status sichtbar), mit Werkzeugen `python scripts/review_list.py terms knowledge.json --out output`. Vor der Bestätigung sind TBX und SKOS leer; die Tabelle zeigt den Arbeitsstand.
- Vom Exportskript erzeugt: `claims.ttl`, `review.csv`, `export-report.json`; zusätzlich `terminology.tbx` und `concepts.ttl` (Terminologie) und/oder `ontology.owl` und `ontology.ttl` (Ontologie).

`knowledge.json` bleibt die einzige Grundlage für Re-Export und Aktualisierung. Nur `approved`-Einträge erscheinen in den aktiven TBX-, SKOS- und OWL-Sichten; alle Aussagen einschließlich Kandidaten und verworfener bleiben zur Rückverfolgbarkeit in `claims.ttl`.

## Übergabe

Liefere die in den Grundlagen (Abschnitt 8) genannten Dateien an Redaktion oder Übersetzung. Nimm deren Rückmeldungen als `candidate`-Einträge mit betroffenen IDs auf und öffne abhängige Prüfungen erneut. Kein anderer Skill muss installiert sein.

## Beispiele

- [examples/requests.md](examples/requests.md): zwei Aufträge zur selben Beispielquelle, je einer pro Modus.
- Im Repository unter `examples/lab-hotplate/`: Eingabetext (`1-input/source.md`), modellierter Wissensraum (`2-knowledge-space/knowledge.json`), Exporte (`3-exports/`) und Prüfliste (`4-review/`) einer fiktiven Laborheizplatte, die in der ganzen Sammlung verwendet wird. Alle Freigaben darin sind künstliche Testkennzeichen.

## Fertig, wenn

- Jede Entität, Benennung und Aussage eine stabile ID, eine Fundstelle und getrennte Evidenz- und Prüfstatus hat.
- Definitionen, Übersetzungen, Werte und regulatorische Anwendbarkeit nicht erfunden sind; Lücken als offene Fragen aufgeführt sind.
- Jede extrahierte Relation entweder als native Aussage oder als Claim erscheint; nichts geht zwischen Sichten stillschweigend verloren.
- Formatvalidierung, Reasoning, fachliche Validierung und regulatorische Konformität getrennt berichtet werden und nur tatsächlich Durchgeführtes als erledigt gilt.
