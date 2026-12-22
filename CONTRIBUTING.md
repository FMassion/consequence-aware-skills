# Mitwirken

Beiträge sind willkommen, besonders:

- **Fachgebietsprofile** für weitere Fachgebiete oder Märkte (Vorlage in `shared/domain-profiles.md`),
- **Prüfaufträge** für `evals/evals.json`, die typische Fehler aus der Praxis abbilden,
- **Testergebnisse** mit verschiedenen Modellen (mit und ohne Skill, mit Angabe von Modell, Datum und Bewertung),
- Korrekturen und Präzisierungen der Anweisungen.

## Regeln

1. **Keine realen Firmen-, Produkt- oder Kundendaten.** Beispiele müssen erfunden sein und dürfen keinem realen Unternehmen, Produkt oder Modell zuzuordnen sein. Keine vertraulichen Dokumente, keine Normvolltexte, keine urheberrechtlich geschützten Fremdtexte.
2. **Belegte Fakten.** Angaben zu Gesetzen und Normen mit Fundstelle und Prüfdatum; im Zweifel als „zu prüfen“ kennzeichnen.
3. **Gemeinsame Dateien** gibt es nur einmal in `shared/`; dort ändern. Kopien in den Skill-Ordnern sind nicht erlaubt, das Build-Skript fügt die Dateien ein.
4. **Tests** vor dem Pull Request ausführen:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

5. Änderungen in `CHANGELOG.md` eintragen und die Version in den Kopfdaten (`metadata.version`) anheben, wenn sich das Verhalten eines Skills ändert.

Mit dem Einreichen eines Beitrags wird zugestimmt, dass er unter der MIT-Lizenz dieses Repositorys veröffentlicht wird.
