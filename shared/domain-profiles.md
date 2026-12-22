# Fachgebiets- und Marktprofile

Gilt für alle drei Skills. Ein Fachgebietsprofil passt die Skills an ein Fachgebiet an, ohne die Skills selbst zu ändern.

Die folgenden Profile sind **Einstiegspunkte für die Recherche**, keine Rechtsberatung und keine vollständige Liste. Bevor eine Vorschrift oder Norm herangezogen wird, sind aktuelle Ausgabe, Geltungsbereich, Rechtsraum und Stichtag des Projekts zu ermitteln und der Volltext zu prüfen. Das Ergebnis gehört mit Evidenzgrad und Abrufdatum in `sources.md`. Die Angaben in dieser Datei wurden im Dezember 2026 geprüft.

## Eigenes Profil schreiben

Lege im Projekt eine Datei `domain-profile.md` an (oder ergänze `project.md`) mit:

1. **Geltungsbereich:** Fachgebiet, Produkt- oder Inhaltsarten, typische Zielgruppen.
2. **Schwerpunkte im Wissensraum:** welche Bereiche (siehe `foundations.md`, Abschnitt 3) die Hauptrisiken tragen.
3. **Konsequenzfokus:** typische physische und nicht-physische Konsequenzkategorien und wie der Schweregrad im Fachgebiet beurteilt wird.
4. **Regulatorische Einstiegspunkte:** Gesetze, Normen und Leitfäden, jeweils als *zu prüfen* gekennzeichnet.
5. **Sprach- und Marktbesonderheiten:** Terminologiequellen, Einheiten, Konventionen, Pflichtsprachen, Signalwörter oder Rechtsformeln.
6. **Prüfrollen:** welche Fachperspektiven die Verifikation braucht (z. B. Technik, Linguistik, Anwendervertretung, Regulierung).
7. **Sperrkriterien:** welche ungeklärten Befunde eine Freigabe verhindern.

## Startprofile

### Maschinen und technische Anlagen

- Schwerpunkte: Betriebsarten, Zustände und Übergänge, Verriegelungen, Instandhaltung und Reparatur, Restrisiken, Rollen (Bedienung, Einrichten, Instandhaltung, Service).
- Konsequenzen: Verletzung, Maschinenschaden, Produktionsausfall, Nichtkonformität.
- Zu prüfen: in der EU Richtlinie 2006/42/EG und Verordnung (EU) 2023/1230, die ab 20. Januar 2027 gilt und die Richtlinie ablöst; maßgeblich ist der Zeitpunkt des Inverkehrbringens. ISO 12100 (Risikobeurteilung), ISO 20607 (Betriebsanleitungen für Maschinen), IEC/IEEE 82079-1 (Nutzungsinformationen), produktspezifische Normen.

### Elektrische Geräte, Laborgeräte und Verbraucherprodukte

- Schwerpunkte: Bemessungswerte (Spannung, Frequenz, Leistung), Einsatzumgebung, heiße Oberflächen, Reinigung, Entsorgung, bestimmungsgemäße Verwendung und vorhersehbare Fehlanwendung.
- Konsequenzen: Verbrennungen, elektrischer Schlag, Brand, Sachschaden, Rückruf.
- Zu prüfen: in der EU Verordnung (EU) 2023/988 über die allgemeine Produktsicherheit (gilt seit 13. Dezember 2024) und Sektorrichtlinien; produktspezifische Sicherheitsnormen (für Laborgeräte z. B. die Reihe IEC 61010). Außerhalb der EU die entsprechenden nationalen Regeln jedes Zielmarkts.

### Medizinprodukte

- Schwerpunkte: Zweckbestimmung, Indikationen und Kontraindikationen, Qualifikation der Anwender, Sterilität, Aufbereitung, Symbole.
- Konsequenzen: Schaden für Patienten oder Anwender, Fehldiagnose, regulatorische Nichtkonformität.
- Zu prüfen: in der EU Verordnung (EU) 2017/745 (MDR), Anhang I Kapitel III (mit dem Produkt gelieferte Informationen); in den USA 21 CFR Part 801 (Labeling). Harmonisierte Normen für Symbole und Gebrauchstauglichkeit.

