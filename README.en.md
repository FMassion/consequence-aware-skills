# Consequence-Aware Skills for Technical Communication

Three open [Agent Skills](https://agentskills.io/specification) for technical writers, terminologists and translators. They help AI agents model the knowledge behind technical content first, then write or translate it, and check what readers will understand, what they will do and what could follow.

[Deutsche Fassung](README.md)

| Skill | Task | Main result |
|---|---|---|
| [`knowledge-space-builder`](skills/knowledge-space-builder/) | Build the knowledge space: concepts, multilingual terms, relations, conditions, regulatory and market context, possible consequences | `knowledge.json`; exports as knowledge-based terminology (TBX, SKOS), ontology (OWL) or both |
| [`consequence-aware-authoring`](skills/consequence-aware-authoring/) | Plan, write and review manuals, instructions, procedures and safety information | Draft with segment IDs, findings with consequence chains, decision items |
| [`consequence-aware-translation`](skills/consequence-aware-translation/) | Translate and review specialised content for any language pair and target market | Target text, terminology decisions, target-market findings, consequence review |

## Why "consequence-aware"?

A sentence can be linguistically correct and still lead a reader to the wrong action. The skills therefore analyse each critical statement as a chain: *segment → plausible reading → action → resulting state → consequence → evidence → measure*. Consequences can be physical (injury, damage, environment) or non-physical (legal, contractual, financial, reputation, security, operational, communication).

This requires a knowledge space that goes beyond the product: use and users, environment, regulations and standards, market and culture, organisational rules and the consequences of wrong information.

## How the skills work together

```mermaid
flowchart LR
    S[Sources, standards, market data, expert knowledge] --> K[knowledge-space-builder]
    K -- knowledge.json, terminology, open questions --> A[consequence-aware-authoring]
    K -- knowledge.json, terminology, open questions --> T[consequence-aware-translation]
    A -- source text with segment IDs and open findings --> T
    A -- new terms, contradictions, consequences as candidates --> K
    T -- new terms, contradictions, consequences as candidates --> K
```

All three follow the same six-phase cycle (prepare, create, verify, post-edit, release, analyse corrections) and share common foundations for evidence levels, status codes, identifiers, the consequence model and the finding format ([shared/foundations.md](shared/foundations.md), in German). How to set up a project folder and which files arise when is described in [shared/workflow.md](shared/workflow.md) (in German). Approved knowledge can be kept in a shared knowledge space with a core and separate areas (e.g. a patent department) for follow-up projects; the skills ask for it at project start (workflow.md, section 6). Each skill also works on its own.

## Quick start

**For end users: [START.md](START.md)** (in German) explains how to get started on one page.

1. Download the three skill ZIP files from the [release page](https://github.com/FMassion/consequence-aware-skills/releases/latest) and install them as skills in your AI application ([docs/installation.md](docs/installation.md), in German).
2. Create a project folder and put your documents in it. The AI creates all further files (`project.md`, `sources.md` …) itself.
3. State your task in one sentence, for example:
   - "Review chapter 4 of this manual for service technicians."
   - "Translate the manual in input/ for users in Mexico."
   - "Extract the terminology from these documents and show it to me as a table."

The AI summarises what it has understood, asks at most three questions and searches for additional sources itself, such as regulations and standards of the target market. To prevent this, add "No web research".

The skill instructions are written in German and apply to any language pair. The skills answer in the language you write in. Status codes, IDs and field names are English so that outputs remain exchangeable internationally.

## Installation in brief

Shared files exist only once in the repository (`shared/`); `python scripts/build_skills.py` assembles three complete, installable skill folders and ZIP files in `build/`. Install those folders, not the repository as a whole. Common locations: `~/.agents/skills/<skill-name>/` (cross-client convention described at agentskills.io), `~/.claude/skills/<skill-name>/` (Claude Code), or the project-level equivalents `.agents/skills/` and `.claude/skills/`. Applications that install skills by upload accept the ZIP of one skill folder. Without skill support, upload **all files** of the built skill folder as project material (not only `SKILL.md`) and ask the AI to follow `SKILL.md`; this is a fallback, not equivalent to a native installation.

## Adapt to your domain and languages

The skills contain no domain-specific rules. Domain knowledge comes from your sources, your project profile and an optional domain profile. [shared/domain-profiles.md](shared/domain-profiles.md) (in German) explains how to write one and gives starter profiles (machinery, electrical and laboratory equipment, medical devices, software and AI, chemicals) plus a market and language checklist. See [docs/customization.md](docs/customization.md) (in German).

## Example

[examples/lab-hotplate/](examples/lab-hotplate/) walks through all three skills with a fictional laboratory hotplate: building the knowledge space, finding a critical authoring defect ("indicator off = cooled down") and translating into en-US with target-market findings.

All examples are invented. They describe no real company, product or model.

## What the skills do not do

- They do not release content. Release and responsibility stay with authorised people.
- They do not prove technical function, legal conformity or real reader behaviour. A model review is not a physical test, a legal assessment or a usability test.
- They do not include standards or third-party texts. Laws and standards found by research are proposals whose applicability and edition a domain expert confirms.

## Quality and testing

- `python -m unittest discover -s tests -v` checks the repository structure, the skill metadata against the specification, links, shared-file consistency and the evaluation files.
- `skills/knowledge-space-builder/tests/` checks the export script.
- Each skill has prepared evaluation prompts with assertions in `evals/evals.json`. They have **not yet been run** against models. See [docs/validation.md](docs/validation.md) (in German) for what has and has not been checked.

## Background

The skills accompany a three-part article series by Francois Massion on AI in technical writing and translation (2027). They implement the six-phase process described there. <!-- Add the link to the published articles here. -->

## Contributing and licence

Contributions such as new domain profiles, evaluation cases and test results with different models are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

Released under the [MIT License](LICENSE): free to use, modify and distribute, including commercially, provided the copyright and licence notice is kept. Third-party standards, publications and software packages referenced here keep their own rights.
