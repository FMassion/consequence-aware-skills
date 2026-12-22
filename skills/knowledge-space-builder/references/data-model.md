# Kanonisches Datenmodell (`knowledge.json`)

`assets/knowledge.schema.json` (JSON Schema 2020-12) beschreibt das Format maschinenlesbar; ein vollständiges Beispiel liegt im Repository unter `examples/lab-hotplate/2-knowledge-space/knowledge.json`. IDs sind lokale, stabile ASCII-Kennungen. `base_iri` auf einen selbst kontrollierten Namensraum ändern. Jeder Nachweis nennt Quelle und Fundstelle; `note` darf eine eigene Paraphrase enthalten, nie eine unlizenzierte Kopie. Feldnamen und Codes sind englisch, Inhalte (Benennungen, Definitionen, Bedingungen) in der jeweiligen Sprache.

## Felder der obersten Ebene

- `base_iri`: Namensraum der exportierten IRIs (endet auf `/` oder `#`).
- `layer` (optional): Schicht des Wissensraums mit `id`, `kind` (`core` = organisationsweit, `area` = Wissensbereich, `project`), optional `description` und `locales` (z. B. `["es-MX"]`).
- `sources`: `id`, `title`, `type` (`manual`, `product_data`, `standard`, `law`, `guidance`, `publication`, `support`, `expert`, `synthetic`, `other`), `version`, optional `url`, `access`.
- `entities`: `kind` `class` (allgemeiner Begriff) oder `individual` (Produktmodell, konkreter Gegenstand, Regelwerk, Kontext …). `category` ist eine freie fachliche Kategorie (z. B. `object`, `process`, `state`, `event`, `regulation`, `context`). Optional ordnet `area` einen Wissensbereich zu (`object`, `use`, `user`, `environment`, `regulation`, `market`, `organisation`, `consequence`). `terminological: false` hält eine Entität aus der Termbank heraus (Seriennummern, Prüffälle, Kontextinstanzen). `terms` enthält sprachspezifische Benennungen mit `role` (`preferred`, `alternative`, `deprecated`, `do_not_translate`), Status und Evidenz; `definitions` sprachspezifische Definitionsentwürfe. Eine Benennung kann eine semantische Anmerkung `note` tragen, z. B. zur Teiläquivalenz in dieser Sprache.
- `properties`: `object`- oder `data`-Eigenschaften mit Definition; Data Properties brauchen `datatype`; feste Einheiten in `unit`. Keine stillschweigende Einheitenumrechnung. Auch Prädikate aus `relations.md` müssen hier deklariert sein, sobald eine Aussage sie verwendet; nur `subClassOf`, `instanceOf` und `related` sind eingebaut.
- `statements`: `subject`, `predicate`, `object` (Entitäts-ID oder typisiertes Literal), `form`, `modality`, `context`, `conditions`, `scope`, `status`, `evidence`, `refs`, optional `consequence`.
- `issues`: offene Fragen, Konflikte, nicht belegte Benennungen, Modellierungsentscheidungen.
- `changes`: dokumentierte Revisionen.

## Kern-, Bereichs- und Projektschicht

Kern (`core`), Wissensbereiche (`area`, z. B. `patente`) und die Projektschicht (`project`) sind getrennte Dateien mit demselben `base_iri` (Ordner: `workflow.md`, Abschnitt 3). Bereiche verweisen auf IDs des Kerns, die Projektschicht auf Kern und Bereiche; keine Schicht ändert Einträge einer anderen, und jede ID darf nur in einer Schicht definiert sein (Präfix je Bereich, z. B. `PAT-S1`). Der Exporter liest mehrere Dateien in dieser Reihenfolge und führt sie zusammen:

```bash
python scripts/export.py wissensraum/core/knowledge.json wissensraum/patente/knowledge.json projekte/x/knowledge.json --mode both --out projekte/x/output/export-1
```

Gleiche Eigenschaften (`properties`) dürfen in mehreren Schichten stehen, wenn sie identisch definiert sind. Jede andere doppelte ID bricht den Export ab. Projektspezifische Geltung einer Aussage (z. B. nur für `es-MX`) gehört zusätzlich in `context` oder `scope` der Aussage.

## Aussageformen

| Form | Bedeutung |
|---|---|
| `subclass` | Klasse → Klasse (`subClassOf`) |
| `instance` | Individuum → Klasse (`instanceOf`) |
| `assertion` | Individuum → Individuum oder Literal |
| `some` | Klasse → Klasse mit existenzieller Restriktion |
| `claim` | alles Bedingte, Kontextabhängige, Modale, Mögliche oder noch nicht Bestätigte; wird nie als Axiom exportiert |

`modality`: `factual`, `possible`, `required`, `prohibited`, `recommended`, `unknown`. Eine Aussage mit Kontext, Bedingungen, Geltungsangaben, nicht faktischer Modalität oder einem Potenzialprädikat (`canCause`, `canPrevent`, `promotes`, `enables`, `invalidates`, `triggersRequirement`, `notAutomaticallyEquivalentTo`) muss die Form `claim` haben; der Exporter weist alles andere zurück.

`consequence` (optional, für Konsequenz-Claims empfohlen): `class` (`physical`, `non-physical`), `category` (siehe Grundlagen, Abschnitt 6), `severity` (`critical`, `major`, `minor`).

## Exportpolitik

- Aktive TBX-, SKOS- und OWL-Sichten enthalten nur `approved` Entitäten, Benennungen, Definitionen und unbedingte faktische Aussagen.
- `claims.ttl` enthält alle Aussagen einschließlich Kandidaten und verworfener mit Status, Kontext, Bedingungen, Geltung, Konsequenzdaten und Quellen. Es ist ein Arbeitsgraph und nicht zum Import als OWL-Fakten gedacht.
- SKOS: terminologische Entitäten, Vorzugs- und alternative Benennungen, Definitionen und bestätigte Begriffsbeziehungen. Nur explizite Abstraktion wird `skos:broader`. Andere freigegebene unbedingte Relationen werden als Begriffsverknüpfungen in einem eigenen Namensraum (`meta:conceptRelation/...`) ausgegeben; ihre ursprüngliche Semantik steht im Claim.
- TBX: kleiner TBX-Basic-Auszug (DCA) mit Begriffseinträgen, Sprachabschnitten, Benennungen und Definitionen. Vollständige Status-, Relations- und Evidenzdaten bleiben im JSON. Vor dem Import gegen das Zielsystem prüfen.
- OWL: Klassen, benannte Individuen, Object und Datatype Properties, freigegebene unbedingte Axiome, jeweils mit Verweis auf ihren Claim annotiert. RDF/XML- und Turtle-Serialisierung werden auf Graphgleichheit verglichen.
- SKOS- und OWL-Dateien sind alternative Sichten mit denselben IDs; nicht ungeprüft gemeinsam als eine OWL-DL-Ontologie importieren.
- Bedingungen in Claims sind Text, keine ausführbaren Regeln. Bei Bedarf in einem eigenen Schritt in SHACL, SPARQL oder Prozesslogik übersetzen.
