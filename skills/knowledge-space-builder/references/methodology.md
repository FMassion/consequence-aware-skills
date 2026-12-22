# Methodik

## Orientierungsquellen

- ISO 704:2022, *Terminology work — Principles and methods*: https://www.iso.org/standard/79077.html
- DIN 2330:2022-07, *Terminologiearbeit — Grundsätze und Methoden*: https://www.dinmedia.de/de/norm/din-2330/354098627
- ISO 1087:2019, *Terminology work and terminology science — Vocabulary* (deutscher Titel: *Terminologiearbeit – Begriffe*): https://www.iso.org/standard/62330.html. Maßgeblich für Fachwörter wie Begriff (*concept*), Benennung (*term*), Merkmal (*characteristic*) und Begriffsbeziehung (*concept relation*). Die frühere DIN 2342 ist zurückgezogen.
- Rat für Deutschsprachige Terminologie (RaDT): *Terminologie trifft KI – Grundlagen für erfolgreiche KI-Projekte*, Stand Oktober 2026, kostenloser Download über https://www.radt.org/ (PDF: https://publikationen.radt.org/RaDT_KI_2026_deutsch.pdf). Empfiehlt u. a. begriffsorientierte Terminologiedatenbanken statt Wortlisten, explizit modellierte Begriffsbeziehungen, Retrieval (RAG) statt Training und die Einbindung von Terminologinnen und Terminologen über das ganze KI-Projekt.
- Massion, F.: *In einer Terminologiedatenbank Definitionen erstellen*, Blogbeitrag, 2019: https://www.dog-gmbh.de/blog/terminologiedatenbank-definitionen-erstellen/
- Gao, Y. et al.: *OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data*, arXiv:2612.10226, 7. Dezember 2026. Befund: von Menschen geprüfte Ontologien verbesserten nachgelagerte Aufgaben bei allen getesteten Systemen um 8,2 bis 13,2 Punkte gegenüber Rohdaten; automatisch erstellte brachten keinen signifikanten Gewinn und verschlechterten bei geringer Datenqualität oder ungenauen Verknüpfungen die Ergebnisse (negativer Transfer).
- ISO 30042:2019, *TermBase eXchange (TBX)*: https://www.iso.org/standard/62510.html und https://www.tbxinfo.net/developer-resources/
- W3C SKOS Reference: https://www.w3.org/TR/skos-reference/ ; OWL 2 Primer: https://www.w3.org/TR/owl2-primer/ ; SHACL: https://www.w3.org/TR/shacl/
- Agent-Skills-Spezifikation: https://agentskills.io/specification

Diese Quellen dienen der methodischen Orientierung. Die folgenden Regeln sind eigenständig formulierte Arbeitsregeln, keine Wiedergabe von Normforderungen; ihre Anwendung ist keine Konformitätsaussage. Wo Konformität zählt, lizenzierte Normausgaben gesondert prüfen.

## Begriffsarbeit

- **Gegenstand** (konkretes Ding), **Begriff** (Abstraktion), **Benennung** (sprachliche Repräsentation) und **Merkmal** unterscheiden.
- Eine ID je Begriff, nicht je Zeichenfolge. Gleichlautende Benennungen können verschiedene Begriffe bezeichnen (Homonymie).
- Begriffsinhalt und -umfang, Fachgebiet, Funktion, Kontext, Oberbegriff und Abgrenzung prüfen.
- Synonyme, Abkürzungen und Schreibvarianten sind Benennungen desselben Begriffs, keine neuen Entitäten.
- Eine Übersetzung wird als äquivalente Benennung desselben Begriffs erfasst, wenn der Begriffsinhalt übereinstimmt.
- **Teiläquivalenz:** Weicht der Begriffsinhalt in einer Sprache nur teilweise ab, die Benennung trotzdem beim Begriff der Leitsprache führen und die Abweichung als semantische Anmerkung (`note`) an der Benennung festhalten (z. B. „umfasst im Zielmarkt auch …“, „nur für gewerbliche Nutzung üblich“). Einen eigenen Begriff mit expliziter Relation nur anlegen, wenn die Abweichung für Prüfungen oder Konsequenzen entscheidend ist (z. B. unterschiedliche rechtliche Einordnung) oder wenn eine Aussage im Wissensraum nur für eine der Bedeutungen gilt.
- **Leitsprache bei vielen Sprachen:** Ab etwa fünf, spätestens bei 30 und mehr Sprachen eine Leitsprache festlegen (meist die Ausgangssprache der Dokumentation oder die Sprache der Entwicklung). Begriffe, Definitionen und Relationen werden in der Leitsprache gepflegt; die anderen Sprachen ergänzen Benennungen und, wo nötig, Anmerkungen. Das verhindert, dass dieselbe Begriffsstruktur in jeder Sprache neu entsteht und auseinanderläuft. Begriffslücken (kein Äquivalent in einer Sprache) als offene Frage führen, nicht durch eine Lehnübersetzung schließen, die niemand verwendet.
- Eine Sprachvariante ist kein Rechtsraum. Nicht-übersetzen-Vorgaben und Benennungsstatus an der Benennung speichern.

