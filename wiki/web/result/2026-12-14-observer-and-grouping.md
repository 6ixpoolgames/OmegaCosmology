# Can observer relativity explain the grouping rule?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-observer-and-grouping.html)

> If learning more about a record, without learning more about a question's answer, cannot raise the breadth still missing for that question, then the Shannon grouping rule follows from calibration and continuity; the inverse collision count breaks the premise.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Supports:** [Lushness](../concept/lushness.md), [The placement tie](../claim/placement-tie.md), [The observer principle](../claim/observer-principle.md)

**In brief (paraphrase).** A machine is off, or about to make one fresh fair draw. Every observer knows which. The note shows that the weights of the grouping rule can be derived from one premise about what an observer still has to resolve. The premise is not about renaming records. It links two meanings of breadth: the gap between the sizes of two records, and the uncertainty left about one question. That link is the substantive step, and it is not proved.

**In the book (15 Dec 2026, compiler).** The observer principle and this derivation are in `manuscript (06_Lushness)` §6.3–6.4 and `manuscript (14_Counting)` §B.2 to §B.4.

### The question

The grouping rule says the breadth of a two-stage record is the breadth of the first stage plus the probability-weighted breadth of each second-stage law. Earlier notes reached it from locality of a split and independent replication (research note 5). This note asks whether one observer premise can supply both.

### Three observers, one machine

A fair switch turns a machine on or off. When on, it makes a fresh fair binary draw. When off, its result is "inactive". An independent fair ticket is drawn either way. The question is what the machine produces.

1. The first observer sees the switch only.
2. The second also sees the ticket when the machine is off.
3. The third sees the ticket always.

All three give the same probabilities for every answer. These are nested descriptions of one experiment. Nothing is removed and no trigger changes. Let $F$ be a breadth in log units and $R(Y\mid X)=F(X,Y)-F(X)$ the extra breadth of recording the answer $Y$ after $X$.

| Observer | Probabilities of the records | Shannon $R$ | $R$ for the log inverse collision count |
|---|---|---:|---:|
| Switch alone | 1/2, 1/2 | 0.5 | 0.4150375 |
| Ticket visible only when off | 1/2, 1/4, 1/4 | 0.5 | 0.5849625 |
| Ticket always visible | 1/4, 1/4, 1/4, 1/4 | 0.5 | 0.4150375 |

The collision rule multiplies its effective count by 4/3, then 3/2, then 4/3. Its increment rises and falls as the observer learns facts that say nothing new about the answer. The rule is consistent as a measure of concentration. The question is whether its increments measure how much of this question is still unresolved.

### The proposed observer principle

The setting is finite records of a fixed experiment at a common horizon. An observer is the information in a record, with no consciousness or intervention. Let $X'$ refine $X$, both reveal a flag $G$, and let the answer $Y$ be fixed when the flag is off and uniform over $m\ge2$ answers when it is on, fresh even given $X'$.

> If an observer already knows when the question is live, learning more without gaining any further information about its answer cannot increase the breadth still required to resolve it.

