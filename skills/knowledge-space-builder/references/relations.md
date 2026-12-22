# Kontrolliertes Relationsinventar (Startprofil)

Verwende diese Prädikate in `knowledge.json`. Die IDs sind englisch, damit Datenbestände sprachübergreifend austauschbar bleiben. Projektspezifische Prädikate nur bei echter semantischer Lücke ergänzen, mit eindeutiger ID, Definition, Argumentrollen und fachlicher Prüfung. Keine Beinahe-Dubletten.

Neben Konsequenzrelationen braucht die Inhaltsprüfung weitere Relationen: Werkstoffe und Eigenschaften (für Logikketten zu Konsequenzen), räumliche Lage (für Abbildungen und Handgriffe), Funktion und Eignung, Reihenfolge, Normen und Geltung. Die Auswahl unten deckt typische Prüffragen der technischen Kommunikation ab; sie ist bewusst kleiner als allgemeine Relationskataloge, weil jede zusätzliche Relation gepflegt, definiert und geprüft werden muss.

**Form:** „Nativ“ heißt, die Relation kann als OWL-Aussage exportiert werden (Form `subclass`, `instance`, `some` oder `assertion`). „Claim“ heißt, sie bleibt immer eine strukturierte Aussage mit Modalität und Bedingungen (Form `claim`).

## 1. Hierarchie und Begriffsabgrenzung

| Prädikat | Bedeutung und Richtung | Form und Hinweise |
|---|---|---|
| `subClassOf` | Unterbegriff → Oberbegriff | Nativ (`rdfs:subClassOf`); `skos:broader` nur bei bestätigter Abstraktion |
| `instanceOf` | Individuum → Klasse | Nativ (`rdf:type`), nie `skos:broader` |
| `related` | Begriff → assoziierter Begriff | `skos:related`, nie Hierarchie |
| `notSameConceptAs` | Begriff → anderer Begriff | Begriffliche Abgrenzung (z. B. Schließen ≠ Verriegeln) |
| `notAutomaticallyEquivalentTo` | Begriff → anderer Begriff | Claim; kontextabhängige Austauschbarkeit |

## 2. Teil, Werkstoff und Eigenschaft

| Prädikat | Bedeutung und Richtung | Form und Hinweise |
|---|---|---|
| `hasPart` | Ganzes → Teil | Nativ zwischen Individuen oder als `some`-Restriktion zwischen Klassen |
| `partOf` | Teil → Ganzes | Invers zu `hasPart`; keine generelle Transitivität |
| `madeOf` | Gegenstand → Werkstoff | z. B. `Stuhl madeOf Holz`; Werkstoffangabe einer Variante nicht verallgemeinern |
| `contains` | Behälter, Gemisch oder Produkt → enthaltener Stoff | z. B. Gerät enthält Batterie, Reinigungsmittel enthält Lösemittel |
| `hasProperty` | Gegenstand oder Stoff → Eigenschaft | z. B. `Holz hasProperty Brennbarkeit`. Eigenschaften als Begriffe (Klassen) modellieren, wenn sie in Logikketten vorkommen; Messwerte als Dateneigenschaften mit Einheit |
| `hasState` | Gegenstand → Zustand | Meist Claim mit Bedingung (z. B. „nach dem Ausschalten“) |

## 3. Räumliche Lage

Räumliche Aussagen hängen vom Bezugssystem ab. Blickrichtung oder Einbaulage immer in `conditions` angeben (z. B. „Blick von vorne auf das Bedienfeld“), sonst sind „links“ und „rechts“ nicht prüfbar.

| Prädikat | Bedeutung und Richtung | Form und Hinweise |
|---|---|---|
| `locatedIn` | Gegenstand → umgebender Ort oder Bereich | z. B. Sicherung im Klemmenkasten |
| `locatedOn` | Gegenstand → Fläche, auf der er sich befindet | |
| `isAbove` / `isBelow` | Gegenstand → Bezugsgegenstand | Bezugssystem angeben |
| `isLeftOf` / `isRightOf` | Gegenstand → Bezugsgegenstand | Blickrichtung angeben |
| `isInFrontOf` / `isBehind` | Gegenstand → Bezugsgegenstand | Blickrichtung angeben |
| `isAdjacentTo` | Gegenstand → benachbarter Gegenstand | Symmetrisch gemeint, aber nicht als OWL-Symmetrie deklarieren |
| `connectedTo` | Anschluss oder Bauteil → verbundenes Bauteil | Art der Verbindung (elektrisch, mechanisch, fluidisch) in der Definition oder als Unterrelation festlegen |

