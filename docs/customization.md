# Anpassung

Die Skills sind bewusst fachgebiets- und sprachneutral. Angepasst wird in drei Ebenen, von leicht bis aufwendig.

## 1. Projektprofil (je Projekt, ohne Änderung der Skills)

Die KI legt `project.md` aus dem Auftrag an ([shared/templates/project.md](../shared/templates/project.md)): Art und Inhalt des Kommunikationsziels, Zielgruppe und Rollen, Sprachen mit Region (z. B. `es-MX`), Zielmärkte, Stichtag, Quellen und Recherche, Verantwortliche. Wer feste Vorgaben hat (z. B. keine Internetrecherche, bestimmte Verantwortliche), trägt sie dort ein oder nennt sie im Auftrag. Das genügt in der Regel. Wo die Projektdateien liegen und wie sie entstehen, steht in [shared/workflow.md](../shared/workflow.md).

## 2. Fachgebietsprofil (je Fachgebiet, ohne Änderung der Skills)

Eine `domain-profile.md` für das eigene Fachgebiet schreiben, wie in [shared/domain-profiles.md](../shared/domain-profiles.md) beschrieben: Schwerpunkte im Wissensraum, Konsequenzfokus, zu prüfende regulatorische Einstiegspunkte, Sprach- und Marktbesonderheiten, Prüfrollen und Sperrkriterien. Zusammen mit dem Projektprofil an den Agenten geben. Neue Profile als Beitrag zu diesem Repository sind willkommen.

## 3. Skills ändern

- **Gemeinsame Regeln** (Statuscodes, Befundformat, Konsequenzklassen, Prüfrollen, Vorlagen) liegen nur einmal in `shared/`. Dort bearbeiten und mit `python scripts/build_skills.py` neue Pakete bauen; das Skript fügt die Dateien in alle drei Skills ein.
- **Relationsinventar und Datenmodell** liegen in `skills/knowledge-space-builder/references/` und `assets/knowledge.schema.json`. Wer Aussagefelder oder Prädikate mit besonderem Exportverhalten ergänzt, passt `scripts/export.py` und dessen Tests an.
- **Arbeitsschritte** stehen in der jeweiligen `SKILL.md`. Jede `SKILL.md` deutlich unter 500 Zeilen halten; Details in `references/` auslagern.
- **Beschreibungen** im Kopf (`description`) entscheiden, wann ein Agent einen Skill aktiviert. Bei unzuverlässiger Aktivierung die Wörter ergänzen, die Nutzer tatsächlich verwenden (z. B. „Betriebsanleitung“, „IFU“, „SOP“, „Lokalisierung“).

## Sprachen

Die Anweisungen sind auf Deutsch verfasst und gelten für beliebige Sprachpaare; die Skills antworten in der Sprache der Nutzer. Sprachspezifisches Wissen gehört in Projektprofil, Termbank und Fachgebietsprofil (z. B. Signalwortkonventionen, rechtlich wirksame Modalverben, vorgeschriebene Dokumentsprachen). Wer die Skill-Dateien selbst übersetzt, lässt Statuscodes, IDs und Dateinamen unverändert, damit Ergebnisse zwischen Teams austauschbar bleiben, und verwendet für Fachwörter der Terminologielehre die Benennungen aus ISO 1087:2019 (z. B. *concept* für Begriff, *term* für Benennung, *characteristic* für Merkmal, *concept relation* für Begriffsbeziehung).

## Verschiedene Modelle

Die Skills setzen keinen bestimmten Modellanbieter voraus. Ergebnisse unterscheiden sich zwischen Modellen. Vor produktivem Einsatz die Aufträge aus `evals/evals.json` mit dem eigenen Modell und eigenen Dokumenten ausführen und Fälle aus dem eigenen Fachgebiet ergänzen. Der Leitfaden [Evaluating skills](https://agentskills.io/skill-creation/evaluating-skills) auf agentskills.io beschreibt einen Vergleich mit und ohne Skill.
