# Erste Schritte

Diese Seite genügt für den Einstieg. Sie richtet sich an Redakteurinnen und Redakteure, Übersetzerinnen und Übersetzer sowie Terminologinnen und Terminologen. Programmierkenntnisse sind nicht nötig, und die übrigen Dateien des Repositorys müssen Sie nicht lesen.

## 1. Skills einrichten

Laden Sie die drei ZIP-Dateien von der [Release-Seite](https://github.com/FMassion/consequence-aware-skills/releases/latest) herunter. Wie Sie sie einrichten, hängt von Ihrer KI-Anwendung ab:

| Anwendung | So richten Sie die Skills ein |
|---|---|
| Anwendung mit Skill-Import (z. B. Claude, Gemini-App, ChatGPT in Geschäftstarifen) | Jede ZIP-Datei einzeln als Skill hochladen. Wo das geht, steht in der Hilfe des Anbieters. |
| Anwendung, die Skills aus einem Ordner liest (z. B. Codex, Claude Code) | ZIP-Dateien entpacken und die Ordner in den Skill-Ordner der Anwendung legen, siehe [docs/installation.md](docs/installation.md). |
| Anwendung ohne Skill-Funktion | Ein Projekt oder einen Chat anlegen und **alle Dateien** des benötigten Skill-Pakets hochladen (nicht nur `SKILL.md`). Dann schreiben: „Arbeite nach SKILL.md.“ |

Welche Anwendungen mit diesen Paketen getestet wurden, steht in [docs/installation.md](docs/installation.md).

## 2. Projektordner anlegen

Legen Sie für jedes Vorhaben einen Ordner an, zum Beispiel `2027-03_anleitung_es-MX`. Legen Sie Ihre Unterlagen in einen Unterordner `input/`: Anleitungen, Spezifikationen, Risikobeurteilung, Terminologielisten (TBX, Excel), Translation Memories (TMX), Bilder.

Mehr brauchen Sie nicht vorzubereiten. Alle weiteren Dateien legt die KI selbst an.

Kann Ihre Anwendung nicht auf Ordner zugreifen, hängen Sie die Unterlagen an den Chat an. Die KI liefert die Projektdateien dann zum Herunterladen; speichern Sie sie im Projektordner.

## 3. Auftrag in einem Satz

Schreiben Sie, was Sie brauchen, für wen und für welches Land. Beispiele zum Kopieren:

**Redaktion**

- „Prüfe Kapitel 4 der Anleitung in input/ für Servicetechniker in Deutschland.“
- „Schreibe aus den Unterlagen in input/ eine Wartungsanleitung für Laborpersonal.“
- „Prüfe, ob die Sicherheitshinweise in Kapitel 2 zu den Handlungsschritten passen.“

**Übersetzung**

- „Übersetze die Anleitung in input/ für Anwender in Mexiko.“
- „Prüfe diese Übersetzung ins Französische für den kanadischen Markt.“
- „Übersetze Kapitel 3 nach en-US und verwende die Terminologie aus input/glossar.xlsx.“

**Terminologie**

- „Extrahiere die Terminologie aus den Unterlagen in input/ und zeige sie mir als Tabelle.“
- „Ergänze englische und spanische Benennungen für die Begriffe in input/termliste.xlsx und belege sie.“
- „Finde widersprüchliche Benennungen in den Unterlagen.“

Den Namen des Skills müssen Sie in der Regel nicht nennen; die Anwendung wählt ihn anhand des Auftrags. Wählt sie keinen, beginnen Sie mit „Verwende consequence-aware-translation: …“ (bzw. den Namen des passenden Skills).

## 4. Was die KI dann tut

1. Sie sichtet die Unterlagen und legt die Projektdateien an (Projektprofil, Quellenverzeichnis, Wissensdatei).
2. Sie sucht nach Wissen aus früheren Projekten (Abschnitt 6) oder fragt Sie danach.
3. Sie zeigt Ihnen kurz, was sie erkannt hat: Auftrag, Zielgruppe, Sprachen, Zielmarkt, vorhandene Unterlagen und genutztes Wissen.
4. Sie stellt höchstens drei Rückfragen, und nur zu Angaben, ohne die sie nicht sinnvoll weiterarbeiten kann.
5. Sie sucht selbst nach weiteren relevanten Quellen, besonders nach Vorschriften, Normen und Fachterminologie des Zielmarkts (für Mexiko z. B. mexikanische Normen, nicht spanische). Jede gefundene Quelle steht mit Adresse und Abrufdatum im Quellenverzeichnis und gilt als Vorschlag, bis Sie sie bestätigen.
6. Sie liefert das Ergebnis und einen Prüfbericht mit den gefundenen Problemen. Fragen, die nur der Hersteller oder eine Fachperson beantworten kann, stehen dort als Klärungsaufträge; betroffene Textstellen bleiben bis zur Klärung sichtbar gesperrt.

Soll die KI nicht im Internet suchen, etwa bei vertraulichen Unterlagen, schreiben Sie dazu: „Keine Internetrecherche.“

## 5. Ergebnisse bestätigen

Alles, was die KI vorschlägt, bleibt ein Vorschlag, bis eine zuständige Person es bestätigt. Bitten Sie um eine Prüfliste: „Zeig mir die Prüfliste für Kapitel 3.“ Sie erhalten eine Tabelle, nach Begriffen gruppiert und mit dem Wichtigsten zuerst, mit Beleg und Fundstelle je Zeile. Tragen Sie in der Spalte „Entscheidung“ **OK**, **Verwerfen**, **Offen** oder **Ändern: …** ein (die Liste gibt es auch als CSV-Datei für Excel) oder antworten Sie direkt im Gespräch: „Nr. 1–12 OK, Nr. 7 offen.“ Bei vielen Begriffen fordern Sie eine kompakte Liste an (eine Zeile je Begriff).

Sie können auch ohne Liste in normalen Worten sagen, was Sie bestätigen, ändern oder offenlassen, zum Beispiel:

> „Die deutschen Benennungen sind in Ordnung. Die englische Benennung für Heizfläche bleibt offen. Quelle S4 ist die richtige Ausgabe.“

Die KI fragt nach Ihrem Namen und Ihrer Rolle, falls sie sie nicht kennt, trägt Ihre Entscheidung mit Datum ein und zeigt Ihnen danach, was sie geändert hat. Die Datei `knowledge.json` müssen Sie dafür nicht öffnen.

## 6. Wissen aus früheren Projekten nutzen

Was in einem Projekt bestätigt wurde, können Folgeprojekte wiederverwenden. Legen Sie dafür neben Ihren Projektordnern einen Ordner `wissensraum/` an. Darin liegt ein Unterordner `core/` für Wissen, das überall gilt. Für Wissen, das nur ein Teil Ihrer Organisation braucht, legen Sie je einen eigenen Bereichsordner an, zum Beispiel `patente/` für die Patentabteilung oder `pumpen/` für eine Produktfamilie. Die Dateien darin legt die KI an. Die Übersicht `wissensraum/index.md` nennt je Bereich, was er enthält, wer zuständig ist, wie aktuell er ist und wofür er verwendet werden darf.

Beim Projektstart fragt die KI: „Gibt es Wissen aus früheren Projekten? Wo liegt es, und welcher Bereich ist relevant?“ Sie können das auch gleich in den Auftrag schreiben: „Nutze den Wissensraum, Bereich Patente.“ Die KI

- verwendet nur bestätigtes Wissen, das zu Thema, Markt und Sprache passt,
- meldet veraltete Einträge, zum Beispiel wenn es eine neue Ausgabe einer Norm gibt, und Widersprüche zu Ihren neuen Unterlagen,
- schlägt am Projektende vor, was in den Wissensraum übernommen werden soll. Sie erhalten dazu die bekannte Prüfliste. Erst nach der Bestätigung durch die zuständige Person ändert die KI den Wissensraum.

Kann Ihre Anwendung nicht auf Ordner zugreifen, laden Sie `index.md` und die Wissensdatei des benötigten Bereichs hoch.

Ein eigener Ordner schützt vertrauliches Wissen nicht. Wer einen Bereich lesen darf, regeln Sie über die Zugriffsrechte Ihres Laufwerks.

## Was die KI nicht übernimmt

- Sie gibt nichts frei. Die Freigabe bleibt bei Ihnen oder der zuständigen Person.
- Sie ersetzt weder Fachprüfung noch Rechtsprüfung noch einen Test mit echten Lesern.
- Fehlendes Fachwissen kann sie nicht erfinden. Sie stellt dann eine konkrete Frage an die zuständige Fachperson.

Weiterführend: Projektordner und Dateien im Detail in [shared/workflow.md](shared/workflow.md), Anpassung an Fachgebiete in [docs/customization.md](docs/customization.md).
