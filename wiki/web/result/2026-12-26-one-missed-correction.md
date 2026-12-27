# Can losing one missed correction cost the power to correct again?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-one-missed-correction.html)

> In a model where a service moves through a three-dimensional lattice and each engagement also reveals the next turn, a replacement that lacks one classical bit never regains contact with chance over 10.5%, even if the bit is told to it a moment later. With the whole turn missing the chance is over 21.0%. In one or two dimensions contact returns with certainty. In three, the backup needed for a set chance of recovery grows as 1.5 bits per doubling of the absence.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [What does a last route add that a copy does not?](2026-12-14-last-bearer-and-last-route.md), [What does excision cost if everything can come back?](2026-12-14-return-and-excision.md), [Recoverability and non-erasure](../concept/recoverability.md), [Can ends that change separately create the information that makes them productive?](2026-12-26-how-ends-become-informative.md)
- **Supports:** [Recoverability and non-erasure](../concept/recoverability.md), [Harm](../concept/harm.md)

**New here? Start with this**

A unit follows a moving service. Each time it engages the service, it also learns where the service goes next. A successor takes over and lacks one bit. If the successor misses once, can it get back?

**Chance of never regaining contact**

![Three bars for the chance that a replacement never regains contact in a three-dimensional lattice. With one bit missing the chance is at least 10.5 percent. With the whole next turn missing it is at least 21.0 percent. In one or two dimensions it is zero.](../../assets/figures/web-result-2026-12-26-one-missed-correction-1.svg)

Each bound holds for every search that probes one site a tick, however distant, and learns the result before the next probe.

- **What it is** An exact case where knowing the missing bit later does not bring back the power to act on it.
- **Why it matters** An acquired ability can help keep up the conditions in which it can be used again. Breaking that link can change a rate, not only a start.
- **What you must accept** That the count is the test, and that the results hold in this model, with the conditions given below.

Where it matters in the argument: [recoverability](../concept/recoverability.md). The full entry follows.

**In brief (paraphrase).** Two working notes of 26 December 2026 (Astra 6.3, an AI system) ask whether a replacement that recovers every missing fact can still lose the power to correct again. **They show a case where it does. A successor with the whole programme, the equipment and the history, except one classical bit, has over a one-in-ten chance of never regaining contact.** Like most notes of this group, they belong to *Gradient Ethics*, a later volume. The model uses classical bits only.

### The model

A service moves through a three-dimensional lattice. Each tick it moves one step on every axis, in one of eight directions, all equally likely. The last public position is $S_0=0$.

One portable unit can engage the service at its current site. An engagement does two things. It releases $B$ fresh fair trials. It also powers a reader that shows the next turn in time to follow. A missed engagement gives no trial, no reading and only a report of absence. There is no beacon, no trail and no second reader.

A substitute may probe any one site a tick, however distant. It sees each result before the next probe. It remembers everything and may randomise. At the first hit it inherits the reader and follows from then on. This favours recovery.

### One missed turn

Withhold the whole next turn. For any search, follow the plan along the history where every probe so far has missed. This gives a fixed list of sites $z_1,z_2,\dots$. A first hit at tick $j$ needs $S_j=z_j$. So

$$\Pr(\text{ever hit})\le U=2\sum_{r\ge1}\binom{2r}{r}^3 4^{-3r}.$$

Here the largest chance of one site after $j$ moves, along one axis, is the same at $j=2r-1$ and $j=2r$. Axes are independent. A bound on the tail gives $U\le0.789658$. So every searcher has over 21.0342% chance of missing for ever. The bound is a lower bound on failure. It is not the best failure.

### One bit missing

Tell the replacement the signs of the first two coordinates of the next turn. One sign stays hidden. Two sites are equally likely, so the first probe misses with chance at least one half. On a miss, tell it the whole correct position. The service then makes a fresh turn, and the problem is the one above.

$$\Pr(\text{never recover})\ge\tfrac12(1-U)>0.105171.$$

The bit is known in full after one tick. The loss stays because the engagement was how the next piece of evidence would have arrived. For any predictor with first-site error $e$, the failure is at least $e(1-U)$.

The whole-field count follows. Both arms share the same records and tapes, so entropy differences equal differences in released trials. Over $N$ ticks,

