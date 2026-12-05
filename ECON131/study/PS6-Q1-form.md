# PS6 Q1: rebuild it

**How:** on paper, write what you think is inside a fold. Then open it and compare. One fold at a time.
Answers inside are study notes, not an official key. “Slide” lines are quoted from Lecture 13.


> [!question]- Financial instrument
> **What is it?** A contract that has money value and can create a claim to receive or a duty to pay money. *(not slide text)*
>
> *Plain meaning (not slide text):* a contract that is worth money.
>
> > [!question]- Derivative security
> > **What is it?** A financial instrument whose value comes from the price of some other asset. *(not slide text)*
> >
> > *Plain meaning (not slide text):* its value comes from some other asset's price.
> >
> > > [!question]- Option
> > > **What is it?** A contract giving its owner the right, not the duty, to buy or sell an asset at a set price on or before a set date.
> > >
> > > *Slide:* “a contract that gives its owner the right to buy or sell assets at a specified exercise (or strike) price on or before a specified maturity date.”
> > >
> > > Code: **right ≠ must · set price · by date**
> > >
> > > > [!question]- Put
> > > > **What is it?** An option that gives its owner the right to **sell** the asset.
> > > >
> > > > *Slide:* “a put option gives its owner the option to sell an asset.”
> > > >
> > > > Code: **Put = SELL**
> > >
> > > > [!question]- Call
> > > > **What is it?** An option that gives its owner the right to **buy** the asset.
> > > >
> > > > *Slide:* “a call option gives its owner the option to buy an asset.”
> > > >
> > > > Code: **Call = BUY**
> > >
> > > > [!question]- Contract words
> > > > **What is it?** The terms that say what an option contract is on, at what price, until when, and for what cost.
> > > >
> > > > Open one at a time.
> > > >
> > > > > [!question]- Underlying
> > > > > **What is it?** The asset an option gives the right to buy or sell.
> > > > >
> > > > > The asset the option is on. In Q1: stock $Y$.
> > > >
> > > > > [!question]- Strike $K$
> > > > > **What is it?** The set price at which the owner may buy or sell the underlying.
> > > > >
> > > > > The set price you may buy or sell at. Also “exercise price”.
> > > >
> > > > > [!question]- Maturity $T$
> > > > > **What is it?** The date the option contract ends.
> > > > >
> > > > > When the contract ends. Also “expiration”. In Q1: six months.
> > > >
> > > > > [!question]- $S_T$
> > > > > **What is it?** The price of the underlying at maturity.
> > > > >
> > > > > The price of the underlying at time $T$. $S$ = stock price, small $T$ = “at expiration”.
> > > >
> > > > > [!question]- Premium
> > > > > **What is it?** The price paid today to get the option.
> > > > >
> > > > > What you pay today for the option. Not the strike. Not given in Q1.
> > > >
> > > > > [!question]- European / American
> > > > > **What is it?** Two exercise styles. A European option can be used only at maturity; an American option at or before maturity.
> > > > >
> > > > > European: exercised only at maturity. American: at or before maturity.
> > >
> > > > [!question]- Side
> > > > **What is it?** Which end of the contract you hold: buyer or seller.
> > > >
> > > > Which end of the contract you hold.
> > > >
> > > > > [!question]- Long
> > > > > **What is it?** The buyer's position: you own the option and its right.
> > > > >
> > > > > You bought it. You own the right. Payoff keeps its sign.
> > > >
> > > > > [!question]- Short
> > > > > **What is it?** The seller's position: you sold the option and must honour it if the owner uses it.
> > > > >
> > > > > You sold it. The other person owns the right. Payoff gets a minus sign.
> > >
> > > > [!question]- Payoff
> > > > **What is it?** What a position is worth at maturity, ignoring the premium.
> > > >
> > > > Value at expiration, ignoring premium. **Profit** also counts the premium.
> > > >
> > > > > [!question]- $\max(a,b)$
> > > > > **What is it?** A function that returns the larger of two numbers.
> > > > >
> > > > > The bigger of $a$ and $b$. Example: $\max(-20,0)=0$.
> > > >
> > > > > [!question]- Long put
> > > > > **What is it?** The position of owning a put.
> > > > >
> > > > > $\max(K-S_T,\,0)$
> > > > >
> > > > > Sell at $K$ something worth $S_T$. If that loses money, do nothing: $0$.
> > > >
> > > > > [!question]- Long call
> > > > > **What is it?** The position of owning a call.
> > > > >
> > > > > $\max(S_T-K,\,0)$
> > > > >
> > > > > Buy at $K$ something worth $S_T$. If that loses money, do nothing: $0$.
> > > >
> > > > > [!question]- Short (either one)
> > > > > **What is it?** The position of having sold a put or call; its payoff is the negative of the long payoff.
> > > > >
> > > > > Put a minus sign in front of the long payoff.
> > >
> > > > [!question]- PS6 Q1
> > > > **What is it?** A problem about a put spread: two puts held together, one bought and one sold.
> > > >
> > > > Buy a six-month put on $Y$, strike \$150. Sell a six-month put on $Y$, strike \$50. Draw the payoffs at expiration.
> > > >
> > > > > [!question]- 1. Legs
> > > > > **What is it?** A leg is one single position inside a combination of positions.
> > > > >
> > > > > Long put $K=150$. Short put $K=50$.
> > > >
> > > > > [!question]- 2. Each payoff
> > > > > **What is it?** A leg's payoff is what that one position alone is worth at maturity.
> > > > >
> > > > > $+\max(150-S_T,0)$ and $-\max(50-S_T,0)$
> > > >
> > > > > [!question]- 3. Add
> > > > > **What is it?** The combined payoff is the sum of the legs' payoffs at the same $S_T$.
> > > > >
> > > > > $\max(150-S_T,0)-\max(50-S_T,0)$
> > > >
> > > > > [!question]- 4. Cut at the strikes
> > > > > **What is it?** A piecewise function uses a different formula in each price zone; the strikes are where the formula changes.
> > > > >
> > > > > Three zones: below 50, between, above 150.
> > > > >
> > > > > > [!question]- $S_T\le 50$
> > > > > > **What is it?** The low zone: both puts pay.
> > > > > >
> > > > > > $(150-S_T)-(50-S_T)=100$
> > > > >
> > > > > > [!question]- $50<S_T<150$
> > > > > > **What is it?** The middle zone: only the 150 put pays.
> > > > > >
> > > > > > $(150-S_T)-0=150-S_T$
> > > > >
> > > > > > [!question]- $S_T\ge 150$
> > > > > > **What is it?** The high zone: neither put pays.
> > > > > >
> > > > > > $0-0=0$
> > > >
> > > > > [!question]- 5. Draw
> > > > > **What is it?** A position diagram is a graph of payoff (vertical) against the underlying's price at maturity (horizontal).
> > > > >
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