Mindest- und Sicherheitsabstände sind Werte (Dateneigenschaft mit Einheit, z. B. `minDistance_mm`), keine räumliche Relation.

## 4. Funktion, Eignung und Verträglichkeit

| Prädikat | Bedeutung und Richtung | Form und Hinweise |
|---|---|---|
| `hasPurpose` | Gegenstand → Funktion oder Zweck | Impliziert nicht, dass eine Handlung stattfindet |
| `isIntendedFor` | Gegenstand → bestimmungsgemäße Verwendung | Herstellerangabe; Grundlage für vorhersehbare Fehlanwendung |
| `isSuitableFor` | Lösung → Zweck oder Bedingung | Claim, wenn bedingt; technische Eignung, keine Zulassung |
| `notSuitableFor` | Lösung → Zweck oder Bedingung | Technische Nichteignung, kein Rechtsverbot |
| `isCompatibleWith` | Gegenstand oder Stoff → anderer Gegenstand oder Stoff | Claim mit Bedingungen (Version, Konzentration, Temperatur) |
| `isIncompatibleWith` | Stoff oder Gegenstand → anderer | Claim; z. B. Reinigungsmittel greift Dichtungswerkstoff an |
| `isSubstituteFor` | Ersatzteil oder Alternative → Original | Austauschbarkeit nur im belegten Umfang |
| `measures` | Messgerät → Messgröße | |
| `indicates` | Anzeige oder Signal → Zustand oder Meldung | Eine Anzeige ist kein Beweis des Zustands |
| `monitors` | Gerät → Prozess oder Zustand | Nicht gleich Beobachtung eines Einzelzustands |
| `controls` | Bedienelement oder Steuerung → Funktion oder Größe | |
| `requiresRole` | Aufgabe → Rolle oder Qualifikation | z. B. Elektrofachkraft; Befugnis, keine Fähigkeitsaussage |

## 5. Ablauf und Zeit

| Prädikat | Bedeutung und Richtung | Form und Hinweise |
|---|---|---|
| `precedes` | Schritt → späterer Schritt | Innerhalb desselben Prozesskontexts |
| `immediatelyPrecedes` | Schritt → direkt folgender Schritt | Nicht gleich `precedes` |
| `during` | Handlung oder Ereignis → Zustand oder Phase, in der es stattfindet | z. B. Messung während des Betriebs |
| `requires` | Prozess → Voraussetzung | Technische Voraussetzung, keine normative Verpflichtung |

Dauern und Wartezeiten sind Werte mit Einheit und Bezugsgröße, keine Relationen.

## 6. Folgen und Schutz

| Prädikat | Bedeutung und Richtung | Form und Hinweise |
|---|---|---|
| `canCause` | Bedingung, Eigenschaft oder Handlung → mögliche Folge | Immer Claim; nie ein tatsächliches Ereignis ableiten |
| `promotes` | Bedingung → begünstigtes Ergebnis (erhöht Wahrscheinlichkeit oder Ausmaß) | Immer Claim |
| `canPrevent` | Bedingung oder Zustand → möglicherweise verhinderter Zustand oder Vorgang | Immer Claim; Polarität neutral |
| `mitigates` | Schutzmaßnahme → Gefährdung oder Risiko | Wirksamkeit muss belegt sein |
| `causes` | Ereignis → tatsächliche Folge oder allgemeine Kausalaussage | Individuenaussage nur bei belegtem Einzelfall; sonst Claim |
| `enables` | Bauart, Merkmal oder Zustand → Fähigkeit oder Möglichkeit | Immer Claim; z. B. getrennt geregelte Kessel → einstellbare Brühtemperatur. Ermöglichen ist keine Verursachung |
| `invalidates` | Handlung oder Zustand → Zertifikat, Zulassung, Garantie oder Freigabe | Immer Claim; z. B. Veränderung eines zugelassenen Funkmoduls → Zulassung erlischt. Konsequenz meist `non-physical` |

