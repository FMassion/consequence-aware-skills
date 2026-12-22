# Konsequenzbewusste Skills für die technische Kommunikation

Drei offene [Agent Skills](https://agentskills.io/specification) für technische Redakteurinnen und Redakteure, Terminologinnen und Terminologen sowie Fachübersetzerinnen und Fachübersetzer. Sie leiten KI-Agenten an, zuerst das Wissen hinter technischen Inhalten zu modellieren, dann zu schreiben oder zu übersetzen und anschließend zu prüfen, was Leser verstehen, was sie tun und welche Folgen daraus entstehen können.

[English version](README.en.md)

| Skill | Aufgabe | Hauptergebnis |
|---|---|---|
| [`knowledge-space-builder`](skills/knowledge-space-builder/) | Wissensraum aufbauen: Begriffe, mehrsprachige Benennungen, Relationen, Bedingungen, regulatorischer und Marktkontext, mögliche Konsequenzen | `knowledge.json`; Export als wissensbasierte Terminologie (TBX, SKOS), Ontologie (OWL) oder beides |
| [`consequence-aware-authoring`](skills/consequence-aware-authoring/) | Handbücher, Anleitungen, Verfahren und Sicherheitshinweise planen, schreiben und prüfen | Entwurf mit Stellen-IDs, Befunde mit Konsequenzketten, Entscheidungsvorlagen |
| [`consequence-aware-translation`](skills/consequence-aware-translation/) | Fachtexte für beliebige Sprachpaare und Zielmärkte übersetzen und prüfen | Zieltext, Terminologieentscheidungen, Zielmarktbefunde, Konsequenzprüfung |

## Warum „konsequenzbewusst“?

Ein Satz kann sprachlich korrekt sein und trotzdem zu einer falschen Handlung führen. Die Skills analysieren deshalb jede kritische Aussage als Kette: *Textstelle → plausible Lesart → Handlung → Folgezustand → Konsequenz → Beleg → Maßnahme*. Konsequenzen können physisch sein (Verletzung, Sachschaden, Umwelt) oder nicht-physisch (rechtlich, vertraglich, finanziell, Image, Sicherheit von Daten, Betrieb, Kommunikation).

Dafür braucht es einen Wissensraum, der über das Produkt hinausgeht: Nutzung und Nutzer, Umgebung, Gesetze und Normen, Markt und Kultur, organisatorische Vorgaben und die Folgen falscher Informationen.

## Zusammenspiel

```mermaid
flowchart LR
    S[Quellen, Normen, Marktdaten, Expertenwissen] --> K[knowledge-space-builder]
    K -- knowledge.json, Terminologie, offene Fragen --> A[consequence-aware-authoring]
    K -- knowledge.json, Terminologie, offene Fragen --> T[consequence-aware-translation]
    A -- Ausgangstext mit Stellen-IDs und offenen Befunden --> T
    A -- neue Benennungen, Widersprüche, Konsequenzen als Kandidaten --> K
    T -- neue Benennungen, Widersprüche, Konsequenzen als Kandidaten --> K
```

Alle drei Skills folgen demselben Sechs-Phasen-Kreislauf (vorbereiten, erstellen, verifizieren, post-editieren, freigeben, Korrekturen analysieren) und teilen gemeinsame Grundlagen für Evidenzgrade, Statuswerte, IDs, das Konsequenzmodell und das Befundformat ([shared/foundations.md](shared/foundations.md)). Wie ein Projekt angelegt wird und welche Dateien wann entstehen, beschreibt [shared/workflow.md](shared/workflow.md). Der Wissensraum-Skill liefert die Grundlage; Redaktion und Übersetzung wenden sie an und geben neue Erkenntnisse als Kandidaten zurück. Bestätigtes Wissen kann in einem gemeinsamen Wissensraum mit Kern und Bereichen (z. B. Patentabteilung) für Folgeprojekte bereitstehen; die Skills fragen beim Projektstart danach ([shared/workflow.md](shared/workflow.md), Abschnitt 6). Jeder Skill funktioniert auch allein.

## Schnellstart

**Für Anwenderinnen und Anwender: [START.md](START.md)** erklärt den Einstieg auf einer Seite.

1. Die drei ZIP-Dateien von der [Release-Seite](https://github.com/FMassion/consequence-aware-skills/releases/latest) herunterladen und in der eigenen KI-Anwendung als Skills einrichten ([docs/installation.md](docs/installation.md)).
2. Einen Projektordner anlegen und die eigenen Unterlagen hineinlegen. Weitere Dateien (`project.md`, `sources.md` …) legt die KI selbst an.
3. Den Auftrag in einem Satz stellen, zum Beispiel:
   - „Prüfe Kapitel 4 dieser Anleitung für Servicetechniker.“
   - „Übersetze die Anleitung in input/ für Anwender in Mexiko.“
   - „Extrahiere die Terminologie aus den Unterlagen und zeige sie mir als Tabelle.“

Die KI fasst zusammen, was sie erkannt hat, stellt höchstens drei Rückfragen und sucht selbst nach ergänzenden Quellen, etwa Vorschriften und Normen des Zielmarkts. Soll sie das nicht, genügt der Zusatz „Keine Internetrecherche“.

Die Anweisungen der Skills sind auf Deutsch verfasst und gelten für beliebige Sprachpaare. Die Skills antworten in der Sprache, in der man schreibt. Statuscodes, IDs und Feldnamen sind englisch, damit Ergebnisse international austauschbar bleiben.

## Anpassung an Fachgebiet und Sprachen

Die Skills enthalten keine fachgebietsspezifischen Regeln. Fachwissen kommt aus den eigenen Quellen, dem Projektprofil und einem optionalen Fachgebietsprofil. [shared/domain-profiles.md](shared/domain-profiles.md) erklärt, wie man ein Profil schreibt, und enthält Startprofile (Maschinen, elektrische und Laborgeräte, Medizinprodukte, Software und KI, Chemikalien) sowie eine Markt- und Sprach-Checkliste. Siehe [docs/customization.md](docs/customization.md).

## Beispiel

[examples/lab-hotplate/](examples/lab-hotplate/) zeigt alle drei Skills an einer fiktiven Laborheizplatte: Aufbau des Wissensraums, ein kritischer Redaktionsfehler („Anzeige aus = abgekühlt“) und die Übersetzung nach en-US mit Zielmarktbefunden. Alle Beispiele sind erfunden und beschreiben kein reales Unternehmen, Produkt oder Modell.

## Was die Skills nicht leisten

- Sie geben nichts frei. Freigabe und Verantwortung bleiben bei befugten Personen.
- Sie beweisen weder technische Funktion noch Rechtskonformität noch tatsächliches Leserverhalten. Eine Modellprüfung ersetzt keinen physischen Test, keine rechtliche Prüfung und keinen Verständlichkeitstest.
- Sie enthalten keine Normen oder fremden Texte. Selbst recherchierte Gesetze und Normen sind Vorschläge, deren Anwendbarkeit und Ausgabe eine Fachperson bestätigt.

## Aufbau des Repositorys

| Ordner | Inhalt |
|---|---|
| `skills/` | Die drei Skills, jeweils nur mit ihren eigenen Dateien |
| `shared/` | Gemeinsame Dateien, die es nur einmal gibt: Grundlagen, Arbeitsablauf, Fachgebietsprofile, Medien und Symbole, Vorlagen |
| `examples/lab-hotplate/` | Durchgängiges Beispiel: Eingabe, Wissensraum, Exporte, Prüfliste |
| `scripts/build_skills.py` | Baut aus `skills/` und `shared/` drei vollständige, installierbare Skill-Ordner und ZIP-Dateien in `build/` |
| `START.md` | Einstieg für Anwenderinnen und Anwender |
| `docs/` | Installation, Anpassung, Validierung |
| `tests/` | Automatische Prüfungen |

## Qualität und Tests

- `python -m unittest discover -s tests -v` prüft Repository-Struktur, Metadaten gemäß Spezifikation, Links in den gebauten Paketen, die Skripte und die Prüfauftragsdateien.
- Jeder Skill enthält vorbereitete Prüfaufträge mit Assertions in `evals/evals.json`.
Die Prüfaufträge wurden **noch nicht** mit Modellen ausgeführt. Details in [docs/validation.md](docs/validation.md).

## Hintergrund

Die Skills begleiten eine dreiteilige Artikelserie von Francois Massion zu KI in Redaktion und Übersetzung (2027) und setzen den dort beschriebenen Sechs-Phasen-Prozess um. <!-- Link zu den veröffentlichten Artikeln hier ergänzen. -->

## Mitwirken und Lizenz

Beiträge wie neue Fachgebietsprofile, Prüffälle und Testergebnisse mit anderen Modellen sind willkommen, siehe [CONTRIBUTING.md](CONTRIBUTING.md).

Veröffentlicht unter der [MIT-Lizenz](LICENSE): freie Nutzung, Änderung und Weitergabe, auch kommerziell, sofern der Urheber- und Lizenzhinweis erhalten bleibt. Rechte an referenzierten Normen, Publikationen und Softwarepaketen bleiben unberührt.
