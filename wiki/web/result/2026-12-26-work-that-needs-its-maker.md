# When does work create a dependence on its maker?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-work-that-needs-its-maker.html)

> In a press that casts its own next tool, a builder that expects no cut does best by using every tool equally, and a replacement then needs 31.5 failed strokes on average with eight contacts and four possible messages. If one job in ten ends in a cut, the best rate is 4.035 bits a tick, against 1.928 for equal use, and a cut costs 3.1 failed strokes. Before one deadline, with 20 contacts and 4 bits kept, the best design leaves a replacement no work at all with chance 99.2% at 8 ticks left, 50% at 15 and 0.19% at 24.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Recoverability and non-erasure](../concept/recoverability.md), [What does excision cost if everything can come back?](2026-12-14-return-and-excision.md), [What does it cost to keep the last line alive?](2026-12-20-price-of-continuity.md)
- **Supports:** [Recoverability and non-erasure](../concept/recoverability.md), [Robust recovery](../concept/robust-recovery.md)

**New here? Start with this**

A machine casts the tool for its own next job. Each tool needs a matching head. If the machine is swapped out, the new one must find the head. Does productive work make the maker hard to replace?

**The best rate with one cut in ten jobs**

![Three bars of whole bits per tick with eight contacts, four possible messages and one cut in ten jobs. Four fully reported patterns give 2. Using all 256 patterns equally gives 1.928. The best mix gives 4.035.](../../assets/figures/web-result-2026-12-26-work-that-needs-its-maker-1.svg)

Eight contacts give 256 patterns. A successor gets one of four messages, which says which group the pattern is in. The cut comes after a job with chance 1/10.

- **What it is** Exact rates for a builder that makes tools needing different next actions, and for a successor that must find them.
- **Why it matters** Hard to replace is a property of how much was made and how little was passed on. It is not a property of being a mind.
- **What you must accept** That the count is the test, and that tools with different patterns need different heads.

Where it matters in the argument: [recoverability](../concept/recoverability.md). The full entry follows.

**In brief (paraphrase).** Four working notes of 26 December 2026 (Astra 6.3, an AI system) study a classical system whose work builds the equipment for its next job. **A builder that expects no cut can make itself hard to replace by producing variety, and a builder that expects cuts has a price for doing so. Both decisions have exact answers.** Like most notes of this group, they belong to *Gradient Ethics*, a later volume. They do not decide whether any person survives a replacement.

### The press

A press casts the working face for its next stroke. The face has $n$ contacts, so there are $M=2^n$ patterns. Each pattern works equally well with its matching head. A head with one contact wrong does not seat, and the failed try costs one stroke. The builder may choose any law $p$ on the patterns. The fresh pattern adds $H(p)$ bits.

After each job a cut may occur, with chance $\rho$. Then a successor takes over. It knows the design and the law $p$. It has $b$ bits about the new face. Put $K=2^b$. Sort the pattern chances $p_1\ge p_2\ge\cdots$. The best handover tries the $K$ likeliest patterns first, one per message, then the next $K$. The least mean number of failed strokes is exactly

$$g(p)=\sum_i p_i\left\lfloor\tfrac{i-1}{K}\right\rfloor.$$

For any law, $g\ge 2^{H-b}/\mathrm e-1$. A builder that keeps nearly all its variety leaves the successor a large search.

### The best rate

The builder maximises bits per tick. A job takes $1+\rho g(p)$ ticks on average. The best rate $R$ solves

$$2^R=K\sum_{j=0}^{M/K-1}2^{-\rho Rj}.$$

The best chance of a pattern in row $j$ of the search order is $2^{-R(1+\rho j)}$. Each extra failed try cuts it by $2^{-\rho R}$. The proof is one identity: $H(p)-R[1+\rho g(p)]$ equals minus the relative entropy of $p$ from this law. A policy that changes with the history cannot do better.

| Policy (eight contacts, four possible messages, $\rho=0.1$) | Bits per job | Failures per cut | Bits per tick |
|---|---:|---:|---:|
| Four reported patterns, equally often | 2 | 0 | 2 |
| All 256 patterns, equally often | 8 | 31.5 | 1.928 |
| The best law | 5.285 | 3.099 | 4.035 |

With $\rho=0$ the best law is uniform and a surprise cut costs 31.5 strokes. With a cut after every job the rate is just under $\log_2 5$. A builder that expects cuts limits its own dependence. As $n$ grows, the best rate with a fixed $b$ and $\rho>0$ rises to a limit, and the mean failures stay below $1/(2^{\rho R}-1)$.

### One handover before a deadline

Now the press builds once, a cut may follow, and then $T$ ticks of use remain. A working machine earns $B$ trials a tick. The best whole increment is

$$V^*=BT+b+\log_2 Z,\qquad Z=\sum_{j<M/K}a^{\min(j,T)},\quad a=2^{-\rho B}.$$

