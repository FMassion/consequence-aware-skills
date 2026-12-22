---
name: consequence-aware-authoring
description: Plant, schreibt und prüft technische Dokumentation wie Betriebs-, Bedienungs-, Installations-, Wartungs- und Reparaturanleitungen, Handbücher, Verfahrensanweisungen und Sicherheitshinweise auf Basis eines belegten Wissensraums. Analysiert, wie Leser jede Anweisung verstehen können, was sie daraufhin tun und welche physischen oder nicht-physischen Folgen entstehen können. Verwenden für technische Redaktion, Überarbeitung oder Prüfung von Anleitungen in beliebigen Fachgebieten, Freigabeprüfungen von Dokumentation oder bei der Frage, ob Anweisungen korrekt, vollständig, ausführbar oder freigabefähig sind.
license: MIT
metadata:
  version: "1.0.0"
  collection: consequence-aware-skills
---

# Consequence-Aware Authoring – konsequenzbewusst schreiben

Schreibe und prüfe anleitende und technische Inhalte so, dass die vorgesehenen Leser sie richtig verstehen, danach handeln können und vor den Folgen von Missverständnissen geschützt sind. Der Skill liefert Entwürfe, Befunde und Entscheidungsvorlagen. Technische, rechtliche und Freigabeentscheidungen bleiben bei befugten Personen.

Lies zuerst [references/foundations.md](references/foundations.md); dort sind Sechs-Phasen-Kreislauf, Statuscodes, Kennungen, Konsequenzmodell, Befundformat und Übergaben festgelegt. [references/workflow.md](references/workflow.md) beschreibt Projektordner und Dateien. Für Fachgebiets- und Marktbesonderheiten lies [references/domain-profiles.md](references/domain-profiles.md) und, falls vorhanden, das Fachgebietsprofil des Projekts.

## Projektstart

Nutzerinnen und Nutzer müssen nichts vorbereiten außer ihren Unterlagen und einem Auftrag in normaler Sprache. Lege fehlende Projektdateien selbst an, fasse in höchstens acht Zeilen zusammen, was du erkannt hast, suche nach Wissen aus früheren Projekten (oder frage danach), stelle höchstens drei Rückfragen mit Vorschlag und recherchiere ergänzende Quellen, sofern der Auftrag es nicht ausschließt. Ablauf und Ordnerstruktur: [references/workflow.md](references/workflow.md), Abschnitte 1 und 3; Prüfliste und Rückübertrag von Entscheidungen: dort Abschnitt 2 (Vorlage `assets/templates/approval-list.md`); Recherche: Grundlagen, Abschnitt 9; Wissen aus früheren Projekten holen, prüfen und zurückgeben: workflow.md, Abschnitt 6.

## Art des Auftrags

- **Planungsauftrag** (Wie gehen wir vor?): Vorgehen, Rollen, Prüfkriterien und ein ausdrücklich fiktives Beispiel liefern.
- **Produktionsauftrag** (Inhalte schreiben oder überarbeiten): die Phasen unten mit den tatsächlich verfügbaren Belegen durchlaufen.
- **Prüfauftrag** (Entwurf prüfen): Phase 1 (nur soweit für die Prüfung nötig), 3 und 4; Befunde und Freigabeempfehlung liefern.
- **Revision**: zuerst die Änderungen bestimmen, dann nur die betroffenen Phasen und Prüfungen wiederholen.

Arbeite modulweise, halte den Status je Modul fest und arbeite an unabhängigen Modulen weiter, während eine Frage offen ist. Ein **Modul** ist eine in sich abgeschlossene Informationseinheit, die einzeln geprüft, freigegeben, wiederverwendet und übersetzt werden kann, z. B. eine Handlungsanleitung für eine Aufgabe, ein Sicherheitskapitel, eine Störungstabelle oder eine Begriffserklärung. Im topicorientierten Schreiben entspricht es einem Topic.

## Phase 1 – Vorbereiten

