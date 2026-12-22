# Arbeitsablauf: Welche Dateien entstehen wann?

Gilt für alle drei Skills. Diese Anleitung zeigt, wie ein Projekt angelegt wird, welche Dateien in welcher Phase entstehen, wer sie bearbeitet und wie eine Quelle oder ein Eintrag freigegeben wird.

## 1. Projektstart

Nutzerinnen und Nutzer bereiten nichts vor außer einem Projektordner mit ihren Unterlagen (oder angehängten Dateien) und einem Auftrag in normaler Sprache. Alles Weitere übernimmt der Skill:

1. **Unterlagen sichten.** Alle bereitgestellten Dateien öffnen, soweit die Anwendung es erlaubt, und in `sources.md` erfassen. Nicht lesbare Dateien nennen.
2. **Vorhandenes Wissen suchen.** Prüfen, ob `project.md` einen Wissensraum nennt oder neben dem Projektordner ein Ordner `wissensraum/` mit einer Übersicht `index.md` liegt. Gibt es keinen Hinweis, fragen: „Gibt es Wissen aus früheren Projekten? Wo liegt es, und welcher Bereich ist relevant?“ Die Frage zählt zu den höchstens drei Rückfragen; bleibt sie unbeantwortet, ohne Wissensraum weiterarbeiten. Ort und gewählte Bereiche in `project.md` eintragen. Holen, Prüfen und Zurückgeben: Abschnitt 6.
3. **Projektprofil anlegen.** Fehlt `project.md`, aus Auftrag und Unterlagen anlegen (Vorlage `assets/templates/project.md`). Nicht Ermittelbares offen lassen und nicht raten.
4. **Kurz zusammenfassen.** In höchstens acht Zeilen zeigen, was erkannt wurde: Auftrag, Art des Kommunikationsziels, Zielgruppe, Sprachen und Gebietsschemata, Zielmarkt, vorhandene Unterlagen, genutztes Wissen aus früheren Projekten, geplanter Rechercheumfang.
5. **Höchstens drei Rückfragen.** Nur zu Angaben, ohne die keine wesentliche Entscheidung möglich ist, typischerweise Zielmarkt, Zielgruppe, Vertraulichkeit und vorhandenes Wissen. Jede Frage mit einem Vorschlag stellen („Ich gehe von Anwendern in Mexiko aus, richtig?“). An Teilen weiterarbeiten, die nicht von der Antwort abhängen. Davon getrennt: Fragen, die nur Hersteller, Fachprüfung oder Kunde beantworten können (z. B. „Darf der Deckel bei STOP geöffnet werden?“), sind **Klärungsaufträge**. Sie stehen ohne Höchstzahl als `Q`-Einträge mit Empfänger im Prüfbericht und blockieren nur die betroffenen Stellen.
6. **Recherchieren.** Ergänzende Quellen nach `foundations.md`, Abschnitt 9, suchen, sofern der Auftrag oder das Projektprofil die Recherche nicht einschränkt.
7. **Arbeiten und berichten.** Ergebnis, Prüfbericht und eine kurze Liste der selbst gefundenen Quellen liefern.

Benutzt die Nutzerin oder der Nutzer keine Dateinamen, Statuscodes oder IDs, antwortet der Skill ebenfalls ohne sie und erklärt einen Code beim ersten Vorkommen. Kann die Anwendung keine Dateien schreiben, liefert der Skill die Projektdateien zum Herunterladen und sagt, in welchen Ordner sie gehören.

## 2. Prüfen und bestätigen

Fachleute bearbeiten keine Statusfelder in `knowledge.json`. Der Skill legt ihnen eine **Prüfliste** vor und überträgt ihre Entscheidungen zurück.

**Prüfliste erstellen.**

