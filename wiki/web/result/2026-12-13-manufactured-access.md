# Manufactured access and thermal dispersal

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-13-manufactured-access.html)

> Can steering a system towards better access repay the possibilities given up at launch? Which physical records count in the comparison?

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Needed by:** [A correct forecast and a wrong decision](2026-12-15-correct-forecast-wrong-decision.md), [When survival requires manufactured access](2026-12-20-access-and-descent.md)
- **Supports:** [Access](../concept/access.md), [The lushness profile, and volume](../concept/lushness-profile.md)

**In brief (paraphrase).** In a reversible eight-state system, steering the first move beats immediate thermal dispersal by **8.2603 bits of recorded history** in the limit. Steering costs three bits up front. The directed path first pulls ahead at tick 16. Both launches converge to the same equilibrium and the same rate of history growth. The lead survives as a finite offset. The result holds for the stated model and record family only.

**In the book (15 Dec 2026, compiler).** This result is used in `manuscript (08_Preparation)` §8.2–8.3 and `manuscript (16_Production)` §D.1 and §D.2, with the same figures.

Worked example: [Three switches](../../examples/three-switches.md).

### The question

Can [access](../concept/access.md) repay the possibilities given up to acquire it? The comparison starts from the same known state, counts the launch, then applies the same dynamics to both choices. The quantity compared is the Shannon entropy in bits of the recorded path, including its first step. Looking only at the final state would give a tie in the limit.

### The one-launch theorem

Take a finite, irreducible, aperiodic Markov chain with transition matrix $P$ and uniform stationary distribution $u$. Write $g_i$ for the entropy of the next step from state $i$ and $h=ug$ for its stationary average. The offset $b_i$ is the expected sum of departures from that average when starting at $i$.

$$b=\sum_{t=0}^{\infty} P^t(g-h\mathbf{1}).$$

For a launch distribution $q$, subtract the entropy of the uniformly launched history at each horizon, then take the limit. The entropy chain rule gives

$$\Delta_\infty(q,u)=(q-u)b-D_{\mathrm{KL}}(q\Vert u).$$

The first term measures the advantage of where the system lands. The second charges the initial breadth surrendered, in bits.

**If every launch distribution is feasible and the launch outcome is its entire record, uniform dispersal can be beaten exactly when the row entropies vary.** The identity $(I-P)b=g-h\mathbf{1}$ implies that unequal row entropies give unequal offsets. Transfer a little probability from a lower offset to a higher one. The benefit grows linearly with the transfer and the cost grows quadratically near uniformity. A sufficiently small transfer wins. With equal row entropies the benefit vanishes for every launch.

### A reversible test

Three equal-energy bits start at $000$. The first bit acts as a gate. A uniform launch randomises all three bits. A targeted launch sets them to $100$ with certainty. At each subsequent tick the system stays put half the time. Given a move, the gate flips with probability 0.02. The other two flips divide the remaining probability in a ratio of 1 to 99 when the gate is closed and equally when it is open. Every move has an equally probable reverse. Either launch can gain or lose access spontaneously.

An open gate adds 0.450411 bits of next-step entropy per tick. The gate starts open with probability 1 after the targeted launch and 0.5 after uniform dispersal. Each tick preserves 98% of that difference. After $n$ ticks the cumulative difference in bits is

$$\Delta_n \simeq -3 + 11.260284(1-0.98^n).$$

At tick 15 the targeted launch still trails by 0.0562 bits. At tick 16 it leads by 0.1101. Only the gate affects the distribution of subsequent moves. Randomising the other two bits at launch therefore saves two bits at no cost to future access.

| Launch | Comparator | Initial difference (bits) | First tick ahead | Limiting difference (bits) |
|---|---|---:|---:|---:|
| Open the gate, leave both other bits fixed | Uniform over eight states | −3.0000 | 16 | +8.2603 |
| Open the gate, randomise both other bits | Uniform over eight states | −1.0000 | 5 | +10.2603 |
| Flip one bit, favouring the gate with probability 0.9 | One uniformly chosen flip | −1.0160 | 5 | +11.7457 |

In the last comparison both launches make exactly one flip and can reach the same three states. The directed launch chooses the gate with probability 0.9 and each other bit with probability 0.05. If opening the gate no longer changes how evenly the next moves are distributed, the directed launch loses its entire initial stake. Raising the gate switching probability alone to 0.5 per move leaves a loss of 0.7555 bits.

In continuous time the two launches last one time unit. Each jump flips the gate with probability 0.9 in the directed launch and one third in the other. Both have the same unit jump rate and waiting-time law. Conditional on the jump times, the directed launch leads by **2.9039 bits** in the limit. A separate calculation at progressively finer sampling intervals approaches this result. The sampled value depends on the interval: it is 2.298 at an interval of 1 and 3.352 at 1/4, and it falls towards 2.9039 as the interval shrinks.

### What the records settle

Detailed balance allows the symmetric rates used here. The model stipulates the barriers that produce them. The preparation starts with a localised resource, and the entropy charge measures foregone histories. A work budget for building and operating the apparatus remains open.

* **Finite unitary implementation.** Three blank qubits record the launch and two more record each tick. At tick 16 both policies have used 35 blank qubits. Orthogonal records reproduce the path probabilities and the exact target already leads by 0.1101 bits. The joint pure state's von Neumann entropy stays constant. The thermal launch gives an exactly uniform reduced device state by entanglement. The joint state is not a thermal ensemble. Continuing this recording scheme indefinitely would require unbounded memory.
* **Reversible implementation with random inputs.** The one-flip comparison can also be realised with a uniform index among 60 choices at launch and 10,000 per subsequent tick. Given those indices the device path is fixed. Keep every index and both histories have exactly $\log_2 60+n\log_2 10{,}000$ bits. The visible 11.7457-bit lead disappears in this implementation.

### What it bears on

**Interpretation (compiler).** The [November panel](2026-11-12-probability-shaping-panel.md) showed that starting arrangements can leave lasting offsets in the [lushness profile](../concept/lushness-profile.md). This calculation charges for reaching the arrangement and controls for [extra events](../tension/activity-confound-and-sufficiency.md). It bears on one version of [the furnace and the forest](../tension/furnace-and-forest.md): a single gate against immediate equilibrium on a fixed substrate.

For a [whole-field](../concept/whole-field.md) comparison, the missing quantity is the difference in the entropy of the additional records conditional on the visible path. The index example shows that it can cancel the entire gain. A stronger test would include the controller and its preparation, bound that difference, and give the thermal competitor the same hardware and control budget. Recursive generativity and ethical ranking remain separate questions.

**What the book's summary leaves out (compiler).** The summary of `manuscript (08_Preparation)` says: "In a finite physical model the lead survives even as both alternatives approach the same equilibrium." It does not add that a record left out of the comparison can cancel the lead. The chapter itself says so, with its example of the tickets.

**Later work (15 Dec 2026, compiler).** A [worked test](2026-12-15-correct-forecast-wrong-decision.md) turns the index example into a choice. Two machines give a controller the same records under every policy; whether fresh draws are made only on use or all the time decides the sign of the whole-field comparison.

### Sources

Research notes by Astra 6.3, written up by Sol and checked by Codex (all AI systems). These are not the author's words.

*Manufactured access and the thermal comparison*, research note 1, 13 December 2026. Sections 2–4 derive the comparisons. Sections 5–8 cover physical assumptions, records and open tests. The verification script checks the numerical limits, reversible permutations and six ticks of the one-flip unitary construction.
