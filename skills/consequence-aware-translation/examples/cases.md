# Drei künstliche Übersetzungsbeispiele

Quellen und technische Merkmale sind zur Veranschaulichung erfunden. Zielbenennungen sind Beispielvorschläge, keine freigegebene Terminologie für ein Produkt. Die Beispiele zeigen das Vorgehen; sie sind keine Messergebnisse.

## 1. Verriegeln ist nicht Schließen

**Auftrag:** „Übersetze T1 ‚Die Abdeckung verriegeln.‘ ins Englische, Variante en-GB. Zielgruppe: Fachpersonal. Prüfe die Handlungsfolge.“

**Beispielquelle S1, Abschnitt 1:** Schließen bewegt die Abdeckung in die geschlossene Position. Verriegeln ist ein gesonderter Vorgang. Verriegeln allein belegt keinen sicheren Zustand.

**Kandidat:** „Lock the cover.“ Nicht „Close the cover.“ Die Unterscheidung ist durch S1 belegt; die englische Benennung bleibt `candidate` bis zur Terminologieentscheidung.

**Konsequenzprüfung:** „Close“ könnte dazu führen, dass die Abdeckung nur zugeklappt, aber nicht verriegelt wird. Die Reaktion des Produkts ist nicht belegt und darf nicht erfunden werden. Bedeutung der Quelle erhalten; keine Freigabe- oder Startanweisungen ergänzen. Status `draft`. Noch kein Test mit Ziellesern.

## 2. Einen Widerspruch im Ausgangstext sichtbar halten

**Auftrag:** „Übersetze T2 ‚Nur im trockenen Innenraum betreiben. Für den Außenbetrieb geeignet.‘ ins Englische, Variante en-GB. Produktvariante und etwaige Ausnahme sind unbekannt.“

**Zieltext:** „Operate only in dry indoor locations. [[blocked T2: Q1 – contradiction in source: indoor only vs. outdoor use]]“ Der erste Satz ist eindeutig und wird übersetzt; der widersprüchliche zweite Satz erhält einen Platzhalter (Grundlagen, Abschnitt 4). Die naheliegende Übersetzung „Suitable for outdoor operation.“ steht nur im Prüfbericht als Formulierung, die nach der Klärung geprüft wird.

**Befund:** Ausschließlicher Innenbetrieb und allgemeine Außeneignung widersprechen sich ohne belegte Unterscheidung. Leser könnten ableiten, dass Außenbetrieb erlaubt ist; konkrete Schäden sind unbekannt. Klärung zu Variante, Betriebsbedingungen und gemeintem Aussageumfang anfordern. Keinen Satz stillschweigend streichen und keine Eignungszusage durch Recherche erzeugen. An unabhängigen Stellen weiterarbeiten.

**Ergebnis:** Zieltext mit Platzhalter plus Prüfbericht; kein freigabefähiger Zieltext für T2. Nach autorisierter Korrektur der Quelle erneut übersetzen und prüfen und die Entscheidung mit Quelle und Version dokumentieren.

## 3. Heizplatte, Abschnitt 3, nach en-US

Eingabe ist der fiktive Ausgangstext der Sammlung (Repository: `examples/lab-hotplate/1-input/source.md`). Ziel: `en-US`, Laborpersonal, US-Markt.

| Stelle | Ausgangstext | Entwurf en-US | Hinweis |
|---|---|---|---|
| T1 | Drehregler auf 0 stellen. | Turn the control knob to 0. | — |
| T2 | Die Restwärmeanzeige leuchtet, solange die Heizfläche wärmer als 60 °C ist. | The residual heat indicator stays on as long as the heating surface is above 60 °C (140 °F). | Umrechnung ergänzt, Originalwert erhalten |
| T3 | Erlischt die Restwärmeanzeige, ist die Heizplatte abgekühlt. | `blocked` – siehe F1 | Ausgangsfehler |
| T4 | Vor dem Reinigen Netzstecker ziehen. | Unplug the hotplate before cleaning. | — |

**Befunde**

Gekürzte Fassung des gemeinsamen Befundformats (Spalten Begriffs-IDs und Status weggelassen).

| ID | Stelle | Ausgangstext | Zieltext | Fehlerart | Plausible Lesart → Handlung | Mögliche Konsequenz | Evidenz | Schweregrad | Maßnahme |
|---|---|---|---|---|---|---|---|---|---|
| F1 | T3 | Erlischt die Restwärmeanzeige, ist die Heizplatte abgekühlt. | (gesperrt; naheliegend wäre „… the hotplate has cooled down“) | `accuracy` (Ausgangsfehler) | „has cooled down“ = gefahrlos berührbar → Fläche wird berührt oder abgewischt | Verbrennung (`physical`, `health`) | Schwelle `explicit` (S1 §3); sichere Temperatur unbekannt | kritisch | Nicht als Sicherheitsaussage übersetzen; Ausgangsfehler an Redaktion und Sicherheitsfachperson eskalieren |
| F2 | Abschnitt 2 | VORSICHT | CAUTION | `locale` | Signalwortstufe in der Zielkonvention anders definiert → Leser unter- oder überschätzen die Gefahr | Verbrennung; `non-physical`, `legal`, falls der Hinweis die Erwartungen des Zielmarkts nicht erfüllt | Gefährdungsstufe der Quelle nicht mit einer Risikobeurteilung verknüpft (`explicit` Lücke) | wesentlich | Gefährdungsstufe nach Risikobeurteilung und Zielkonvention (z. B. Normenreihe ANSI Z535) zuordnen; Entscheidung durch die verantwortliche Person |
| F3 | Abschnitt 2 | leicht entzündliche Flüssigkeiten | highly flammable liquids | `terminology` | Nur ein Teil der entzündbaren Flüssigkeiten scheint ausgeschlossen → andere werden erhitzt | Brand (`physical`, `property`) | Ältere Gefahrenbezeichnung; gemeinte Kategorien in S1 nicht festgelegt | wesentlich | Klären, welche Flüssigkeiten gemeint sind; an die im Zielmarkt verwendete Gefahreneinstufung anpassen |
| F4 | Abschnitt 1 | 230 V ~, 50 Hz | 230 V AC, 50 Hz | `audience` | Als passend für die US-Netzversorgung gelesen → Anschluss an ungeeignete Versorgung oder implizierte Marktaussage | `physical`, `property`; `non-physical`, `legal` | Bemessungsspannung `explicit`; US-Eignung von S1 nicht abgedeckt | wesentlich | „230 V“ beibehalten; Wert nicht ändern; als Produkt- und Marktfrage melden |

**Ergebnis:** Abschnitte 1 und 3 (außer T3) als `draft`; T3 und Abschnitt 2 `blocked`, bis Entscheidungen dokumentiert sind. Rückmeldung an den Wissensraum: neue en-US-Benennungen als `candidate`, Befunde F1–F4 verknüpft mit Q1–Q4 der Beispieldatei `knowledge.json`.