- Nur vorlegen, was der aktuelle Auftrag braucht (z. B. die Begriffe und Aussagen des zu schreibenden oder zu übersetzenden Kapitels), und nur Einträge mit Prüfstatus `candidate`. Bei Folgeprojekten nur neue und geänderte Einträge.
- Je Begriff gruppieren: Begriff, Benennungen je Sprache, Definitionen und die Aussagen, deren Subjekt er ist. Gruppen mit kritischen oder wesentlichen Konsequenzen zuerst; dazu sicherheitsrelevanten Konsequenzaussagen einen Schweregrad geben und kritische offene Fragen als „kritisch“ kennzeichnen. Auch bei einer reinen Terminologieprüfung die kritischen Aussagen aufnehmen, die von den geprüften Begriffen ausgehen.
- Je Zeile: laufende Nummer, Art, Sprache, Inhalt in lesbarer Form, Beleg (Evidenzgrad in Worten, Quelle) und Fundstelle. Bei Evidenz `hypothesis` (z. B. unbelegte Übersetzungsvorschläge) „kein Beleg“ anzeigen; die Quelle, aus der der Vorschlag stammt, ist nur Bezug, kein Beleg. Die Quellenpassage, auf der ein Eintrag beruht, kurz daneben zeigen, wenn die Quelle vorliegt; sonst die Fundstelle so genau angeben, dass sie ohne Suchen auffindbar ist.
- Kurz halten: Mehr als etwa 40 Zeilen überfordern eine Prüfung. Dann kompakt prüfen lassen (eine Zeile je Begriff mit allen Benennungen und Definitionen, Aussagen einzeln) oder auf die Begriffe des Auftrags beschränken.
- Entscheidungsmöglichkeiten: **OK** (bestätigen), **Verwerfen**, **Offen**, **Ändern: …** (mit gewünschter Änderung). Eine kompakte Zeile gilt für alle darin genannten Einträge.
- Mit Werkzeugen: `python scripts/review_list.py make knowledge.json --out review/approval-<n> [--ids …] [--compact]` (Skill `knowledge-space-builder`) erzeugt `approval-list.md` zum Lesen und `approval-list.csv` zum Ausfüllen in einer Tabellenkalkulation. Ohne Werkzeuge dieselbe Tabelle nach `assets/templates/approval-list.md` erstellen.
- Wer nur die Terminologie sehen will, erhält eine **Terminologietabelle** (eine Zeile je Begriff, Sprachen als Spalten, Status sichtbar): `python scripts/review_list.py terms knowledge.json --out output`. Sie zeigt auch unbestätigte Vorschläge; TBX und SKOS enthalten erst nach der Bestätigung Einträge.

**Entscheidungen zurückübertragen.**

