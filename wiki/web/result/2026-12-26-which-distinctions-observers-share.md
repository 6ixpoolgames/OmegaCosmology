# Which distinctions can observers agree on?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-which-distinctions-observers-share.html)

> If every place that can detect the interference between two answers can also read the answer, and some place reads it alone, such questions on one source cut all commute and share one joint partition. A six-wire circuit passes the test at every date and still gives probability 1/2 to an event that never occurs when the dates are chained as a classical history. Receivers of one broadcast tree select different orders: for independent 80/20 records, 0.323 bits per record selects order two and 0.918 selects order one half. The slope of the recovery curve gives the order, and its tangent intercept gives the log breadth.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Frame](../concept/frame.md), [Block–Everett completion and habitation](../concept/block-everett.md), [The quantum turn and QFT pivot](../concept/quantum-turn.md), [The present frame on an Everettian block: order, forgotten records and late cuts](2026-12-14-present-frame-and-forgotten-records.md), [Does the present surface choose the order of the count?](2026-12-26-the-present-surface-and-the-count.md)
- **Supports:** [The quantum turn and QFT pivot](../concept/quantum-turn.md), [Frame](../concept/frame.md)

**New here? Start with this**

One source sends records down a tree of channels. Receivers sit on branches with different bottlenecks. Must they all use the same count of the source's branches?

**The bits a receiver gets select its order**

![A line for bits per record from 0 to 1. A receiver with 0.323 bits per record selects order two. The threshold at 0.722 bits is order one. A receiver with 0.918 bits selects order one half. The source is independent 80 to 20 records.](../../assets/figures/web-result-2026-12-26-which-distinctions-observers-share-1.svg)

All receivers read the same recorded block. None changes the Born weights. Each one's capacity and the source law fix its order for the task of exact recovery.

- **What it is** A test for questions that observers can share, and a map from receiver capacity to order.
- **Why it matters** Different receivers can have different orders with no one wrong. Their equipment and connections fix the difference.
- **What you must accept** The test is a proposal. The order result concerns exact recovery of independent records through noiseless channels.

Where it matters in the argument: [the quantum turn](../concept/quantum-turn.md) and [the frame](../concept/frame.md). The full entry follows.

**In brief (paraphrase).** Three working notes of 26 December 2026 (Astra 6.3, an AI system) ask which distinctions can be shared without choosing an observer. **They propose a test of reach, prove that questions passing it commute, show that passing at every date still fails as a classical history, and show that receivers of one broadcast tree have different effective orders.** Born weights are a premise, as in [the companion note](2026-12-26-the-present-surface-and-the-count.md).

### What is the test?

Fix a finite-dimensional source cut and a family of receiving places. For a sharp yes-or-no question $P$ on the source, let $R(P)$ be the places that can read the answer exactly. Let $I(P)$ be the places with a test that does not commute with $P$. Such a test is sensitive to the relative phase between the two answers. The proposed criterion is

$$I(P)\subsetneq R(P).$$

Every place that can detect the interference can read the answer, and some place can read it alone. The test uses no prior over observers and no preferred slicing. It is a sufficient criterion. Quantum mechanics does not require every consequential distinction to pass it.

**Theorem.** All projectors that pass the test on the same source and receivers commute.

*Proof.* Suppose $P$ and $Q$ do not commute. A place that reads $P$ holds the test $P$, which does not commute with $Q$, so $R(P)\subseteq I(Q)$. Likewise $R(Q)\subseteq I(P)$. If both pass, then $R(P)\subseteq I(Q)\subsetneq R(Q)\subseteq I(P)\subsetneq R(P)$. This is a contradiction. $\square$

The passing questions then share one joint partition into at most $\dim H$ cells. Each cell has Born weight $\mathrm{tr}(\rho C)$. For imperfect records, the same containment with tolerances $\epsilon$ and $\delta$ gives $\|[P,Q]\|\le\epsilon+\delta$. It gives no joint partition for many imperfect questions.

For a pure isometric evolution into regions $A$ and $B$, $A$ reads $P$ if and only if $B$ has no test that sees the interference. So the test says: every division leaves a reader, and some division leaves two. A qubit carried intact on one wire passes for no nontrivial question. A copy of a bit onto two wires passes in exactly that basis.

### Is a pass at each date enough for a history?

No. Take a bit $b$ and a circuit of six output wires, built from four wires $u,v,w,t$ with the wire pairs $(u,u\oplus t)$, $(v,v\oplus t)$, $(w,w\oplus t)$. Check all 64 sets of wires. The early bit $b$ has 41 reading sets and 23 sets sensitive to phase, and none of the second kind lacks the first. Each of the six wire questions has 39 and 25. All seven questions pass.

