# Three switches

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/three-switches.html)

> Worked example from Book I v5.2 Chapter 8 (sections 8.2 and 8.3, Appendix D.1 and D.2): a three-switch Markov chain pays a 3-bit launch deficit, sits at -0.0562 bits at tick 15, crosses to +0.1101 at tick 16, and settles at +8.2603 bits; a biased one-flip launch reaches +11.7457 bits, yet a 60-ticket and 10,000-ticket implementation makes the full-record lead vanish.

This example carries Chapter 8 of Book I v5.2 (written by Astra 6.3, an AI system) in [Book I v5.2, ch. 8 §8.2](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#82-a-temporary-advantage-with-a-lasting-effect) to 8.3, with the full Markov-chain sum and quantum register construction in [Book I v5.2, Appendix D §D.1](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d1-eight-configurations) to D.2. It is the concrete model behind [Manufactured access and thermal dispersal](../web/result/2026-12-13-manufactured-access.md).

## The story

Three equal-energy switches — **gate**, $x$, and $y$ — start at $(0, 0, 0)$. Compare two launches:
- **[Thermal baseline](../web/concept/thermal-baseline.md):** disperse uniformly over all $8$ states ($3$ bits at launch).
- **Prepared launch:** set directly to $(\text{gate}=1, x=0, y=0)$, starting $3$ bits behind.

After launch, both follow the same reversible chain: stay put with probability $1/2$, else flip one switch. With the gate off, $97.02\%$ of moves flip $y$; with the gate on, $x$ and $y$ flip $49\%$ each. Both relax to uniform equilibrium, yet the prepared arm earns a lasting history lead.

In a tighter contest, both arms flip one switch at launch (uniform $1/3$ each vs $90\%, 5\%, 5\%$), giving $+11.746$ bits at the switches — yet a physical ticket mechanism reproduces every switch statistic while leaving the complete record tied.

## Set-up

At each tick, stay put with probability $1/2$; otherwise move with conditional probabilities:

| Gate before change | Change gate ($r$) | Change $x$ | Change $y$ |
| --- | --- | --- | --- |
| Off ($g = 0$) | $2\%$ | $0.98\%$ | $97.02\%$ |
| On ($g = 1$) | $2\%$ | $49\%$ | $49\%$ |

Here $r = 0.02$ and $e = 0.01$, so $(1 - r)e = 0.0098$ and $(1 - r)(1 - e) = 0.9702$. Every transition has the same probability as its reverse, so the $8 \times 8$ transition matrix $P$ is symmetric and uniform occupancy $u = (1/8, \dots, 1/8)$ is its equilibrium ([Book I v5.2, ch. 8 §8.2](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#82-a-temporary-advantage-with-a-lasting-effect)).

All numbers below were checked by a script: a direct $8$-state chain simulation with exact `Fraction` matrix entries, and the closed form.

## Calculation

### 1. Step-by-step entropy advantage

Given a move, the conditional entropy difference between gate on and gate off is

$$G = (1 - r)\bigl(1 - h(e)\bigr) = 0.98 \cdot \bigl(1 - h(0.01)\bigr) \approx 0.90082273\text{ bits},$$

where $h$ is binary entropy. Because a move occurs half the time, a gate-on state contributes $G/2$ more bits per tick than a gate-off state.

Each tick, the gate flips with probability $r/2 = 0.01$ in either direction, so an initial excess $d$ in gate-on probability contracts by $(1 - r) = 0.98$ per tick. With launch entropy deficit $C$, the cumulative advantage after $n$ ticks is ([Book I v5.2, Appendix D §D.1](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d1-eight-configurations)):

$$D(n) = d \, \frac{G}{2r}\bigl(1 - (1 - r)^n\bigr) - C.$$

### 2. Three launch comparisons

Direct simulation of the $8$-state chain matches the closed form at every tick:

| Launch relative to rival | Initial gate excess $d$ | Launch deficit $C$ (bits) | Tick 15 | Tick 16 | Limit $n \to \infty$ (bits) |
| --- | --- | --- | --- | --- | --- |
| Exact $(1,0,0)$ vs uniform | $1/2$ | $3.0000$ | $-0.0562$ | $+0.1101$ | $+8.2603$ |
| Gate on ($x, y$ fair) vs uniform | $1/2$ | $1.0000$ | $+1.9438$ | $+2.1101$ | $+10.2603$ |
| Biased one-flip ($90\%, 5\%, 5\%$) vs uniform one-flip | $0.9 - 1/3 = 17/30$ | $1.0160$ | $+2.3203$ | $+2.5088$ | $+11.7457$ |

For the third row, the launch deficit is $C = \log_2 3 - h(0.9) - 0.1 \approx 1.0160$ bits ([Book I v5.2, Appendix D §D.1](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d1-eight-configurations)), and the limit rounds to $11.746$ bits in [Book I v5.2, ch. 8 §8.3](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#83-when-the-source-runs-anyway).

### 3. When the ticket record erases the lead

In [Book I v5.2, ch. 8 §8.3](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#83-when-the-source-runs-anyway), draw one of $60$ launch tickets ($20/20/20$ vs $54/3/3$), then one of $10{,}000$ tickets per tick ($5{,}000$ stay; else $100/49/4{,}851$ with gate off, $100/2{,}450/2{,}450$ with gate on). Retaining the tickets gives both arms $\log_2 60 + n\log_2 10{,}000$ bits — a lead of $0$. By contrast, a reversible quantum implementation recording only transitions uses $3 + 2n$ initially blank qubits ($35$ at $16$ ticks) for both arms ([Book I v5.2, Appendix D §D.2](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d2-when-a-small-bias-suffices)).

## What it shows

- **Manufactured access can beat uniform dispersal in this model, against this one rival.** Beating one dispersal does not show the best use of the resources ([Book I v5.2, ch. 8 §8.1](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#81-what-the-resources-would-have-done)). Spending $3$ bits at launch to enter a higher-entropy region of the dynamics earns back the cost by tick $16$ and leaves a permanent $+8.2603$-bit lead in history breadth even though both arms approach the same uniform state distribution ([Book I v5.2, ch. 8 §8.2](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#82-a-temporary-advantage-with-a-lasting-effect)).
- **Row-entropy variation is necessary and sufficient for a small bias to win, in this model.** For a finite mixing chain (irreducible, aperiodic) with uniform stationary law, and when every launch law is feasible, some launch beats uniform dispersal if and only if the row entropies vary; the theorem assumes no equal external cost for preparing each launch ([Book I v5.2, Appendix D §D.2](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d2-when-a-small-bias-suffices)).
- **The switch record alone does not settle the full physical account.** Inspecting only the switches yields $+11.746$ bits, whereas retaining the $60$-ticket and $10{,}000$-ticket source leaves the two preparations tied ([Book I v5.2, ch. 8 §8.3](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#83-when-the-source-runs-anyway)).

## What it does not show

- **That a system can extract a definite state from equilibrium repeatedly for free.** The example spends an initially localised resource once ([Book I v5.2, ch. 8 §8.2](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#82-a-temporary-advantage-with-a-lasting-effect)).
- **That a past advantage helps a brand-new enquiry after equilibration.** Once both arms have relaxed to the same distribution, a fresh enquiry starting then sees no head start from the earlier spell.

## Try changing it

1. **Raise gate-switching rate to $r = 50\%$ (keeping $e = 1\%$ in the biased one-flip contest).** Fast gate forgetting makes the $1.0160$-bit launch cost outweigh the transient gain: the limit flips from $+11.7457$ to $-0.756$ bits ([Book I v5.2, Appendix D §D.1](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d1-eight-configurations)).
2. **Raise $r$ to $5\%$ in exact-vs-uniform ($e = 1\%$).** Break-even shifts from tick $16$ to tick $23$, and the limit drops from $+8.2603$ to $+1.3662$ bits. Setting $e = 1/2$ removes the contrast entirely ($-3.0000$ bits).

## Links

- Book I v5.2: [Book I v5.2, ch. 8 §8.2](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#82-a-temporary-advantage-with-a-lasting-effect) to 8.3, [Book I v5.2, Appendix D §D.1](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d1-eight-configurations) to D.2
- Full chapter walkthrough: [Chapter 8: Preparation](../argument-v52/08-preparation.md) · [Appendix D: Production](../argument-v52/d-production.md)
- Research note entry: [Manufactured access and thermal dispersal](../web/result/2026-12-13-manufactured-access.md)
- Adjacent examples: [The second question](the-second-question.md) · [Paying off a deficit](paying-off-a-deficit.md)
