# What does excision cost if everything can come back?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-return-and-excision.html)

> With every configuration recurring almost surely, protecting a founder can still win or lose by a margin that depends on how far its successors can pass on capacity, a delay costs exactly the sum of its tail probabilities times the later gains, and a permanently restricted access costs a positive rate forever.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [When better recovery earns fewer bits](2026-12-14-recovery-and-policy.md), [Seventeen stations and sixteen rounds](2026-12-14-local-generativity.md)
- **Needed by:** [What does it cost to keep a rival from returning?](2026-12-14-singleton-and-renewal.md), [Can losing one missed correction cost the power to correct again?](2026-12-26-one-missed-correction.md), [When does work create a dependence on its maker?](2026-12-26-work-that-needs-its-maker.md)
- **Supports:** [Excision and excisive policy](../concept/excision.md), [Recoverability and non-erasure](../concept/recoverability.md)

**In brief (paraphrase).** Research note 33 asks what it costs to lose a founder, or to have its routes restricted, when every arrangement of working and idle stations can come back. It keeps three questions apart: which configurations are possible, how likely they are to be available when needed, and how many additional distinctions the whole apparatus generates because of the difference, net of what the same resources do elsewhere. Possible return does not make the loss free. Whether protecting the original wins depends on whether its successors can make further successors, and the same ability can make replacement cheap enough to reverse the choice. **The models are finite and the productive gain is an input, so this is a result about how lushness accounts for loss and restriction. It makes no claim about how the thesis ranks excision, and none about ethical weight.**

### A delay and the last round of growth

Let $D$ be the number of complete rounds lost before an equivalent capability is available, and $V(n)$ the best additional joint history entropy it can deliver with $n$ rounds left, with $g_j=V(j)-V(j-1)$. If a return leaves the same productive state with a shorter lease and the return is observable in time, the shortfall against immediate access is exactly

$$V(T)-\mathbb E\,V\big((T-D)_+\big)=\sum_{t=0}^{T-1}\Pr(D>t)\,g_{T-t}.$$

For two return laws, A's advantage is $\sum_t[\Pr(D_A\le t)-\Pr(D_B\le t)]\,g_{T-t}$, plus any difference in the rest of the account. If $g_n\to g$ and the mean wait is finite, the first gap tends to $g\,\mathbb E D$. A fixed batch of work that can all be caught up has $g=0$; continuing production can leave a permanent offset. An unlimited horizon alone does not imply eventual return: if the chance of a first return on attempt $t$ is at most $2^{-t-1}$, the probability of ever returning is at most $1/2$.

### Worked example 1: a line with paid construction

One initial stock protects a threatened founder or is released to another project. The founder is active with probability $3/4$ if protected and $1/4$ if released; the test contributes the same binary entropy either way. Every station gives a four-way result each round. Ordinary operation, with probabilities $(1/2,1/4,1/8,1/8)$, is worth $7/4$ bits; productive operation, with four equal chances, is worth 2 bits, so $g=1/4$. Release gets a one-bit head start $C=1$ from a separate project. On a line of $M$ sites, a lost founder is restored by a fair opportunity each round and a ready site can convert its right neighbour at the cost of a productive round. The net advantage of protection is

$$H_{\rm protect}-H_{\rm release}=\frac g2\Big[A(T)+\sum_{j=1}^{M-1}A(T-j-1)\Big]-1,\qquad A(n)=2(1-2^{-\max(n,0)}).$$

| Eight sites | Gap in probability of founder availability | Net protection advantage, bits |
|---:|---:|---:|
| 5 rounds | 0.015625 | -0.226563 |
| 6 rounds | 0.007813 | +0.011719 |
| 8 rounds | 0.001953 | +0.502930 |
| 16 rounds | 0.00000763 | +0.998058 |
| Limit | 0 | +1 |

Both plans recover almost surely; protection saves one round on average. The gross gain approaches $Mg$: one expected round saved at the founder eventually saves one productive round at every site. The formula for the best programme matched backward induction in 1,280 comparisons.

### Worked example 2: a ring where every pattern recurs

Put $M$ sites on a ring. Each round each site draws a fresh start (probability $r$) and an inheritance block (probability $d$). A site is active if it has a fresh start, or inheritance is unblocked and it or a neighbour was active before. For $0<r,d<1$ every pattern has positive probability from every pattern, so every finite sequence recurs almost surely under both choices. With $K_T$ the expected number of additional active station-rounds from starting the original active,

$$H_{\rm protect}(T)-H_{\rm release}(T)=\frac{K_T}{8}-1,\qquad K_T\le 1+\frac{3(1-d)(1-r)}{r}.$$

That bound is the ceiling on the marginal influence of one launch, uniform in ring size and horizon. It is not a ceiling on what the whole system can generate. For five sites:

