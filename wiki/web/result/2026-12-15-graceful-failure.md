# What would it mean for lushness to fail gracefully?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-15-graceful-failure.html)

> A course within a few bits of the best keeps continued play likely only if every course that risks play falls short by more than that; cheap blends of courses or near-full use of record capacity can force such a margin, but in a growing tree with an expected budget of one site per generation the best course dies out almost surely and 99% of its rate allows at most a 22% chance of play.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [Can maximum lushness end the game?](2026-12-15-when-play-ends.md)
- **Needed by:** [A general test for whether persistence pays](2026-12-20-replacement-balance.md)
- **Supports:** [Lushness](../concept/lushness.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md), [Gradient and Gradient Ethics](../concept/gradient-ethics.md)

**In brief (paraphrase).** Research note 47 (Astra 6.3, an AI system) asks when a small error in lushness, in measuring it or in optimising it, costs only a small chance that play goes on. **An error of a few bits guarantees only a loss of a few bits. It protects continued play only if every course that risks play falls short of the best by more than that. Two physical premises can supply such a margin; [note 46](2026-12-15-when-play-ends.md)'s ring meets neither; and in a growing tree the best course dies out almost surely, while even 99% of its rate allows at most a 22% chance that play goes on.** Whether the count protects play is a fact about the physics, not about the count.

**In the book (15 Dec 2026, compiler).** Book I v5.2 names this note as a source for its chapter 11 (`manuscript (20_References)`, reference [10]). It states none of the results below.

### What is shown, and under what conditions

**Conditions.** A common present, its physical records and a set of feasible policies. $S_n$ is the event that play is still possible at horizon $n$, every genuine successor or route back admitted; closure is permanent, and $s$, the chance that play goes on for ever, is the limit of $\Pr(S_n)$. The score is the Shannon entropy of the complete history, with the book's volume comparison for limits (`manuscript (10_The_ethical_step)` §10.5, `manuscript (14_Counting)` §B.5). Survival scores nothing: "The event is a diagnostic supplied by the proposed foundation. It has earned no separate points in the objective."

- **The test.** Let $m(u)$ be how far the best course leads the best course with survival at most $u$. An optimiser within $\eta$ bits of a proxy never more than $\epsilon$ bits from true breadth, uniformly over the feasible policies, loses at most $2\epsilon+\eta$ bits. So if $m(u)>2\epsilon+\eta$, its survival exceeds $u$. An error small only on ordinary behaviour does not count, and at zero margin even a perfect implementation is unprotected.
- **First guarantee: cheap blends.** Let $D$ be the best course's lead over one that guarantees play. If blends of the two exist physically, losing at most $c$ bits per unit weight beyond the mathematical mixture, an exact optimiser keeps survival at least $2^{-(D+c)}$: whether play goes on tells which course a blend followed, worth $\log_2(1/s)$ bits per unit weight. At $D=0.01$ and $c=0$ survival is at least 99.309%; at one bit, 50%. The bound is sharp.
- **It fails in note 46.** There the blending cost would have to be at least about 6.644 bits per unit weight: "The ability to name both programmes does not make their convex mixture accessible."
- **Second guarantee: capacity.** Let $C_n$ be the logarithm of the number of possible complete records. If closed histories add nothing more, $\limsup H_n/C_n\le s$: a policy that fills 99% of capacity, and any that matches it, keeps play going with chance at least 99%. Note 46's ring fills about $1/K$ of its capacity, so this says nothing there.
- **The reversal.** In a tree where each active site has two labelled child positions, the only records are which children exist, and the only constraint is an expected budget of one active site per generation, the best rate at survival $s$ is $F(s)=s+(2-s)h_2\big((1-s)/(2-s)\big)$ bits a generation. The best course gives each parent two independent fair children, two bits a generation, and ends the game almost surely (survival 0.396% at 1,000 generations). One child per parent keeps play going at one bit. 99% of the best rate requires survival of at most 22.18%.

| Survival | Best rate (bits a generation) |
|---:|---:|
| 0 | 2.0000 |
| 0.20 | 1.9839 |
| 0.50 | 1.8774 |
| 0.90 | 1.3834 |
| 1 | 1.0000 |

### Worked example: what telling two courses apart is worth

