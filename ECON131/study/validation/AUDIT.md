# ECON131 validation crawl — first pass

Source revision: `361b5e9108a1a18c2daacc6b0d6613c903c1e865`.

## Results

| Measure | Count |
|---|---:|
| lecture count | 14 |
| lecture files read | 28 |
| topic count | 109 |
| numbered actions | 268 |
| source quote units | 109 |
| page marker units | 65 |
| verification cue units | 25 |
| wikilink or markdown link units | 9 |
| duplicate id lectures | 0 |
| mirror numbered mismatches | 2, 9 |
| concept notes | 85 |
| actual concept notes | 81 |
| concepts with source | 81 |
| concepts with prereqs | 79 |
| concept edges | 109 |
| progress rows | 81 |
| rep rows | 2 |
| problem set questions | 15 |
| proposed lecture edges | 145 |

## Highest downstream dependency counts (proposed lecture graph)

- **L3.2 — Time value and rate matching**: 40 downstream topics
- **L2.1 — FX market structure**: 39 downstream topics
- **L2.3 — Exchange rates and direct/indirect quotes**: 37 downstream topics
- **L7.1 — Compound interest**: 21 downstream topics
- **L2.4 — Appreciation, depreciation, devaluation and trade**: 20 downstream topics
- **L7.2 — Nominal versus effective interest**: 20 downstream topics
- **L7.3 — Present and future value**: 19 downstream topics
- **L2.5 — Percentage change and inverse quotes**: 17 downstream topics
- **L1.2.1 — Multinational corporations**: 16 downstream topics
- **L7.4 — Bond cash flows and discount factors**: 15 downstream topics
- **L13.1 — Option contract and exercise style**: 13 downstream topics
- **L7.5 — Bond price**: 11 downstream topics

## Repair queue

1. **L2, L9** — Numbered primary and mirror sections differ, so canonical synchronization is not established.
   - Requirements: 9.8, 2.6. Status: fail.
   - Next: Reconcile changes, designate primary copy, synchronize only after inspecting user-authored additions. Do not overwrite automatically.

2. **L1–L5, L14–L15** — Earlier notes rely partly on existing transcriptions; L14/15 original PDFs were inspected in conversation but binary originals are not in repository snapshot. Page markers are not source fidelity proof.
   - Requirements: 1.1, 1.2, 1.5, 1.8. Status: unknown.
   - Next: Compare every source passage to original PDFs and attach page-level references; preserve figure and source errors.

3. **all topics** — Existing lecture-level links are not equivalent to atomic prerequisite edges; newly inferred graph is a proposed DAG.
   - Requirements: 6.1.1, 6.1.2, 6.2.4, 9.3, 9.4. Status: unknown.
   - Next: Review graph and link each prerequisite atom, equation, example and exercise in the lecture Markdown.

4. **mathematical topics** — Study lines often supply formulas and procedures but explicit complete symbol-type-domain/unit inventories are not guaranteed.
   - Requirements: 3.1.1, 3.2.1, 3.2.3, 3.3.4, 4.1.3, 4.3.3, 7.2.2. Status: unknown.
   - Next: Create one structured object record per symbol/equation, including role, type, domain, input/output and validity.

5. **worked mathematical problems** — Verification cues extracted, but actual independent numeric and semantic verification not run corpus-wide.
   - Requirements: 8.1.1, 8.1.3, 8.4.1, 8.4.4. Status: unknown.
   - Next: Recompute worked results, test boundaries and dimensions; distinguish mathematical proof from plausibility.

6. **PS1–PS6** — 15 question-level links in map; proposed atomic targets now recorded. Assignment tracker currently only lists PS2.
   - Requirements: 9.5, 9.6. Status: unknown.
   - Next: Extend generated assignment tracker using all source problem sets; avoid editing generated files directly.

7. **all learner abilities** — Historical reps exist, but do not prove present independent mastery; no new learner test performed.
   - Requirements: 10. Status: unknown.
   - Next: Record closed-book recognition, execution, permutation, transfer and delayed retest with timestamps and evidence.

## Scope and limits

All 212 paths inventoried; content read for all 28 lecture Markdown copies, all 85 concept-directory notes, and 14 supporting course files. No exhaustive PDF/textbook/exam/remaining-file content review. The source revision is pinned. No new learner tests were administered. Source fidelity, mathematical correctness and mastery are not inferred from structural patterns. The proposed topic graph is acyclic; recorded concept prerequisites are separately preserved. See JSON for evidence, exact line ranges and copy differences. This crawl does not rewrite existing study material.
