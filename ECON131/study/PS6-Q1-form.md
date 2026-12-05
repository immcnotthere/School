# PS6 Q1: rebuild it

**How:** on paper, write what you think is inside a fold. Then open it and compare. One fold at a time.
Answers inside are study notes, not an official key. “Slide” lines are quoted from Lecture 13.


> [!question]- Financial instrument
> *Plain meaning (not slide text):* a contract that is worth money.
>
> > [!question]- Derivative security
> > *Plain meaning (not slide text):* its value comes from some other asset's price.
> >
> > > [!question]- Option
> > > *Slide:* “a contract that gives its owner the right to buy or sell assets at a specified exercise (or strike) price on or before a specified maturity date.”
> > >
> > > Code: **right ≠ must · set price · by date**
> > >
> > > > [!question]- Put
> > > > *Slide:* “a put option gives its owner the option to sell an asset.”
> > > >
> > > > Code: **Put = SELL**
> > >
> > > > [!question]- Call
> > > > *Slide:* “a call option gives its owner the option to buy an asset.”
> > > >
> > > > Code: **Call = BUY**
> > >
> > > > [!question]- Contract words
> > > > Open one at a time.
> > > >
> > > > > [!question]- Underlying
> > > > > The asset the option is on. In Q1: stock $Y$.
> > > >
> > > > > [!question]- Strike $K$
> > > > > The set price you may buy or sell at. Also “exercise price”.
> > > >
> > > > > [!question]- Maturity $T$
> > > > > When the contract ends. Also “expiration”. In Q1: six months.
> > > >
> > > > > [!question]- $S_T$
> > > > > The price of the underlying at time $T$. $S$ = stock price, small $T$ = “at expiration”.
> > > >
> > > > > [!question]- Premium
> > > > > What you pay today for the option. Not the strike. Not given in Q1.
> > > >
> > > > > [!question]- European / American
> > > > > European: exercised only at maturity. American: at or before maturity.
> > >
> > > > [!question]- Side
> > > > Which end of the contract you hold.
> > > >
> > > > > [!question]- Long
> > > > > You bought it. You own the right. Payoff keeps its sign.
> > > >
> > > > > [!question]- Short
> > > > > You sold it. The other person owns the right. Payoff gets a minus sign.
> > >
> > > > [!question]- Payoff
> > > > Value at expiration, ignoring premium. **Profit** also counts the premium.
> > > >
> > > > > [!question]- $\max(a,b)$
> > > > > The bigger of $a$ and $b$. Example: $\max(-20,0)=0$.
> > > >
> > > > > [!question]- Long put
> > > > > $\max(K-S_T,\,0)$
> > > > >
> > > > > Sell at $K$ something worth $S_T$. If that loses money, do nothing: $0$.
> > > >
> > > > > [!question]- Long call
> > > > > $\max(S_T-K,\,0)$
> > > > >
> > > > > Buy at $K$ something worth $S_T$. If that loses money, do nothing: $0$.
> > > >
> > > > > [!question]- Short (either one)
> > > > > Put a minus sign in front of the long payoff.
> > >
> > > > [!question]- PS6 Q1
> > > > Buy a six-month put on $Y$, strike \$150. Sell a six-month put on $Y$, strike \$50. Draw the payoffs at expiration.
> > > >
> > > > > [!question]- 1. Legs
> > > > > Long put $K=150$. Short put $K=50$.
> > > >
> > > > > [!question]- 2. Each payoff
> > > > > $+\max(150-S_T,0)$ and $-\max(50-S_T,0)$
> > > >
> > > > > [!question]- 3. Add
> > > > > $\max(150-S_T,0)-\max(50-S_T,0)$
> > > >
> > > > > [!question]- 4. Cut at the strikes
> > > > > Three zones: below 50, between, above 150.
> > > > >
> > > > > > [!question]- $S_T\le 50$
> > > > > > $(150-S_T)-(50-S_T)=100$
> > > > >
> > > > > > [!question]- $50<S_T<150$
> > > > > > $(150-S_T)-0=150-S_T$
> > > > >
> > > > > > [!question]- $S_T\ge 150$
> > > > > > $0-0=0$
> > > >
> > > > > [!question]- 5. Draw
> > > > > x-axis $S_T$, y-axis payoff. Flat at 100 to $(50,100)$, line down to $(150,0)$, flat at 0.
> > > > >
> > > > > Name: bear put spread. This is payoff, not profit.

## Blank form (copy to paper)

```
Financial ______ -> ________ securities -> ______ -> ____ options, ____ options
Put  = right to ____          Call = right to ____
K = ______   T = ______   S_T = ______
Long = ______                 Short = ______
Long put payoff  = max(____ - ____, 0)
Long call payoff = max(____ - ____, 0)
Q1 legs: ______ put K=____ ,  ______ put K=____
Total payoff = ________________________
S_T <= ___ : ____    between: ______    S_T >= ___ : ____
Graph: points (__,__) (__,__) (__,__)
```
