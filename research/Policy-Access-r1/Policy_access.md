# Which policy can still be chosen?

*Omega Cosmology · research note 24 · 14 December 2026*

[Note 23](../Repair-and-Timing-r1/Repair_and_timing.md) exhibited a reversal under conditioning. Its claim about the absence of a maximiser assumed access to a family of contingent plans. Precommitment changes that family. Fix the hardware first.

## A switch that can close

Retain the original random walk with first arrival $N$, the recorded pair and the two operations Early and Build. Each release adds $c=1-h_2(1/4)$ bits. The first member of the pair is a fresh fair bit in either mode. Use these existing bits to drive a second walk from one, independently of the first walk. Its first arrival $M$ ends access to the switch. Count the pair once. Both walks are physically represented in the new model.

The selector may be fixed at launch. Alternatively, if the apparatus supports it, leave a single writable response bit until $S=\min(N,M)$. The opportunity may arrive first, including a tie. Otherwise the switch closes before the opportunity. The response must be set by that instant. It remains fixed thereafter. Early and Build are indivisible operations, with the original timing. No borrowing capacity from the other operation after commitment is allowed.

Every candidate sees the same world up to commitment, apart from its own control records. Allow any causal choice of the response using the available past, including committing earlier. Assume that all extra controls are deterministic functions of records already counted, or have a bounded difference in additional entropy, and cannot anticipate or change the walk, signal law or deadline. The winning rule needs only a physical indication of which event ends the wait.

**Rule F.** If the opportunity arrives while the switch still works, Build. Otherwise commit to Early.

## Why every materially different response loses in this model

Let $I$ denote $N\le M$. In the original notation the burst cost of Build at horizon $T$ is zero unless $T/3<N<T$. It is at most $T$ released ticks. On $I$ this cost has expectation at most $T\Pr(N>T/3,M>T/3)=O(1)$ since each walk survives with probability of order $T^{-1/2}$. The recurrent bonus on any fixed arrived history grows like $\log_2 T$.

A rival using Early on a positive probability of $I$ therefore gives up an unbounded gain. To see this, keep just a positive mass at one fixed arrival date. The total adverse contribution on all of $I$ is bounded as above.

A rival using Build on a positive probability of $M<N$ has done so on some positive mass at a fixed loss date and fixed remaining distance $x>0$. The remaining walk is fresh from $x$. Its first hit after $j$ further steps has probability $x\binom{j}{(j+x)/2}/(j2^j)$ on allowed parities by path reflection. The chance of landing in $T/2<N\le3T/4$ is of order $T^{-1/2}$. On those paths the rival loses at least $T/4$ releases, while its possible gain everywhere is at most logarithmic. This loss also diverges.

Thus F beats every feasible rule that selects a different operation with positive probability. The proof bounds the whole causal class even if only a subset can be built. It requires that F itself is implementable. Equal-response controllers can differ in overhead. With only the two fixed programmes available at launch, Early wins instead. The two apparatuses answer different questions.

## The return on keeping access

Write $b_k=\binom{2k}{k}/4^k$. The probability $N=2k+1$ is $b_k/(2k+2)$ and $\Pr(M\ge2k+1)=b_k$. Hence $\Pr(I)=\sum b_k^2/(2k+2)=2/\pi$. Substitute $b_k=(2/\pi)\int_0^{\pi/2}\sin^{2k}x\,dx$ for one factor and sum the series to obtain $(2/\pi)\int_0^{\pi/2}(1+\cos x)^{-1}\,dx$.

Before costs, F beats Early by $(2c/\pi)\log_2 T+O(1)$ bits. The bounded remainder follows by using $N\le T/6$ for the full logarithmic bonus within a constant and bounding the omitted mass on $I$ by $O(1/T)$. Any bounded setup deficit is eventually recovered.

If choosing flexible hardware commits it to run until $S$, the expected number of charged ticks through $T$ is $(2/\pi)\ln T+O(1)$ by summing the joint survival probabilities. A loss of $d$ actual bits of alternative activity each live tick makes the threshold $d=c/\ln 2$, about 0.27227 bits per tick. Below it F wins against fixed commitment. Above it fixed Early wins. Equality needs the offsets. A controller allowed to cancel the charge at will is another physical policy family.

The observation required here is one binary distinction at the right time. The regulatory alternatives in v4.2 §17.3 and the conditions in Proposition A.13.2 remain relevant. A single controller can implement the distinction if the information reaches it in time. The example supplies no theorem about the number of independent agents required.

All results concern the specified history model. The original spatial supplement does not automatically supply a second walk sensor or writable latch. Their availability in the new apparatus is a premise. The infinite-time result requires growing record capacity. No law of actual cosmology is inferred.

[Check script](check.py) · [Numerical checks](checks.txt)