- Die Person füllt die Spalte „Entscheidung“ aus oder antwortet im Gespräch („Nr. 1–12 OK, Nr. 7 offen, bei Nr. 3 englische Benennung noch nicht“). Formlose Aussagen ohne Prüfliste („Die deutschen Benennungen sind in Ordnung“) werden genauso behandelt; ist unklar, welche Einträge gemeint sind, fragt der Skill nach.
- Bei Antworten im Gespräch Nummer und Inhalt abgleichen: Beschreibt die Person zu einer Nummer etwas anderes, als in der Zeile steht, oder nennt sie eine Nummer, die es nicht gibt, diese Nummer nicht übertragen, als **Rückfrage** vermerken und nachfragen; die übrigen Entscheidungen übertragen.
- Vor dem Übertragen Name und Rolle der entscheidenden Person kennen; fehlt eines davon, nachfragen.
- Übertragen: nur den Prüfstatus ändern (`approved`, `rejected`), nie den Evidenzgrad; eine bestätigte Ableitung bleibt `derived`. Hat sich der Status eines Eintrags seit Erstellung der Prüfliste geändert, nicht übertragen, sondern melden. „Ändern: …“ nicht als Bestätigung werten: Die gewünschte Änderung im betroffenen Feld umsetzen (z. B. Benennung, Definition, Bedingung), im Feld `changes` mit Entscheidungs-ID vermerken; der Eintrag bleibt `candidate` und kommt in die nächste Prüfliste. Ist die Änderung nicht eindeutig, nachfragen. Wird eine neue Vorzugsbenennung bestimmt, wird die bisherige zur zulässigen Benennung (`alternative`, Prüfstatus `candidate`); ob sie stattdessen abgelehnt (`deprecated`) oder gestrichen werden soll, nachfragen.
- Protokollieren: eine Zeile in `decisions.md` (ID, Datum, bestätigte, verworfene, zu ändernde und offene Nummern, Fassung, Name und Rolle) und je geändertem Eintrag einen Vermerk im Feld `changes` von `knowledge.json`.
- Danach anzeigen, was bestätigt, verworfen, offen und zu ändern ist, und Regelverstöße melden (z. B. ein bestätigter Begriff ohne bestätigte Vorzugsbenennung).
- Mit Werkzeugen: `python scripts/review_list.py apply knowledge.json <ordner>/approval-list.csv --by "<Name>" --role "<Rolle>" --decision-id D<n> --decisions decisions.md`, Entscheidungen aus dem Gespräch zusätzlich mit `--decide "1-12=ok" --decide "7=offen"`. Zurückgehaltene Nummern mit `--decide "41=Rückfrage"`; nicht vorhandene Nummern meldet das Skript selbst als Rückfrage. Das Skript prüft die Regeln und schreibt bei einem Verstoß nichts.
- Danach Terminologietabelle und Exporte neu erzeugen (Exporte in einen neuen Ordner), damit sie den bestätigten Stand zeigen; im Gespräch sagen, welche Dateien aktualisiert wurden.

Eine Sammelbestätigung ist zulässig, wenn die Entscheidung die betroffenen Einträge, Sprachen und die Fassung eindeutig benennt.

**Ohne `knowledge.json`.** Prüft oder übersetzt ein Skill ohne Wissensdatei, gilt dasselbe Verfahren für das, was er selbst vorschlägt. Die Prüfliste enthält dann die neuen Quellen, die abgeleiteten Anforderungen, die vorgeschlagenen Benennungen und die Entscheidungsvorlagen. Bestätigungen werden so übertragen: Quellen in `sources.md` (Spalte Prüfstatus), Benennungen und Aussagen in `knowledge-updates.md` (Prüfstatus je Zeile), abgeleitete Anforderungen (`R…`) in der Anforderungsliste von `review.md` (Status je Zeile), Entscheidungsvorlagen und Abgrenzungen in `decisions.md` (Status `proposed` → `decided` mit Name und Rolle). Das Skript `review_list.py` gibt es nur im Skill `knowledge-space-builder`; ohne Wissensdatei die Vorlage `assets/templates/approval-list.md` verwenden. Ein späterer Lauf von `knowledge-space-builder` übernimmt `knowledge-updates.md` in die Wissensdatei.

## 3. Projektordner

Projektdateien gehören in einen eigenen Arbeitsordner, nicht in den Ordner, in dem die Skills installiert sind. Skills werden bei Updates ersetzt; Projektdaten müssen erhalten bleiben.

**Standard: ein Projekt.**

```text
<projektname>/                   # z. B. 2027-03_anleitung_es-MX
  input/                         # Unterlagen der Nutzer (Anleitungen, Risikobeurteilung, TBX, TMX, Bilder)
  project.md                     # Projektprofil (legt der Skill an)
  sources.md                     # Quellenverzeichnis (legt der Skill an)
  knowledge.json                 # Wissensdatei
  review.md                      # Prüfbericht(e)
  decisions.md                   # Entscheidungen, sobald welche anfallen
  knowledge-updates.md           # Vorschläge für die Wissensdatei bzw. den gemeinsamen Wissensraum
  review/approval-1/             # Prüflisten, je Prüfrunde ein Ordner (Abschnitt 2)
  output/                        # Entwürfe, Übersetzungen, Terminologietabelle, Exporte
```

