# Undoing a distinction: which groups of carriers can make two futures agree, and what that costs

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-undoing-a-distinction.html)

> For two pure records of a finite set of tensor-factor carriers, with arbitrary joint unitary control on a set S, a unitary on S takes one record to the other up to phase exactly when S meets every minimal revealing set; this gives a minimum hitting-set price, a time ultrametric, a composition law for partial overlap, and a no-signalling criterion for when the opportunity to align lasts. It prices reversal, not breadth.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Supports:** [Recoverability and non-erasure](../concept/recoverability.md), [Consequence](../concept/consequence.md), [The quantum turn and QFT pivot](../concept/quantum-turn.md)

**In brief (paraphrase).** Research note 21 asks what has to be brought into one physical operation before two different futures can agree again. Take two pure records $x,y$ of a fixed finite set $N$ of carriers (declared tensor factors). A set $T$ of carriers *reveals* a difference if its joint reduced states differ. If an arbitrary joint unitary on a set $S$ is available, then a unitary on $S$ takes $x$ to $y$ up to phase if and only if the untouched complement $\bar S$ has identical joint reduced states, if and only if $S$ meets every inclusion-minimal revealing set. The note builds a price, a time, a partial-overlap profile and a persistence test from that one relation. Its companion, [the action needed to undo a distinction](2026-12-14-action-to-undo.md), prices the rotation itself.

**In the book (15 Dec 2026, compiler).** `manuscript (13_Records)` §A.5 uses the main rule: a correcting set must meet every smallest set that could still reveal the difference.

### The relation and its duality

The note calls the family of inclusion-minimal revealing sets $\mathcal W_{xy}$. Theorem 1 gives the three equivalent statements above; the proof is Uhlmann (Schmidt) uniqueness on the complement plus extension of a partial isometry to a unitary. The largest attainable overlap with control on $S$ is the root fidelity of the complement marginals, $V_S=f(\rho^x_{\bar S},\rho^y_{\bar S})$, which is the maximal visibility of the balanced interferometer in [note 20, Part V](2026-12-14-when-branches-meet.md).

In hypergraph language the minimal correcting sets are the blocker of the minimal revealing sets, and the blocker of the blocker returns the original family. The finite check confirms this on all 168 antichains of four systems (the Dedekind number for four elements), empty cases included. So knowing which groups can read a difference and which can undo it is one piece of information, not two.

### Prices and a time ultrametric

Let $c(S)$ be the cost of gaining the control, with $c(\varnothing)=0$, monotone, strictly positive for a nonempty set, and subadditive: $c(S\cup T)\le c(S)+c(T)$. The separation is the cheapest set that hits every revealing set, $d_c(x,y)=\min_S c(S)$ over hitting sets. Under these assumptions it is a metric on pure rays (Theorem 2). If cost means the time at which all members are available in parallel, $c(S)=\max_{j\in S}\tau_j$, the result is
$$d_{\rm time}(x,y)=\max_{T\in\mathcal W_{xy}}\min_{j\in T}\tau_j,$$
which satisfies the strong triangle rule $d(x,z)\le\max\{d(x,y),d(y,z)\}$, so alignable classes at each deadline nest.

### A worked example

One fair bit, three geometries (unit site prices, full access to each chosen group):

| Encoding | Smallest group that reads it | Smallest group that undoes it |
|---|---:|---:|
| $n$ copies, $\lvert0^n\rangle$ against $\lvert1^n\rangle$ | 1 | $n$ |
| Relative phase, $(\lvert0^n\rangle\pm\lvert1^n\rangle)/\sqrt2$ | $n$ | 1 |
| Three-qutrit shares, $\lvert\psi_b\rangle=3^{-1/2}\sum_j\lvert j,j+b,j+2b\rangle$ | 2 | 2 |

In the phase case every proper marginal is identical. In the share case every single system is uniformly mixed and any two give $b$ by subtraction. With site prices $1,3,7$ the cheapest hitting set costs 4 when prices add and 3 when they are arrival times in parallel. With eight sites reached at times $1,\dots,8$ the copied bit has time distance 8, the phase bit 1, and a single marker of overlap $1/\sqrt2$ arriving at time 8 has 4. Checks: 2 to 8 sites confirm the (read, align) pairs $(1,n)$ and $(n,1)$.

### Partial overlap and a composition law

The residual angle at control $S$ is $\theta_S=\arccos V_S$, and the budget profile $\Theta_b=\min_{c(S)\le b}\theta_S$ obeys $\Theta_{b+b'}(x,z)\le\Theta_b(x,y)+\Theta_{b'}(y,z)$, with no positive tolerance declared identity, and is continuous at every budget. For access that expands in parallel, $D_H=\tfrac2\pi\int_0^H\theta_{S(t)}\,dt$ is a pseudometric in units of time. A distinction fully readable until time $\tau$ gives $\min(H,\tau)$; constant overlap $1/\sqrt2$ until then gives half. For a whole response map, keeping a reference outside $S$ makes agreement for every input equivalent to one unitary on $S$ (a finite Stinespring uniqueness).

