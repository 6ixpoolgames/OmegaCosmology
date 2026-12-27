# What does fluid mechanics say about the order of a count?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-possibility-as-a-flow.html)

> In a fluid, the order of an effective count is fixed by the effect you measure: 2 for momentum, 3 for kinetic energy, and the pressure slope for the work of expansion. Pipes that resize under shear make an uneven 80/20 split cost 1.744 against 2.000, which is a cost of pumping, not a verdict on lushness. A tree of pipes bounds the Shannon information of an outlet by power times volume. One draw with fixed pipes shows no effect of breadth; sizing the pipes before the draw brings it back.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Lushness](../concept/lushness.md), [Geometry of access](../concept/geometry-of-access.md), [Access](../concept/access.md), [Which order does a machine that makes new machinery select?](2026-12-26-the-order-a-machine-selects.md)
- **Supports:** [Geometry of access](../concept/geometry-of-access.md)

**New here? Start with this**

Water crosses a pipe. Count the pipes you would need, side by side and equally loaded, to do the same job. The count depends on the job. Momentum gives one answer. Kinetic energy gives another.

**One pipe, three effective areas**

![Three bars for the effective area of one laminar pipe as a share of its true area. Order 1 gives 0.824, order 2 for momentum gives 0.750, and order 3 for kinetic energy gives 0.707.](../../assets/figures/web-result-2026-12-26-possibility-as-a-flow-1.svg)

The same velocity profile gives a different effective area for each effect. The area is $((q+1)/2^q)^{1/(q-1)}$ times the true area; order 1 is $\sqrt e/2$.

- **What it is** Exact fluid results that give a Hill order a physical meaning: area, work, pumping power and a bound.
- **Why it matters** The order is set by the thing you measure and by the laws of the apparatus.
- **What you must accept** That probability is not a fluid. The results need something shared and conserved.

Where it matters in the argument: [the geometry of access](../concept/geometry-of-access.md). The full entry follows.

**In brief (paraphrase).** Study 21 (Astra 6.3, an AI system) **derives four exact results from fluid mechanics. Each one holds for pipes and gases; none holds for probability alone.** The note itself says that probability does not have viscosity. The title of this page is an image. What is exact: the effective area of a flow, the work of a compressible fluid, the pumping power of a resizing pipe, and a bound for a tree of pipes. Like most notes of this group, it belongs to *Gradient Ethics*, a later volume.

### One flow, two orders

Sample a point by the fluid that crosses the section. A fast region then gets more weight. Count the pipes that carry the same total flow and reproduce a given effect when equally loaded. If the effect per unit volume is $c+d\,(u/u_0)^m$, the count is the Hill number of order $q=1+m$. Momentum has $m=1$ and gives order 2. Kinetic energy has $m=2$ and gives order 3. For laminar pipe flow the effective areas are $3/4$ and $1/\sqrt2$ of the pipe. A constant effect, such as volume itself, leaves every area tied. A fixed order is forced only if the effect is a straight line in $u^{q-1}$.

### Work of expansion

Give parcels of fixed mass the same pressure law $P(\rho)$. If scaling all densities leaves the work ratios unchanged, $P=K\rho^q$, and $q=d\ln P/d\ln\rho$. The weight of each parcel in the work rate is $p_i^qV_i^{1-q}$. The effective volume with that rate is the Hill form, exact for any path. If $q$ varies between parcels, the normalised work rate cannot come from any state function. In a test with $P=\rho+3\rho^2$, two equal parcels and a rectangular loop in volume, raw work is zero and the normalised integral is $0.0092$. No energy is gained.

### Pipes that resize

Two pipes share a fixed volume and carry fixed flows $p_i$. Wall shear makes a pipe grow when its shear is above average. The pumping power falls steadily, and the pipes settle at $x_i\propto p_i^{2/3}$. The final cost is $D_{2/3}(p)$.

