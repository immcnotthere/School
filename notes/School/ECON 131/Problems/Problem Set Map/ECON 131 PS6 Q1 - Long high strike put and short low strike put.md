---
type: problem
parent: "[[ECON 131]]"
course: "ECON 131"
domain: econ
problem_set: 6
question: 1
date: 2026-12-03
status: untested
mastery: 0
lecture_match: verified
lectures: ["[[ECON 131 Lecture 13 - Options]]"]
prereqs: []
tags: [econ131, homework, practice]
---
# ECON 131 PS6 Q1 - Long high strike put and short low strike put

[[ECON 131 - Problem Set Lecture Map|All problem sets]] · [Source in School repository](https://github.com/immcnotthere/School/blob/main/ECON131/files/homework/ECON131%20Problem%20Set%2006%20-%20Options%20and%20currency%20hedging%20(transcription).md)

> [!info] Lecture alignment
> Primary: [[ECON 131 Lecture 13 - Options]]
> Supporting: None required beyond primary lecture.
> Evidence: Lecture 13 §3 combining options (different call/put example); PS6 p. 1.

## Question (source-based restatement)
Buy six-month put on stock Y strike $150, sell six-month put strike $50. Draw combined payoff at expiration.

## Skills and prerequisites
Signed option payoffs, piecewise cases and position diagram.

## Method: sentence → concepts

A fill-in form that works by word position, with no finance knowledge needed.

```
You are a text splitter. Words may be made up; never guess meanings or use outside knowledge. Use only positions in the sentence.
Output ONLY these 8 lines. Copy words exactly. If a line has two different answers, separate them with " ; ". Never repeat the same answer.
1. ACTIONS = the verb right after "you", and the verb right after "and"
2. LENGTH = the word right after "a" that follows each of those verbs
3. KIND = all the words after the LENGTH word and before the next "on" (check BOTH halves of the first sentence)
4. ON = the word "on" plus the words after it, up to "with" (only the first time)
5. NUMBER NAME = the words between "with an" or "with a" and the next "of" (no amounts)
6. DRAWING = the words after "Draw a", up to "showing"
7. SHOWN = the words after "showing the", up to "when"
8. END = every word after "when", to the end (keep a leading "the")
```

| Slot | Q1 gives | Your concept |
|---|---|---|
| ACTIONS | buy ; sell | selling options (buy is extra) |
| LENGTH | six-month | annuality |
| KIND | put option | put |
| ON | on stock Y | transjectivity |
| NUMBER NAME | exercise price | exercise price |
| DRAWING | position diagram | position diagram |
| SHOWN | payoffs | payoffs |
| END | the options expire | expiration of options |

**Tested 12-04** (Haiku, thinking off, a new process per run): 30/30 on sentences with made-up words, 5/5 on Q1, 5/5 on the Lecture 13 call/put question.
**Limit:** every test used this same sentence shape (“…you ___ a ___ … and ___ a ___ …. Draw a … showing the … when …”). A differently worded question needs different positions.

## Decompose the question

> [!quote] Verbatim
> Suppose that you buy a six-month put option on stock Y with an exercise price of \$150 and sell a six-month put option on Y with an exercise price of \$50. Draw a position diagram showing the payoffs when the options expire.

Concepts 1–8 are your list. **↑** is what each piece hands upward.


> [!question]- 1. Put — “put option”
> **What is it?** An option giving its owner the right, not the duty, to **sell** an asset at a set price.
>
> **↑** the payoff shape $\max(K-S_T,0)$
>
> > [!question]- Option
> > **What is it?** A contract giving its owner the right, not the duty, to buy or sell an asset at a set price on or before a set date.
> >
> > **↑** you may walk away, so the owner never gets less than $0$
> >
> > > [!question]- Derivative security
> > > **What is it?** A security whose value comes from another asset's price.
> > >
> > > **↑** an option is one
> > >
> > > > [!question]- Financial instrument
> > > > **What is it?** A contract with money value. *(wording not from slides)*
> > > >
> > > > **↑** a derivative is one
>
> > [!question]- Call (the contrast)
> > **What is it?** The right to **buy**.
> >
> > **↑** not in this question: do not use $S_T-K$

> [!question]- 2. Annuality — “six-month”
> **What is it?** How long the contract runs, measured against a year. Six months $=0.5$ year.
>
> **↑** both puts end on the same date. The $0.5$ changes no number in this diagram.

> [!question]- 3. Stock option transjectivity — “on stock Y”
> **What is it?** The tie between option and stock: the option's value exists only in relation to $Y$'s price.
>
> **↑** both payoffs depend on the same $S$, so they can be added
>
> > [!question]- Stock
> > **What is it?** A share of ownership in a company.
> >
> > **↑** its price $S$ goes on the horizontal axis
>
> > [!question]- Underlying
> > **What is it?** The asset an option is written on.
> >
> > **↑** here: $Y$

> [!question]- 4. Exercise price — “\$150”, “\$50”
> **What is it?** The set price at which the owner may sell. Also called strike, $K$.
>
> **↑** $K=150$ (bought), $K=50$ (sold); the graph bends at both

> [!question]- 5. Selling options — “sell”
> **What is it?** Taking the other side: you are paid to take on the duty if the owner uses the right. Also “short”.
>
> **↑** minus sign: $-\max(50-S_T,0)$
>
> > [!question]- Buying (“buy”; added, not on your list)
> > **What is it?** Paying to own the right. Also “long”.
> >
> > **↑** plus sign: $+\max(150-S_T,0)$

> [!question]- 6. Position diagram
> **What is it?** A graph of payoff (up) against the stock price at expiration (across).
>
> **↑** the thing you hand in
>
> > [!question]- Piecewise zones
> > **What is it?** A different formula in each price range, cut at the strikes.
> >
> > **↑** three line pieces
> >
> > > [!question]- $S_T\le 50$
> > > **What is it?** Both puts pay.
> > >
> > > **↑** $(150-S_T)-(50-S_T)=100$
> >
> > > [!question]- $50<S_T<150$
> > > **What is it?** Only the 150 put pays.
> > >
> > > **↑** $150-S_T$
> >
> > > [!question]- $S_T\ge 150$
> > > **What is it?** Neither pays.
> > >
> > > **↑** $0$

> [!question]- 7. Payoffs
> **What is it?** What a position is worth at expiration, ignoring the premium. Profit would subtract it.
>
> **↑** total $=\max(150-S_T,0)-\max(50-S_T,0)$
>
> > [!question]- $\max(a,0)$
> > **What is it?** The larger of $a$ and $0$.
> >
> > **↑** “use the option only if it pays” in math

> [!question]- 8. Expiration of options — “when the options expire”
> **What is it?** The moment the contract ends. Also maturity, $T$.
>
> **↑** evaluate everything at $S_T$

> [!abstract]- Put it together (answer, open last)
> ```mermaid
> flowchart BT
>   P["1 put: max(K − S_T, 0)"] --> L1["bought: +max(150 − S_T, 0)"]
>   P --> L2["sold: −max(50 − S_T, 0)"]
>   K["4 strikes 150, 50"] --> L1
>   K --> L2
>   B[buy = +] --> L1
>   S["5 sell = −"] --> L2
>   M["2 six-month"] --> E["8 expiry: S_T"]
>   Y["3 on stock Y"] --> E
>   L1 --> PAY["7 total payoff"]
>   L2 --> PAY
>   E --> PAY
>   PAY --> D["6 diagram: 100 | 150 − S_T | 0"]
> ```

## Closed-book attempt
- [ ] Identify the target and givens without notes.
- [ ] Select the method and justify each step.
- [ ] Complete the algebra or explanation; check units/signs.
- [ ] Compare against the key only after attempting.

> [!tip]- Method / formula (study aid)
> $$Y=\max(150-S_T,0)-\max(50-S_T,0)$$
> $$Y=\begin{cases}100&S_T\le50\\150-S_T&50<S_T<150\\0&S_T\ge150\end{cases}$$
> Graph knots (0,100), (50,100), (150,0); extend right at 0. No stock leg or premium supplied.

> [!check]- Answer / source distinction
> Added solution (not official): bear put spread; horizontal 100 then declining slope −1 then zero. Payoff, not profit.

> [!question]- Transfer drill (new, not official)
> Reverse long and short positions; draw the resulting graph.

## Recall log
| Date/time | Attempt | Result | Confusion / next review |
|---|---|---|---|

No mastery or recall recorded until actual work is demonstrated.