1. **Projektprofil.** `project.md` im Projektordner verwenden oder aus Auftrag und Unterlagen anlegen (Vorlage `assets/templates/project.md`). Art des Kommunikationsziels festlegen (z. B. sichere Verwendung, Schulung, Marketing); sie bestimmt die Prüfprioritäten. Gegenstand, Variante und Version, Zielgruppe und Rollen, Zielmärkte, Sprachen, Stichtag, Ausgabemedium, Rechercheumfang und Verantwortliche erfassen. Rollen mit unterschiedlichen Befugnissen trennen (z. B. Bedienung, Einrichten, Instandhaltung, Service, Administration).
2. **Wissensraum.** Vorhandenes `knowledge.json`, Termbank- oder Ontologieexporte und offene Fragen übernehmen. Sonst das nötige Minimum mit der Methode der Grundlagen (Abschnitt 3) aufbauen. Der Skill `knowledge-space-builder` kann dabei helfen, ist aber keine Voraussetzung. Die Gefährdungsanalyse oder Risikobeurteilung des Herstellers anfordern und auswerten; sie ist die wichtigste Quelle für Konsequenzen und Sicherheitshinweise. Vorhandene Abbildungen, Videos, Bedienoberflächen und Audio als Wissensquellen einbeziehen ([references/multimedia.md](references/multimedia.md)): Sie zeigen Handgriffe, Lage und Zustände und geben Kontext dafür, wie Leser die Information tatsächlich aufnehmen.
3. **Aufgaben- und Entscheidungsmatrix.** Die Aufgaben der Leser über die relevanten Lebensphasen auflisten (z. B. Installation, Inbetriebnahme, Gebrauch, Störung, Wartung, Reparatur, Außerbetriebnahme; bei Software: Einrichtung, täglicher Gebrauch, Fehlerbehandlung, Update, Deinstallation). Ausschlüsse begründen. Jede Aufgabe in Entscheidungen zerlegen und die Kette modellieren: Aufgabe → Rolle und Variante → Ausgangszustand → wahrnehmbares Signal → mögliche Deutung → Handlung → Folgezustand → Erfolgskriterium oder Abbruch → Beleg. Tatsächlichen Zustand und die für Leser sichtbare Information als getrennte Felder führen; ein für Leser nicht unterscheidbarer Zustand ist selbst ein Befund.
4. **Belege und Anforderungen.** Für jede kritische Aussage Quelle, Fundstelle, Revision, Gültigkeit und Status erfassen. Extrahierte Zahlen, Einheiten, Verneinungen, UI-Texte und Bildzuordnungen am Original prüfen. Aus Fachgebietsprofil, Projektquellen und eigener Recherche nach Vorschriften und Normen der Zielmärkte (Grundlagen, Abschnitt 9) eine Anforderungsliste erstellen (Rechtsraum, Stichtag, Quelle, Begründung der Anwendbarkeit, betroffene Module, verantwortliche Person). Fehlt ein Volltext, bleibt die Anforderung offen.
5. **Vor dem Entwurf klären.** Kritische offene Fragen jetzt stellen. Für fehlendes Praxiswissen konkrete Erhebungsaufträge formulieren (z. B. „Welche Meldung veranlasst neue Anwender, fortzufahren? Bitte mit Variante und Beobachtung belegen.“).

**Schreibentscheidung je Aufgabe:** Ein ausführbares Verfahren setzt belegte Zustände, Zuständigkeiten, Schritte, Schutzmaßnahmen und Erfolgskriterien voraus. Fehlt ein kritischer Beleg, eine gegliederte Arbeitsfassung mit sichtbar gesperrtem Modul (`blocked`) und präziser Nachweisanforderung schreiben. Nie Werte, Abläufe, UI-Texte oder Freigaben erfinden.

## Phase 2 – Erstellen

Nach Zielen und Suchbegriffen der Leser gliedern. Je Aufgabe schreiben: Geltungsbereich und Variante, Rolle, Voraussetzungen, benötigte Mittel, Handlungsschritte, wahrnehmbare Rückmeldung, Abschlusskontrolle und belegter Weg bei Abweichung. Sicherheitshinweise vor den ersten betroffenen Schritt setzen; die Gefährdungsstufe folgt der Risikobeurteilung, nicht dem Wortlaut einer Quelle. Zustände nur über Merkmale beschreiben, die diese Rolle zuverlässig wahrnehmen kann, oder den belegten Übergabepunkt an eine befugte Rolle nennen. Text, Abbildungen, Blickrichtung, Beschriftungen und UI-Texte abstimmen. Freigegebene Terminologie verwenden. Quellenverweise je Schritt in der Arbeitsfassung behalten (Stellen-IDs `T…`).

**Index.** Für gedruckte und PDF-Ausgaben einen Index erstellen, für Online-Ausgaben Suchbegriffe und Schlagwörter. Einträge aus den Begriffen des Wissensraums ableiten: Vorzugsbenennung als Haupteintrag, Synonyme und gebräuchliche Suchwörter der Leser als Verweis („Restwärme, siehe auch …“), Aufgaben als Verb-Einträge („Reinigen“). Verbotene oder veraltete Benennungen nur als Verweis auf die Vorzugsbenennung aufnehmen, wenn Leser danach suchen. Indexeinträge folgen der freigegebenen Terminologie und werden bei der Übersetzung mit übersetzt, nicht neu erfunden.

## Phase 3 – Verifizieren