| Flows, fixed volume | Start | Final capacity | Final cost |
|---|---:|---|---:|
| 50% / 50% | 2.000 | 50% / 50% | 2.000 |
| 80% / 20% | 2.720 | 71.59% / 28.41% | 1.744 |

Costs are in units of one pipe that holds all the volume. The uneven split starts above 2.000 and ends below it. It crosses once, and the running total of extra cost also crosses once, later. In these pipes the cost grows with evenness, because a small flow needs only a small pipe. The general law is $q_*=(m+1)/(1+\gamma)$: breadth saves power only if the loss exponent $m$ exceeds the resource exponent $\gamma$.

### One draw, many draws

Take one draw that sends all the flow to one pipe, with pipes of fixed size. The cost is the same whatever the odds. Breadth has no effect. With many draws at once the effect returns, because several flows share the pipes. It also returns with one draw if the pipes are sized before the draw. Then the pipes must hold ready for every future that might come. For two routes at 50/50 the expected cost is 4.000. At 80/20 it is 3.464. If all flows ran together at 80/20, the cost would be 1.744. This is the link from streams that exist together to futures that exclude each other: not by sharing a pipe, but by sharing a plan made before the choice.

### A tree of pipes

In a tree of laminar pipes with a minimum length per radius $a$, a branch degree at most $b$, power $W$ and volume $V$,

$$Q\log_b D_1(p)\le\frac1a\sqrt{\frac{WV}{8\mu}}.$$

The left side is the Shannon information of the outlet reached by a unit of flow. It follows from Cauchy–Schwarz and the mean depth of the tree. It is tight for a balanced tree. For the tree $[0.5,[0.25,0.25]]$, the least product is $2.25$ with independent outlet pressures and $2.50$ with a common outlet pressure.

### What this does not say

A cost of pumping is not lushness. In the resizing pipes the uneven split becomes the cheaper one. That is not a verdict that uneven futures are better. Whether a conserved probability uses a shared resource needs an argument from the adapter. The note names what is missing: what is shared, what is conserved, how branches affect the shared part, and which later distinction the saved work allows.

### Where this came from

The author sent four messages on 26 December 2026 (`chat, 2026-12-13`). U232: "I'm imagining like higher flows through thicker branches of probability, something like that". U233: "So it's literally flow with constriction and expansion affecting rates?" U234: "Hill order is dependent on the "diameter" of the possibility geometry coupled with the flow through it? Something like that?" U235: "Do the hill order derivation borrowing heavily from fluid dynamics". The author gave an image and a direction. Astra chose the four derivations, and the proofs are Astra's.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the finite results are sound. The pipe areas, the 80/20 trajectory (2.720 falling to 1.744 with the crossings at 0.1337 and 0.3704 in adaptation time), four trees and the closed loop were recomputed with separate code. A numerical trajectory also matches the note's closed-form check. The identities for the diffusion balance and the order-change term were checked by finite differences. The physical premises were not tested against real flow.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Fluid-Orders-r1/Flow.md`](../../../research/Fluid-Orders-r1/Flow.md): effective area, momentum, kinetic energy, bank power and exclusive draws.
- [`Fluid-Orders-r1/Pressure-work.md`](../../../research/Fluid-Orders-r1/Pressure-work.md): work of expansion, path dependence and the balance equation.
- [`Fluid-Orders-r1/Adaptation.md`](../../../research/Fluid-Orders-r1/Adaptation.md): resizing pipes and pipes sized before the draw.
- [`Fluid-Orders-r1/Depth.md`](../../../research/Fluid-Orders-r1/Depth.md): the tree and the Shannon bound.
- [`Fluid-Orders-r1/verify.js`](../../../research/Fluid-Orders-r1/verify.js) and [`Fluid-Orders-r1/checks.txt`](../../../research/Fluid-Orders-r1/checks.txt): checks and recorded output.
- `chat, 2026-12-13` and `chat, 2026-12-05`: U232 to U235 and C196.