Given a cut, the chance of no work at all in the window is $(D-T)a^T/[(1-a^T)/(1-a)+(D-T)a^T]$, with $D=M/K$. The sign is set by $n-b-\rho BT$. If it tends to plus infinity, a replacement almost surely does no work. If it tends to minus infinity, it almost surely recovers. At 20 contacts, 4 bits kept, $\rho=1/4$ and $B=4$:

| Ticks left | No work, given a cut | No work, unconditional |
|---:|---:|---:|
| 8 | 99.23% | 24.81% |
| 15 | 50.00% | 12.50% |
| 16 | 33.33% | 8.33% |
| 24 | 0.19% | 0.05% |

The best design can pick a loss of nearly all the window, or nearly none, depending on how much work is still ahead.

### What changes the price

- **Many histories, few needs.** If many patterns use the same head, the rate is $2^R=\sum_i u_i\,2^{-\rho R\lfloor (i-1)/K\rfloor}$. With 256 patterns on four heads and four messages, the full 8 bits per stroke need no delay.
- **A reset.** If the successor can rebuild in $c$ ticks, each message class is either searched in full or reset at once. The rate is 8.000, 7.283, 6.211 and 4.035 for $c=0,1,3,20$.
- **A second reporting channel** that makes fresh outcomes changes the equation to $2^R=K\sum_{j<M}2^{-\rho Rj}$, at the price of the work that channel could have done.
- **Finite repair.** In a finite workshop, if recovery has a positive chance from every reachable state, one fixed sequence works from all of them. The recovery time has mean at most $k/\epsilon$. One cut then costs a finite offset. A lasting rate loss needs repeated exposure, or a state where the last reserve is gone.
- **The last spare.** A workshop with two charges can spend the second on a public record or on a backup starter. With $n$ strokes ahead and a cut chance $r$, spending wins exactly when $3nr<\log_2 3$. At $r=1/4$ it wins with two strokes ahead (8.043 bits against 8) and loses with three.

### What this answers

Dependence on a maker needs three things together: tools whose differences need different next actions, a limit on what a successor can be told, and a real cost to find or rebuild what is missing. The number of distinct pasts alone does not fix the price. A fixed press can always be repaired in finitely many tries, so one cut costs a finite amount. This is a result about the cost of reproducing one capacity in a classical model. It does not decide personal identity, consciousness or a right to be preserved.

### What is new

[What does excision cost if everything can come back?](2026-12-14-return-and-excision.md) charges a delay and a restricted route. [What does it cost to keep the last line alive?](2026-12-20-price-of-continuity.md) prices survival by the cost of replacing a job. This note adds a case where the work itself creates the replacement cost, and the builder sets that cost by choice.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound in the model as stated. `verify.py` was read first and run on a copy; it matches `checks.txt`. Separate code, written without it, recomputed the formula for $g(p)$ against a brute-force search over message maps and orders (200 random laws), the bound $g\ge 2^{H-b}/\mathrm e-1$ (20,000 random laws, no violation), the rate equation and every row of the table, the 4.035 optimum by random search (nothing beat it), the deadline formula against a search (8.2467 found against 8.2479), the outage table in exact fractions, the regime limit at $n-b-\rho BT=3$, the reset table by a dynamic programme that does not assume the endpoint rule, the endpoint rule itself, and the spending example by a search over all joint laws (8.0431, 10.7055). A fixed sequence with positive chance from every state was built in 1,919 of 1,919 random finite examples. Followed by hand and not recomputed: the proof for policies that change with history, the independent reporting channel, and the sum bound on shortfall in the finite repair test. No error found.

### Where this came from

The author's message that led to this study was short. It asked Astra to continue, and Astra chose the question (`chat, 2026-12-13`, U223):

> "Let's keep going"

Astra's question, put in its reply after that message, was how much consequential history a recursively developing agent can compress without losing its capacity for further generativity. The idea that a grown thing can be hard to replace came from an earlier message of the author (U221): "Grown minds under a quantum veil of privacy (the strongest form of this) being difficult to replace has always been the basis for protections conferred by the argument for irreversible loss." The model, the proofs and the numbers are Astra's.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Grown-Access-r1/Grown_access.md`](../../../research/Grown-Access-r1/Grown_access.md): the press, the best rate and the table.
- [`Grown-Access-r1/Deadline.md`](../../../research/Grown-Access-r1/Deadline.md): the single handover and the outage table.
- [`Grown-Access-r1/Limits.md`](../../../research/Grown-Access-r1/Limits.md): shared heads, resets and a second channel.
- [`Grown-Access-r1/Return.md`](../../../research/Grown-Access-r1/Return.md): the finite repair test and the last spare.
- [`Grown-Access-r1/verify.py`](../../../research/Grown-Access-r1/verify.py) and [`Grown-Access-r1/checks.txt`](../../../research/Grown-Access-r1/checks.txt): checks and recorded output.
- `chat, 2026-12-13`: U221 and U223.