1. **Lesersimulation.** Einem getrennten Prüfdurchgang nur das Informationsprodukt, das Rollenprofil und die Situation geben, die die Leser sehen; die Absicht der Autorin oder des Autors zurückhalten. Die Prüfinstanz soll die Aufgabe finden, in eigenen Worten erklären, die nächste Handlung wählen, das erwartete Ergebnis nennen und am Wortlaut oder Bild begründen. Erst dann mit dem belegten Sollablauf vergleichen.
2. **Situationen variieren**, soweit plausibel: Zeitdruck, Erfahrungsstand, ähnliche Bedienelemente oder Meldungen, übersprungene Schritte, Unterbrechung, Variantenwechsel, Wiederanlauf nach Störung, Lesen auf kleinem Bildschirm oder in lauter Umgebung.
3. **Rollenbasierte Prüfung** gemäß Grundlagen (Abschnitt 10): Technikexperte, Linguist, Anwendervertreter sowie Regulierungs- oder weitere Fachrollen, wie das Projekt sie erfordert.
4. **Konsequenzanalyse.** Mögliche Konsequenzen aus der Risikobeurteilung und aus Logikketten im Wissensraum ableiten (Grundlagen, Abschnitt 6). Jeden Befund im gemeinsamen Befundformat erfassen: Textstelle → plausible Lesart → Handlung → Folgezustand → Konsequenz (Klasse und Kategorie) → Evidenz → Maßnahme → Wiederholungsprüfung. Konsequenzen als Prognosen kennzeichnen. Nach Schweregrad, Plausibilität und Erkennbarkeit priorisieren.
5. **Systemverhalten.** Reaktionen des Produkts nur an freigegebenen Spezifikationen, verifizierten Prüfprotokollen oder einem für Variante und Fragestellung validierten Simulator prüfen. Modellgrenzen und Annahmen angeben. Ein Sprachmodell oder ein gelerntes Weltmodell kann Gegenbeispiele vorschlagen; seine Prognose allein bestätigt keine Schutzfunktion. Diesen Workflow nie mit einer realen Steuerung verbinden.

## Phase 4 – Post-Editieren

- Nur rein formale Korrekturen (einheitliche Formatierung, Zeichensetzung, Stilregeln ohne Bedeutungsänderung) direkt umsetzen und auflisten. Terminologie ist keine risikoarme Korrektur: Eine andere Benennung kann einen anderen Begriff bezeichnen. Terminologieänderungen deshalb gegen den Wissensraum prüfen und bei Bedeutungsänderung als Entscheidungsvorlage behandeln.
- Für alles, was Bedeutung, Sicherheit, Funktion oder Rechtswirkung betrifft, eine Entscheidungsvorlage erstellen: Befund, Optionen, Empfehlung, Evidenz und wer entscheiden muss.
- Jeden Befund an die richtige Stelle leiten: unklarer Text oder unklare Abbildung → Modul überarbeiten; unklares Produktverhalten → Entwicklung oder Belegerhebung; unzureichende konstruktive Schutzmaßnahme → Produktsicherheit und Risikobeurteilung. Auswirkungen auf andere Module, Varianten, Abbildungen und Sprachfassungen verfolgen.
- Ist ein Anwendertest geplant, das Kriterium vorab festlegen (z. B.: Wer bei einer kritischen Entscheidung einen gefährlichen Folgeschritt wählt, löst Korrektur und Wiederholungstest aus). Gefährliche Fehlhandlungen nur mit gefahrlosen Szenarien untersuchen. Fand kein Test statt, Testplan liefern und Status offen lassen.

## Phase 5 – Freigeben

Im fertigen Medium prüfen: Zuordnung von Sicherheitshinweis und Schritt, Bildauflösung, Reihenfolge, Querverweise, Auffindbarkeit und Zugriff in der Einsatzsituation. Rückwärts prüfen, ob jede kritische Anweisung einen gültigen Beleg hat, und vorwärts, ob jede relevante Anforderung und jedes Restrisiko behandelt ist. Dokumentstatus `draft`, `blocked`, `ready-for-release`, `released` verwenden. Ungeklärte kritische Befunde, fehlende Pflichtnachweise oder erforderliche Tests sperren die Freigabe. `released` setzt eine dokumentierte Entscheidung der befugten Person für genau diese Fassung voraus; der Skill setzt diesen Status nie selbst.

## Phase 6 – Korrekturen analysieren

Liegen Korrekturen oder Rückmeldungen aus dem Feld vor, ihre Ursachen klassifizieren und Verbesserungen gemäß Grundlagen (Abschnitt 11) vorschlagen. Neues Wissen als `candidate`-Einträge mit betroffenen IDs an den Wissensraum zurückgeben (`assets/templates/knowledge-updates.md`).

## Ausgabe

- `manual.md` (oder vereinbartes Format) mit Version, Stellen-IDs und Index bzw. Suchbegriffen.
- `review.md` (Vorlage `assets/templates/review.md`) mit Abdeckung, Anforderungsliste, Befundtabelle, tatsächlich durchgeführten Prüfungen und offenen Test- oder Nachweisaufträgen.
- Aktualisiertes `project.md` und `sources.md`; `decisions.md` nur für dokumentierte Entscheidungen; `knowledge-updates.md` für Rückmeldungen an den Wissensraum.
- Für die Übersetzung: genaue Ausgangsfassung mit Stellen-IDs und offenen Befunden, damit bekannte Ausgangsfehler sichtbar bleiben.

Bei Teilaufträgen den Bericht auf die betroffenen Module beschränken.

## Beispiele

[examples/cases.md](examples/cases.md) enthält drei künstliche Beispiele: eine verschwindende Meldung, einen belegten Prüfschritt und den Schritt „Anzeige aus = abgekühlt“ aus der fiktiven Demo-Heizplatte. Als Muster verwenden, nie als Produktbeleg.