### Software, IT und KI-Systeme

- Schwerpunkte: Versionen, Konfigurationen, Berechtigungen, Datenflüsse, unumkehrbare Aktionen (löschen, überschreiben, veröffentlichen), Sicherheitseinstellungen, Updates.
- Konsequenzen: Datenverlust, Sicherheitsvorfälle, Datenschutzverletzungen, finanzieller Schaden, Betriebsausfall.
- Zu prüfen: ISO/IEC/IEEE 26514 (Informationen für Softwarenutzer); in der EU Verordnung (EU) 2024/2847 (Cyber Resilience Act) für Informationen an Nutzer von Produkten mit digitalen Elementen und Verordnung (EU) 2024/1689 (KI-Verordnung), Artikel 13, für Betriebsanleitungen von Hochrisiko-KI-Systemen, jeweils mit eigenen Geltungsdaten.

### Chemikalien und Gefahrstoffe

- Schwerpunkte: Stoffidentität, Gefahrenklassen, Expositionswege, Lagerung, Unverträglichkeiten, Erste Hilfe, Entsorgung.
- Konsequenzen: Gesundheitsschäden, Umweltschäden, rechtliche Nichtkonformität.
- Zu prüfen: in der EU Verordnung (EG) Nr. 1907/2006 (REACH), Anhang II (Sicherheitsdatenblätter), und Verordnung (EG) Nr. 1272/2008 (CLP); in anderen Märkten die jeweilige Umsetzung des Global Harmonisierten Systems (GHS).

### Übergreifend: Produkthaftung

In der EU war die Richtlinie (EU) 2024/2853 über die Haftung für fehlerhafte Produkte bis 9. Dezember 2026 umzusetzen; sie erfasst auch Software. Die Darbietung eines Produkts einschließlich Anleitungen und Warnhinweisen ist einer der Faktoren bei der Beurteilung, ob es fehlerhaft ist. Das ist Kontext für die Einschätzung des Schweregrads, keine Prüfung, die die Skills durchführen können.

## Markt- und Sprach-Checkliste

Prüfe diese Punkte für jeden Zielmarkt. Jeder kann ändern, was Leser tun.

| Thema | Frage |
|---|---|
| Einheiten und Formate | Welche Einheiten, Dezimaltrennzeichen, Datums- und Zeitformate werden erwartet? Umrechnung erhält Wert und Genauigkeit; verbindliche Originalwerte bleiben stehen. |
| Bemessungswerte | Sind Spannung, Frequenz, Steckertyp, Druck oder andere Bemessungswerte angegeben? Nie eine Produkteigenschaft ändern, damit sie zum Markt „passt“; Abweichungen als Befund melden. |
| Sicherheitshinweise | Welche Konvention gilt für Signalwörter und Gefährdungsstufen (z. B. ISO 3864-2, in den USA die Normenreihe ANSI Z535)? Die Gefährdungsstufe folgt der Risikobeurteilung, nicht dem Wortlaut der Quelle. |
| Rechtssprache | Tragen Modalverben rechtliches Gewicht (muss, soll, sollte, darf; must, shall, should, may)? Sind Gewährleistungs-, Haftungs- oder Konformitätsaussagen betroffen? |
| Pflichtsprachen | Welche Sprachen und Varianten sind im Markt für welche Dokumentarten vorgeschrieben? |
| Regulatorische Verweise | Gelten im Zielmarkt andere Gesetze, Normen oder Behörden? Ein aus der Quelle übernommener Verweis kann im Zielmarkt falsch sein. |
| Kultur und Register | Anrede, Humor, Redewendungen, Bedeutung von Farben und Symbolen, Beispiele, die in der Zielkultur nicht funktionieren. |
| Benutzeroberfläche | Werden UI-Beschriftungen übersetzt oder bleiben sie in der Ausgangssprache? Stimmt der Text mit dem überein, was Nutzer tatsächlich sehen? |
