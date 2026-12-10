---
course: ECON131
status: active
created: 2026-12-08
scope: 109 lecture topic nodes, 85 concept notes, 15 homework questions, 19 practice-final subquestions
---
# ECON 131 ontology enrichment — active task plan

## Scope and invariants
- Preserve original lecture notes, graph and homework sources. Add enrichment under this directory. Do not mark student mastery based on generated materials.
- Priority order: exam blockers first; then prerequisites by downstream count, then remaining nodes. Before enriching a node, inspect its source lecture, and resolve or flag conflicting assumptions. Lecture 6 intentionally omitted.
- Graph source: [dependency graph](../validation/dependency-graph.json). Topic edges are proposed, not official. The graph revision and original lecture line numbers can drift: search exact section heading when necessary.
- Course completion means all topic records have a source audit, atomic objectives, dependency links, formulas (where applicable), recall/recognition/execution/transfer gates, answer checks, and documented limitations; standalone concepts are reconciled without duplicates; assessment links verified or explicitly flagged.

## Work packages
- [ ] P0 audit source sections, citations, missing topics, discrepancies, original vs derived material.
- [ ] P1 decompose each topic into terminology, definition, purpose, variables/units, assumptions, atomic actions.
- [ ] P2 identify primitive equations, derive relationships, specify quote/time conventions, validate by independent substitution.
- [ ] P3 produce recognition cue, execution steps, worked example, cold-recall prompt, transfer prompt, answer key and failure tags.
- [ ] P4 crosswalk all homework subquestions, lecture exercises and final questions; flag unassessed topics and PS3 Q2 attribution.
- [ ] P5 reconcile 85 legacy concept notes to lecture IDs; report duplicates, orphan topics, missing concepts and source provenance.
- [ ] P6 record mastery events only on actual student performance; separate assisted from cold, date and error tag; retention checkpoints +1/+3/+7/+14/+21 days when mastery demonstrated.
- [ ] P7 audit graph for unresolved IDs, cycles, inconsistent formulas, missing source coverage; report completion and blockers.

## Node acceptance criteria (atomic checklist per node)
A01 name/acronym; A02 definition; A03 purpose; A04 recognition cue; A05 direct prerequisites; A06 variables; A07 units; A08 assumptions; A09 equation; A10 derivation; A11 manipulation; A12 standard execution; A13 interpretation; A14 transfer; A15 error diagnosis; A16 delayed recall prompt. For nonmathematical concepts explicitly mark A06–A11 as not applicable where justified. Each record distinguishes observed student evidence from proposed exercises.

## Execution protocol
1. Read this plan, existing batch files, and exact lecture source. Select next unfinished node(s); do not overwrite original source.
2. Complete 3–6 nodes per batch, with actual source links and verified examples, then commit as new batch file. Update this plan or status ledger after confirming commit. If the node cannot be verified, mark blocked and specify why; never invent source.
3. Prioritize the following queue, but prerequisites may be brought forward. Report concrete commits, new records, remaining work, and blockers.
4. After all nodes, perform crosswalk and reconciliation audits; do not claim completion merely because a scheduled run finishes.

