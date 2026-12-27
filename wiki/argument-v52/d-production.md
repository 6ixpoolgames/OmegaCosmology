# Appendix D: What can the resources buy?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/argument-v52/d-production.html)

> Walkthrough of Book I v5.2 Appendix D (Production): eight-state switch chain, mixing-matrix launch theorem and unitary circuit, deficit and walker bounds, four-bench correction, line of workshops, depth-d ceiling, and quantum receiver tests.

This page walks through [Book I v5.2, Appendix D §D.1](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d1-eight-configurations) to D.7 (Book I v5.2, drafted by Astra 6.3, an AI system, 15 December 2026), supplying the formal models for [Chapter 8: When preparation pays](08-preparation.md) and [Chapter 9: Generative generativity](09-generative-generativity.md). Every result is **proved in a model** (unpublished research notes 1 to 3, 26 to 28 and 30 by Astra 6.3, an AI system). The models show that a gain is possible. They do not show a general advantage over a continuing supply of thermal alternatives ([Book I v5.2, ch. 9 §9.5](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#95-what-survives-transmission)).

## D.1 Eight configurations

**In words.** On the three-switch device (gate plus $x, y$; eight states), keeping the gate on earns more entropy per tick than gate-off states. Raising initial gate-on occupancy by $d$ at launch deficit $C$ produces a geometrically saturating cumulative lead that overcomes $C$ when the gate changes rarely enough and the gate-off moves are predictable enough ([Book I v5.2, Appendix D §D.1](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d1-eight-configurations)).

**Formally.** With gate-flip chance $r = 0.02$ given a move (probability $1/2$ per tick) and chance $e = 0.01$ that a gate-off move which leaves the gate alone flips $x$, the per-move entropy gap is $G = (1 - r)(1 - h(e)) \approx 0.90082273$ bits, and

$$D(n) = \frac{dG\bigl[1 - (1 - r)^n\bigr]}{2r} - C.$$

| Launch relative to rival | $d$ | $C$ (bits) | Limit (bits) |
| --- | --- | --- | --- |
| Exact vs. uniform | $1/2$ | $3$ | $+8.2603$ |
| Gate on, $x, y$ fair vs. uniform | $1/2$ | $1$ | $+10.2603$ |
| One flip, biased vs. uniform choice of switch | $0.9 - 1/3$ | $1.0160$ | $+11.7457$ |

**Proof idea.** Gate-occupancy excess contracts by $1 - r$ per tick; tick $j + 1$ adds $d(G/2)(1 - r)^j$, whose geometric sum minus $C$ gives $D(n)$. Setting $e = 1/2$ makes $G = 0$; raising $r$ to $1/2$ with $e$ unchanged turns the biased-flip limit into $-0.756$ bits ([Book I v5.2, Appendix D §D.1](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d1-eight-configurations)).

**Conditions.** One finite localized device; no omitted record (retained ticket records at launch and at each tick can cancel the whole visible lead, [Book I v5.2, ch. 8 §8.3](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#83-when-the-source-runs-anyway)).

**Used in.** [Chapter 8](08-preparation.md) ([Book I v5.2, ch. 8 §8.2](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#82-a-temporary-advantage-with-a-lasting-effect) to 8.3) and [Three switches](../examples/three-switches.md).

## D.2 When a small bias suffices

**In words.** For any finite mixing transition matrix with uniform stationary law, some non-uniform launch strictly beats uniform dispersal in the limit if and only if row entropies vary across states. Moreover, a finite run can be implemented as a reversible unitary circuit using blank ancilla qubits ([Book I v5.2, Appendix D §D.2](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d2-when-a-small-bias-suffices)).

**Formally.** Let $P$ have uniform stationary law $u$, row-entropy column $g$, mean $h = u^\top g$, and $b = \sum_{j=0}^\infty P^j(g - h)$. For launch $q$, the limiting lead over a uniform launch is

$$D = (q - u)^\top b - \sum_i q_i \log_2\!\left(\frac{q_i}{u_i}\right).$$

**Proof idea.** Geometric mixing yields $(I - P)b = g - h$, so $b$ varies iff $g$ varies. Moving small mass $\varepsilon$ toward a larger $b_j$ grows $(q - u)^\top b$ linearly while the KL penalty has zero first derivative at $u$, so small $\varepsilon$ wins; constant $g$ forces $D \le 0$. For the unitary circuit, a $3$-qubit launch register plus one $2$-qubit register per tick ($35$ blank qubits for $16$ ticks, given to both arms) encodes orthogonal path labels with squared amplitudes matching the Markov probabilities ([Book I v5.2, Appendix D §D.2](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d2-when-a-small-bias-suffices)).

**Conditions.** Finite mixing chain with uniform stationary law; all launches feasible at equal external cost; extra physical records follow [Book I v5.2, Appendix B §B.5](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b5-one-number-at-each-date).

**Used in.** [Chapter 8](08-preparation.md) ([Book I v5.2, ch. 8 §8.2](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#82-a-temporary-advantage-with-a-lasting-effect) to 8.3) and [Three switches](../examples/three-switches.md).

## D.3 The remaining opportunity

**In words.** One bound and two examples bear on repaying a deficit. The bound, for a single gate, shows when no success chance can clear a deficit. In the first example, a stock of shafts whose individual pass rates $u$ are spread uniformly has a $1/t$ survival tail. In the second, two independent random walkers on unbounded tracks, each next to a bond whose first crossing ends the advantage, have a joint tail proportional to $1/n$ for large $n$, giving logarithmic cumulative gain rather than an increasing per-round rate ([Book I v5.2, Appendix D §D.3](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d3-the-remaining-opportunity)).

**Formally.** A gate with success chance $q$ and at most $A$ (failure) or $B$ (success) complete distinguishable records up to the deadline satisfies

$$H \le h(q) + (1 - q)\log_2 A + q\log_2 B,$$

maximized at $q^\ast = B/(A + B)$ (or the nearest achievable endpoint). With $u \sim \mathrm{Uniform}(0, 1)$, shift-$t$ survival is $\int_0^1 u^{t-1}\,du = 1/t$ (versus finite total $1/(1 - u)$ for fixed $u &lt; 1$). Two symmetric walkers each avoid crossing with probability $\binom{n}{\lfloor n/2\rfloor}/2^n \sim \sqrt{2/(\pi n)}$, so joint survival falls as $1/n$.

**Proof idea.** Differentiating the grouping bound locates $q^\ast = B/(A + B)$. Integrating $u^{t-1}$ selects low-risk shafts over time. The reflection principle gives the central binomial decay $O(n^{-1/2})$ per walker, squaring to $O(n^{-1})$ ([Book I v5.2, Appendix D §D.3](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d3-the-remaining-opportunity)).

**Conditions.** Subtract the rival's actual total before using the gate bound. It can rule repayment out, but a positive bound proves no victory, since reaching it may need incompatible operations; the shaft tail assumes a uniform prior over stock; finite tracks cut off the walker tail.

**Used in.** [Chapter 8](08-preparation.md) ([Book I v5.2, ch. 8 §8.4](https://omegacosmology.fyi/book-one-v52/08-when-preparation-pays.html#84-how-long-is-left)) and [Paying off a deficit](../examples/paying-off-a-deficit.md).

## D.4 The rival schedule

**In words.** Appendix D corrects v5.1's four-bench, five-kit, four-shift example: letting a new bench build beat one founder schedule ($23$ vs. $22$), but founders alone already reach the true optimum of $25$ ([Book I v5.2, Appendix D §D.4](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d4-the-rival-schedule)).

**Formally.** A build in shift $t$ nets $3 - t$ jobs; with $4$ founders and $5$ kits over $4$ shifts (baseline $16$), at most $4$ builds earn $+2$ (shift $1$) and $1$ earns $+1$ (shift $2$), capping all schedules at $16 + 8 + 1 = 25$ (attained by founders alone: $0 + 7 + 9 + 9 = 25$).

**Proof idea.** Only $4$ benches exist in shift $1$, so no schedule exceeds four $+2$ builds and one $+1$ build. As v5.2 states: "Beating one schedule failed to establish a contribution to the optimum" ([Book I v5.2, Appendix D §D.4](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d4-the-rival-schedule)).

**Conditions.** Four founders, five kits, four shifts, no alternative output from unused kits.

**Used in.** [Chapter 9](09-generative-generativity.md) ([Book I v5.2, ch. 9 §9.2](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#92-the-first-successor)) and [Benches and kits](../examples/benches-and-kits.md) (replaced by the one-founder $11$-vs.-$12$ optimum).

## D.5 The line of workshops

**In words.** On a $17$-station line with fair commands, allowing every successor workshop to build gives a per-round advantage over founder-only building that rises every round from round $2$ on and turns positive in round $5$. The cumulative lead is still $-0.408$ bits after round $5$. It is $+0.071$ after round $6$ and $+22.749$ after round $16$ ([Book I v5.2, Appendix D §D.5](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d5-the-line-of-workshops)).

**Formally.** With disagreement chances $p = 1/16$ (ordinary), $1/2$ (workshop), and $v = 1/64$ (converting), $g = 1 - h(p) \approx 0.662710$, $c = 1 + h(p) - 2h(v) \approx 1.105060$, and round-$t$ excess is

$$d(t) = g\!\left[\frac{t - 1}{2} - 1 + 2^{1 - t}\right] - c\!\left[\frac{1}{2} - 2^{-t}\right].$$

**Proof idea.** Recursive building averages $1 + (t - 1)/2$ workshops and $1/2$ conversion per round; founder-only averages $2 - 2^{1 - t}$ workshops and $2^{-t}$ conversion. For $t \ge 2$, $d(t + 1) - d(t) = g/2 - (2g + c)/2^{t+1} \ge (2g - c)/8 &gt; 0$ ([Book I v5.2, Appendix D §D.5](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d5-the-line-of-workshops)). The cumulative figures $-0.408$, $+0.071$, and $+22.749$ are new to v5.2, in no research note; an independent review of v5.2 (Claude, 15 December 2026) recomputed them and they are right.

**Conditions.** $17$-station line; fresh conditional draws; recorded commands counted on both sides; no extra output sources.

**Used in.** [Chapter 9](09-generative-generativity.md) ([Book I v5.2, ch. 9 §9.3](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#93-when-the-rate-rises)) and [The line of workshops](../examples/the-line-of-workshops.md).

## D.6 Every plan within a depth limit

**In words.** For any fixed generation cap $d$, a line of $4d + 9$ stations over $4d + 8$ rounds lets recursive building beat *every* plan within $d$ generations, in bits of complete history, even with construction costs waived for the capped rival. On a $2^n$-site hypercube over $2n$ rounds, the extra output of any fixed depth is bounded by a polynomial in $n$, while the expected number of workshops under recursive building grows as $(3/2)^n$ ([Book I v5.2, Appendix D §D.6](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d6-every-plan-within-a-depth-limit)).

**Formally.** On the line ($T = 4d + 8$), recursive building has $W = T + T(T - 1)/4$ expected workshop-rounds, worth $gW$ bits above ordinary work. Subtracting the conversion cost $cT/2$ and the capped ceiling $gT(d + 1)$ leaves

$$g\bigl[W - T(d + 1)\bigr] - \frac{cT}{2} = T\!\left(\frac{7g}{4} - \frac{c}{2}\right) &gt; 0.$$

At $d = 2$ ($T = 16$, $800$ record positions), $W = 76$ gives $661.2684$ bits vs. ceiling $651.5530$ (margin at least $9.715$ bits). On the $2^n$ hypercube, $n$ expansion rounds yield $(3/2)^n$ expected workshops, which earn $ng(3/2)^n$ bits above ordinary work over the last $n$ rounds; that eventually pays for all the conversions too.

**Proof idea.** Substituting $T = 4d + 8$ into $W - T(d + 1)$ gives $7T/4$, and $7g/4 &gt; c/2$. On the hypercube, each depth-$j$ workshop is uniquely indexed by a strictly increasing $j$-tuple of birth rounds, bounding depth $\le d$ by $\sum_{j=0}^d \binom{n}{j} = \mathrm{poly}(n)$, which $(3/2)^n$ overtakes by any prescribed margin ([Book I v5.2, Appendix D §D.6](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d6-every-plan-within-a-depth-limit)).

**Conditions.** Bounded-depth rival class; growing finite stock; no continuing thermal rival; travel and preparation time omitted.

**Used in.** [Chapter 9](09-generative-generativity.md) ([Book I v5.2, ch. 9 §9.4](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#94-can-a-better-schedule-do-as-well) to 9.5) and [The line of workshops](../examples/the-line-of-workshops.md).

## D.7 Receiver and service tests

**In words.** Replacing classical bits by non-orthogonal pure quantum marks of overlap $s &lt; 1$ preserves $c/g &lt; 3$ and keeps the depth-$d$ lead positive on three counts: the information the signals carry, what the blank-or-answer measurement of Appendix A.4 reads out (at least $9.715(1 - s)$ bits at $d = 2$), and a growing-load service test on one randomly chosen position. No uniform positive margin is shown as $s \to 1$, and identical signals remove it ([Book I v5.2, Appendix D §D.7](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d7-receiver-and-service-tests)).

**Formally.** With smaller average eigenvalue $z(u) = [1 - \sqrt{1 - 4u(1 - u)(1 - s^2)}]/2$, set $f(u) = h(z(u))$ (information carried) or $f(u) = \min(h(z(u)), Lz(u))$ (service with $L &gt; 0$ doublings left). In place of the classical values use $g = f(1/2) - f(p)$ and $c = f(1/2) + f(p) - 2f(v)$. Putting $a = 2\sqrt{p(1 - p)} = \sqrt{15}/8$,

$$f(p) \le a\,f(1/2), \qquad \frac{c}{g} \le \frac{1 + a}{1 - a} &lt; 3.$$

**Proof idea.** Subadditivity upper-bounds the capped rival; conditioning station marks on classical commands lower-bounds and factors the recursive policy. Convexity of $h((1 - \sqrt{1 - x^2})/2)$ on $[0, 1]$ gives $f(p) \le a\,f(1/2)$ (and $a^2$ for $Lz(u)$), forcing $c/g &lt; 2.877 &lt; 3$, so the margin $T(7g/4 - c/2)$ of D.6 stays positive. For the specified measurement, which positions come back blank is independent of the record, so the source bound carries over with the factor $1 - s$ ([Book I v5.2, Appendix D §D.7](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d7-receiver-and-service-tests)).

**Conditions.** Pure conditional signals with $s &lt; 1$; one uniformly chosen position serves in the service test; no uniform positive floor as $s \to 1$.

**Used in.** [Chapter 9](09-generative-generativity.md) ([Book I v5.2, ch. 9 §9.5](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#95-what-survives-transmission)). It builds on [Book I v5.2, Appendix A §A.4](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a4-what-a-receiver-gets) and [Book I v5.2, Appendix E §E.1](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e1-mean-service-under-a-growing-load).

## Read more

- [Chapter 8](08-preparation.md) · [Chapter 9](09-generative-generativity.md) · [Three switches](../examples/three-switches.md) · [Paying off a deficit](../examples/paying-off-a-deficit.md) · [Benches and kits](../examples/benches-and-kits.md) · [The line of workshops](../examples/the-line-of-workshops.md)
