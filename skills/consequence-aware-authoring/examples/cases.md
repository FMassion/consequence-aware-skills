# Drei künstliche Redaktionsbeispiele

Alle Quellen, IDs und technischen Merkmale sind zur Veranschaulichung erfunden. Sie beschreiben kein reales Produkt. Die Beispiele zeigen das Vorgehen; sie sind keine Messergebnisse und kein Nachweis, wie gut ein Sprachmodell solche Fehler in echten Dokumenten findet.

## 1. Eine verschwundene Meldung ist kein Zustand

**Auftrag:** „Prüfe den Entwurf T1: ‚Wenn die Meldung erlischt, ist die Störung behoben.‘“

**Beispielquelle:** S1, UI-Beschreibung, Revision 1, Abschnitt 2: Eine Meldung kann nach dem Quittieren verschwinden, auch wenn ihre Ursache fortbesteht. Der zulässige Wiederanlauf ist nicht dokumentiert.

**Befund F1**

| Feld | Inhalt |
|---|---|
| Textstelle | T1 |
| Plausible Lesart | Meldung weg = Ursache beseitigt |
| Handlung | Anwender arbeitet weiter |
| Mögliche Konsequenz | Störung besteht möglicherweise fort; weitere Produktreaktionen unbekannt (je nach Produkt physisch oder betrieblich) |
| Evidenz | Widerspricht S1 §2 (`explicit`); Konsequenz ist Prognose |
| Schweregrad | kritisch (Fehlentscheidung zur Funktion) |
| Maßnahme | Übergang sperren; Nachweis für Wiederanlauf und unterscheidbare Zustände anfordern |

**Ergebnis:** Modul `blocked`. Keine Ersatzanweisung zum Wiederanlauf erfinden. Unabhängige Module weiterbearbeiten. Ein Anwendertest fand nicht statt.

## 2. Einen belegten Prüfschritt redigieren

**Auftrag:** „Formuliere aus der folgenden Beispielquelle einen Displaytest.“

**Beispielquelle:** S2, Testoberfläche, Revision 1, Abschnitt 1: Rolle Testperson; Zustand Simulationsmodus; Taste „Anzeigetest“. Betätigen zeigt das Muster „ABC“. Erscheint ein anderes Muster, Test abbrechen und an die Testleitung melden. Prüfkriterium ist genaue Übereinstimmung; die Simulation ist mit keiner Anlage verbunden.

**Entwurf T2:** „Gilt nur für die Testoberfläche im Simulationsmodus. 1. Taste *Anzeigetest* drücken. 2. Prüfen, ob das Muster *ABC* erscheint. Erscheint ein anderes Muster, Test abbrechen und den Befund an die Testleitung melden. Der Test ist abgeschlossen, wenn das Muster genau übereinstimmt.“

**Ergebnis:** Schritte und Abweichungsweg sind im Beleg enthalten. Sprachliche und logische Selbstprüfung möglich; kein Nachweis realer Geräteeigenschaften. Status `draft` bis zur vereinbarten unabhängigen Prüfung.

## 3. „Anzeige aus“ heißt nicht „gefahrlos berührbar“

Eingabe ist der fiktive Ausgangstext der Sammlung, die Beschreibung der Demo-Heizplatte. Im Repository liegt er unter `examples/lab-hotplate/1-input/source.md` (Eingabe); `2-knowledge-space/` enthält den daraus modellierten Wissensraum, `3-exports/` die Exporte.

**Textstelle T3 (Quelle, Schritt 3):** „Erlischt die Restwärmeanzeige, ist die Heizplatte abgekühlt.“

**Befund F3**

| Feld | Inhalt |
|---|---|
| Plausible Lesart | Anzeige aus = Fläche kann berührt und gereinigt werden |
| Handlung | Anwender berührt oder wischt die Heizfläche direkt |
| Folgezustand | Fläche kann noch bis zu 60 °C haben (S1 §3 Schritt 2) |
| Mögliche Konsequenz | Verbrennung (`physical`, `health`); Schweregrad durch die Risikobeurteilung zu bestätigen |
| Evidenz | Schwelle `explicit` (S1 §3); gefahrlos berührbare Temperatur: unbekannt (keine Quelle) |
| Schweregrad | kritisch bis zur Klärung |
| Maßnahme | Zuständige Sicherheitsfachperson fragen, welcher Zustand für welche Handlung sicher ist. Bis dahin nicht „abgekühlt“ schreiben, nur den belegten Sachverhalt (Anzeige erlischt unter 60 °C) beschreiben und das Modul `blocked` halten |

**Mögliche Formulierung nach Klärung** (nur wenn die Fachperson das Verfahren bestätigt): „Die Restwärmeanzeige erlischt, wenn die Heizfläche unter 60 °C liegt. Die Fläche kann dann noch heiß sein. Vor dem Reinigen [belegte Wartezeit oder Prüfung].“ Die Klammer wird aus Belegen gefüllt, nicht von der Redaktion.
