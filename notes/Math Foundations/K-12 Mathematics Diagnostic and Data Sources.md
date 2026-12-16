---
title: K–12 Mathematics Foundations — Diagnostic and Data Sources
date: 2026-12-16
tags: [mathematics, foundations, diagnostic, curriculum]
---

# Objective

Reconstruct mathematical knowledge from grades 1–12, moving quickly through retained concepts and testing definitions, application, justification, and proof independently. Grade labels follow an approximate conventional US sequence, not a transcript or exhaustive curriculum.

## Initial concept inventory (grades 1–8)

| Grade | Concept | Recall target | Diagnostic prompt |
|---|---|---|---|
| 1 | Inverse operations | Addition and subtraction undo each other. | 8 + ? = 13 |
| 2 | Positional notation | A base-10 digit's value depends on position. | Value of 7 in 3,704 |
| 3 | Perimeter | Total length of a closed boundary; distinguish area. | Perimeter of 7 cm by 6 cm rectangle |
| 4 | Divisibility and factors | A factor divides an integer without remainder. | Identify factors of 24 |
| 5 | Fraction equivalence | Rewrite using equal denominators before addition/subtraction. | 3/4 - 2/3 |
| 5 | Decimal multiplication | Multiply place values via powers of ten. | Is 0.4 × 0.3 = 0.012? |
| 6 | Ratio and proportionality | Relative magnitudes; partition a total into equal ratio units. | Split 64 in ratio 3:5 |
| 7 | Operator precedence | Powers precede unary minus; parentheses define the base. | -3² + (-2)³ |
| 8 | Slope | Vertical change divided by horizontal change. | Slope through (-2,3), (4,-9) |
| 8 | Pythagorean theorem and converse | In Euclidean geometry a triangle with largest side c is right iff a²+b²=c². | Is a 7-24-25 triangle right? |

## Priority recall cards

- Decimal multiplication: Why do decimal places add? 10^a × 10^b = 10^(a+b); 0.4 × 0.3 = 12/100 = 0.12.
- Operator precedence: Distinguish -x² from (-x)².
- Exponent parity: For negative real base and positive integer exponent, even yields positive, odd yields negative.
- Slope: Define geometrically and algebraically; m = Δy/Δx for Δx ≠ 0. Example: (-9-3)/(4-(-2)) = -2.
- Converse: Reverse antecedent and consequent of P ⇒ Q; the converse is not automatically true.
- Pythagorean theorem: Right triangle implies a²+b²=c²; converse requires a triangle with c the longest side. 49+576=625.
- Biconditional: P iff Q requires both directions; necessary and sufficient conditions.

A correct isolated item is evidence, not proof of mastery. Personal score and answer log intentionally omitted from this repository note.

## Curriculum and proof targets

Grades 1–5: arithmetic, place value, measurement, multiplication/division, factors, fraction operations, angles, area and volume.
Grades 6–8: ratios, percentages, rational numbers, expressions, equations, probability, transformations, linear functions, Pythagorean theorem.
Grades 9–12: algebra I, Euclidean geometry, algebra II, trigonometry, precalculus, sequences and introductory limits (placement varies).
Geometry: definitions/postulates, conditional logic, triangle congruence (SSS, SAS, ASA, AAS, HL for right triangles), similarity, angle relations, circles, constructions, deductive proofs. Require proof construction, not only recognition.

## External data sources (verified documentation, not yet imported)

1. Marble Skill Taxonomy v1 — https://github.com/davidlinjiahao/marble-os-taxonomy
   - Elementary/primary scope, 503 math topics out of 1,590 overall; 3,221 prerequisite edges across all subjects.
   - data/topics.json, data/dependencies.json, data/curriculum-standards.json, data/manifest.json.
   - Stable topic IDs, mastery criteria, assessment prompts, age ranges, standards links; dependencies distinguish hard/soft.
   - Database ODbL 1.0; Marble-authored text CC BY-SA 4.0; upstream standards have separate terms. Credit Marble Skill Taxonomy (v1), © Generative Spark, Inc. (Marble), https://withmarble.com.
2. Learning Commons Knowledge Graph — https://github.com/learning-commons-org/knowledge-graph
   - Open US academic standards, math learning components, Math Coherence Map, Eedi Misconceptions Graph; download catalog and JSONL graph.
   - Use as full-school standards backbone; check coverage by grade, and each dataset's terms (typically CC BY 4.0 or CC0 for open data).
3. MathFish — https://huggingface.co/datasets/allenai/mathfish
   - 21,776 K–12 problems drawn from Illustrative Mathematics and Fishtank Learning, with standards annotations and source metadata. Not every item is tagged, and not every task is a standalone assessment or has a solution.
   - Database ODC-By 1.0; underlying Illustrative Mathematics CC BY 4.0 and Fishtank CC BY-NC-SA 4.0.
4. Khan Academy Exercises — https://github.com/Khan/khan-exercises
   - Deprecated standalone exercise framework; reusable parameterized exercises. Framework MIT; exercises CC BY-NC-SA. Not verified as a complete modern curriculum export.
5. California standards resources — https://www.cde.ca.gov/Re/cc/mathresources.asp

## Proposed data model

Keep source data, normalized concepts and personal observations separate. A concept contains local ID, name, grade range, domain, definition, prerequisites (typed and sourced), mastery evidence, standard IDs, question IDs, source/license and validation state. An assessment item includes prompt, answer/rubric, skill targets, difficulty and provenance. A private attempt record includes timestamp, item ID, response, correctness, assistance and next review. Do not equate one multiple-choice result with mastery or infer exact prerequisites from shared standards alone.

## Next steps

1. Download and validate Marble JSON; filter math topics and inspect their dependencies.
2. Obtain Learning Commons standards, learning components and progression datasets. Join by verified source IDs; preserve hard/soft/source distinctions and flag unmapped concepts.
3. Attach MathFish problems via standard IDs and audit the item-to-concept alignment. Separate sources by licensing terms; avoid automatic redistribution of restricted exercises.
4. Use Khan exercises for randomized practice where useful. Add original free-response definition, proof and counterexample tasks, especially for secondary geometry.
5. Audit grade-level coverage and retest priority concepts with independent items. Store learning attempts locally rather than in the public-facing curriculum note.
