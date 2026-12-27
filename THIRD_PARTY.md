# Third-party attribution and licenses

This repository builds on classical TRIZ and on several open-source projects.
The project's own content is **proprietary**: “All rights reserved” (see
[`LICENSE`](LICENSE)). Public visibility does not grant an open-source license
for the project content. The components below retain their own licenses.

## 1. TRIZ methodology

- **Author:** Genrich S. Altshuller (Генрих Саулович Альтшуллер), 1926–1998.
- **Works used as the methodological basis:** “Creativity as an Exact Science”
  (1979), “To Find an Idea” (“Найти идею”), ARIZ-85C (1985), the 39×39
  contradiction matrix, the 40 inventive principles, the 76 standard solutions,
  and the trends of engineering system evolution.
- **What is used here:** the method, terminology, and the structure of the
  knowledge base. The specific YAML/CSV implementation in `agent/knowledge/`
  is derived from the open-source Heinrich project (see below) and extended.
- **Additional references in `agent/knowledge/76_standard_solutions.md`:**
  Salamatov (1999), Mann (2002), and ICG training materials. Those works remain
  attributed to their authors.

TRIZ is a methodology, not a software license. The books and the method remain
attributed to their authors; this repository does not claim authorship of TRIZ.

## 2. Heinrich — The Inventing Machine

- **Project:** Heinrich: The Inventing Machine.
- **Author:** Nick Scherbakov and Heinrich contributors.
- **License:** Apache License 2.0 (Copyright 2025 Nick Scherbakov and Heinrich
  Contributors).
- **Repository:** <https://github.com/NickScherbakov/Heinrich-The-Inventing-Machine>
- **What is used here:** the 39 parameters, the base of the 40 principles, the
  effects database, the seven-module pipeline as a reference architecture, and
  the general shape of the contradiction matrix. The matrix in this repository
  is expanded to 1,190 pairs; the principles file is extended.
- **License text:** [`LICENSES/Apache-2.0-heinrich.txt`](LICENSES/Apache-2.0-heinrich.txt).

## 3. OpenClaw

- **Project:** OpenClaw — an open-source agent runtime.
- **Copyright:** OpenClaw Foundation, 2026.
- **License:** MIT.
- **Repository:** <https://github.com/openclaw/openclaw>
- **What is used here:** the agent/subagent model, skills, cron, workspace, and
  file-based memory patterns described in `agent/`.
- **License text:** [`LICENSES/MIT-openclaw.txt`](LICENSES/MIT-openclaw.txt).

## 4. anatomy

- **Project:** anatomy — crafted isometric SVG figures that explain technical
  ideas as real physical objects.
- **Author:** Ryan.
- **License:** MIT (Copyright (c) 2026 Ryan).
- **Repository:** <https://github.com/wheresryan22/anatomy>
- **What is used here:** the C4 interactive stand in
  `cases/c4-dipole/assets/` was built with the anatomy kit; the generated
  `dipole.js` / `dipole-light.js` include portions of the kit code.
- **License text:** [`LICENSES/MIT-anatomy.txt`](LICENSES/MIT-anatomy.txt).

## 5. triz-skills

- **Project:** triz-skills — TRIZ Skills for Claude and ChatGPT, a plugin marketplace
  with two plugins, `technical-triz` and `business-triz`.
- **Maintainer:** Truinorva; individual skills carry the authors named in the
  header comment of each `SKILL.md` (Jens Traeger, Tanasak Pheunghua, Robert
  Adunka, Ece Oezbey, Horst Nähler). Upstream of most skills:
  <https://github.com/jenson500/triz-prompt-engineering> (MIT).
- **License:** MIT (Copyright (c) 2025–2026 truinorva and the individual authors
  named in the header comment of each SKILL.md).
- **Repository:** <https://github.com/truinorva/triz-skills> — commit
  `11cdf716206bcf65b67802742afa9443c2e04bae` (v1.2.0).
- **What is used here** (adapted: translated and restructured for this
  pipeline; the upstream `SKILL.md` files are not vendored):
  - Matrix 2003, 2256 cells verbatim — `agent/knowledge/matrix_2003.csv`,
    `agent/knowledge/matrix_2003_parameters.yaml`;
  - separation strategies (Litvin; Zlotin/Zusman) with the applicability
    check — `agent/knowledge/separation_principles.md`;
  - six resource types, IFR with X, operators A–F and 7A–7J —
    `agent/knowledge/resource_analysis.md`;
  - function-analysis rules, Mini-ISQ, RCA+ — `agent/methods/FRONTEND.md`;
  - perception mapping, solutions at system levels — `agent/methods/BUSINESS.md`.
  Method names remain attributed to their authors: RCA+ to Valeri Souchkov,
  Perception Mapping to Darrell Mann, the strategy→principle assignment to
  S. Litvin (1993) and Zlotin/Zusman.
- **Not taken:** `agent/knowledge/76_standard_solutions.md` keeps its own
  edition (Salamatov 1999; Mann 2002), which numbers standards differently
  from the Adunka edition used upstream; see section 1.
- **License text:** [`LICENSES/MIT-triz-skills.txt`](LICENSES/MIT-triz-skills.txt).

## 6. External search APIs

The agent's search adapters use public APIs. Their terms of service apply to
the corresponding requests; no API keys are stored in this repository. The
`science-search` and `patent-search` adapters themselves are part of the private
working environment and are not vendored here.

| Source | Purpose | Entry point |
|---|---|---|
| EPO OPS (Espacenet) | Worldwide patent search | <https://developers.epo.org> |
| USPTO Open Data Portal | US patent search | <https://data.uspto.gov> |
| Rospatent online API | RU patent search | <https://online.rospatent.gov.ru> |
| arXiv | Preprints | <https://arxiv.org> |
| Crossref | Journal metadata and DOIs | <https://www.crossref.org> |
| Semantic Scholar | Citation-aware paper search | <https://www.semanticscholar.org/product/api> |

## 7. Python dependencies

- **PyYAML 6.x** — MIT License (Copyright (c) 2017–2021 Ingy döt Net;
  2006–2016 Kirill Simonov). Used by `agent/eval/run_eval.py` and `agent/scripts/complete_principles.py`;
  installed from
  `requirements.txt`, not vendored.
- **Repository:** <https://github.com/yaml/pyyaml>
- **License text:** [`LICENSES/MIT-PyYAML.txt`](LICENSES/MIT-PyYAML.txt).

## 8. Case material

The C4 “Differential dipole (Ormia)” page is an illustrative case, not a
measurement report. The concept has a **CONSIDER (32)** verdict in the track B
report and a preliminary patent category **N2**. The patent assessment is not a
legal conclusion and does not guarantee patentability. Numbers marked
`[estimate]` are case estimates.

The full anti-drone research archive, client files, API keys, and session memory
are intentionally not part of this repository.

## Effects database sources (knowledge/effects_database.json)

The expanded effects database (107 entries) cites each entry's quantitative
facts to a primary source in its `source` field: peer-reviewed papers (DOI),
classical handbooks (e.g. Яворский & Детлаф 1968; CRC Handbook; NASA SP-8003),
and standard monographs (Brennen 1995; Rosensweig 1985; Sloan & Koh 2008;
Krauss 2005; Conway 1999; Breck 1974, a.o.). Those works remain the property of
their authors and publishers; the compilation, function taxonomy, and bilingual
lexicon are original to this repository.