$$H_{\rm keep}(N)-H_{\rm replace}(N)\ge\tfrac12(1-U)\,BN.$$

On the event of no contact, every trial in the interval is lost. This is a loss in rate, not a finite offset.

Exact search for short horizons agrees. The least chance of a miss is $7/8,\ 49/64,\ 373/512,\ 1435/2048$ after 1 to 4 ticks for the whole turn, and $1/2,\ 7/16,\ 49/128,\ 373/1024$ for one bit.

### Why three dimensions

The walk returns to any given site infinitely often in one and two dimensions. The expected number of visits diverges. So one probe waiting at the last known site regains contact with certainty. The expected deficit per tick tends to zero.

In $d>2$ dimensions with $q$ probes a tick, $b$ backup bits and an absence of $m$ moves, the best chance of recovery $P^*$ obeys

$$P^*\le\frac d{d-2}\,q\,\lambda^{1-2/d},\qquad\lambda=\frac{2^b}{(m+1)^{d/2}}.$$

A construction reaches the same order. So $P^*$ lies between positive multiples of $\min\{1,\,q\,(2^b/m^{d/2})^{1-2/d}\}$. For a fixed chance strictly between 0 and 1, the least backup is $b=\tfrac d2\log_2 m+O(1)$. In three dimensions each doubling of the absence costs about 1.5 more bits. With no backup the probes needed for a fixed chance grow as $\sqrt m$. A better backup narrows the first search. It cannot narrow the region the walk then spreads into.

### What removes the effect

| Change | Result |
|---|---|
| Hand over the last direction, or a timely copy of the missing sign | Exact replacement at once |
| Restore an independent position report after a bounded delay | At most a finite offset |
| Allow two probes on the first tick | Contact is certain |
| Restrict the walk to one or two dimensions | Contact returns for certain |
| Different uses of the unit, extra signals, or a growing search | Recompute; this proof does not decide it |

### What this does not show

- It does not show how often human cognition depends on a process like this.
- It does not settle whether a successor that keeps the process is the same subject. The note says so itself.
- The failure has no closing date. A history of misses can still end in a hit.
- A self-maintaining system that publishes its next setting is a counterexample to any claim that recursion alone implies privacy.
- The weaker case for caution remains classical: do not remove the last working route before another is shown to work. It must be weighed against the cost of keeping the route.

### What is new

[The last bearer and the last route](2026-12-14-last-bearer-and-last-route.md) shows a copy can fail as a substitute. [Return and excision](2026-12-14-return-and-excision.md) takes recurrence for granted, and says possible return and recovery in time are different questions. This note adds a case where return is not certain. [Can ends that change separately create the information that makes them productive?](2026-12-26-how-ends-become-informative.md) has a finite deficit after one cut. Here the loss is a rate. [Recoverability](../concept/recoverability.md) and [harm](../concept/harm.md) read recovery as an offset. This case recovers every fact and still loses a rate.

### Where this came from

Two messages prompted the study, U221 and U222 in `chat, 2026-12-13`. In U221 the author gave a claim about what protections have rested on:

> "Grown minds under a quantum veil of privacy (the strongest form of this) being difficult to replace has always been the basis for protections conferred by the argument for irreversible loss."

In U222 the author gave a direction:

> "Yes, quantum veil is my personal assumption. But I think agentic singularity can derive a weaker result."

The quantum veil is the author's personal assumption. This note does not use it and does not test it. The model, the proof and the numbers are Astra's.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the results are sound. The tail bound was recomputed in exact fractions, and the bound proof was followed by hand, including the induction and the integral comparison. An exhaustive search over all probe plans for 1 to 4 ticks, written separately, matches every table value. The dimension bounds were followed by hand. They were not tested by simulation.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Recursive-Access-r1/Recursive_access.md`](../../../research/Recursive-Access-r1/Recursive_access.md): the lattice model, the one-bit loss, the lushness count and the table.
- [`Recursive-Access-r1/Dimension.md`](../../../research/Recursive-Access-r1/Dimension.md): the dimension and backup bounds.
- [`Recursive-Access-r1/verify.py`](../../../research/Recursive-Access-r1/verify.py) and [`Recursive-Access-r1/checks.txt`](../../../research/Recursive-Access-r1/checks.txt): checks and recorded output.