| $r$ | $d$ | Who transmits | 4 rounds | 16 rounds | Limit |
|---:|---:|---|---:|---:|---:|
| 1/16 | 3/8 | Nobody | -0.734 | -0.698 | -0.698 |
| 1/16 | 3/8 | Only the original | -0.398 | -0.212 | -0.211 |
| 1/16 | 3/8 | Every active site | -0.226 | +0.305 | +0.318 |
| 1/8 | 3/8 | Every active site | -0.380 | -0.249 | -0.249 |
| 5/32 | 1/8 | Only the original | -0.259 | +0.104 | +0.113 |
| 5/32 | 1/8 | Every active site | -0.213 | -0.120 | -0.120 |

At $r=1/16$, $d=3/8$ the ability to pass on capacity changes the decision: protection first wins at six rounds with all links. At $d=3/8$ the limiting crossover lies between $r=0.087396$ and $0.087397$. The last two rows show the opposite effect: letting every site transmit raises production under both policies and lowers the marginal case for this founder, because replacements gain from the extra contacts.

### Worked example 3: a policy that keeps restricting access

Start both rings idle. Each site draws a permission to receive activity from a neighbour with probability $a$, whether or not it matters. A launch switch fixes $a_-=1/4$ or $a_+=3/4$; both have the same permission entropy $h_2(1/4)=h_2(3/4)$, and neither blocks any finite pattern, so every finite sequence recurs under both. The restrictive setting gets the same one-bit head start. For $M\ge3$ and $T\ge2$,

$$H_+(T)-H_-(T)\ \ge\ -C+(T-2)\,M g\,r(1-r)^2d(1-d)(a_+-a_-).$$

For the five-site ring with $r=1/16$, $d=3/8$ the proof guarantees at least 0.0080466 additional bits per round. Solving the 32-state system gives a limiting advantage of **0.315080 bits per round**. The permissive policy first overcomes the one-bit head start at nine rounds and leads by 2.244700 bits at sixteen. A permanent difference in access can therefore cost a positive rate forever even though every finite pattern remains reachable, whereas one loss under a recovering law has a finite cost.

### Limits

**From the note.** The examples use conditional laws on a prepared apparatus, with an explicit advantage of an active site over a productive baseline. If the two output laws earn equal conditional entropy the production term vanishes, and if work displaces a richer process it reverses. Nothing establishes a general advantage of civilisation over a thermal background. A hidden supply of fair tickets driving a deterministic decoder would need a new count, and an independent new source of randomness under the permissive policy would need a different comparison. No bonus for identity, speed, complexity or survival is added. A particular identity can end while an operational replacement remains possible ([note 32](2026-12-14-last-bearer-and-last-route.md)). The limiting comparisons use differences of finite-horizon counts, not infinite entropies.

**Interpretation (compiler).** The model's losses are a recorded test and a permission rule. Only the third example is close to an *excisive policy* in the Nexus sense, which removes the routes by which variety could regrow; the first two are about losing and regaining a founder. The headline's "every arrangement can recur" is a property of the ring; the line restores the founder and keeps it.

**Note, 26 Dec 2026 (compiler).** Getting the fact back is not getting the power to act back. In one model, a replacement that learns the missing bit one tick later still has over a 10% chance of never regaining contact ([one missed correction](2026-12-26-one-missed-correction.md)). Where a timely exact substitute exists, the loss is capped at one launch ([when copies are cheap](2026-12-26-when-copies-are-cheap.md)).

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library, exact fractions, no writes) and run in a clean folder; it matches `checks.txt`, including the 1,280 line comparisons. An independent forward enumeration of the five-site ring over all 32 states reproduced the all-links row: -0.225651 at 4 rounds, first win at 6, +0.305108 at 16.

- The delay identity, the line formula, the decomposition into $K_T$, the ancestor formula and the uniform bound were re-derived by hand and agree. The ceiling at $r=1/16$, $d=3/8$ is 29.125; the limiting $K$ is about 10.5.
- Signs depend on the inputs $g=1/4$, $C=1$ and the loss probabilities $3/4$ and $1/4$, and on ring size five (line size eight). The note states these but not next to each table.
- The restricted-access bound needs $M\ge3$ and a coupling of the permission draws; both are in the note.
- The title says "excision"; see the compiler's interpretation above.

### Waiting on the author

1. Which losses count as an *excisive policy* for the cost calculation: a founder lost by chance, a founder removed by a controller, or a permanent restriction of the routes by which activity can regrow?
2. Should the cost of delay and of restricted access, as lushness counts them, be read as the ethical cost of excision, or only as a measure of what is lost in breadth?

### Sources

Research note 33 by Astra 6.3 (an AI system). These are not the author's words.

- [`Return-and-Excision-r1/Return_and_excision.md`](../../../research/Return-and-Excision-r1/Return_and_excision.md): the identities, the three models and the bounds.
- [`Return-and-Excision-r1/checks.txt`](../../../research/Return-and-Excision-r1/checks.txt): the exact checks.