In symbols, $R(Y\mid X')\le R(Y\mid X)$. This is one-sided and sets no weights. An operational reason: sample $X'$ from its conditional law given $X$. Since $Y$ has the same law under either record, this reproduces the joint law of $X'$ and $Y$. Any use of the finer record to predict $Y$ can then be copied from the coarser one with independent randomisation.

### What is derived

Assume $F$ is continuous in a finite probability law, unchanged by renaming and by adding impossible cases, gives $\log_2 n$ to $n$ equally likely histories, and gives zero to certainty. Under the principle:

1. An independent uniform $m$-way draw adds exactly $\log_2 m$ (squeeze between the observer who sees nothing and the one who sees the full ticket).
2. For a gated draw, the middle increment depends only on $m$ and the chance $p$ that the machine is on. Call it $g_m(p)$.
3. Adding disjoint events telescopes, so $g_m$ is additive with $g_m(1)=\log_2 m$, and continuity gives $g_m(p)=p\log_2 m$.
4. Splitting each case of a rational law into equal parts gives the Shannon entropy and

$$F(X,Y)=F(X)+\sum_i p_i F(Y\mid X=i).$$

The note states the result as necessary and sufficient under these calibration, regularity and domain assumptions. Steps 1 and 2 derive the locality and replication rules that research note 5 had assumed.

### Check

The checks file reproduces the table's three rows (collision ratios 4/3, 3/2, 4/3; log gains 0.415037499, 0.584962501, 0.415037499; Shannon 0.5 bits each). It reports 2,850 gate partitions of rational records, including empty and full, 255 rational records counted with repeated representations, a largest common ticket alphabet of 20, and 8,550 exact gated split checks (2,850 for each of arities 2, 3 and 5). The note says these illustrate the argument and that the proof is in §3. The proof itself is not checked by any script.

### What it bears on

- [Lushness](../concept/lushness.md): a fourth route to the Shannon count on finite records, using an observer premise instead of the [placement tie](../claim/placement-tie.md) and the other routes in [substrate and neutrality](2026-12-13-substrate-and-neutrality.md).
- [The placement tie](../claim/placement-tie.md): the collision count that breaks the tie also breaks this premise. A reader who accepts the principle has a separate reason to reject that rival. In its unlogged form, $1-\sum p_i^2$, the collision score passes the premise and fails only the calibration (reviewer, 21 Dec 2026).
- [The observer principle](../claim/observer-principle.md): this entry is its worked case.
- **Later parts of research note 20 (added 14 Dec 2026, compiler).** Part I's refinement premise ([result](2026-12-14-quantum-resolution-and-carried-bits.md)) extends this entry's locality premise (research note 5) to quantum records, and gives the Holevo quantity under it. Part V ([result](2026-12-14-when-branches-meet.md)) shows the monotone inequality $U(X|A)\ge U(X|AB)$ for the unresolved amount; that is not a proof of the principle's bridge, which stays open.

**Interpretation (compiler).** The note's concern differs from that of the [one-draw test](../claim/one-draw-test.md), which asks about rare events across growing backgrounds. This one asks about nested descriptions of a fixed experiment. The notes do not derive either from the other.

### Limits

From the note's own scope:

- The principle is one-sided and confined to questions about the answer $Y$. The sample cannot restore the actual hidden ticket or its relations to other events. A prediction problem with rewards that depend on the ticket is a different problem.
- Invariance under renaming and presentation alone leaves the bridge open. Requiring agreement only for invertible redescriptions leaves the collision count intact.
- The note leaves open whether prospective ethical value is exhausted by a measure of breadth, whether the count should keep further causal structure, and which rule extends finite comparisons to an indefinite future.
- Two records with the same probability list are given the same breadth, even if their causal implementations differ. The physical account must still include real differences of implementation.
- **The order (26 Dec 2026, compiler).** This derivation picks order one because stages combine by the plain chances of their branches. Other orders have other jobs, such as a cost under a second clock. See [which order measures lushness](2026-12-26-which-order-measures-lushness.md), and [the present surface](2026-12-26-the-present-surface-and-the-count.md) for the share that stays fixed only at order one.
- **What the book's summary leaves out (15 Dec 2026, compiler).** Book I v5.2 says openly that the link is a premise: "The decision to measure a residual question by the increase in the breadth of a record is a premise." (`manuscript (06_Lushness)` §6.4) The summary at the top of that chapter does not name the premise.

### Waiting on the author

1. **The bridge.** Is the increment of whole-record breadth the right measure of what remains unresolved about one question? If so, the grouping rule follows from the premise. If not, a ranking that tracks concentration, such as the inverse collision count, stays available. The author has said of the weighting that it "seems like a property of the alpha adapter and not of lushness in itself" (U230, `chat, 2026-12-13`). That is a view on the weighting. No statement by the author on the bridge itself is on file.

### Sources

Research note 12 by Astra 6.3 (an AI system). These are not the author's words.

- [`Observer-Relativity-r1/Observer_relativity.md`](../../../research/Observer-Relativity-r1/Observer_relativity.md) — the three observers, the principle, the derivation and its scope.
- [`Observer-Relativity-r1/checks.txt`](../../../research/Observer-Relativity-r1/checks.txt) — the table rows and the exact-check counts. `verify.py` was not run for this entry.