**Definitionen** (Arbeitsregeln in Anlehnung an ISO 704 und den oben genannten Blogbeitrag):

1. Alle Definitionen nach demselben Muster bauen: **Oberbegriff + unterscheidende Merkmale** („Mobiltelefon: tragbares Telefon, das über Funk mit dem Telefonnetz kommuniziert“).
2. Den Oberbegriff zuerst nennen; er muss selbst im Wissensraum vorkommen oder allgemein verständlich sein.
3. Nur Merkmale aufnehmen, die für die Arbeit mit dem Begriff nötig sind und ihn von Nachbarbegriffen abgrenzen.
4. Welche Merkmale relevant sind, hängt von Fachgebiet und Zweck ab; verschiedene Nutzergruppen können verschiedene Merkmale brauchen. Bei gemeinsamer Terminologie mehrerer Gruppen die Merkmale abstimmen und die Entscheidung dokumentieren.
5. Eine Definition je Begriff, in der Leitsprache; in andere Sprachen übersetzen, nicht neu formulieren.
6. Sprachspezifische Abweichungen im Begriffsverständnis als Anmerkung an der Benennung der betroffenen Sprache festhalten.
7. Quelle angeben; wo hilfreich eine Abbildung oder die Einordnung in ein Klassifikationssystem ergänzen.
8. Keine zirkulären oder inhaltsleeren Definitionen („Halter: hält etwas fest“), keine bloßen Synonyme, keine ungesicherten Merkmale. Werte eines konkreten Gegenstands von definierenden Merkmalen trennen. Nicht jede Kombination aus Gegenstand und Eigenschaft ist ein neuer Begriff. Prozess und Ergebnis unterscheiden (z. B. *Montage* als Tätigkeit und als montierte Einheit).

## Modellierungsregeln

Die folgenden Beispiele sind künstlich konstruiert und stammen aus keiner Herstellerdokumentation.

- **Klasse und Zustand trennen.** `Hotplate` ist eine Klasse, `DemoHotplate` ein Individuum. `surfaceTemperature_degC = 80` beschreibt einen Zustand dieses Individuums und erzeugt keine neue Klasse. Zahlenwerte sind typisierte Literale mit Einheit und Bezugsgröße.
- **Bedingte Folgen bedingt lassen.** „Berühren der Heizfläche nach dem Ausschalten kann Verbrennungen verursachen“ enthält Zustand, Handlung und mögliche Folge. Es belegt weder eine eingetretene Verbrennung noch, wie lange die Fläche heiß bleibt.
- **Teil-Ganzes-Beziehungen präzisieren.** „Jede Heizplatte hat eine Heizfläche“ ist eine Klassenrestriktion. „Diese Heizplatte hat Heizfläche X“ ist eine Individuenaussage. Keine von beiden ordnet alle Heizflächen einer Heizplatte zu.
- **Reihenfolge, Dauer und Geltung trennen.** „Vor dem Reinigen ausschalten“ legt eine Reihenfolge fest, keine Wartezeit. Ein Grenzwert ist nur mit Kontext, Bezugsgröße und Quelle interpretierbar. Grenzwerte nie von einer Variante auf alle übertragen.
- **Begriffsgleichheit und Zulässigkeit trennen.** Funktional ähnliche Lösungen können unterschiedliche Einsatzbedingungen oder Zulassungen haben. Herstellerangabe, Empfehlung, Norm, Gesetz und Erfahrungswissen sind verschiedene Quellenarten.
- **Sichten bewusst wählen.** Wissensbasierte Terminologie bildet Benennungen, Definitionen und Begriffsbeziehungen ab. Eine Ontologie formalisiert zusätzlich Klassen, Individuen und Axiome. Bedingte Aussagen bleiben in beiden strukturierte Claims.
- **Migrationen prüfen.** Begriffe, Relationen und Quellen vor und nach einer Änderung inventarisieren. Richtung, Modalität, Bedingungen und IDs erhalten. Ein Kausalpfad ist eine zu prüfende Hypothese, kein Schadensnachweis.

## Konsequenzen modellieren

Konsequenzen verbinden den Wissensraum mit Redaktion und Übersetzung. Sie lassen sich nicht vollständig aufzählen; die Grundlagen (Abschnitt 6) nennen zwei Wege, sie zu finden: die vorhandene Gefährdungsanalyse oder Risikobeurteilung und Logikketten im Wissensraum. Die Risikobeurteilung ist dabei die erste Quelle: Gefährdungen, Gefährdungssituationen, Schutzmaßnahmen und Restrisiken aus ihr als Begriffe und Claims übernehmen, mit Fundstelle.

Für jede kritische Handlung oder Aussage erfassen:

1. die **Bedingung oder das Missverständnis** (z. B. „Anzeige aus wird als ‚Fläche kalt‘ gelesen“),
2. die **mögliche Folge** als Claim mit `modality: possible`,
3. **Konsequenzklasse, Kategorie und Schweregrad** (Grundlagen, Abschnitt 6),
4. die **Evidenz** für die Folge und für ihre Wahrscheinlichkeit; beide sind oft verschieden.

