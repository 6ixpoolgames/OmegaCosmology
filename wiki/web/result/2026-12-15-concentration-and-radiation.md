# What breaks the advantage of concentration?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-15-concentration-and-radiation.html)

> Putting future work on fewer histories loses when doubling the input buys less than twice the breadth; when every active line must write into one shared bank of identical light modes, every programme with any chance of ending play loses at a positive rate, so the best programmes keep play going, while new modes, idle spares put to work or a known deadline can undo this.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [Can maximum lushness end the game?](2026-12-15-when-play-ends.md), [The present frame on an Everettian block: order, forgotten records and late cuts](2026-12-14-present-frame-and-forgotten-records.md), [Can the dying walk beat the persistent circuit in a finite physical system?](2026-12-14-physical-return.md)
- **Needed by:** [Can the survivors build their way out of diminishing returns?](2026-12-15-building-channels.md), [Extinction and the work that survives it](2026-12-20-extinction-and-production.md), [Which order does a machine that makes new machinery select?](2026-12-26-the-order-a-machine-selects.md)
- **Supports:** [The rate principle (conditional): a guaranteed rate beats every finite head start](../claim/rate-principle.md), [Persistence and the persistence filter](../concept/persistence.md)

**In brief (paraphrase).** Research note 48 asks when it pays to put all future work on a few histories rather than some on every one. [Research note 46](2026-12-15-when-play-ends.md) had built a ring of lines in which every breadth-maximising policy gambles on ending play, because two lines together earn exactly what they would earn apart. Note 48 names what reverses that, diminishing returns: "Spreading the work wins when doubling the input buys less than twice the additional breadth." It then derives such a shortfall from physics rather than assuming one: identical photons sharing one set of modes have fewer distinguishable arrangements than photons kept apart. **In that device every programme with any chance of ending play loses at a positive rate, so the best programmes keep play going. New modes, spare supplies put to other work, or a known deadline can undo this.**

**In the book (15 Dec 2026, compiler).** The count of identical photons in shared modes is in `manuscript (11_Reversal)` §11.3 and `manuscript (17_Pressure)` §E.5. The book does not use the ring in which every line writes into one shared bank.

### What is shown, and under what conditions