## Active queue — all 109 lecture topic nodes
| Order | Node | Topic | Direct prerequisites | Atomic deliverable |
|---:|---|---|---|---|
| 1 | L3.2 | Time value and rate matching | None in graph | Source-check, define, derive if applicable, test and link |
| 2 | L7.3 | Present and future value | L7.1, L7.2 | Source-check, define, derive if applicable, test and link |
| 3 | L13.5 | Binomial method 1: replication | L13.1, L3.2 | Source-check, define, derive if applicable, test and link |
| 4 | L14.2 | Two-period options and delta | L14.1 | Source-check, define, derive if applicable, test and link |
| 5 | L15.3 | Importer: Orloge | L15.1 | Source-check, define, derive if applicable, test and link |
| 6 | L8.2 | All-in-cost | L7.5, L7.6 | Source-check, define, derive if applicable, test and link |
| 7 | L3.3 | Covered interest parity | L3.1, L3.2 | Source-check, define, derive if applicable, test and link |
| 8 | L9.4 | Default probability | L9.3 | Source-check, define, derive if applicable, test and link |
| 9 | L4.6 | Relative PPP | L4.2, L4.4, L2.5 | Source-check, define, derive if applicable, test and link |
| 10 | L10.2 | Discounted cash flows | L7.3 | Source-check, define, derive if applicable, test and link |
| 11 | L2.1 | FX market structure | None in graph | Source-check, define, derive if applicable, test and link |
| 12 | L2.3 | Exchange rates and direct/indirect quotes | L2.1 | Source-check, define, derive if applicable, test and link |
| 13 | L7.1 | Compound interest | L3.2 | Source-check, define, derive if applicable, test and link |
| 14 | L2.4 | Appreciation, depreciation, devaluation and trade | L2.3 | Source-check, define, derive if applicable, test and link |
| 15 | L7.2 | Nominal versus effective interest | L7.1 | Source-check, define, derive if applicable, test and link |
| 16 | L2.5 | Percentage change and inverse quotes | L2.3, L2.4 | Source-check, define, derive if applicable, test and link |
| 17 | L1.2.1 | Multinational corporations | None in graph | Source-check, define, derive if applicable, test and link |
| 18 | L7.4 | Bond cash flows and discount factors | L7.3 | Source-check, define, derive if applicable, test and link |
| 19 | L13.1 | Option contract and exercise style | None in graph | Source-check, define, derive if applicable, test and link |
| 20 | L7.5 | Bond price | L7.4 | Source-check, define, derive if applicable, test and link |
| 21 | L2.2 | Instruments | L2.1 | Source-check, define, derive if applicable, test and link |
| 22 | L10.6 | Portfolio mean and variance | None in graph | Source-check, define, derive if applicable, test and link |
| 23 | L3.1 | Forward contracts and premium | L2.2, L2.3, L2.5 | Source-check, define, derive if applicable, test and link |
| 24 | L12.1 | Portfolio assignment | None in graph | Source-check, define, derive if applicable, test and link |
| 25 | L1.1.1 | Relevance of international finance | None in graph | Source-check, define, derive if applicable, test and link |
| 26 | L1.1.2 | Globalization and the rise of MNCs | L1.1.1, L1.2.1 | Source-check, define, derive if applicable, test and link |
| 27 | L7.6 | Yield to maturity | L7.5 | Source-check, define, derive if applicable, test and link |
| 28 | L11.2 | Cross-listing and depositary receipts | None in graph | Source-check, define, derive if applicable, test and link |
| 29 | L4.2 | Price level, index and inflation | None in graph | Source-check, define, derive if applicable, test and link |
| 30 | L7.7 | Term structure and bootstrapping | L7.4, L7.5 | Source-check, define, derive if applicable, test and link |
| 31 | L8.1 | Sources of funds | L1.2.1 | Source-check, define, derive if applicable, test and link |
| 32 | L9.1 | Brady bonds | L7.4 | Source-check, define, derive if applicable, test and link |
| 33 | L11.3 | Vehicles for investing in foreign stocks | L11.2 | Source-check, define, derive if applicable, test and link |
| 34 | L11.1 | Sharpe ratio | L10.6 | Source-check, define, derive if applicable, test and link |
| 35 | L12.5 | Narrow search | L12.1, L11.3 | Source-check, define, derive if applicable, test and link |
| 36 | L3.6 | Transaction exchange risk and hedging | L3.1, L3.2, L2.3 | Source-check, define, derive if applicable, test and link |
| 37 | L4.1 | Law of one price | L2.3 | Source-check, define, derive if applicable, test and link |
| 38 | L4.3 | Purchasing power | L4.2, L2.3 | Source-check, define, derive if applicable, test and link |
| 39 | L5.1 | BOP accounts and net foreign assets | None in graph | Source-check, define, derive if applicable, test and link |
| 40 | L8.4 | Currency denomination and break-even FX | L2.3, L3.2, L8.1 | Source-check, define, derive if applicable, test and link |
| 41 | L9.2 | Country spread without collateral | L9.1, L7.6, L7.7 | Source-check, define, derive if applicable, test and link |
| 42 | L12.6 | Get data | L12.5 | Source-check, define, derive if applicable, test and link |
| 43 | L13.6 | Binomial method 2: risk-neutral valuation | L13.1, L3.2 | Source-check, define, derive if applicable, test and link |
| 44 | L14.3 | Foreign-currency option definitions | L13.1, L2.3 | Source-check, define, derive if applicable, test and link |
| 45 | L15.4 | Swap | None in graph | Source-check, define, derive if applicable, test and link |
| 46 | L1.1.3 | Trade openness | L1.1.2 | Source-check, define, derive if applicable, test and link |
| 47 | L1.1.4 | Financial openness | L1.1.2 | Source-check, define, derive if applicable, test and link |
| 48 | L4.4 | Absolute purchasing power parity | L4.1, L4.3 | Source-check, define, derive if applicable, test and link |
| 49 | L5.2 | Double-entry accounting | L5.1 | Source-check, define, derive if applicable, test and link |
| 50 | L12.2 | Economic analysis | L12.1 | Source-check, define, derive if applicable, test and link |
| 51 | L12.7 | Calculate returns and estimates | L12.6 | Source-check, define, derive if applicable, test and link |
| 52 | L1.3.1 | Trade globalization: benefits and costs | L1.1.3 | Source-check, define, derive if applicable, test and link |
| 53 | L2.7 | Vehicle currency and cross rates | L2.3 | Source-check, define, derive if applicable, test and link |
| 54 | L9.3 | Strip collateral | L9.2 | Source-check, define, derive if applicable, test and link |
| 55 | L12.8 | Vary weights and plot frontier | L12.7, L10.6 | Source-check, define, derive if applicable, test and link |
| 56 | L14.1 | Reminder: two pricing methods | L13.5, L13.6 | Source-check, define, derive if applicable, test and link |
| 57 | L15.1 | Hedge transaction risk with options | L14.3, L3.6 | Source-check, define, derive if applicable, test and link |
| 58 | L1.3.3 | Financial globalization: benefits and costs | L1.1.4 | Source-check, define, derive if applicable, test and link |
| 59 | L2.8 | Triangular arbitrage | L2.7 | Source-check, define, derive if applicable, test and link |
| 60 | L4.7 | Real exchange rate | L4.2, L2.3 | Source-check, define, derive if applicable, test and link |
| 61 | L5.4 | Balance of payments identity | L5.2 | Source-check, define, derive if applicable, test and link |
| 62 | L5.6 | Exchange-rate regimes | L2.4 | Source-check, define, derive if applicable, test and link |
| 63 | L5.7 | Central-bank balance sheet | None in graph | Source-check, define, derive if applicable, test and link |
| 64 | L10.4 | CAPM | None in graph | Source-check, define, derive if applicable, test and link |
| 65 | L11.4 | Dollar return and variance of foreign equities | L2.5, L10.6 | Source-check, define, derive if applicable, test and link |
| 66 | L11.6 | Hurdle rate | L11.1, L10.6 | Source-check, define, derive if applicable, test and link |
| 67 | L12.9 | Optimize Sharpe | L12.8, L11.1 | Source-check, define, derive if applicable, test and link |
| 68 | L15.6 | Currency swap | L15.4, L8.4 | Source-check, define, derive if applicable, test and link |
| 69 | L1.2.2 | Foreign market entry modes | L1.2.1 | Source-check, define, derive if applicable, test and link |
| 70 | L1.3.2 | Trade war: 2018 and 2025 | L1.3.1 | Source-check, define, derive if applicable, test and link |
| 71 | L1.3.4 | Overall evaluation of globalization | L1.3.1, L1.3.3 | Source-check, define, derive if applicable, test and link |
| 72 | L2.6 | Market shocks and policy actions | L2.4, L2.5 | Source-check, define, derive if applicable, test and link |
| 73 | L2.9 | Kimchi premium and capital controls | L2.8, L1.1.4 | Source-check, define, derive if applicable, test and link |
| 74 | L2.10 | Bid-ask spreads | L2.3 | Source-check, define, derive if applicable, test and link |
| 75 | L2.11 | Real effective exchange rate (REER) | L2.5 | Source-check, define, derive if applicable, test and link |
| 76 | L3.4 | Carry trade | L3.2, L2.5 | Source-check, define, derive if applicable, test and link |
| 77 | L3.5 | Uncovered interest parity | L3.3 | Source-check, define, derive if applicable, test and link |
| 78 | L3.7 | Handout problem 1: forward discount | L3.1 | Source-check, define, derive if applicable, test and link |
| 79 | L3.8 | Handout problem 2: forward and money-market hedge | L3.6 | Source-check, define, derive if applicable, test and link |
| 80 | L3.9 | Handout problem 3: covered interest arbitrage | L3.3 | Source-check, define, derive if applicable, test and link |
| 81 | L4.5 | Big Mac Index | L4.4 | Source-check, define, derive if applicable, test and link |
| 82 | L4.8 | Handout exercise: hamburgers and sushi | L4.2, L4.6, L4.7 | Source-check, define, derive if applicable, test and link |
| 83 | L5.3 | Classify transactions | L5.2 | Source-check, define, derive if applicable, test and link |
| 84 | L5.5 | National income and product accounts | L5.4 | Source-check, define, derive if applicable, test and link |
| 85 | L5.8 | FX intervention | L5.6, L5.7 | Source-check, define, derive if applicable, test and link |
| 86 | L7.8 | Why the term structure generally increases | L7.2, L7.7 | Source-check, define, derive if applicable, test and link |
| 87 | L7.9 | Bond-pricing exercises | L7.5 | Source-check, define, derive if applicable, test and link |
| 88 | L8.3 | Domestic, foreign and Eurobonds | L8.1, L7.4 | Source-check, define, derive if applicable, test and link |
| 89 | L8.5 | Centralized versus decentralized debt | L8.4, L1.2.1 | Source-check, define, derive if applicable, test and link |
| 90 | L9.5 | Latin American debt crisis | L9.1, L8.4 | Source-check, define, derive if applicable, test and link |
| 91 | L9.6 | European debt crisis | L9.2 | Source-check, define, derive if applicable, test and link |
| 92 | L10.1 | Valuation by comparables | None in graph | Source-check, define, derive if applicable, test and link |
| 93 | L10.3 | Growth from retention | L10.2 | Source-check, define, derive if applicable, test and link |
| 94 | L10.5 | Beta and security classification | L10.4 | Source-check, define, derive if applicable, test and link |
| 95 | L10.7 | N-asset portfolio | L10.6 | Source-check, define, derive if applicable, test and link |
| 96 | L11.5 | Foreign-equity return example | L11.4, L11.1 | Source-check, define, derive if applicable, test and link |
| 97 | L11.7 | Home bias | L11.6 | Source-check, define, derive if applicable, test and link |
| 98 | L12.3 | Event studies | L12.2 | Source-check, define, derive if applicable, test and link |
| 99 | L12.4 | Trade-war hedge | L12.2, L10.6 | Source-check, define, derive if applicable, test and link |
| 100 | L12.10 | Present summary | L12.9, L12.2 | Source-check, define, derive if applicable, test and link |
| 101 | L13.2 | Put-call parity | L13.1, L7.3 | Source-check, define, derive if applicable, test and link |
| 102 | L13.3 | Combining options | L13.1 | Source-check, define, derive if applicable, test and link |
| 103 | L13.4 | Factors affecting option values | L13.1 | Source-check, define, derive if applicable, test and link |
| 104 | L13.7 | One-period call and put example | L13.5, L13.6 | Source-check, define, derive if applicable, test and link |
| 105 | L14.4 | Currency call pricing | L14.1, L14.3, L3.2 | Source-check, define, derive if applicable, test and link |
| 106 | L15.2 | Exporter: Pfimerc | L15.1 | Source-check, define, derive if applicable, test and link |
| 107 | L15.5 | Interest-rate swap | L15.4 | Source-check, define, derive if applicable, test and link |
| 108 | L15.7 | Comparative borrowing advantages | L15.6, L8.2 | Source-check, define, derive if applicable, test and link |
| 109 | L15.8 | Credit default swap | L15.4, L9.4 | Source-check, define, derive if applicable, test and link |