Nicht-physische Folgen (rechtlich, vertraglich, finanziell, Image, IT-Sicherheit, Betrieb, Kommunikation) werden ebenso modelliert. Ein Konsequenz-Claim wird nie zu einem OWL-Axiom.

### Kausalstärke wählen

Quellen schreiben oft „verursacht“, wo sie nur eine Möglichkeit, Begünstigung oder ein Ziel belegen. Das Prädikat richtet sich nach dem, was die Fundstelle trägt:

| Prädikat | Wann | Beispiel (künstlich) |
|---|---|---|
| `causes` | Allgemein und ohne Einschränkung belegte Wirkung oder belegter Einzelfall | Erwärmung über die Ausfalltemperatur `causes` Ausfällung |
| `canCause` | Mögliche Folge, meist unter Bedingungen | Kalkablagerung `canCause` verringerte Lebensdauer |
| `promotes` | Erhöht Wahrscheinlichkeit oder Ausmaß („fördert“, „begünstigt“, „in Verbindung mit“) | hartes Wasser `promotes` Korrosion |
| `enables` | Macht eine Fähigkeit oder Möglichkeit erst verfügbar | zweiter Regelkreis `enables` einstellbare Temperatur |
| `canPrevent` | Kann einen Zustand oder Vorgang verhindern; auch das erklärte Ziel einer freiwilligen Norm | Prüfnorm (wenn angewendet) `canPrevent` Schadstoffabgabe |

Ein datierter Einzelbefund (Untersuchung, Rückruf, Unfall) wird als Ereignis-Individuum mit Datum und Quelle modelliert und mit `causes` an seine beobachtete Folge gebunden. Er wird nicht zur allgemeinen Regel; eine daraus abgeleitete allgemeine Aussage ist höchstens `promotes` oder `canCause` mit Evidenz `derived`. Widersprechende spätere Befunde (Ereignis-Individuen) mit `contradicts` verbinden.

### Konsequenzen über Logikketten finden

Einzelne Tripel sind oft harmlos; erst ihre Verkettung zeigt ein Risiko. Beispiel (künstlich):

| Nr. | Subjekt | Prädikat | Objekt |
|---|---|---|---|
| A1 | Stuhl | `madeOf` | Holz |
| A2 | Holz | `hasProperty` | Brennbarkeit |
| A3 | Brennbarkeit | `canCause` | Brand (Bedingung: Zündquelle in der Nähe) |
| A4 | Brand | `subClassOf` | Sachschaden (Bereich `consequence`) |
| A5 | offener Ofen | `hasProperty` | Zündquelle |

Der Satz „Stellen Sie den Stuhl neben den offenen Ofen“ verbindet Stuhl und offenen Ofen räumlich (`isAdjacentTo`). Über A1–A5 ergibt sich eine mögliche Konsequenz „Brand“ (`physical`, `property`), obwohl keine Quelle die Kombination nennt. So vorgehen:

1. In der Textstelle die Begriffe und die Handlung erkennen und ihren IDs zuordnen.
2. Ketten von diesen Begriffen zu Begriffen im Bereich `consequence` suchen. Das Skript `scripts/chains.py` listet solche Ketten aus `knowledge.json` auf; ohne Werkzeuge dieselbe Suche manuell durchführen.
3. Jede Kette auf Plausibilität im konkreten Kontext prüfen: Treffen die Bedingungen der Claims zu (hier: Zündquelle in der Nähe)? Ist eine Schutzmaßnahme (`mitigates`) belegt?
4. Eine plausible Kette als Claim (`canCause`, `modality: possible`) mit Evidenz `derived` erfassen und die verwendeten Aussagen-IDs in der Fundstelle nennen. Die Kette ersetzt keine Risikobeurteilung; sie liefert einen Prüfauftrag.

Ketten werden nicht automatisch transitiv geschlossen: Jede abgeleitete Konsequenz ist ein Kandidat für die Fachprüfung.

## Quellen- und Qualitätspolitik

- Nur eine dokumentierte menschliche Prüfung rechtfertigt `approved`. Künstliche Beispiel- und Testdaten dürfen ausschließlich für Tests vorab freigegeben sein.
- Quellenverankerung vor Begriffsfülle: Ein kleiner, belegter und geprüfter Wissensraum ist nützlicher als eine umfangreiche, ungeprüfte Hierarchie (vgl. OntologyBench oben).
- Sprach-, Technik- und Rechtsprüfung können durch verschiedene Rollen erfolgen; festhalten, wer was entschieden hat.
- Widersprüchliche Aussagen getrennt erhalten; keine automatische Bevorzugung der neueren Quelle ohne Prüfung ihrer Geltung.
- Bei externen Quellen URL, Abrufdatum, Ausgabe, Verbindlichkeit und Geltungsbereich notieren.
- Die Freigabe einer Benennung ist keine Freigabe einer technischen Aussage.
- Ein fehlender Wert wird nie als `false` oder `0` interpretiert.
