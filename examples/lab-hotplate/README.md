# Durchgängiges Beispiel: fiktive Laborheizplatte

Dieses Beispiel zeigt, wie die drei Skills zusammenarbeiten. Es ist ein künstliches Beispiel zur Veranschaulichung, kein Messergebnis. Gegenstand, Text und Werte sind erfunden und beschreiben kein reales Produkt, keinen Hersteller und kein Modell. Alle „Freigaben“ sind synthetische Testkennzeichen.

## Ordner

| Ordner | Rolle | Inhalt |
|---|---|---|
| `1-input/` | Eingabe | `source.md`: fiktiver deutscher Ausgangstext mit absichtlich eingebauten Schwächen |
| `2-knowledge-space/` | Arbeitsergebnis von `knowledge-space-builder`, Eingabe für Exporte | `knowledge.json`: modellierter Wissensraum |
| `3-exports/` | Ausgabe von `export.py` | TBX, SKOS, OWL (RDF/XML und Turtle), Claims-Graph, technische Aussagenliste `review.csv` |
| `4-review/` | Ausgabe von `review_list.py make` | Prüfliste der offenen Vorschläge für Fachleute (`approval-list.md` zum Lesen, `approval-list.csv` zum Ausfüllen) |

Die Exporte lassen sich neu erzeugen:

```bash
python skills/knowledge-space-builder/scripts/export.py examples/lab-hotplate/2-knowledge-space/knowledge.json --mode both --out /tmp/exports
python skills/knowledge-space-builder/scripts/chains.py examples/lab-hotplate/2-knowledge-space/knowledge.json
python skills/knowledge-space-builder/scripts/review_list.py make examples/lab-hotplate/2-knowledge-space/knowledge.json --out examples/lab-hotplate/4-review
```

## Ausgangslage

Eine kurze deutsche Anleitung (Beispielquelle S1, [1-input/source.md](1-input/source.md)) soll für Laborpersonal in den USA nach en-US übersetzt werden. Die Quelle enthält absichtlich vier Schwächen.

## Schritt 1 – Wissensraum (`knowledge-space-builder`)

Ergebnis: [2-knowledge-space/knowledge.json](2-knowledge-space/knowledge.json) und die daraus mit `export.py` erzeugten Exporte in [3-exports/](3-exports/).

| Wissensbereich | Inhalt im Beispiel |
|---|---|
| Gegenstand | Heizplatte, Heizfläche, Restwärmeanzeige; Demo-Heizplatte als Individuum mit 230 V und Anzeigeschwelle 60 °C |
| Nutzung | Ausschalten vor Reinigen (Reihenfolge, keine Wartezeit) |
| Konsequenzen | Restwärme kann Verbrennungen verursachen; entzündbare Flüssigkeit kann Brand verursachen (Claims mit Klasse, Kategorie, Schweregrad) |
| Regulierung | ISO 13732-1 nur als Rechercheeinstieg (`hypothesis`, `candidate`) |
| Markt | US-Markt als Kontext (`candidate`); Netzspannung als offene Frage |

Offene Fragen Q1–Q4 stehen im Feld `issues`. Die wichtigste (Q1, kritisch): Bedeutet „Anzeige aus“ „gefahrlos berührbar“?

## Schritt 2 – Redaktion (`consequence-aware-authoring`)

Die Redaktion prüft Abschnitt 3 und findet in Schritt 3 („Erlischt die Restwärmeanzeige, ist die Heizplatte abgekühlt.“) einen kritischen Befund: Leser könnten die Fläche bei bis zu 60 °C berühren. Der Schritt wird gesperrt, die Sicherheitsfachperson gefragt; es wird weder eine Wartezeit noch eine sichere Temperatur erfunden. Ausführlich: [Fall 3](../../skills/consequence-aware-authoring/examples/cases.md#3-anzeige-aus-heißt-nicht-gefahrlos-berührbar).

## Schritt 3 – Übersetzung (`consequence-aware-translation`)

Die Übersetzung nach en-US übernimmt den offenen Befund, statt ihn mit „has cooled down“ zu übertünchen, und ergänzt drei Zielmarktbefunde: Signalwortstufe, veraltete Gefahrenbezeichnung, 230 V gegenüber US-Netzspannung. Ausführlich: [Fall 3](../../skills/consequence-aware-translation/examples/cases.md#3-heizplatte-abschnitt-3-nach-en-us).

## Schritt 4 – Rückkopplung

Neue en-US-Benennungen und die Befunde F1–F4 gehen als `candidate` an den Wissensraum zurück und werden mit Q1–Q4 verknüpft. Nach der Entscheidung der Fachpersonen werden die gesperrten Stellen überarbeitet und alle abhängigen Prüfungen erneut geöffnet.

## Ausprobieren

Die drei Skills installieren und nacheinander fragen:

1. „Baue mit knowledge-space-builder den Wissensraum für source.md auf. de-DE nach en-US, US-Markt, Modus terminology, keine externe Recherche.“ (Recherche ist sonst Standard; hier ist sie ausgeschlossen, damit die Ergebnisse mit den Beispieldateien vergleichbar bleiben.)
2. „Prüfe Abschnitt 3 der Quelle mit consequence-aware-authoring auf Folgen von Missverständnissen.“
3. „Übersetze die Quelle mit consequence-aware-translation nach en-US für Laborpersonal und übernimm die offenen Befunde.“

Die Ergebnisse mit den Fällen oben vergleichen. Abweichungen zwischen Modellen sind zu erwarten; Rückmeldungen dazu sind willkommen (siehe [CONTRIBUTING.md](../../CONTRIBUTING.md)).
