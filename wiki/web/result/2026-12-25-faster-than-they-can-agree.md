# Can fresh choices come faster than separated sites can agree on them?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-25-faster-than-they-can-agree.html)

> For two workshops that recede at 0.1c, 110 fresh paired choices give 100 that can be used together and 90 that can still change both sites. Long-run rates fall by 1/(1+b) and (1-b)/(1+b). With equal yields, keeping 95% of the best output needs 72.5% of installations to proceed without waiting. A charter with the same local powers loses nothing.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Does a perfect copy that arrives late cost nothing?](2026-12-25-copy-that-arrives-late.md), [How far can a common decision reach?](2026-12-14-causal-reach.md), [What happens to cooperation when power is unequal?](2026-12-25-when-power-is-unequal.md)
- **Supports:** [Stewardship under capability asymmetry](../concept/stewardship-and-asymmetry.md), [Geometry of access](../concept/geometry-of-access.md)

**New here? Start with this**

Two workshops each move away from a start point at half the speed of light. Each makes a fresh choice every round. How many of those choices can still be used together, or still change the other workshop?

**110 rounds, each site at 0.5c**

![Three bars for 110 rounds of paired choices with each workshop receding at half the speed of light. 110 pairs are generated. 73 can be used together. 36 can still change both sites.](../../assets/figures/web-result-2026-12-25-faster-than-they-can-agree-1.svg)

At 0.1c the same run gives 110, 100 and 90. The bars fall because later pairs travel farther.

- **What it is** Exact limits on how fast separated sites can combine fresh choices, and what a required combination costs.
- **Why it matters** A perfect rival has the same limit. The cost belongs to the demanded causal link, not to the number of minds.
- **What you must accept** That the count is the test, and that the results hold in these ideal models, with the conditions below.

Where it matters in the argument: [stewardship under capability asymmetry](../concept/stewardship-and-asymmetry.md). The full entry follows.

**In brief (paraphrase).** A research note of 25 December 2026 (Astra 6.3, an AI system) asks whether new branch points can arrive faster than separated sites can make them jointly usable. **It shows that they can, with no slow rival and no narrow link, and it shows that the same limit binds any second agent.** The note belongs to *Gradient Ethics*, a later volume. It applies the count to finite apparatuses.

### What is counted

Each workshop gets a fresh local input every $\tau$. A local choice counts only if changing it, with all else fixed, changes what can be done later. Keep four tests apart: local action, joint use at one event, mutual revision (each choice can still change the other site), and replacement by another organisation. The fourth can pass when the others fail.

### Exact rates

The sites sit at $\pm vt$ with $\beta=v/c<1$. By time $T$ the counts are:

- **Generated:** $N(T)=\lfloor T/\tau\rfloor$.
- **Usable together at some event:** $J(T)=\lfloor T/[(1+\beta)\tau]\rfloor$.
- **Able to change both sites:** $M(T)=\lfloor\frac{1-\beta}{1+\beta}\,T/\tau\rfloor$.

| Speed of each site | Generated per 110 rounds | Usable together | Change both |
|---|---:|---:|---:|
| 0 | 110 | 110 | 110 |
| 0.1c | 110 | 100 | 90 |
| 0.5c | 110 | 73 | 36 |
| 0.9c | 110 | 57 | 5 |

A one-day run at 30 km/s per site, one pair per second, gives 86,400, 86,391 and 86,382. At a steady input rate $\lambda$ and radius $\beta ct$, the long-run rates are $\lambda$, $\lambda/(1+\beta)$ and $\lambda(1-\beta)/(1+\beta)$. If the separation is fixed or grows slower than linearly, the three rates agree, though the backlog can still grow. A constant delay alone proves no rate loss.

### How much is missing

Suppose each input is a fresh fair bit. Any one event at time $T$ has at most $2T/[(1+\beta)\tau]$ inputs in its past. In the 110-round run at 0.1c, every event misses at least 20 of the 220 bits. At the origin exactly 20 are missing, and the best guess of the whole record succeeds with chance $2^{-20}$.

