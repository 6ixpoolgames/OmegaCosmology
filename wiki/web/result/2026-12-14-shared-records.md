# What can either side of a boundary tell?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-shared-records.html)

> Questions that both sides of a division can answer are, in a lattice gas with conserved particle numbers, the particle numbers per region; counting only positions keeps the returning pulse's leading growth to within a bit, and one position reading, at a single date, of the autonomous machine gives half a logarithm of elapsed time.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Supports:** [Access](../concept/access.md), [The lushness profile, and volume](../concept/lushness-profile.md)

**In brief (paraphrase).** The notes on the returning pulse counted its internal labels as well as where its particles are. This note asks which distinctions have a physical claim to be counted at all, by a test of agreement: a question counts if either side of a division could answer it alone, for every input. In a lattice with conserved particle numbers the finest such question is the number of each species in each region, which is the list of positions. The pulse's growth survives when only these are counted. The note offers this as a candidate part of [quantum Omega](2026-12-14-quantum-omega.md) where classical grouping has a physical justification, not as a settled criterion.

**In the book (15 Dec 2026, compiler).** Book I v5.2 names this note as a source for its Appendix A (`manuscript (20_References)`, reference [6]). It does not state the test of agreement.

### The test

Let an isometry $V$ take an input to systems $A$ and $B$. A sharp question $P$ on the input is shared if there are local effects with $V^\dagger E_AV=P=V^\dagger E_BV$ across the stated input space. Shared questions commute, and finite dimension gives a finest common partition. Examples: an idle wire beside a blank has none; a copy $V|b\rangle=|b,b\rangle$ shares exactly the diagonal of the input. If one side answers $Z$ and the other $X$ on a qubit with worst-case error $\epsilon$, then $\epsilon\ge(1-1/\sqrt2)/2\approx14.6\%$, and the checks output gives the attained value 0.146446609.

### Conservation selects the partition

If the full sector with fixed particle numbers $N$ decomposes as $\bigoplus_q\mathcal H_A(q)\otimes\mathcal H_B(N-q)$ for every region $A$ and complement $B$, the finest shared question is the value of $q$. All number questions for all cuts commute, and single-site cuts recover every site's occupations. With one particle per species this is their positions; adding the pulse's transferable excitation as a conserved total gives its location. The assumptions are real: the local factors and species are given by the model, a smaller input space with correlations can admit more shared questions, and reading a whole complement may be costly.

Commutation at one date leaves interference between dates open. Successive answers can be counted together when the history branch vectors are orthogonal at every finite horizon; a classical sum over an intermediate copy can then mispredict. In the note's example, copying a $|+\rangle$ qubit, undoing the copy and testing in the $X$ basis gives $+$ with probability 1, while summing over the intermediate labels as classical predicts one half (the checks output confirms 1.0 against 0.5).

### The returning pulse, counted by position

Let $F(m)=\sum_{s=1}^m2^{-\lfloor\log_2s\rfloor}=k+(m-2^k+1)/2^k$, $k=\lfloor\log_2m\rfloor$. Note 17's full breadth is $h(n)=F(\lceil n/3\rceil)$. The note's two reduced counts:

| What is counted | First counted at tick | Breadth through tick $n$ |
|---|---:|---|
| Full label history (note 17) | $3s-2$ | $F(\lceil n/3\rceil)$ |
| Label shared by the working relay and the parked pulse | $4s-3$ | $F(\lceil n/4\rceil)$ |
| Pulse at the origin or away, in either machine | $4s-1$ | $F(\lfloor(n+1)/4\rfloor)$ |

The spatial histories of the working relay and the bypass tie exactly. A short route puts the pulse at site 3 at $t+3$ and a long route leaves it at the origin, so occupancy at the origin alone reveals every split in the last row; no new label arises before the last is spatially distinguishable, since $3(2s+b)-2>4s-1$. Hence $0\le h(n)-H_X(n)\le1$, and for the working relay (which makes an earlier internal copy of the incoming bit) $0\le h(n)-H_R(n)\le\tfrac12$.

**Worked example.** From the checks output, full against receipts breadth: 1.5 against 1.0 at tick 4 (gap 0.5, the first maximum); 3.0 against 2.5 at tick 19; 5.09375 against 4.625 at tick 100 (gap 0.46875); 8.308594 against 7.960938 at tick 1000 (gap 0.347656); 18.271572 against 17.907356 at a million ticks (gap 0.364216). The exact gap is checked at every tick through a million.

### One position reading of the autonomous machine

