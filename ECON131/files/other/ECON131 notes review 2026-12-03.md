# ECON 131 notes and solutions review, 2026-12-03

No notes were changed. "Repo" = `~/code/School/ECON131/files/lectures`. The vault copies of L1-L5 and L7-L15 differ
from the repo only in links. Another session was editing these notes during the review, so line numbers may drift:
search by section (L03 "PS1 Q3", L05 section 6 "Claude's explanation", L04 section 8 "Answer 3", L09 section 1 "Question 3").

## Fix before the final

1. **L9 Q3, default probability: the method differs from the PS4 official key.** `L09 MD` lines 70, 169, 191-199, 252.
   The note uses the yield shortcut p = 1 - 1.0626/1.1288 = 5.9%. The PS4 key discounts survival-weighted coupons at US
   spot rates: 31.96 = sum(t=2..10) 7(1-p)^t/(1+s_t)^t, which gives p = 6.34% on the same Peru data.
   The note already says Q3 is unconfirmed in class. On an exam, use the PS4 form unless Hu showed the shortcut.
2. **L9 Q2, spread compares different cash flows.** `L09 MD` line 187. The note defines spread as same cash flows, but
   compares the stripped yield (coupons years 2-10) with the US yield of the full bond (6.26%). On the same stripped
   flows the US yield is 5.82% and the spread 7.06%, not 6.62%. The note calls 6.62% the class answer: keep it for the
   exam, but know the definition and the number do not match.
3. **L2 lecture note omits handout sections 7 (bid-ask) and 8 (REER).** The note's units stop at L2.9 (triangular
   arbitrage, then Kimchi). The L2 card file covers both: bid-ask CHF 150 costs $125; REER change is 0%.

## Wrong statements (small)

4. **PS1 Q3: "printed proceeds expression is malformed" is false.** `L03 MD` line 517; vault
   `Problems/Problem Set Map/ECON 131 PS1 Q3 - ...` line 44. The key image shows 1,500,000 x 1.52/1.5 x (1+1.45%) =
   $1,542,040, which is correct.
5. **L5 regime list is not ordered by central-bank control.** `L05 MD` line 276. Target zone and crawling peg come
   after "no separate legal tender" in the handout list, so "runs from least to most control" is wrong.
6. **L4 alternate reading: 3.2%, not 3.3%.** `L04 MD` line 411. With $/yen up 10%, real dollar depreciation is 3.16%
   (the note's 3.3% matches the rise in the inverse, $/yen, real rate: a different base, not an arithmetic slip).
7. **L2 raw class notes: "trade war 2 started April 2024"** (`L02 MD` lines 276, 639). It was April 2025 (from general
   knowledge, not a course source). These are your verbatim words; L2.6.3 already warns they are unverified.
   The class-note triangle example also has garbled quote labels (flagged at L2.8.3) and says 33.4% for 33.3%.

## Checked and correct

- **All 15 problem-set questions (PS1-PS6):** numbers recomputed by script. PS3-PS6 question text matches the original
  PDFs in `~/Downloads`. Official-key errors the notes flag in PS3 (year-3 factor 0.63442; 111 for 110) are real.
  PS5 and PS6 have no official key: those solutions are study answers.
- **L3, L4 (except item 6), L5 (except item 5):** parity, hedge, PPP and BOP formulas and worked examples read through.
- **L7, L8, L10-L15:** worked numbers reproduce (bond prices, spot rates, Intel AIC 5.30%, break-even FX, CAPM,
  Sharpe, hurdle rate, binomial trees, currency replication, option hedges, swap AIC 8.98% and 14.41%).

- **OCS units for L11-L15** (added at 14:15, during the review; read afterwards, not by Opus): formulas and numbers match.

## Not checked

- L12 OCS slide-number and chart references (images).
- L1 note against its 21 slides; L1/L2 outside-the-course material (Bitcoin, Kimchi sources, event figures).
- Vault `Study/`, `Concepts/`, other `Decks/`, `Isolated/` class notes, textbook claims, recordings.
- Swap AIC 13.80% and 9.60% and swapped principal amounts (taken from the textbook exhibit).
- L2-L5 were read from lines containing numbers or key terms, not every line of prose.
- No PDF annotations were found in the lecture or problem-set PDFs; "annotations" was read as note commentary.

## Second opinion (Opus 5.5)

Confirmed findings 1-7 (6 with the caveat above) and found no new errors in what it checked: PS1-PS6 numbers and the
L3, L4 and L11 formulas and examples it sampled. It did not check L5 sign conventions, or L7, L8, L10, L12-L15 prose
beyond the problem-set sections. Its advice for the exam: use the PS4 survival-weighted equation (Peru p = 6.34%).

## Fixes applied 2026-12-03

Findings 1-7 fixed in the School repo (committed and pushed) and the vault. Class answers and raw class notes were
kept as written, with labelled corrections beside them. Vault lecture files are left uncommitted (they also hold
another session's uncommitted work).
