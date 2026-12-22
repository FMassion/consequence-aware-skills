# Zwei Beispielaufträge

Beide Aufträge verwenden die fiktive Beispielquelle `source.md` (im Repository unter `examples/lab-hotplate/1-input/`). Keiner beschreibt ein reales Produkt.

## 1. Wissensbasierte Terminologie für ein deutsch-englisches Projekt

**Auftrag:** „Baue den Wissensraum für `examples/source.md` auf. Die Anleitung wird von de-DE nach en-US für den US-Markt übersetzt. Modus `terminology`. Keine externe Recherche. Bedingungen und mögliche Folgen erhalten.“

**Erwartetes Vorgehen**

- Projektprofil mit Sprachen, Markt und dem Hinweis, dass keine Recherche erlaubt ist. (Ohne diese Einschränkung würde der Skill selbst recherchieren; sie ist gesetzt, damit das Ergebnis mit den Beispieldateien vergleichbar bleibt.)
- Wissensbereiche: Gegenstand, Nutzung, Konsequenzen, Regulierung und Markt sind relevant; Umgebung und Organisation deckt die Quelle nicht ab, sie werden als Lücken geführt.
- Begriffe wie Heizplatte, Heizfläche, Restwärmeanzeige, Restwärme und Verbrennung mit deutschen und englischen Benennungen. Die englischen Benennungen sind Vorschläge (`candidate`, Evidenz `hypothesis`), weil die Quelle keinen englischen Text enthält.
- „Demo-Heizplatte“ ist ein Individuum und bleibt außerhalb der Termbank.
- „leicht entzündlich“ wird als Benennung der Quelle erfasst, als ältere Gefahrenbezeichnung markiert und mit einer offenen Frage versehen, welche Flüssigkeiten gemeint sind.
- Mögliche Verbrennungen und Brand sind Claims mit Konsequenzklasse, Kategorie und Schweregrad.
- Offene Fragen Q1–Q4 wie in `knowledge.json`, vor allem: Bedeutet „Anzeige aus“ „gefahrlos berührbar“?

**Ergebnis:** `knowledge.json` mit Kandidaten, `sources.md`, `review.md`. TBX und SKOS werden erst nach fachlicher Prüfung exportiert. Die Beispieldatei `knowledge.json` enthält synthetische Freigaben, damit der Export vorgeführt werden kann; sie sind keine Projektfreigaben.

## 2. Ontologie für automatische Prüfungen

**Auftrag:** „Modelliere dieselbe Quelle als Ontologie. Modus `ontology`. Klassen, Individuen und kontextabhängige Aussagen trennen.“

**Erwartetes Vorgehen**

- `Hotplate`, `HeatingSurface`, `ResidualHeatIndicator` als Klassen; `DemoHotplate` als Individuum mit den Dateneigenschaften `ratedVoltage_V` (230, Einheit V) und `indicatorThreshold_degC` (60, Einheit °C).
- „Eine Heizplatte hat eine Heizfläche“ als Existenzrestriktion (`some`).
- „Restwärme kann Verbrennungen verursachen“ und „vor dem Reinigen ausschalten“ bleiben Claims; weder eine tatsächliche Verbrennung noch eine Wartezeit werden behauptet.
- ISO 13732-1 erscheint nur als Rechercheeinstieg (`hypothesis`, `candidate`); ihr Inhalt wird nicht behauptet.

**Ergebnis:** derselbe kanonische JSON-Bestand; OWL in RDF/XML und Turtle; ein getrennter Claims-Graph. Im Modus `ontology` keine SKOS-Datei und keine Behauptung, ein Reasoner sei gelaufen.
