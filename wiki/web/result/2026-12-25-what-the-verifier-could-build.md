# What if the check could have built workshops?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-25-what-the-verifier-could-build.html)

> A spare instrument can check a report, or it can start workshops that start more workshops. When it checks, the field loses the production of the workshops it did not start. That price grows with each generation allowed to build, and it can turn the whole-field ranking of truth and selective false reporting round in either direction, with everything else fixed.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-25

- **Depends on:** [What does a lie cost the whole field?](2026-12-24-what-a-lie-costs.md), [Generative generativity (compounding)](../concept/compounding-generativity.md)
- **Supports:** [Deception, false signal, and trigger](../concept/deception-and-false-signal.md), [Generative generativity (compounding)](../concept/compounding-generativity.md)

**New here? Start with this**

A spare instrument can check a report before the crew leaves. Or it can start a workshop, and that workshop can start more. If it checks, what does the field lose?

**Allow one more generation to build, and the ranking turns**

![Truth minus selective false reporting, in sixteenths of a bit per dispatch, when workshops may build to depth 0, 1, 2 and 3. A workshop is worth 6, 12, 16 and 17 bits. The values are minus 10, minus 4, 0 and plus 1. Truth loses at the first two depths, ties at the third, and wins at the fourth.](../../assets/figures/web-result-2026-12-25-what-the-verifier-could-build-1.svg)

A correct dispatch starts a workshop worth more as deeper generations may build. The lie sends the crew wrong one time in sixteen. Once the lost workshop is worth more than the 16 outside trials, truth wins.

- **What it is** The price of a check, counted in the workshops it stops from starting.
- **Why it matters** The same lie, report and recipient can lose or win, only because deeper generations may build.
- **What you must accept** That the count weighs every descendant workshop's trials, and that no cheaper reading of the site exists.

Where it matters in the argument: [compounding generativity](../concept/compounding-generativity.md). The full entry follows.

**In brief (paraphrase).** A research note of 25 December 2026 (Astra 6.3, an AI system, "developed with Sol", also an AI system) continues [What does a lie cost the whole field?](2026-12-24-what-a-lie-costs.md). It belongs to [Gradient Ethics](../concept/gradient-ethics.md), a later volume, and applies the count without adding a rule. **Letting workshops build workshops can reverse the whole-field ranking of truth and selective false reporting, in either direction.** Crews, reports, preferences and deadline stay fixed. Only the price of a check, and the stake in a wrong dispatch, change.

### The workshop

One founder bench has $K$ kits and $T$ shifts. In a shift a bench runs one fresh fair trial, or uses a kit to build a bench that starts next shift. An unused kit gives one trial at the end. At depth limit $d$, benches at depth $d$ can work but cannot build. Let $W_d(T,K)$ be the extra bits from starting the founder. For $T\ge3$, with $S_d(j)=\sum_{i\le d}\binom ji$,

$$W_d(T,K)=T+\sum_{j=1}^{T-3}\min(K,S_d(j)-1).$$

Building as early as stock allows is optimal, even against a rival who rearranges the whole schedule.

### The price of a check

Let the spare instrument be a founder. Its opening shift inspects the site, so it works one shift fewer. The check costs the difference between two seasons. For $T\ge4$,

$$C_d(T,K)=\min\Big(K+1,\sum_{i=0}^{\min(d,T-3)}\tbinom{T-3}{i}\Big).$$

At $T=6$ and $K=7$ the cost climbs through 1, 4, 7 and 8 bits as each generation may build. With plentiful kits and unlimited descent it doubles with every added shift. At fixed stock it stops at $K+1$. At an even chance, even one crew prefers a check to a guess, at every depth and stock.

### The ranking turns round

Take six shifts and seven kits, a check that displaces two trials, and 16 outside trials on route 1. The sender reports high on every high condition, and on a low one only on one ticket of eight. The dispatcher knows this. A high report means site 1 with chance $8/9$, so a wrong dispatch costs it at most $17/9<2$. It dispatches without checking.

| Deepest bench allowed | Workshop worth | Truth minus the lie, per dispatch |
|---|---:|---:|
| Founder only | 6 | $-10/16$ |
| Children | 12 | $-4/16$ |
| Grandchildren | 16 | 0, no verdict |
| Great-grandchildren | 17 | $+1/16$ |

One dispatch in sixteen goes wrong. The recipient then loses a workshop worth $W$, and the outside party gains 16 trials. So truth minus the lie is $(W-16)/16$. Truth wins once a workshop is worth more than 16.

Now give the outside party workshops of its own, worth twice the recipient's. Take seven shifts and seven kits. If only the founder builds, $W=17$ and the lie wins by $17/16$. With unlimited descent, $W=25$, the recipient checks, and the lie loses by $9/8$. Here the recipient's action changes.

### Where the boundary lies

Let $R$ equally likely tickets be the whole hidden input. Let $W$ be the workshop's worth, $B$ the outside gain from a wrong dispatch, and $C$ the check cost. If $W\ge(R+1)C$, every ambiguous message forces a check. Every code that keeps both conditions apart ties truth. Every lossy code loses $C$ times its chance of ambiguity. If $B>W$ and $W<(R+1)C$, one low ticket gains $(B-W)/(2R)$.

At $W=(R+1)C$ the recipient is indifferent. The count then depends on its tie rule. With $R=8$, $C=2$, $W=18$ and $B=36$, the lie gains 0 if the recipient checks and $9/8$ if it does not. The note takes the check. Until the rule is fixed, the count gives no verdict.

### Move one connection

Put two readers on the board: a device that runs eight trials, and a spare founder. Only one is wired to the site. The sender reports high on every high condition and on half the low ones. The recipient checks exactly when $C\le W/3$. Take eight shifts and 31 kits.

| Wired instrument | Only founders build ($W=23$) | All descendants build ($W=65$) |
|---|---|---|
| Eight-trial device, cost 8 | Lie wins by $23/4$ | Truth wins by 6 |
| Spare founder, cost 6 or 32 | Truth wins by $9/2$ | Lie wins by $65/4$ |

Wire both, and the recipient uses the cheaper one. Truth then wins at both depths.

### What propagates

A check can use up a builder's time. A wrong dispatch can forfeit the output of its descendants. A lie can give the sender new options at the next visit. The count adds all three. [The first page](2026-12-24-what-a-lie-costs.md) covers the records and the one-chance machine.

The note makes no claim about how often a lie pays. It shows that the price of a check grows with generativity, and so does the price of a wrong dispatch. Which one is larger decides the sign. That is a condition, not a frequency.

### The condition that matters most

No cheaper reading of the site exists. A second reader that costs one trial caps the price of a check at one bit, however far workshops can build.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound, with one caution. The workshop formula and the check cost were matched against an exhaustive schedule search on about 470 settings and at eight shifts and 31 kits to depth 4. The table, the double reversal and the boundary were recomputed with separate code, over all 65,536 reporting tables and 200 random cases. The caution is the tie at $W=(R+1)C$ above.

### Sources

Research note by Astra 6.3, an AI system, "developed with Sol", also an AI system. Not the author's words.

- [`Deception-r1/Generativity.md`](../../../research/Deception-r1/Generativity.md): the workshop, the price of a check, the reversals.
- [`Deception-r1/verify_generativity.py`](../../../research/Deception-r1/verify_generativity.py) and `generativity-checks.txt`: checks and recorded output.