Dateien entstehen erst, wenn sie gebraucht werden. Vorlagen liegen im Skill unter `assets/templates/`.

**Ausbaustufe: gemeinsamer Wissensraum für viele Projekte.** Wer mehrere Projekte mit demselben Fachwissen bearbeitet, legt neben den Projektordnern einen Wissensraum an:

```text
wissensraum/
  index.md                       # Übersicht der Bereiche (Vorlage knowledge-index.md)
  core/                          # organisationsweit gültiges Wissen (Schicht core)
    knowledge.json, sources.md, decisions.md
  patente/                       # ein Wissensbereich (Schicht area), z. B. für die Patentabteilung
    knowledge.json, sources.md, decisions.md
<projektname>/                   # Projektordner wie oben; knowledge.json = Projektschicht
```

Die Bereichsübersicht `index.md` nennt je Bereich Inhalt, Sprachen und Märkte, zuständige Person, Stand, letzte Entscheidung, Vertraulichkeit, zulässige Verwendung und nächste Überprüfung. Ein Bereich verweist auf `core/`, ändert es aber nicht; die Projektschicht verweist auf `core/` und die gewählten Bereiche. IDs sind über alle Schichten eindeutig; Quellen und Aussagen eines Bereichs tragen deshalb ein Präfix (z. B. `PAT-S1`). Der Bereichsordner allein schützt vertrauliches Wissen nicht; dafür braucht es Zugriffsrechte auf dem Laufwerk.

## 4. Dateien je Phase

| Phase | Datei | Wer legt an / bearbeitet | Inhalt |
|---|---|---|---|
| 1. Vorbereiten | `project.md` | Skill legt aus dem Auftrag an; Nutzerin oder Nutzer bestätigt oder ergänzt | Auftrag, Ziel, Zielgruppe, Sprachen, Märkte, Recherche, Verantwortliche |
| 1. Vorbereiten | `sources.md` | Skill erfasst bereitgestellte und selbst recherchierte Quellen; Mensch bestätigt | Alle Quellen mit Prüfstatus |
| 1. Vorbereiten | `knowledge.json` | Skill `knowledge-space-builder` (oder vereinfacht die anderen Skills) | Begriffe, Benennungen, Aussagen, Konsequenzen, offene Fragen |
| 2. Erstellen | Entwurf oder Übersetzung in `output/` | Skill | Text mit Stellen-IDs (`T…`) und Quellenverweisen |
| 3. Verifizieren | `review.md` | Skill, Fachprüfung durch Menschen | Befunde im gemeinsamen Format |
| 4. Post-Editieren | `review.md`, `decisions.md` | Skill bereitet vor, Mensch entscheidet | Umgesetzte Korrekturen, Entscheidungsvorlagen |
| 5. Freigeben | `decisions.md` | Befugte Person entscheidet, Skill protokolliert | Freigabe genau einer Fassung |
| 6. Korrekturanalyse | `knowledge-updates.md`, `review.md` | Skill schlägt vor, Mensch entscheidet | Ursachen, Verbesserungen, neue Einträge für den Wissensraum |

## 5. Wie eine Quelle freigegeben wird

1. **Erfassen.** Der Skill trägt jede neue Quelle in `sources.md` ein: ID, Titel, Ausgabe, Herkunft (bereitgestellt oder selbst recherchiert, bei Webquellen mit URL und Abrufdatum), Geltungsbereich, Zugang, Prüfstatus `candidate`.
2. **Prüfen.** Die fachlich zuständige Person prüft: Ist es die richtige Ausgabe oder Revision? Gilt sie für Variante, Markt und Stichtag des Projekts? Ist sie vollständig zugänglich? Ist sie vertrauenswürdig (Herausgeber, Status, Datum)?
3. **Entscheiden.** Die Person teilt ihre Entscheidung mit, auch formlos im Gespräch oder über die Prüfliste (Abschnitt 2). Sie wird in `decisions.md` festgehalten (wer, Rolle, Datum, Quelle, Fassung, Ergebnis). Danach setzt der Skill den Prüfstatus in `sources.md` auf `approved` oder `rejected` und verweist auf die Entscheidung `D…`.
4. **Verwenden.** Aussagen aus einer Quelle mit Status `candidate` dürfen verwendet werden, bleiben aber selbst `candidate`. Für eine Freigabe des Dokuments (Phase 5) müssen alle kritischen Aussagen auf freigegebenen Quellen beruhen oder einzeln entschieden sein.

