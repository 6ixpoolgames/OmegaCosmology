# Who can change what counts as success?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-revision-of-ends.html)

> In a two-qubit model a retained central veto over a priority costs log2(4/3) = 0.415 bits of recorded breadth per decision when the command is read in its control basis, while a centre that dictates either end ties with local revision when the command is read only in the complementary basis, so a difference in authority over ends can be invisible to the record count.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Can two different responses beat two copies of the better one?](2026-12-14-quantum-singleton.md), [What does it cost to keep a rival from returning?](2026-12-14-singleton-and-renewal.md)
- **Needed by:** [Can a bounded singleton win under uncertainty?](2026-12-14-control-and-adapters.md), [Is a perfectly coordinated plurality a singleton?](2026-12-14-coordination-and-refusal.md), [Can excision beat the best nonexcisive policy?](2026-12-14-last-independent-route.md), [How much margin does the last word require?](2026-12-14-margin-of-control.md), [Can a lusher world lose the ability to value anything differently?](2026-12-15-value-drift.md), [Can ends that change separately create the information that makes them productive?](2026-12-26-how-ends-become-informative.md)
- **Supports:** [Excision and excisive policy](../concept/excision.md), [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md), [Stewardship under capability asymmetry](../concept/stewardship-and-asymmetry.md)

**In brief (paraphrase).** Research note 36 asks what it takes for a regulator's end to be its own, and what the centre pays to keep the last word on that end. An end is operative if a register $G$ fixes which of two incompatible outcomes counts as success, and the regulator keeps protecting that outcome as the routes to it change. In a two-qubit toy the price of a retained veto is positive when one record is read and zero when another is, so the note concludes that authority over ends and a positive rate of recorded breadth do not go together by necessity. **The conclusion is conditional on the readout, and the note leaves the question of independent valuers open.**

**In the book (15 Dec 2026, compiler).** `manuscript (12_The_last_word)` §12.4 and `manuscript (18_Correction)` §F.2 use the test of an end: see what is protected when the routes to it change. The book does not use the prices of a veto.

### What is shown, and under what conditions

A command carrier $M$ and a priority register $G$ (initially 0) each hold one excitation on two rails. On a locked route the regulator cannot change $G$. On a writable route it can rotate $G$ to either value before the deadline, and the centre has no gate in that region. Later means are fully delegated. The operation is chosen before the draw, and there is no ancilla, uncounted key or pre-entangled receiver.

- **Ceilings on the joint word $(M,G)$.** If both commands leave $G$ writable, 4 words and 2 bits are possible. If at least one command forces $G=0$ even against a local write, at most 3 words remain, so the ceiling is $\log_2 3$ and the gap is $\log_2(4/3)=0.4150375$ bits per decision, attained. If the centre must dictate either end (two commands forcing different results) at most 2 words and 1 bit remain.
- **A directed local write.** If the local write follows a recorded assessment $L$ with probability $3/4$ the entropy is $1+h_2(1/4)=1.8113$ bits, a margin of 0.2263156 bits over the veto ceiling. It vanishes if $L$ settles $G$ with certainty.
- **Repeated decisions.** A retained veto over $N$ independent decisions allows at most $N\log_2 3$ bits against $2N$ for local revision, an effective-count ratio of at least $(4/3)^N$.
- **Block vetoes.** A blanket veto over a whole block of $d$ priority values is far cheaper than separate ones: eight successive one-bit vetoes cost 3.32030 bits, a single 8-bit blanket veto ($d=k=256$, one forbidden value) costs 0.00562, and dictating any one of 256 patterns costs 8.
- **The readout decides.** Let the selector read the command in the control basis with probability $r$ and in the complementary basis otherwise. Local revision records 2 bits, the best veto records $1+\log_2(1+2^{-r})$, and central dictation records $2-r$. At $r=0$ the Bell state $(|00\rangle+|11\rangle)/\sqrt2$ gives 2 bits with no local write authority at all, so dictation, veto and local revision tie. A second implementation that copies its control-basis label to an outside register on a fraction $r$ of trials adds $r$ bits to all three and leaves the gaps unchanged.