**`mitigates` und `canPrevent` sind nicht redundant.**

- `mitigates` verbindet eine **beabsichtigte Schutzmaßnahme** mit einer **Gefährdung oder einem Risiko** und sagt, dass sie Eintrittswahrscheinlichkeit oder Schadensausmaß verringert, nicht unbedingt ganz verhindert. Sie stammt typischerweise aus der Risikobeurteilung: `Schutzhandschuhe mitigates Verbrennung`, `Restwärmeanzeige mitigates Berühren heißer Fläche`.
- `canPrevent` beschreibt neutral, dass eine **beliebige Bedingung** einen Zustand oder Vorgang verhindern kann, auch einen erwünschten: `Verschmutzter Sensor canPrevent Kalibrierung`, `Fehlende Freigabe canPrevent Inbetriebnahme`. Daraus können selbst Konsequenzen folgen.

Faustregel: Ist das Subjekt eine Schutzmaßnahme und das Objekt eine Gefährdung, `mitigates` verwenden. In allen anderen Fällen `canPrevent`.

## 7. Normen, Geltung und Kontext

| Prädikat | Bedeutung und Richtung | Form und Hinweise |
|---|---|---|
| `mandates` | Regelwerk → Anforderung | Anwendbarkeit gesondert prüfen |
| `triggersRequirement` | Produktmerkmal → Anforderung, Prüfung oder Zulassung | Immer Claim mit Markt oder Rechtsraum in `context` oder `scope`; z. B. eingebautes Funkmodul → Funkzulassung. Sagt nicht, welches Regelwerk gilt |
| `recommends` | Leitfaden → Empfehlung | Keine Verpflichtung |
| `prohibitedInContext` | Handlung → Kontext | Claim bei bedingtem Verbot |
| `appliesInContext` | Regel oder Anforderung → Geltungskontext | Nicht gleich `hasUseContext` |
| `hasUseContext` | Situation → Anwendungskontext | Kontextübereinstimmung begründet keine Geltung |
| `appliesIn` | Regelwerk → Gebiet | Nicht der Rechtsraum einer Situation |
| `hasJurisdiction` | Kontext → Rechtsraum | Nie aus der Sprache ableiten |
| `contradicts` | Befund, Quelle oder Regelwerk (Entität) → widersprechende Entität | Widersprüche sichtbar halten; beide bleiben erhalten. Widersprechen sich zwei **Aussagen**, keinen `contradicts`-Eintrag anlegen, sondern einen `issues`-Eintrag mit beiden Aussage-IDs (z. B. „Q1 (kritisch): A28 widerspricht A29“) |

## Regeln

- Inverse nur bei echter Umkehrung deklarieren. OWL-Domain und -Range erzeugen Inferenzen; sie sind keine Eingabeprüfungen.
- Keine automatischen Subproperties oder Symmetrie für fachspezifische Relationen.
- `broader` ist nicht automatisch Klasseninklusion oder Teil-von.
- Für Klassenaussagen mit Existenzbedeutung die Form `some` ausdrücklich wählen; nie eine bloße Assoziation umdeuten.
- Schutzfunktionen als Ursache-Wirkung erfassen: auslösender Zustand `causes` oder `canCause` Schutzreaktion (z. B. Übertemperatur → Abschaltung), Schutzfunktion `mitigates` Gefährdung. Grenzwerte als Dateneigenschaft mit Einheit; Angaben eines Modells nicht verallgemeinern.
- Logikketten (z. B. `madeOf` → `hasProperty` → `canCause`) sind Hilfsmittel, um mögliche Konsequenzen zu finden. Das Ergebnis einer Kette ist höchstens `derived` und wird als Claim mit der Kette als Ableitung erfasst, nie als neues OWL-Axiom (siehe `methodology.md`, „Konsequenzen über Logikketten finden“).
- Nicht-physische Risiken als mögliche Folgen modellieren und in Redaktion oder Übersetzung an der konkreten Situation prüfen.
