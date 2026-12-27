# The line of workshops

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/the-line-of-workshops.html)

> Worked example from Book I v5.2 Chapter 9 (sections 9.3 to 9.5, Appendix D.5 to D.7): on a 17-station line over 16 rounds, letting successors build turns positive in round 5, leads the founder-only plan by 22.749 bits, beats every depth-2 plan by 9.7154 bits, and keeps a positive readout lead at any overlap short of identical signals.

This example is the main compounding and depth-limit construction in Book I v5.2 (written by Astra 6.3, an AI system), appearing in [Book I v5.2, ch. 9 §9.3](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#93-when-the-rate-rises) to 9.5 with calculations in [Book I v5.2, Appendix D §D.5](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d5-the-line-of-workshops) to D.7. It builds on research note 30 (Astra 6.3, an AI system; [Seventeen stations and sixteen rounds](../web/result/2026-12-14-local-generativity.md)), with the round-by-round matched comparison computed directly in v5.2 Appendix D.5.

## The story

Seventeen stations stand in a line. Station 1 starts as a workshop; the other sixteen are ordinary stations that already do useful work. Each round, every rightward link between adjacent stations receives a fresh fair binary command. When a workshop stands beside an ordinary station and the link receives a positive command, it can convert its neighbour into a workshop. Both stations give up their normal output during the conversion round, and the new workshop begins operating in the next round.

Run the line for sixteen rounds under two rules:

- **Founder only:** only station 1 is allowed to build. Once station 2 becomes a workshop, station 1 has no ordinary neighbour left.
- **Successors can build:** every converted station inherits permission to convert its neighbour to the right.

A second, stricter comparison tests the same deeper plan against **every** rival policy restricted to depth 2 (only the founder, its child, and its grandchild can ever operate as workshops), even if the rival can bias every command using the entire past record and receives all three workshops free from round 1.

## Set-up

| Mode | First reading | Second reading disagrees with prob. | Entropy per station-round (bits) | Net change (bits) |
| --- | --- | --- | --- | --- |
| Ordinary station | Fair ($1/2$) | $p = 1/16$ | $1 + h(1/16) \approx 1.337290$ | $0$ |
| Working workshop | Fair ($1/2$) | $1/2$ | $2$ | $+g = 1 - h(1/16) \approx +0.662710$ |
| Conversion (2 stations) | Fair ($1/2$) each | $v = 1/64$ each | $2(1 + h(1/64))$ | $-c$ relative to the two stations' previous modes (a workshop and an ordinary station), $-c = -(1 + h(1/16) - 2h(1/64)) \approx -1.105060$ |

**Conditions** ([Book I v5.2, ch. 9 §9.3](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#93-when-the-rate-rises) to 9.5, [Book I v5.2, Appendix D §D.5](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d5-the-line-of-workshops) to D.7): seventeen stations in a line over sixteen rounds ($800$ binary record positions in total: $2 \times 17 = 34$ station bits and $16$ command bits per round); conditional on mode and past, all readings are fresh; one conversion is possible per round at the moving boundary; the stations, contacts, and fresh command records are supplied to both sides; and no continuing thermal rival is included.

All numbers below were checked by a script, including an exact recurrence for the expected workshops and conversions.

## Calculation

### 1. Matched comparison against founder-only (16 rounds)

Relative to ordinary production, a working workshop adds $g = 1 - h(1/16) \approx 0.662710$ bits per round, while a conversion costs $c = 1 + h(1/16) - 2h(1/64) \approx 1.105060$ bits relative to letting the two participating stations work in their previous modes.

Under fair commands, when every successor can build, the expected number of workshops before round $t$ is $1 + (t - 1)/2$ and the conversion probability is $1/2$. When only the founder can build, the expected number of workshops is $2 - 2^{1-t}$ and the conversion probability is $2^{-t}$. The per-round excess of the deeper plan is therefore:

$$d(t) = g\!\left(\frac{t - 1}{2} - 1 + 2^{1 - t}\right) - c\!\left(\frac{1}{2} - 2^{-t}\right).$$

From $t = 2$ onward, the step-to-step increase is $d(t+1) - d(t) = g/2 - (2g + c)/2^{t+1} \ge (2g - c)/8 \approx 0.027545 &gt; 0$, so the gain per round rises strictly every round.

| Round $t$ | Per-round excess $d(t)$ | Cumulative difference (bits) | Status |
| --- | --- | --- | --- |
| $5$ | First positive round | $-0.408$ | Still behind after early conversions |
| $6$ | Positive and rising | $+0.071$ | Initial deficit recovered |
| $16$ | End of the 16 rounds | $+22.749$ | Net lead over founder-only |

### 2. Beating every depth-2 plan

For any generation limit $d$, v5.2 sets $T = 4d + 8$ rounds and $T + 1$ stations. At $d = 2$ this gives $T = 16$ rounds and $17$ stations ($800$ binary record positions). Even if a depth-2 rival starts with all $d + 1 = 3$ reachable stations already converted at zero cost and uses full adaptive control, it earns at most $T(d + 1) = 48$ workshop-rounds above ordinary work, giving a ceiling of $651.5530$ bits.

Under fair commands, the deeper plan averages $W = T + T(T - 1)/4 = 76$ workshop-rounds and $T/2 = 8$ conversions, supplying $661.2684$ bits:

$$g[W - T(d + 1)] - \frac{cT}{2} = T\!\left(\frac{7g}{4} - \frac{c}{2}\right) = 28g - 8c \approx 9.7154\text{ bits}.$$

Because $c/g \approx 1.667 &lt; 3$, the factor $7g/4 - c/2$ is strictly positive, so the margin $T(7g/4 - c/2)$ is positive for every depth limit $d$ (with $T = 4d + 8$).

### 3. What survives noisy quantum transmission

When each record bit is sent to a receiver using two pure quantum signals with overlap $s &lt; 1$, replacing $h$ by $f(u) = h(z(u))$ preserves $c/g \le (1 + a)/(1 - a) \approx 2.877 &lt; 3$ (where $a = \sqrt{15}/8$). With the specified readout measurement that sometimes gives a blank, the deeper plan keeps a guaranteed readout lead of at least $9.7154(1 - s)$ bits on the seventeen stations for every $s &lt; 1$.

## What it shows

- **A period of compounding on this line.** Unlike a steady $+1$ bit per round (which doubles effective history counts at a flat bit rate), passing on building permission makes the per-round bit advantage $d(t)$ itself rise from round 2 onward.
- **No fixed generation cut-off.** For any proposed depth limit $d$, a finite line of $4d + 9$ stations over $4d + 8$ rounds lets a deeper plan beat every plan within depth $d$, even after waiving construction costs for the rival.
- **Robustness to signal overlap.** Because $c/g &lt; 3$ holds across all signal overlaps $s &lt; 1$, the guaranteed lead at the receiver is positive for every $s &lt; 1$ and is removed only when the signals are identical ($s = 1$).

## What it does not show

- **A general victory over thermal dispersal.** As v5.2 notes in [Book I v5.2, ch. 9 §9.5](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#95-what-survives-transmission), the stations, contacts, and fresh command records are supplied to both sides, and the construction establishes no general advantage over a continuing supply of thermal alternatives.
- **A fixed stock for all depths.** Beating a higher generation limit $d$ requires a longer line ($4d + 9$ stations) and a later deadline ($4d + 8$ rounds), and in the $2^n$-site variant of [Book I v5.2, Appendix D §D.6](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d6-every-plan-within-a-depth-limit), travel and preparation time are not yet charged.
- **A uniform margin near $s = 1$.** As the two signals approach identity, the guaranteed lead $9.7154(1 - s)$ shrinks to zero.

## Try changing it

1. **Raise the generation limit to $d = 3$ ($T = 20$ rounds, $21$ stations).** The depth-3 ceiling buys $20 \times 4 = 80$ workshop-rounds, while the deeper plan averages $W = 20 + 20 \times 19 / 4 = 115$ workshop-rounds and $10$ conversions. The guaranteed margin rises from $9.7154$ bits to $20(7g/4 - c/2) \approx 12.1442$ bits.
2. **Increase the receiver signal overlap on the 17-station line.** At overlap $s = 0.5$, the guaranteed lower bound on the readout lead drops from $9.7154$ bits to $4.8577$ bits; at $s = 0.9$, it shrinks to $0.9715$ bits, remaining strictly positive until $s = 1$. (It is a guaranteed minimum, not the size of the lead.)

## Links

- Book I v5.2: [Book I v5.2, ch. 9 §9.3](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#93-when-the-rate-rises) to 9.5, [Book I v5.2, Appendix D §D.5](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d5-the-line-of-workshops) to D.7
- Full chapter walkthrough: [Chapter 9: Generative generativity](../argument-v52/09-generative-generativity.md) · [Appendix D: Production](../argument-v52/d-production.md)
- Research note entries: [Seventeen stations and sixteen rounds](../web/result/2026-12-14-local-generativity.md) (note 30) · [When does making another builder pay?](../web/result/2026-12-14-recursive-production.md)
- Next example: [Two sites and three](two-sites-and-three.md)