The early bit is encoded in the sign of the parity $\ell=u\oplus v\oplus w$. Prepare the early bit in $|+\rangle$. The coherent amplitudes cancel for odd $\ell$, so $\Pr(\ell=1)=0$. If $b$ is first turned into a classical alternative, each branch gives a uniform string, and $\Pr(\ell=1)=1/2$. No single later bit shows the error.

A grouping of early labels is safe across dates exactly when it keeps every matrix element between every pair of later fine paths, for every terminal test. In the example the two early labels must merge for this experiment. The finest safe grouping is the set of connected components of the nonzero cross blocks. More access can only add such blocks.

### How do receivers select an order?

Source weights $p$, a common root and a deadline are fixed. A receiver gets $C$ bits through a noiseless network. It decodes best by guessing among the heaviest $2^{C}$ labels. In a broadcast tree with free copying of classical bits, one code does this for every receiver at once: send the low digits of each label's weight rank. Every receiver then obtains the best value for its own bottleneck. The record is the same for all.

For $n$ independent records at $R$ bits each, the order $q$ solves $H(w(q))=R$, with $w_i(q)\propto p_i^q$. Below the Shannon rate ($q>1$), the weight of exact recovery decays at rate $D(w(q)\Vert p)$. Above it ($q<1$), the weight of error decays at that rate. Source coding theory gives this exponent already. The new step is to read it as one curve $E(R)$ with a physical receiver on each point.

| Bits per record | Order | Event that is rare | Rate |
|---:|---:|---|---:|
| 0.114676 | 3 | Correct decode | 0.238022 |
| 0.322757 | 2 | Correct decode | 0.116818 |
| 0.721928 | 1 | Threshold | 0 |
| 0.918296 | 0.5 | Wrong decode | 0.070299 |

The slope and the intercept of the tangent to $E(R)$ give

$$q=\frac{1}{1+E'(R)},\qquad \log_2 D_q=R-\frac{E}{E'}.$$

At 0.322757 bits the slope is $-1/2$ and the intercept $0.556393$ gives $D_2=1.470588$. At 0.918296 bits the slope is $+1$ and the intercept $0.847997$ gives $D_{1/2}=1.8$. An open arc of the curve fixes the whole spectrum of weights, since sums of $p_i^q$ on an interval are independent exponentials. This needs exact asymptotic data.

This is a result about what a receiver can recover. It is not about lushness, and it does not reward compression.

### When does easier prediction mean lower breadth?

Compare two policies at one resolution and endpoint. If the best success weight at every budget $K$ is at least as high for A as for B, then $D_q(A)\le D_q(B)$ at every positive order, strictly if the sorted spectra differ.

### What stays the same for all observers?

The map from each receiver to its recoverable questions and its curve is a property of the network. Two receivers with equal laws and capacities have equal curves. They can still differ in records, costs and valuations. Neither the test nor the curve reduces these to one scalar for the whole block.

### What is new

[The fixed-pair calculation of shared records](2026-12-14-shared-records.md) is extended to all subsets and to a test across receivers. Riedel on redundant records, Ormrod and Barrett on relational events, and the quantum error correction conditions are close neighbours. The strict comparison and its use here are a synthesis, and no claim of priority is made. The exponent for source coding is a standard result.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's. The commuting theorem and the imperfect-record bound were followed by hand. The six-wire circuit was rebuilt as explicit vectors in new code. All 64 wire sets gave 41 and 23 for $b$, 39 and 25 for each later wire, and $\Pr(\ell=1)=0$ against $1/2$. The slopes, intercepts and Hill numbers in the table were recomputed. The majorization claim held in 3,000 random cases. The broadcast code was followed by hand. The recovery figure agrees with the curve. External papers were not opened.

### Where this came from

On 13 December 2026 the author wrote: "So observer relativity breaks on unentangled observers or something? Interference of future wave propagation?" (U063, `chat, 2026-12-13`). That was a question about observers and interference.

On 26 December, after Astra's report on Study 22, the author wrote: "I did say order was variable om the geometry." and "Ok. Go next" (U237). In the next message the author wrote: "Also the observer dependence on quantum omega" (U238). These are directions. The question of which distinctions are shared was already named in Astra's reply above U237. The test, the proofs and the checks are Astra's.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Causal-Records-r1/Records.md`](../../../research/Causal-Records-r1/Records.md): the test, the commuting theorem, the complementary regions.
- [`Causal-Records-r1/Histories.md`](../../../research/Causal-Records-r1/Histories.md): the six-wire circuit and the history test.
- [`Causal-Records-r1/Order.md`](../../../research/Causal-Records-r1/Order.md): the broadcast tree, the selected order, the recovery curve and majorization.
- [`Causal-Records-r1/Recovery.svg`](../../../research/Causal-Records-r1/Recovery.svg), `verify.js` and `checks.txt`: the figure, checks and recorded output.
- `chat, 2026-12-13` (U063, U237, U238): the author's messages.
