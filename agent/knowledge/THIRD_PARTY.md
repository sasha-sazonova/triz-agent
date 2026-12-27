# Third-party attribution — triz-skills (truinorva)

Adopted 2026-12-26 into the triz agent workspace. Source repository:
**truinorva/triz-skills** — <https://github.com/truinorva/triz-skills> — commit `11cdf716206bcf65b67802742afa9443c2e04bae`
(v1.2.0, 2026-11-04). **License: MIT** (full text at the end of this file).
Upstream of most skills: **jenson500/triz-prompt-engineering** — <https://github.com/jenson500/triz-prompt-engineering> (MIT).

The MIT license requires that the copyright notice and permission notice be included in all copies or
substantial portions of the software. This file carries that notice for everything below.

> Copyright (c) 2025-2026 truinorva and the individual authors named in the header comment of each SKILL.md.
> Licensed under the MIT License — permission notice and full license text at the end of this file.

## What was taken, and from where

| Our file | What it contains | Upstream source (path inside triz-skills) | Upstream author (SKILL.md header) |
|---|---|---|---|
| `knowledge/matrix_2003.csv` | Matrix 2003, 2256 cells, verbatim | `technical-triz/skills/contradiction-solver/references/Matrix_2003_AI.csv` | Jens Traeger |
| `knowledge/matrix_2003_parameters.yaml` | 48 parameters, EN names verbatim | `…/contradiction-solver/references/Matrix_2003_Parameters.csv` | Jens Traeger |
| `knowledge/separation_principles.md` | Separation strategies, Litvin and Zlotin/Zusman variants, applicability check | `technical-triz/skills/physical-contradictions/` (SKILL.md + 3 reference files) | Tanasak Pheunghua; strategy→principle assignment: S. Litvin (1993), Zlotin/Zusman |
| `knowledge/resource_analysis.md` | 6 resource types, IFR with X, search grid, operators A–F and 7A–7J, R0→R3, priority rule | `technical-triz/skills/resource-analysis/`, `…/derivative-resources/` (+3 reference files); the nine-field MATChEMIB list also appears verbatim in `technical-triz/skills/ideality/SKILL.md` | Jens Traeger, rev. Robert Adunka (resource-analysis, ideality); Tanasak Pheunghua (derivative-resources) |
| `methods/FRONTEND.md` | Function-analysis rules, Mini-ISQ checklist, RCA+ (9 steps), CECA | `technical-triz/skills/function-analysis/`, `…/system-description/`, `…/root-conflict-analysis/`, `…/cause-effect-chain-analysis/` | Jens Traeger (function-analysis, RCA+, CECA); Robert Adunka (system-description). RCA+ methodology: Valeri Souchkov |
| `methods/BUSINESS.md` | Perception mapping, function analysis for non-engineers, solutions at system levels | `business-triz/skills/perception-mapping/`, `…/business-function-analysis/`, `…/solutions-at-system-levels/` | Dr. Robert Adunka (perception-mapping, solutions-at-system-levels); Tanasak Pheunghua (business-function-analysis). Perception mapping: Darrell Mann |
| `craft/` agents derived from the above | Resource miner, function analyst, RCA | same as the three rows above | same |

All files above are **adaptations** (translated to Russian, restructured for this pipeline), not copies.
Methodology names (TRIZ, ARIZ, RCA+, MPV, Perception Mapping) remain attributed to their authors.

## What was NOT taken, and why

- `knowledge/76_standard_solutions.md` — **not replaced.** Our file follows Salamatov (1999) / Mann (2002)
  with a flat three-level numbering; triz-skills follows Adunka / TRIZ Consulting Group with four-level
  numbering where a group has substandards (`5.1.1.1 … 5.1.1.9`). These are different editions, not a defect.
  Switching editions is an owner decision; the 27 `related_standards` links in `effects_database.json`
  are consistent with our current file and were left untouched.
- The upstream `SKILL.md` files as working skills — they are interactive dialogues (ask for a working
  mode, wait for the user, one step per session) and do not fit this pipeline's auto-mode and gate control.
- `innovation-checklist` ISQ assets (PDF/XLSX) — not copied; only the questionnaire structure was consulted.
- `sustainability-assessment` — not adopted (out of scope of this adoption).
- `ideality/SKILL.md` — not adopted as a method; only its nine-field MATChEMIB enumeration is reproduced
  inside `resource_analysis.md` (credited in the table above).
- Principle names ("IP #N Name") appearing in `separation_principles.md` are the canonical 40 inventive
  principles already present in this workspace as `knowledge/40_principles.yaml`; the upstream copies of the
  40-principles list were used only to cross-check numbering.

## Existing attributions preserved

- `knowledge/76_standard_solutions.md` keeps its own header: Salamatov (1999) "TRIZ: The Right Solution
  at the Right Time"; Mann (2002) "Hands-On Systematic Innovation", Ch. 8; ICG Training & Consulting.
- `knowledge/contradiction_matrix.csv` — the Altshuller matrix; cell 19→9 corrected 2026-12-26 against the
  official Altshuller Fund table (<https://www.altshuller.ru/triz/technique2.asp>, "Алгоритм изобретения",
  1973, Приложение 1).

## MIT License (verbatim from triz-skills/LICENSE)

```
MIT License

Copyright (c) 2025-2026 truinorva and the individual authors named in the
header comment of each SKILL.md.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