### Opportunity to align is no-signalling

Compare two cuts $s<t$ related by a unitary $W$, with $S_u$ the jointly controllable systems and $B_u$ the rest. Theorem 4: every pair alignable at $s$ is still alignable at $t$ if and only if no operation confined to $S_s$ can signal to $B_t$ (one-way no-signalling, the semicausality of the operations literature), if and only if one channel carries the earlier outside state to the later one for every input. Example: $\lvert00\rangle$ and $\lvert10\rangle$ align by a flip of the first site; after a controlled flip copies the first bit they are $\lvert00\rangle$ and $\lvert11\rangle$ and the first site alone no longer suffices. A growing region of control can lose the ability to align a pair if a record escapes faster than control spreads.

A reversible circuit can raise the cost of undoing one mark exponentially in depth (copying a bit to a blank per occupied site gives $2^h$ after $h$ layers) while breadth stays at one bit. The note states plainly that the separation cannot be added to the history count by default.

### What it bears on

- [Recoverability and non-erasure](../concept/recoverability.md): a finite, exact account of which groups can restore agreement, and which cannot because they miss a revealing set. **Interpretation (compiler):** this is a physical analogue of the question the concept asks of loss that can or cannot be rebuilt; the note does not make the link.
- [Consequence](../concept/consequence.md): a difference stored in a copied record and one stored in a phase have the same breadth and opposite reversal geometry.
- [Present frame](../concept/frame.md): Theorem 4 is the condition under which a merger of records survives a change of cut. It does not deduplicate the past or supply interference amplitudes at a graph node.
- [When branches meet](2026-12-14-when-branches-meet.md): the same root-fidelity quantity, now with the groups that achieve it.
- [The furnace and the forest](../tension/furnace-and-forest.md): none. It prices reversal, not breadth, persistence or rival comparison (see the review below).

### Limits

From the note: it takes pure records of a fixed factorisation, arbitrary joint unitary control on $S$ and a coherently controlled device; when spatial separation or a conservation law blocks joint operations, only the complement condition (necessity) survives. A mixed-input version is a reset into a paid sink that restores no interference. Which operations are possible in the unrestricted world is left open.

### Checks

`checks.txt` reports all finite checks passed (the 168-antichain double blocker, copy and phase costs for 2 to 8 sites, the three-share code, 1,600 union and angle triangle checks, 25 duration triangles, 25 isometry pairs and the moving-frame example). `verify.py` was not run for this entry.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. Theorems 1 to 4 were checked by hand and agree; the reviewer re-ran `verify.py` in isolated mode and got 17 of 17 lines identical to `checks.txt`. Most of that output is a fixed string printed after assertions pass, so a match means no assertion failed, not that independent numbers agree; the checks use finite instances (fixed seed) and prove nothing in general. They are not tautological: the monoid, the 168-antichain double blocker, the Uhlmann-against-reduced-state check and the Cayley completion are real tests.

- **The headline drops its conditions.** "Sufficient for coherent alignment precisely when it intersects every group that can still reveal a difference" holds for pure global records and arbitrary joint unitary control on $S$, with a coherently controlled device and a declared factorisation. Sufficiency presupposes the operation can be implemented.
- **"Agree by any means fails the triangle inequality" is over-strong.** The example is a hand-built three-state monoid with three operations (the note itself calls it a possible restricted reset interface). The exact global price is infinite for distinct pure states, so the statement is about a stated interface of reset operations.
- **Metric needs positive prices.** The arrival-time version allows zero arrival, where it is only a pseudometric; the ultrametric statement does not say so.
- **Mixed inputs without a control line** are asserted as a sketch rather than proved; correct as a sketch.
- **Not checked.** The note's first section attributes statements to the author from earlier material that the reviewer did not open; the attributions are not reproduced here and could not be confirmed.
- **Relevance.** The note is about the cost of undoing a difference. It does not bear on the furnace comparison. Its one use there is a no-go: separation can grow exponentially in depth while breadth stays at one bit, so separation is not a proxy for lushness.

### Waiting on the author

1. Is the price of undoing a distinction (access, time or action) a quantity the framework wants beside breadth, for example in the account of recoverability and harm, or is it to stay outside the count, as the note itself says it must by default?
2. Which of the three currencies (carriers reached, time of earliest alignment, action) is the one the framework would use for the reversibility of a loss?

### Sources

Research note 21 by Astra 6.3 (an AI system). These are not the author's words.

- [`Consequential-Separation-r1/Consequential_separation.md`](../../../research/Consequential-Separation-r1/Consequential_separation.md): the theorems, prices, profile and persistence test.
- [`Consequential-Separation-r1/checks.txt`](../../../research/Consequential-Separation-r1/checks.txt): the finite checks.