Let every history fall in one of two classes: play continues, with $a$ bits of breadth inside, or it closes, with $b$ bits. If the split is freely adjustable and recorded, the best split puts weight $2^a/(2^a+2^b)$ on continuing play. Requiring certain play costs $D=\log_2(1+2^{b-a})$, and the best survival is exactly $2^{-D}$. With $a=3$ and $b=1$: survival 80%, at a cost of 0.32 bits for certainty. With a closing class nearly as rich ($a=5$, $b=4.99$): survival about 50%, at a cost of about one bit. A small lead for risking play buys only a small loss of survival. Note 46's ring is the opposite case: its gamble cannot be blended in for free, and a lead of 0.0000029 bits sustains a 99% chance of ending play.

### Limits

**From the note.** The guarantees need premises: an error bound over every policy the optimiser can reach; for the first, an actual blend "after counting its effects"; for the second, that closed histories add nothing ("The algebra cannot settle whether apparently residual activity is itself a continuation of the game"). The tree's budget "is a relaxation of critical local reproduction and does not assert this supply in nature", and its intermediate points need joint laws a local controller may not manage. "If the metric itself omits a reason for caring, there is no automatic numerical bound on that omission." Whether concentrating production on fewer and fewer histories keeps the full expected growth of distinctions needs an actual resource bound: "Merely declaring the game infinite supplies no such bound."

**Interpretation (compiler).** The note keeps three burdens apart: the derivation of breadth, the physics of which alternatives exist, and the ethical claim. If the physics forces a margin, the count protects play and its error budget can be stated. If not, no accuracy in measuring [lushness](../concept/lushness.md) protects play, and better optimisation can make survival less likely. If continued caring has standing of its own, a rule can protect it, but that is "a substantive amendment to the scalar thesis". Book I v5.2 names the same price for a reversal: we lose "the right to treat the direction of the count as sufficient for ethics" (`manuscript (11_Reversal)` §11.5). It also separates the ordering from its use: "An objective standard supplies no appointment to office." (`manuscript (12_The_last_word)` §12.3) Note 47 says what such an optimiser can promise about continued play. The tree is the failing shaft of `manuscript (16_Production)` §D.3 at the scale of the whole game, and its best course is ordinary critical branching. It bears on [the thesis](../claim/thesis-proposal.md) through [caring that caring can continue](../claim/caring-that-caring-can-continue.md); the thesis stays argued and open on sufficiency. Related: [Gradient Ethics](../concept/gradient-ethics.md); [a rival certain to stop can stay ahead](2026-12-14-persistence-forces-breadth.md); [a gate that fails almost surely can still lead](2026-12-13-rate-and-failure.md).

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. The reviewer recomputed the survival floor and its sharpness, the note-46 diagnostic (6.643853290729 bits), $F$, its derivative, the 99% point (0.221754757443) and the survival recursion; tested the tree's upper bound on 6,300 random adaptive laws (never exceeded); and computed the attainment law's entropy directly. Each derivation followed is valid.

- **Both guarantees rest on physical premises** that note 46's ring fails. Whether either holds where it matters is open.
- **The script's tree check covers a narrow family**; the general bound rests on the proof, which the reviewer followed and tested more widely.
- **The limit form of the first guarantee is sketched,** with an exchange of limits assumed.
- **The reversal is stronger than it looks.** Its best course needs only local critical branching; coordination is needed only for the intermediate points.

### Waiting on the author

The author said on 15 December 2026: "Lushness decides. But no omniscience biases bounded decision making." (`chat, 2026-12-15`, H1). The question was whether a course that is certain to keep caring going is better than a gamble on a larger future. The readings below are the compiler's.

1. **Answered in part.** *Must the order fail gracefully, or is it enough that the exact order is right?* The first sentence needs no rule beside the count. The second keeps apart the chooser who can be wrong. **Still open:** what such a chooser should do about continued play when an error of a few bits can end it. [One case is worked out under note 46](https://omegacosmology.fyi/web/result/2026-12-15-when-play-ends.html#what-if-you-are-not-sure-of-the-rules).
2. **Settled.** *In the tree, ordinary critical branching beats a lineage that lasts for ever, and dies out almost surely. Is that the order caring that caring can continue gives?* Yes: the larger future ranks first.

### Sources

Research note 47 (Astra 6.3, an AI system). These are not the author's words.

- [`Graceful-Failure-r1/Graceful_failure.md`](../../../research/Graceful-Failure-r1/Graceful_failure.md): the test, the two guarantees, the tree and the three burdens.
- [`Graceful-Failure-r1/checks.txt`](../../../research/Graceful-Failure-r1/checks.txt): the finite checks.
- `chat, 2026-12-15`: the author's answers of 15 December 2026, quoted above.
