# consequence-aware-authoring

Plant, schreibt und prüft Handbücher, Anleitungen, Verfahrensanweisungen und Sicherheitshinweise auf Basis eines belegten Wissensraums und analysiert, wie Leser jede Anweisung verstehen können und was daraus folgen kann. Fachgebietsneutral: Maschinen, Geräte, Software, Medizin, Chemie oder andere Inhalte, angepasst über Projektprofil und optionales Fachgebietsprofil. Die Anweisungen für den Agenten stehen in [SKILL.md](SKILL.md).

Es werden keine Skripte benötigt. Der Zugriff auf Dokumente, Bilder und Videos hängt von den Werkzeugen der verwendeten Anwendung ab.

| Pfad | Inhalt |
|---|---|
| `SKILL.md` | Anweisungen für den Agenten |
| `examples/cases.md` | Drei künstliche Beispiele |
| `evals/evals.json` | Vorbereitete Prüfaufträge mit Assertions (nicht im Paket enthalten) |

Gemeinsame Dateien liegen nur einmal unter `shared/` im Wurzelordner und werden beim Bauen der Pakete eingefügt (`python scripts/build_skills.py`): `references/foundations.md` (Grundlagen: Phasen, Status, IDs, Konsequenzmodell, Befundformat, Übergaben), `references/workflow.md` (Projektordner und Dateien), `references/domain-profiles.md`, `references/multimedia.md`, Vorlagen unter `assets/templates/` und `LICENSE`.

Der Skill liefert Arbeitsfassungen und nachvollziehbare Befunde. Eine Modellprüfung allein bestätigt weder technische Richtigkeit noch beobachtete Verständlichkeit noch Zielmarkteignung. Autorisierte Freigaben und reale Tests werden gesondert dokumentiert.