## Status ledger
- 2026-12-08: active plan initialized, commit d7fe80fda237676bd9d157708e50ace97271fc1a.
- 2026-12-08: [Batch 01 — Foundations and Replication](01%20-%20Foundations%20and%20Replication.md) committed (9b20ccb0a7f2d3a7902ea8eff04f289172fd9ec7). Enriched-draft nodes: L3.2, L3.3, L7.3, L13.5, L14.2. Source sections checked; student mastery unverified. 5/109 nodes authored; independent final audit pending.
- 2026-12-09: [Batch 02 — Hedging Financing and Valuation](02%20-%20Hedging%20Financing%20and%20Valuation.md) committed (eb6b645fda151574b379019226f3bd10f3c94fa1), read-back verified. Enriched-draft nodes: L15.3, L8.2, L9.4, L4.6, L10.2. OCS lecture text checked; numerical examples independently checked; original PDF and PS4 key audit pending; fee basis assumption flagged. Student mastery unverified. 10/109 nodes authored; 99 remaining.
- 2026-12-09: [Batch 03 — FX and Compounding Foundations](03%20-%20FX%20and%20Compounding%20Foundations.md) committed (2b2d27ce389e4d600a612f833edd880ea2966963), read-back verified. Enriched-draft nodes: L2.1, L2.3, L7.1, L2.4, L7.2. OCS sections checked; quote inconsistencies, yen/yuan labels and OTC regulation distinction flagged. Original PDF comparison and formal assessment crosswalk pending. Student mastery unverified. 15/109 nodes authored; 94 remaining.
- 2026-12-09: [Batch 04 — FX Returns MNCs Bonds and Options](04%20-%20FX%20Returns%20MNCs%20Bonds%20and%20Options.md) committed (35637aec8bd68b5e6bfcddefbadf7ba0ec73a248), read-back verified. Enriched-draft nodes: L2.5, L1.2.1, L7.4, L13.1, L7.5. Exact lecture Markdown sections checked; original PDF comparison and formal assessment crosswalk pending. Student mastery unverified. 20/109 nodes authored; 89 remaining.
- Next: L2.2, L10.6, L3.1, L12.1, L1.1.1; then continue queue, skipping already authored nodes.
