# Wissensraum: Übersicht der Bereiche

<!--
Diese Datei liegt als `wissensraum/index.md` im gemeinsamen Wissensraum, nicht im Skill-Ordner.
Sie sagt neuen Projekten, welches Wissen es gibt, wer dafür zuständig ist und wie aktuell es ist.
Ablauf: workflow.md, Abschnitte 1 und 6. Der Skill pflegt die Spalten „Stand“ und „Letzte Entscheidung“;
Zuständigkeit, Vertraulichkeit und Verwendung legen Menschen fest.
-->

Gemeinsamer Namensraum (`base_iri`) aller Bereiche: 

| Bereich (Ordner) | Schicht | Inhalt (Fachgebiet, Produkte, Wissensbereiche) | Sprachen und Märkte | Zuständig (Name, Rolle) | Stand (Datum) | Letzte Entscheidung | Vertraulichkeit | Darf verwendet werden für | Nächste Überprüfung |
|---|---|---|---|---|---|---|---|---|---|
| `core/` | `core` | Organisationsweit gültiges Wissen | | | | | intern | alle Projekte | |
| `<bereich>/` | `area` | z. B. Patentabteilung: Schutzrechtsbegriffe, Anspruchsformulierungen | | | | | z. B. vertraulich | z. B. nur Projekte der Patentabteilung | |

## Hinweise

- Jeder Bereichsordner enthält `knowledge.json` (Feld `layer`: `kind` `area`, `id` = Ordnername), `sources.md` und `decisions.md`.
- IDs sind über alle Bereiche eindeutig. Quellen und Aussagen eines Bereichs erhalten deshalb ein Präfix, z. B. `PAT-S1`, `PAT-A3`.
- Ein Bereich verweist auf Einträge von `core/`, ändert sie aber nicht.
- Ein Ordner schützt vertrauliches Wissen nicht. Wer einen Bereich lesen darf, regeln Zugriffsrechte auf dem Laufwerk.