**Conditions.** Two policies start from one recorded fair draw, at [one physical cut](2026-12-14-present-frame-and-forgotten-records.md), with the same equipment and stores. One policy, *spread*, works on both outcomes; the other, *concentrate*, does twice the work on one outcome and none on the other. Nothing passes between histories, and the later production law is the same wherever work is done. Breadth is the Shannon entropy of the complete record in bits ($H=\log_2L$ in Book I's notation).

- **The test.** If $G(x)$ is the extra breadth bought by input $x$, spreading leads by $G(1)-\tfrac12G(2)$. A constant shortfall every round eventually covers any fixed head start, as the [rate principle](../claim/rate-principle.md) says; a one-off shortfall need not.
- **Dependence alone is not enough.** A reversible gate can make two outputs share 0.188722 bits on every use and leave the total unchanged: the second output gains exactly what they share. Note 46's correlation cost something only because it held each output's own breadth fixed.
- **Counting modes.** One photon in a packet with two polarisation modes has two distinguishable records. Two identical photons in the same packet have three ($|2,0\rangle$, $|1,1\rangle$, $|0,2\rangle$), not four. Two photons on half the histories give at most $\tfrac12\log_23=0.792481$ bits against one: a shortfall of 0.207519 bits per use, with no interaction. In general $n$ identical photons in $M$ modes carry $\log_2\binom{n+M-1}{n}$ bits, and each extra photon adds less.
- **The forcing device.** Take note 46's ring: up to $K$ lines, each of which may pass on, split in two or end, leaving one successor on average. Each round every active line sends one excitation into a common bank of $M$ modes, then the bank is sealed. Spare supplies exist on every history but stay idle. If $s$ is the chance that play never ends, every programme falls behind the single continuing line by at least $d_M(1-s)$ bits a round in the long run, with $d_M=\log_2\frac{2M}{M+1}$ (0.415 for two modes). "Every programme admitting permanent closure with positive probability loses at a positive rate." A programme within $\epsilon$ bits a round of the best must keep $s\ge1-\epsilon/d_M$.
- **Storage.** If lines may save excitations and code across rounds, the long-run rate is at most $1+sMg(1/(Ms))$ bits a round, where $g$ is the entropy of a thermal mode. It rises strictly with $s$. With two modes: 3.755 at $s=1$, 3.000 at $s=\tfrac12$, 1.142 at $s=0.01$.
- **A broadband line.** At the same mean power and number of signal families, a fraction $s$ of histories can supply at most $\sqrt s$ of an ideal line's leading capacity: one per cent of histories, at most ten per cent. In the three-dimensional field of [note 16](2026-12-14-physical-return.md) the fraction is $s^{1/4}$. To match the continuing line, survivors need about $1/s$ times as many families.
- **A bounded region.** Assuming nuclearity, a standard hypothesis of local quantum field theory that bounds how many states can be made locally at limited energy, an arbitrarily rare set of histories in a fixed region at bounded mean energy contributes vanishingly little. "It does not establish strict loss at every nonzero risk."

| Round | Lead of the always-risk policy (bits) |
|---:|---:|
| 1 | 1.000000 |
| 10 | 0.337492 |
| 11 | 0.131152 |
| 12 | −0.075777 |
| 100 | −18.336837 |

Two positions, two modes. The risk-taker's lead is $(2+d)(1-2^{-N})-Nd/2$ after $N$ rounds, with $d=0.415$.

### Worked example: two positions, two modes

Start with one line in a ring of two positions. Each round a single line can route its successor left or right on a fair draw (one bit), or make both occupation bits fair (two bits), which leaves none, one or two lines. Its excitation then writes one of two words into the bank (one bit). The safe policy earns 2 bits a round for ever. The risk-taker earns 3 bits a round while it still has one line. Once it splits, half its histories are empty and earn nothing, and half hold two lines, which earn 2 bits of choices plus $\log_23$ from two excitations in two modes: $(2+1.585)/2=1.792$ bits a round on average, 0.208 short of 2. Its early lead peaks at 1.49 bits after three rounds and is gone after eleven. From round 12 it trails, and by round 100 it trails by 18.3 bits. Over an indefinite future it loses without bound.

### Limits

**From the note.** "The choice of a common bank is a physical restriction." If two photons can travel in separate slots, all four words return and this loss disappears; a retained source label or memory does the same. The forcing result "can fail if the rival opens new modes or uses the dormant supplies for other work." Closed histories may stay productive through the substrate, and survivors may build new channels; a local deficit decides only if it outweighs those over the horizon. "At a finite horizon the early lead matters." "None of these calculations bounds the entire history of our universe."

**Interpretation (compiler).** Note 46 left open whether maximising breadth reliably keeps play going. In note 48's devices it does, whenever concentrated work must pass through the same finite channels: crowded modes, a fixed line, a bounded region. There the breadth order agrees with a preference that an earlier draft, v5.1, set beside it: "Another might seek the longest continuation of any capacity to respond." (`manuscript (13_Thesis)` §13.2) The two can still part when survivors can open new channels, which [note 49](2026-12-15-building-channels.md) takes up. The thesis stays argued and open on sufficiency.

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only, no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. The gate, the mode counts, the capacity bound (on 20,000 random laws), the two-position profile (by enumerating every history to round 5), the ring bound for four positions, and the storage and broadband formulas were recomputed. The field-theory inequality was tested on 36,004 random finite cases that are not diagonal, with no violation.

- **The headline drops what decides it**: one shared bank of indistinguishable modes, idle spares, no new modes, and the indefinite comparison.
- **A known deadline favours risk late.** In the two-position device the best programme for a fixed end risks the line only in the last three rounds, and then leads by 1.49 bits at every horizon.
- **Spreading** here means keeping activity on every history of a draw, not dividing work among agents.
- **The bound is not tight.** With four positions, a policy that always gambles trails by 0.42 bits a round in the long run, against a guaranteed 0.31.

### Sources

Research note 48 by Astra 6.3 (an AI system). These are not the author's words.

- [`Concentration-and-Radiation-r1/Concentration_and_radiation.md`](../../../research/Concentration-and-Radiation-r1/Concentration_and_radiation.md): the test, the mode count, the forcing device, storage, the broadband line and the local field bound.
- [`Concentration-and-Radiation-r1/checks.txt`](../../../research/Concentration-and-Radiation-r1/checks.txt): the finite checks.
