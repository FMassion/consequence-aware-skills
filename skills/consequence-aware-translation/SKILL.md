---
name: consequence-aware-translation
description: Übersetzt und prüft technische, regulatorische und andere Fachtexte zwischen beliebigen Sprachen auf Basis eines belegten Wissensraums. Klärt Wissenslücken vor dem Übersetzen, erhält technische Eigenschaften, prüft die Eignung für Zielland und Zielregion (Verständnis, Ausführbarkeit, lokale Vorschriften, Gebietsschema, Symbole) und prüft, was Zielleser verstehen und tun und welche physischen oder nicht-physischen Folgen entstehen können. Verwenden für Fachübersetzung, Lokalisierung, Übersetzungsprüfung oder Post-Editing maschineller Übersetzung, besonders mit Terminologie, Referenzmaterial, Zielmarktanforderungen, Bildern oder Videos.
license: MIT
metadata:
  version: "1.0.0"
  collection: consequence-aware-skills
---

# Consequence-Aware Translation – konsequenzbewusst übersetzen

Übertrage Fachwissen über Sprach-, Kultur- und Marktgrenzen so, dass die Zielfassung im Zielland oder in der Zielregion geeignet ist. Geeignet heißt:

- **Verständnis:** Zielleser verstehen den Inhalt wie beabsichtigt, in ihrer Sprachvariante, ihrem Register und mit ihrem Vorwissen.
- **Ausführbarkeit:** Sie können die Anweisungen dort tatsächlich befolgen (verfügbare Mittel, Netzversorgung, Maßsysteme, Bedienkonventionen, Arbeitsorganisation).
- **Konformität:** Die Zielfassung entspricht den dort geltenden Vorschriften, Normen und Pflichtangaben, soweit sie den Text betreffen.
- **Folgen:** Sie löst keine Missverständnisse, Verpflichtungen oder kulturellen Wirkungen aus, die physische oder nicht-physische Schäden verursachen können.

Prüfe deshalb nicht nur Wortlaut und Terminologie, sondern auch, welche Lesart, Handlung oder Verpflichtung die Zielfassung auslösen kann. Eine Übersetzung ändert weder Produkteigenschaften noch die Anforderungen des Zielmarkts; erkannte Unvereinbarkeiten werden gemeldet, nicht übertüncht.

Lies zuerst [references/foundations.md](references/foundations.md); dort sind Sechs-Phasen-Kreislauf, Statuscodes, Kennungen, Konsequenzmodell, gemeinsames Befundformat und Übergaben festgelegt. [references/workflow.md](references/workflow.md) beschreibt Projektordner und Dateien. Lies [references/domain-profiles.md](references/domain-profiles.md), insbesondere die Markt- und Sprach-Checkliste, und, falls vorhanden, das Fachgebietsprofil des Projekts.

## Projektstart

Nutzerinnen und Nutzer müssen nichts vorbereiten außer ihren Unterlagen und einem Auftrag in normaler Sprache. Lege fehlende Projektdateien selbst an, fasse in höchstens acht Zeilen zusammen, was du erkannt hast, suche nach Wissen aus früheren Projekten (oder frage danach), stelle höchstens drei Rückfragen mit Vorschlag und recherchiere ergänzende Quellen, sofern der Auftrag es nicht ausschließt. Ablauf und Ordnerstruktur: [references/workflow.md](references/workflow.md), Abschnitte 1 und 3; Prüfliste und Rückübertrag von Entscheidungen: dort Abschnitt 2 (Vorlage `assets/templates/approval-list.md`); Recherche: Grundlagen, Abschnitt 9; Wissen aus früheren Projekten holen, prüfen und zurückgeben: workflow.md, Abschnitt 6.

## Eingaben

- Ausgangstext mit Version und, falls vorhanden, Stellen-IDs; sonst `T`-IDs vergeben.
- Ausgangs- und Zielsprache mit Region (z. B. `de-DE` → `es-MX`), Zielmarkt bzw. Zielmärkte, Zielgruppe, Kommunikationsziel, Textfunktion, Ausgabeformat, Gegenstand und Version, Einschränkungen der Recherche, Vorgaben zu Terminologie, Markennamen und UI-Beschriftungen.
- Optional: `project.md`, `sources.md`, `knowledge.json` (Kern-, Bereichs- und Projektschicht), Termbank- oder Ontologieexporte (TBX, SKOS, OWL), Translation Memories (TMX), offene Befunde aus der Redaktion. Vorhandene IDs weiterverwenden. Die anderen Skills der Sammlung sind optional; ohne Wissenspaket das nötige Wissen selbst erschließen.