**Conditions.** The score is the Shannon entropy of the recorded joint words $(M,G)$ and the readout. A veto is an exactly locked rail, and approximate vetoes are not treated. The tie at $r=0$ holds for the choice of record, not for any physical advantage of dictation.

### Worked example: three rules, same two qubits

With the command read in its control basis ($r=1$): local revision gives 2 bits, a retained veto at most $\log_2 3=1.585$ and dictation of either end 1 bit. The veto costs 0.415 bits and dictation 1 bit. With the command read only in the complementary basis ($r=0$) all three give 2 bits. At $r=1/2$ the values are 2, 1.77155 and 1.5. The same qubits and the same circuit realise both regimes, which is why the note says that a variable priority does not show a live right of revision, and a tie in records does not show equal control.

### Limits

**From the note.** The example has two priorities and a regulator. It does not establish the extinction of every other valuer, rule out the regeneration of independent agency, or show a cosmologically dominant singleton. It defeats the proposed universal inference from losing authority over ends to losing a positive rate of recorded breadth. A centre may irrevocably commission the process that later resists its corrections. If that resistance counts as independent local authorship, reproducing it concedes the plurality. If authorship is defined by origin, a further ethical premise is needed. The note leaves open whether caring that caring can continue is fully met when every future instance of caring is an instrument of one unanswerable end.

**Interpretation (compiler).** The note defeats a universal inference, that losing authority over ends always lowers recorded breadth at a positive rate. It neither supports nor refutes any claim about how the thesis ranks excision, and it shows no strict gain from excision either. Where the three tie ($r=0$), the thesis gives [no verdict](https://omegacosmology.fyi/web/claim/thesis-proposal.html#does-a-tie-mean-equal-value) between them (added 15 December 2026).

**Later work (15 Dec 2026, compiler).** [Research note 50](2026-12-15-value-drift.md) uses this note's test of an operative end in a world with no centre. Standards copied from freely chosen teachers drift, almost surely, to a single end on the course with the most lushness. The ability to adopt another end can go without anyone holding a veto.

**Later model (26 Dec 2026, compiler).** In a model with a hidden, drifting coupling between two workshops, ends revised separately can build the match between them, and one controller can also reach the best rate ([how ends become informative](2026-12-26-how-ends-become-informative.md)).

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (NumPy needed, no network, subprocess or writes), run in a clean folder and matches `checks.txt` exactly. The block formulas were recomputed in exact fractions. A hill-climb over general complex two-qubit states, with the veto and dictation constraints imposed, reproduced the three optima at $r=0,\ 0.25,\ 0.5,\ 1$ and never exceeded them (veto 2.0, 1.8804, 1.77155, 1.58496).

- The headline joins two readout regimes: the veto cost is for $r>0$ and the free dictation is for $r=0$. At $r=0$ the veto and local revision also reach 2 bits, so it is a three-way tie caused by the choice of record.
- For $r>0$ dictation is dearer than a one-sided veto (at $r=1$, 1 bit against 0.415). "Last word" means the exact veto in the first claim and full dictation in the second.
- The step from "rate of recorded breadth" to the success measure of Book I is not argued, and the entropy of the command itself counts as breadth.
- Approximate vetoes, ancillas and a lottery over programmes are outside, and these are what make the three-word and two-word ceilings hold.
- Not tested by the script: that the veto class formalises "keeping the last word", the repetition claims beyond the count $3^n$, and the larger block rows (formula only).

### Waiting on the author

1. Which control is "the last word" for the thesis: a one-sided veto over an end, or the power to dictate it?
2. If a centre's authority over ends leaves the breadth count unchanged at one readout and lowers it at another, which readout is the right test of a lost independent valuer?
3. A process the centre commissions that then upholds its own revision against every objection: does it count as the independent source of correction the thesis cares about, or does origin settle it?

### Sources

Research note 36 by Astra 6.3 (an AI system). These are not the author's words.

- [`Revision-of-Ends-r1/Revision_of_ends.md`](../../../research/Revision-of-Ends-r1/Revision_of_ends.md): the priority register, the ceilings, repeated and block vetoes, the quantum readout and the omnigenerative singleton.
- [`Revision-of-Ends-r1/checks.txt`](../../../research/Revision-of-Ends-r1/checks.txt): the finite checks.