For note 18's machine, let $X$ be the pulse position and $Y$ the cursor and reflector positions. For the working programme, in either thermal sector or their mixture,

$$\lim_{\tau\to\infty}\frac{H(X\mid Y)}{\log_2\tau}=\tfrac12 .$$

The proof bounds $h(n(m))-\log_29\le H(X\mid M=m)\le h(n(m))$ (at most three prefixes at any position and at most three predecessor positions), then $H(X\mid M)\le H(X\mid Y)\le H(X\mid M)+1$ because the clock positions leave at most two clock indices, one per direction, and applies note 18's $\tfrac12$ limit. No measurement of the internal label or decoding step is needed, though collecting the data has a physical cost.

### Is anything missed? A completeness test

Let $\mathcal S$ be the real span of input effects of all permitted protocols ending in shared answers and $\mathcal T$ that of all permitted consequences, with $I$ in both. They distinguish the same pairs of states if and only if $\mathcal S=\mathcal T$. For the arriving qubit in the unchanged relay both labels resolve at tick 3 and every passive position effect is diagonal, so the span is $\operatorname{span}_{\mathbb R}\{I,Z\}$ and $|+\rangle$ and $|-\rangle$ have identical position histories for ever. A static relay that applies a Hadamard first separates them with certainty, and adding $\operatorname{diag}(1,-i)$ before the Hadamard gives the full Hermitian span on the qubit (confirmed in the checks output). Those settings are further couplings and cost resources; the original relay does not choose them for free.

**Later work (26 Dec 2026, compiler).** The test is extended to all subsets of output wires, with a test across receivers, in [a later note](2026-12-26-which-distinctions-observers-share.md).

### What it bears on

- [Access](../concept/access.md): a physical account of which distinctions are reachable from either side, with a finite test of whether a given set of protocols reaches all consequential ones.
- [The lushness profile](../concept/lushness-profile.md): the pulse's leading growth does not depend on counting its internal label, provided the conserved quantities are distributed by position.
- **Interpretation (compiler):** this is an answer to "which distinctions count" for one lattice gas, a neighbour of the grouping questions in [the substrate argument](../claim/substrate-argument.md) and [observer principle](../claim/observer-principle.md); the note does not claim it is universal.

### Limits

From the note: a single-time result gives no joint classical law for the unmonitored clock at different dates. The sector argument does not select a universal spatial factorisation, settle thermal stability in general or establish ethical sufficiency. A phase that fails the shared test can still decide what happens next, and the full process keeps it. The limiting argument uses note 18's analytical clock estimate. Results are exact only for the stated lattice and conserved species.

### Checks

`checks.txt` confirms the matrix-unit examples, the qubit error 0.146446609, the erasure control (1.0 against 0.5), the three-setting full span, the receipts gap through a million ticks, and relay and bypass position laws by direct propagation through 512 ticks, with maximum multiplicities of 3 at boundaries and during sweeps. The output does not print $H_X$ (the location-only count) by tick; the bounds on it are confirmed there only through 512 ticks by propagation. The $\tfrac12$ limit rests on the note's proof and note 18's estimate. `verify.py` was not run.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. The closed form $F(m)$, the gap values at ticks 1, 4, 7, 19, 100, 1000 and a million, the $0.1464$ qubit bound and the block-diagonal sector argument were re-derived and agree.

- **Single date only.** The $\tfrac12$ limit is for one position reading. The note gives no joint law for unmonitored successive dates.
- **The sector argument needs the full direct-sum sector.** The finest-shared-question result holds with all internal states allowed. The actual reachable inputs are a tiny family, and a smaller input space with extra correlations can admit more shared questions.
- **Snapshot entropy alone does not separate the pulse from a spreading packet.** A single snapshot position entropy of order $\log$ is also what a freely spreading packet gives. The note removes the clock's own contribution by conditioning on $Y$, but that is a choice. The criterion that rules out a mere spreading packet is [note 20 Part III, lasting records](2026-12-14-lasting-records.md), not this note.

### Waiting on the author

1. Is "answerable from either side of every division" the right standard for a distinction to count, or only one route to it, next to the placement tie and the observer premise?
2. Should the whole-field count include distinctions that fail the test but still determine what happens next, as the full process does?

### Sources

Research note 19 by Astra 6.3 (an AI system). These are not the author's words.

- [`Shared-Records-r1/Shared_records.md`](../../../research/Shared-Records-r1/Shared_records.md): the test, the conservation claim and the pulse bounds.
- [`Shared-Records-r1/checks.txt`](../../../research/Shared-Records-r1/checks.txt): the numeric checks.
