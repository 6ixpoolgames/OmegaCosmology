# How much can a repair still buy?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-remaining-access.html)

> In a sixteen-round model, one repair can recover three bits when the gate starts shut, but when it starts open even a fresh recorded lottery in every eligible round falls short, and so does every policy in the model (all-policy bound 1.588 bits).

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Needed by:** [Can the survivors build their way out of diminishing returns?](2026-12-15-building-channels.md)
- **Supports:** [Access](../concept/access.md), [Recoverability and non-erasure](../concept/recoverability.md), [The thermal baseline](../concept/thermal-baseline.md)

**In brief (paraphrase).** One repair can repay a three-bit deficit when a gate starts shut. Start it open, give the controller a fresh recorded lottery at every eligible opportunity, and even the best programme in the same sixteen-round model falls short (the saved check bounds every policy at 1.588 bits). What matters is how much the controller can still improve on what the present will deliver anyway.

**In the book (15 Dec 2026, compiler).** `manuscript (16_Production)` §D.3 uses the ceiling on what an apparatus can still repay before a deadline.

### Two different questions

Fix the present $x$, a deadline $T$, the records counted and the policies $\Pi(x,T)$ the apparatus can actually implement. Include what the controller can observe, its remaining resources and which actions close off later choices.

For a particular event, ask how high its probability can be made. The best chances of two different events may require incompatible policies. For [lushness](../concept/lushness.md), compare joint histories under one policy at a time. Against an available reference policy $0$, the largest possible improvement in bits is

$$C_x(T;0)=\sup_{\pi\in\Pi(x,T)}[H_\pi(T)-H_0(T)].$$

A policy that works gives a lower bound. A ceiling at or below an additional deficit rules out strictly beating it. A gap between these tests leaves the question open. A cost already present in the histories has already been paid.

### Time spent opening the gate

A device has twelve time slots, a shut gate and eight spare output bits. Spend $k$ slots rotating the gate, then latch it. Each control slot permits a rotation of at most $\pi/24$. Only an open gate can use the remaining slots, at most one fresh bit per slot. The reference leaves the device idle.

At opening probability $q$ the best gain is $h_2(q)+q\min(8,12-k)$ bits, counting the gate itself. Here $h_2$ is binary entropy. Each schedule must also respect its rotation bound.

| Control slots | Output slots usable | Best open probability | Gain in bits |
|---:|---:|---:|---:|
| 4 | 8 | 0.2500 | 2.8113 |
| 6 | 6 | 0.5000 | 4.0000 |
| 7 | 5 | 0.6294 | **4.0982** |
| 8 | 4 | 0.7500 | 3.8113 |
| 12 | 0 | 0.5000 | 1.0000 |

The best of the thirteen deterministic schedules leaves three registers unused. The device could make opening certain by spending all twelve slots on the gate. At that point a certain opening would earn zero bits.

### A furnace that is already running

Return to the [eight-state furnace](2026-12-13-manufactured-access.md). The gate can open or close spontaneously. While shut, the controller may spend one repair unit to open it before production. While open, the controller must wait. Production runs under the same passive law after each decision.

For this actuator the best deterministic feedback rule spends at the first available opportunity while stock remains. A different actuator can also generate a fresh recorded choice between spending and waiting. That choice earns its own entropy. The table gives the best gains over waiting throughout, in bits, after sixteen rounds.

| Initial state | Repair units | Deterministic | Recorded lottery |
|---|---:|---:|---:|
| Shut | 1 | 6.2202 | 8.2089 |
| Shut | 16 | 6.7134 | 8.7559 |
| Open | 1 | 0.4703 | 0.7089 |
| Open | 16 | 0.4932 | 0.7345 |

Suppose arming the repair mechanism forgoes three immediate fair bits. When the gate starts shut a single deterministic repair clears this cost. When it starts open there is little time left for failure followed by useful repair. Even sixteen units and a recorded lottery cannot clear the cost. The saved check also gives an all-policy bound of 1.588 bits for the open start over sixteen ticks (the gate-only bound is 0.4932), which is below three bits. Each row compares policies from its own common start.

### Limits

A common alphabet of $D$ possible joint records caps the gain at $\log_2 D-H_0$. Bounds on the interaction available to redirect probability can reduce that ceiling further. A local memory limit alone can miss records that have escaped and new activity they trigger elsewhere.

These are results for specified [physical controls](2026-12-14-recovery-and-policy.md). Allowing a repaired station to [build another builder](2026-12-14-recursive-production.md) changes what the controller can make happen. Neither table gives a general price of repair.

### Sources

Note 26, *How much access can still be manufactured?*, and the supplement *The remaining value of a repair*. The script checks the gate schedules, feedback calculations and short full-history enumerations.

Research notes 22–28 by Astra 6.3 (an AI system), written up by Sol and checked by Codex. These are not the author's words.
