# Installation

Ein Skill nach der [Agent-Skills-Spezifikation](https://agentskills.io/specification) ist ein Ordner mit einer `SKILL.md` auf oberster Ebene plus optional `references/`, `assets/` und `scripts/`. Installiert werden die einzelnen Skill-Ordner, nicht das Repository als Ganzes.

Im Repository liegen gemeinsame Dateien (Grundlagen, Arbeitsablauf, Vorlagen, Lizenz) nur einmal unter `shared/`. Ein installierbarer Skill entsteht deshalb erst durch den Build, der diese Dateien in jeden Skill einfügt.

## Dateien beziehen

- **Release-ZIPs (empfohlen):** je Skill eine ZIP-Datei von der [Release-Seite](https://github.com/FMassion/consequence-aware-skills/releases/latest) des Repositorys. Jede ZIP enthält genau einen vollständigen Skill-Ordner.
- **Selbst bauen:** Repository klonen und `python scripts/build_skills.py` ausführen (Python 3.10+, keine weiteren Pakete nötig). Das Skript legt in `build/` drei vollständige Skill-Ordner und die ZIP-Dateien an.

## Ablageort

Wo eine Anwendung nach Skills sucht, hängt von der Anwendung ab. Maßgeblich sind deren Dokumentation und die [Liste kompatibler Anwendungen](https://agentskills.io/clients). Verbreitete Konventionen:

| Geltungsbereich | Pfad | Hinweis |
|---|---|---|
| Benutzer (alle Projekte) | `~/.agents/skills/<skill-name>/` | Anwendungsübergreifende Konvention, beschrieben auf agentskills.io |
| Projekt | `<projekt>/.agents/skills/<skill-name>/` | dieselbe Konvention für ein Projekt oder Repository |
| Claude Code, Benutzer | `~/.claude/skills/<skill-name>/` | |
| Claude Code, Projekt | `<projekt>/.claude/skills/<skill-name>/` | |

Anwendungen, die Skills per Upload installieren, akzeptieren eine ZIP-Datei, die den Skill-Ordner enthält.

Beispiel (macOS oder Linux, anwendungsübergreifend, Benutzerebene):

```bash
mkdir -p ~/.agents/skills
python scripts/build_skills.py
cp -R build/knowledge-space-builder build/consequence-aware-authoring build/consequence-aware-translation ~/.agents/skills/
```

## Anwendungen im Überblick

Skill-Unterstützung und Zugriff auf einen lokalen Projektordner sind zwei getrennte Fragen. Stand der Herstellerangaben: Dezember 2026. Mit den Paketen dieses Repositorys wurde noch keine Anwendung getestet; Ergebnisse von Tests werden hier nachgetragen.

| Anwendung / Betriebsart | Skills laut Hersteller | Lokaler Projektordner mit Schreibzugriff | Mit diesen Paketen getestet |
|---|---|---|---|
| Claude im Web | ZIP-Upload eigener Skills; Codeausführung muss aktiviert sein ([Hilfe](https://support.claude.com/en/articles/12512180-use-skills-in-claude)) | Nicht durch den Upload; Cowork erreicht Ordner nur, solange die Desktop-App auf dem Rechner geöffnet ist | nein |
| Claude Desktop (Cowork), Claude Code | Skills und Plugins ([Hilfe](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile)) | Ja, für ausdrücklich verbundene Ordner | nein |
| ChatGPT, Cloud-Projekt | Verwaltete Skills für berechtigte Business-, Enterprise-, Healthcare- und Edu-Konten ([Hilfe](https://help.openai.com/en/articles/20001066)) | Nein | nein |
| ChatGPT-Desktop-App, Codex CLI, IDE-Erweiterung | Skill-Ordner mit `SKILL.md`, `references/`, `assets/`, `scripts/` aus `.agents/skills` ([Anleitung](https://learn.chatgpt.com/docs/build-skills)); Codex ist in allen ChatGPT-Tarifen enthalten ([Hilfe](https://help.openai.com/en/articles/11369540)) | Codex arbeitet in einem Projektverzeichnis; Berechtigungen siehe Herstellerdokumentation | nein |
| Gemini-App | Import eines Skills als `SKILL.md`, Ordner oder ZIP, höchstens 100 Dateien und 100 MB; Skripte mit Internetzugriff werden blockiert ([Hilfe](https://support.google.com/gemini/answer/18977944?hl=en)) | Nein; Dateien können aus Google Drive gewählt werden | nein |

## Ohne Skill-Unterstützung

Unterstützt eine Anwendung keine Skills, ein Projekt (oder einen Chat) anlegen und **alle Dateien** des benötigten, gebauten Skill-Ordners als Projektmaterial hochladen: `SKILL.md`, alle Dateien unter `references/` und `assets/templates/`, beim Wissensraum-Skill zusätzlich `assets/knowledge.schema.json`. Nur `SKILL.md` und `foundations.md` genügen nicht, weil die Skills auf Arbeitsablauf, Fachgebietsprofile, Medienregeln, Vorlagen und Datenmodell verweisen. Dann sagen: „Arbeite nach SKILL.md.“ Das ist eine Ersatzlösung; eine native Skill-Installation ist vorzuziehen.

## Optional: Skripte

Nur `knowledge-space-builder` enthält Skripte (`export.py`, `chains.py`, `review_list.py`). `export.py` braucht Python 3.10 oder neuer mit `rdflib` und `jsonschema`, siehe [dessen README](../skills/knowledge-space-builder/README.md); `review_list.py` (Prüfliste und Rückübertrag von Entscheidungen) und `chains.py` brauchen nur Python. Ohne Python erstellt die KI die Prüfliste nach der Vorlage und überträgt die Entscheidungen selbst. Die beiden anderen Skills brauchen keine Software außer der Agent-Anwendung.

## Projektdateien

Projektdateien (`project.md`, `sources.md`, `knowledge.json` …) gehören in einen eigenen Arbeitsordner, nicht in den Skill-Ordner, damit sie bei einem Update der Skills erhalten bleiben. Die KI legt sie selbst an; Nutzerinnen und Nutzer stellen nur ihre Unterlagen bereit. Empfohlene Struktur: [shared/workflow.md](../shared/workflow.md). Einstieg für Anwender: [START.md](../START.md).

## Installation prüfen

Den Agenten fragen: „Welche Skills hast du für technische Dokumentation?“ Er sollte die drei Skills mit Namen nennen. Danach einen der Aufträge aus `skills/<skill>/evals/evals.json` im Repository ausführen.

## Vertraulichkeit

Die Skills senden selbst nichts. Wo Dokumente verarbeitet werden, hängt von der verwendeten Anwendung und dem Modell ab. Für vertrauliches Material eine dafür freigegebene Umgebung verwenden, z. B. ein lokal oder im Unternehmen betriebenes Modell. Die Skills recherchieren standardmäßig im Internet, wenn die Anwendung das erlaubt, und verwenden dabei keine vertraulichen Inhalte in Suchanfragen. Für vertrauliche Projekte im Auftrag oder in `project.md` „Keine Internetrecherche“ angeben.