Dasselbe Verfahren gilt für Begriffe, Benennungen, Aussagen und Übersetzungen: Der Skill schlägt vor (`candidate`), ein Mensch entscheidet, die Entscheidung steht in `decisions.md`.

## 6. Wie Wissen über Projekte hinweg genutzt und gepflegt wird

1. **Fragen.** Beim Projektstart nach vorhandenem Wissen suchen oder fragen (Abschnitt 1, Schritt 2). Ort des Wissensraums und gewählte Bereiche stehen danach in `project.md`.
2. **Eingrenzen.** `wissensraum/index.md` lesen und nur `core/` und die Bereiche wählen, deren Inhalt, Sprachen und Märkte zum Auftrag passen und deren zulässige Verwendung das Projekt einschließt. Ist ein Bereich als vertraulich oder für andere Zwecke markiert, nicht öffnen, sondern nachfragen. Die Auswahl mit Begründung in `project.md` festhalten.
3. **Holen.** Das Wissen bleibt im Wissensraum; die Projektschicht verweist nur auf dessen IDs. Als gesichertes Wissen gelten nur Einträge mit Prüfstatus `approved`; Vorschläge (`candidate`) aus dem Wissensraum sind Hinweise und bleiben Vorschläge. Aussagen, deren `context` oder `scope` auf andere Märkte, Sprachen oder Varianten beschränkt ist, nicht auf das Projekt übertragen (eine Aussage für `es-MX` gilt nicht für `fr-CA`). Ohne Ordnerzugriff lädt die Nutzerin oder der Nutzer `index.md` und die `knowledge.json` der benötigten Bereiche hoch; Änderungen liefert der Skill zum Herunterladen.
4. **Prüfen.** Vor der Verwendung prüfen und im Prüfbericht melden: (a) Bereiche, deren Stand älter ist als die vermerkte nächste Überprüfung; (b) Einträge, deren Quelle eine neuere Ausgabe hat (z. B. neue Normausgabe aus Unterlagen oder Recherche), als `Q`-Eintrag „Aktualität prüfen“ mit betroffenen IDs; (c) Widersprüche zwischen freigegebenem Wissen und den neuen Unterlagen als Befund und in `issues`. Nichts davon still überschreiben: Der Wissensraum ändert sich erst nach einer Entscheidung (Schritt 5).
5. **Zurückgeben.** Am Projektende neue und geänderte Einträge in `knowledge-updates.md` sammeln, je Eintrag mit Zielschicht (`core`, Bereichs-ID oder nur `project`) und Begründung. Daraus eine Prüfliste erstellen (Abschnitt 2) und sie der für den Zielbereich zuständigen Person aus `index.md` vorlegen. Erst nach ihrer Bestätigung überträgt der Skill `knowledge-space-builder` die Einträge in die `knowledge.json` des Zielbereichs, ergänzt dort `sources.md` und `decisions.md` und aktualisiert in `index.md` Stand und letzte Entscheidung. Verworfene Vorschläge bleiben im Projekt.

Exporte (TBX, SKOS, OWL) können aus allen gewählten Schichten gemeinsam erzeugt werden, in der Reihenfolge Kern, Bereiche, Projekt:

```bash
python scripts/export.py wissensraum/core/knowledge.json wissensraum/patente/knowledge.json <projekt>/knowledge.json --mode terminology --out <projekt>/output/export-1
```