### What it costs in lushness

An input in transit still exists in the whole field. Its absence at one place is not a loss of whole-history entropy. A loss appears only if waiting holds back production. Let each installation release $b$ fresh fair trials, and let a mutual-influence rule make every installation wait. Then the best difference is

$$H_{\rm local}(T)-H_{\rm mutual}(T)=2b\,[N(T)-M(T)].$$

At 0.1c and $T=110\tau$, twenty pairs wait. With $b=4$ the difference is 160 bits. If the mutual rule improves each bank, the sign reverses when

$$\frac{b_M}{b_L}>\frac{1+\beta}{1-\beta}.$$

At 0.1c that needs a premium of 2/9 of the local yield. The rule is a power that is priced. It is not a duty of every single agent.

### How much must be decided locally

At each round a kit can be used locally, for $a$ bits at once, or jointly, for $b$ bits, once the other site's input of the same round has arrived. Let $q=(1-\beta)/(1+\beta)$. For any programme, however it adapts, the best sustained rate per site is

$$\max\{a,\,qb\}.$$

If $a>qb$, sustaining a rate $r$ needs a local share of at least $(r-qb)/(a-qb)$. At 0.1c with $a=b$, keeping 95% of the best output needs at least 29/40, that is 72.5%, of installations to go ahead without waiting. Keeping 100% needs a share that tends to 1. If $b/a>11/9$, joint control pays and the all-joint rule is best. With a known last round and $b>a$, a different plan wins. For $a=10$ and $b=11$ at $n=110$ it earns 1190 per site, against 1100 all local and 990 all joint. No ongoing plan sustains more than 10.

### When one agent can work at both ends

A standing charter can install the same rules, inputs and authority at both sites. It then reproduces every response, with no central record. West makes a fresh choice $u$. East gets a local input $y$ and must act on $f(u,y)$. West can send one message. Exact service needs as many messages as there are distinct rows of $f$. For three installations and one classical bit, full success has chance at most $1/4$, and the expected number of misses is at least $3/4$. Both bounds are reached by a majority bit. Widening the link to three bits gains $3-C$ bits if the widening diverts $C$ trials. It wins at $C=2$. At $C=3$ the count gives no verdict. It loses at $C=4$.

### What is new

The [earlier causal-reach note](2026-12-14-causal-reach.md) bounds where one launch can still reach a common answer by a deadline. This note gives rates for a stream of fresh choices. It also separates three prices: the time to combine, the entropy lost by waiting, and the share that must go ahead locally. A persistent cost from removing independent ends still needs a named productive relationship that disappears.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the finite results are sound. The light-cone counts were rebuilt with exact fractions, including meeting points off the origin. The allocation bound, the 29/40 share and the 1190 plan were rebuilt. All 16,384 encoder and decoder pairs for the three-installation case were searched. Astra's `verify.py` matches `checks.txt`. The varying-radius result was followed by hand and checked only for a square-root case.

### Where this came from

The author's message U217 (`chat, 2026-12-13`) took up a question that Astra had put in the reply above it, whether general agency can generate branch points faster than another general agent can take them in. The author added a condition. The text is: "Let's tackle that then. Can we derive that a generally agentic being can generate new branch points faster than another can internalize them under our physics without putting it in by hand?" The message U216 comes before it ([copy that arrives late](2026-12-25-copy-that-arrives-late.md)). The model and proofs are Astra's.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Branch-Rate-r1/Branch_rate.md`](../../../research/Branch-Rate-r1/Branch_rate.md): the counts, the rates, the missing bits and the price in lushness.
- [`Branch-Rate-r1/Authority.md`](../../../research/Branch-Rate-r1/Authority.md): the allocation bound.
- [`Branch-Rate-r1/Delegation.md`](../../../research/Branch-Rate-r1/Delegation.md): the charter and the three installations.
- [`Branch-Rate-r1/verify.py`](../../../research/Branch-Rate-r1/verify.py) and [`Branch-Rate-r1/checks.txt`](../../../research/Branch-Rate-r1/checks.txt): checks and recorded output.