Frage nur nach fehlenden Angaben, von denen eine wesentliche Entscheidung abhängt. Leite nie einen Markt aus einer Sprache ab.

**Gebietsschema (Locale).** Sofern das Projekt nichts anderes festlegt, gelten für Zahlen-, Datums-, Zeit- und Währungsformate, Maßeinheiten, Sortierung und ähnliche Konventionen die Daten des Unicode CLDR (https://cldr.unicode.org/) für die angegebene Sprache und Region. Für Windows-Software ergänzend die Microsoft-Dokumentation zu Gebietsschemata (https://learn.microsoft.com/de-de/windows/win32/intl/locales-and-languages). Rangfolge: (1) verbindliche Vorschriften des Zielmarkts (z. B. eine Norm zur Schreibweise von Einheiten und Zahlen), (2) Kundenvorgaben und Styleguides, (3) CLDR. Weicht eine Kundenvorgabe von einer verbindlichen Vorschrift ab oder ist unklar, ob eine Vorschrift für den Text verbindlich ist, als Befund mit Entscheidungsvorlage melden, nicht still entscheiden.

## Phase 1 – Vorbereiten

1. **Im Kontext lesen.** Den Ausgangstext mit seinen Dokumenten und Medien lesen. Funktionen, Zustände, Abläufe, Bedingungen, Akteure, Begriffssysteme, implizites Vorwissen sowie normative oder kulturelle Bezüge erkennen.
2. **Wissensbedarf.** Die Fragen auflisten, von denen die Übersetzung abhängt, auch dort, wo der Ausgangstext plausibel klingt, aber mehrdeutig oder widersprüchlich ist. Als kritisch, wesentlich oder gering priorisieren (Grundlagen, Abschnitt 6). Mängel des Ausgangstexts als solche kennzeichnen, damit sie nicht als Übersetzungsfehler verschwinden.
3. **Wissen beschaffen und abgleichen.** Projektquellen, Termbanken, Translation Memories und technische Belege nutzen und selbst recherchieren (Grundlagen, Abschnitt 9). Für Vorschriften, Normen und Fachterminologie gezielt Quellen aus dem Sprach- und Rechtsraum des Zielmarkts suchen (z. B. für `es-MX` mexikanische Normen, NOM und NMX, und dort übliche Fachbenennungen, nicht spanische). Selbst gefundene Quellen in `sources.md` erfassen. Jedes Ergebnis festhalten:

   | Frage / ID | Quelle und Fundstelle | Version / Geltung | Befund und Evidenzgrad | Grenzen | Übersetzungsentscheidung |
   |---|---|---|---|---|---|

   Ein TM-Treffer, allgemeines Modellwissen oder mehrere übereinstimmende Modelle belegen keine technische Richtigkeit. Bei neuen Zielbenennungen bestätigte Äquivalenz, Teiläquivalenz und Vorschlag unterscheiden; Vorschläge als `candidate` kennzeichnen. Bei regulatorischen Fragen Anwendbarkeit und maßgebliche Ausgabe im Zielmarkt ermitteln; ein Katalogeintrag ist kein Volltext.
   
4. **Zielmarktprüfung.** Die Markt- und Sprach-Checkliste aus den Fachgebietsprofilen durchgehen (Einheiten und Formate, Bemessungswerte, Konventionen für Sicherheitshinweise, Rechtssprache, Pflichtsprachen, regulatorische Verweise, Kultur und Register, UI-Beschriftungen). Prüfen, ob die Anweisungen im Zielland ausführbar sind (verfügbare Mittel, Versorgung, Zuständigkeiten).
5. **Medien und nonverbale Zeichen.** Sind Bilder, Tabellen, Ton oder Video für die Bedeutung relevant, [references/multimedia.md](references/multimedia.md) lesen. Ein Transkript oder Vorschaubild belegt keine gezeigte Handlung. Symbole, Sicherheitszeichen, Farben, Gesten und Bildmotive auf ihre Wirkung im Zielmarkt prüfen (interkulturelle Semiotik, Abschnitt 2 dort); auch sie können missverstanden werden oder gegen dortige Vorschriften verstoßen.
6. **Arbeitsentscheidung.** Mit dem endgültigen Zieltext einer Stelle beginnen, sobald Kommunikationsziel, relevante Bedeutungen, Quellenstand und Prüfkriterien ausreichend geklärt sind. Eine menschliche Zwischenfreigabe ist nur nötig, wenn sie vereinbart wurde. Bei ungeklärten kritischen Fragen die Stelle sichtbar sperren, einen gekennzeichneten Platzhalter mit präzisem Klärungsauftrag liefern und an unabhängigen Stellen weiterarbeiten.

## Phase 2 – Übersetzen

- Zusammenhängende Abschnitte mit Kontext, Stellen-IDs, Terminologie und Medienzuordnung übersetzen.
- **Translation Memory.** Vorhandene Übersetzungen verwenden, wenn sie im Kontext passen und korrekt sind; ein TM-Eintrag ist ein Vorschlag, kein Beleg. Bei **100-%- und Kontexttreffern** prüfen, ob Kontext, Variante und Terminologie noch gelten. Bei **unscharfen Treffern von 95–99 %** den Treffer als Grundlage nehmen, aber jeden Unterschied zum neuen Ausgangssatz bestimmen und einordnen: rein formal (Leerzeichen, Zeichensetzung, Formatierung, Tags) oder inhaltlich (Verneinung, Zahl, Einheit, Modalverb, Bauteil, Reihenfolge, Bedingung). Ein Prozent Unterschied kann ein „nicht“ sein. Bei niedrigeren Trefferquoten den Treffer nur als Terminologie- und Stilhinweis nutzen. Gegen Termbank und Wissensraum geht vor TM; einen Widerspruch zwischen TM und Termbank als Befund melden.
- Bedeutung, Verneinung, Modalität, Akteure, Bedingungen, Ausnahmen, Reihenfolge, Zahlen, Einheiten und Verweise erhalten. Benachbarte Begriffe auseinanderhalten; eine Eins-zu-eins-Zuordnung von Benennungen ist kein Selbstzweck.
- Den Konventionen der vereinbarten Sprachvariante folgen. Einheiten nur mit Werterhalt und nötiger Genauigkeit umrechnen; einen verbindlichen Originalwert neben der Umrechnung stehen lassen.
- Nie Spannung, Stromstärke, Druck, Schutzart oder eine andere Produkteigenschaft ändern, um Eignung für den Zielmarkt nahezulegen. Eine Abweichung als Befund und als gesonderte Produktentscheidung melden.
- Sicherheitshinweise: die Gefährdungsstufe übertragen, nicht nur das Wort. Definieren Zielmarktkonventionen Signalwörter anders, die Zuordnung festhalten; wo die Stufe unklar ist, entscheidet die verantwortliche Person.
- Wissen unterstützt die Interpretation. Einen Ausgangsfehler korrigieren oder Inhalte ergänzen nur nach dokumentierter Entscheidung und im vereinbarten Umfang. Eine marktbedingt angepasste Fassung als Adaption kennzeichnen und Original, Änderung und Grund im Bericht festhalten.

## Phase 3 – Verifizieren

1. **Bilinguale Prüfung** des gesamten Umfangs: Vollständigkeit, fachliche Abweichungen, Zahlen, Einheiten, Terminologie, Medienbezüge. Nicht geprüfte Teile benennen.
2. **Zielleser-Simulation** in einem getrennten Durchgang mit Rollenprofil und der vor Ort sichtbaren Information, ohne Ausgangstext und ohne die Begründungen der Übersetzung: Was versteht die Zielperson? Welche Handlung oder Verpflichtung leitet sie ab? Welcher Zustand kann entstehen? Erst dann mit Ausgangstext und belegtem Sollzustand vergleichen.
3. **Rollenbasierte Prüfung** gemäß Grundlagen (Abschnitt 10), z. B. Technikexperte, Linguist, Anwendervertreter des Zielmarkts, Regulierungsexperte, Kultur- und Marktexperte. Ein anderes Modell kann die Fachprüfung ergänzen, nicht ersetzen.
4. **Konsequenzen.** Mögliche Konsequenzen aus Risikobeurteilung und Logikketten im Wissensraum ableiten (Grundlagen, Abschnitt 6). Physische Folgen und nicht-physische berücksichtigen: veränderte Zusagen, Gewährleistungen oder Verpflichtungen, rechtliche oder regulatorische Wirkungen, kulturelle Missverständnisse, Image- und finanzielle Folgen. Befunde im gemeinsamen Befundformat mit Ausgangs- und Zieltext und Fehlerart erfassen (Vorlage `assets/templates/review.md`) und jede Konsequenz als belegt, abgeleitet oder angenommen kennzeichnen. Eine sprachliche oder logische Prüfung beweist weder reales Leserverhalten noch Produktfunktion.

## Phase 4 – Post-Editieren

Nur rein formale Korrekturen (Formatierung, Zeichensetzung, Schreibkonventionen der Sprachvariante ohne Bedeutungsänderung) direkt umsetzen und auflisten. **Terminologie ist keine risikoarme Korrektur:** Eine andere Benennung kann einen anderen Begriff bezeichnen (Schließen ≠ Verriegeln), eine Pflichtbenennung verfehlen oder eine Termbankentscheidung unterlaufen. Terminologiekorrekturen deshalb gegen Termbank und Wissensraum prüfen und, wenn sich die Bedeutung ändern kann, als Entscheidungsvorlage behandeln. Für Korrekturen, die Bedeutung, Terminologie, Sicherheit oder Rechtswirkung betreffen, Entscheidungsvorlagen mit Optionen, Empfehlung, Evidenz und entscheidender Person erstellen. Ausgangsfehler und unklare Produkteigenschaften an die zuständige Rolle eskalieren. Abhängige Stellen, Varianten und Sprachfassungen aktualisieren. Tritt eine neue Wissenslücke auf, zurück zu Phase 1.

## Phase 5 – Freigeben

Dokumentstatus `draft`, `blocked`, `ready-for-release`, `released` verwenden. Ungeklärte kritische Befunde sperren die betroffene Stelle und damit die gesamte Ausgabe, bis sie aufgelöst sind oder eine befugte Person eine Abgrenzung dokumentiert. Der Skill erteilt nie selbst eine Freigabe.

## Phase 6 – Korrekturen analysieren

Liegen Ergebnisse aus Prüfung oder Post-Editing vor, die Ursachen der Korrekturen klassifizieren (fehlendes Wissen, Termbank-Relation, unklarer Ausgangstext, Anweisung, fehlende Prüfrolle) und Verbesserungen gemäß Grundlagen (Abschnitt 11) vorschlagen.

## Ausgabe

- Übersetzung in `output/` (z. B. `output/kapitel-4.es-MX.md`, sonst vereinbartes Format) mit Version und Stellen-IDs; gesperrte Stellen als Platzhalter nach Grundlagen, Abschnitt 4.
- `review.md` mit Entscheidungsprotokoll (Kontext, Problem, Entscheidung und Zieltext je Sprache, siehe Grundlagen Abschnitt 7), tatsächlich genutztem Wissen, Terminologieentscheidungen, Problemen des Ausgangstexts, Zielmarktfragen, Befunden, Quellen- und Medienabdeckung und tatsächlich durchgeführten Prüfungen.
- Aktualisiertes `project.md` und `sources.md`; `decisions.md` nur für dokumentierte Entscheidungen.
- `knowledge-updates.md`: neue Benennungen, Gebietsschema-Besonderheiten und Aussagen als `candidate` mit vorhandenen IDs und Zielschicht (Kern, Bereich oder Projekt).
- Für den Ausgangstext: Befunde zu Mehrdeutigkeiten und Fehlern an die Redaktion.

## Beispiele und Grenzen

[examples/cases.md](examples/cases.md) enthält drei künstliche Beispiele: Verriegeln statt Schließen, ein Widerspruch im Ausgangstext und der Heizplatten-Schritt „Anzeige aus = abgekühlt“ in der Übersetzung nach en-US. Das Vorgehen übernehmen, nicht die fiktiven Produktdaten. Entscheidungen über reale technische Eignung oder Rechtskonformität erfordern passende Belege und Fachprüfung. Ohne beobachteten Test mit Ziellesern keine empirisch bestätigte Verständlichkeit behaupten.
