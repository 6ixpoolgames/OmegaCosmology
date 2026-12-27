# Quantum access

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/concept/quantum-access.html)

> Quantum access asks which physical groups can reveal or coherently undo a distinction, including one carried entirely by correlations.

*Entry (generated):* **concept** · status **defined** · standing **proposed** · updated 2026-12-14

- **Depends on:** [Access](access.md), [Distinction](distinction.md), [The quantum turn and QFT pivot](quantum-turn.md)
- **Supported by:** [Which quantum differences count as facts?](../result/2026-12-21-finest-undisturbed-record.md)
- **Mentioned on:** [Access, recovery and consequence](../../access-glossary.md) (4), [Geometry of access](geometry-of-access.md) (2), [Chapter 5: What makes a future accessible?](../../argument-v52/05-access.md) (1), [Concepts](../../concepts.md) (1), [Nine answers in ten](../../examples/nine-answers-in-ten.md) (1), [Robust recovery](robust-recovery.md) (1), [Undoing a distinction: which groups of carriers can make two futures agree, and what that costs](../result/2026-12-14-undoing-a-distinction.md) (1), [Which quantum differences count as facts?](../result/2026-12-21-finest-undisturbed-record.md) (1)

> **Quantum access** is the ability to put a physical distinction to use through the interactions available at a given place, time and cost. Reading a record and undoing it can require very different groups of systems. (Compiler's formulation)

| Facts | |
|---|---|
| Standing | Proposed name for a set of operational questions |
| Physical setting | Finite quantum systems with stated carriers, interactions and outside records |
| Results | [Resolution](../result/2026-12-14-quantum-resolution-and-carried-bits.md), [merging](../result/2026-12-14-when-branches-meet.md) and [alignment](../result/2026-12-14-undoing-a-distinction.md) |
| Updated | 14 December 2026 |

### What it means

A bit is copied to eight sites. Anyone who reaches one site can learn the answer. Anyone trying to remove every copy has to reach all eight. There is a quantum way to store the same bit that reverses both answers.

Consider a source with two equally likely alternatives. Keep the source and ask which sites reveal its mark and which sites must be controlled to change the mark.

| Encoding | How to read the answer | How to change the mark |
|---|---|---|
| Each site carries the same zero or one | Read any site | Change every site |
| A plus or minus sign distinguishes two joint states | Combine results from all eight sites | Flip the phase at any one site |

In the second row the alternatives are the quantum sum and difference of *all zero* and *all one*, with the same weight on each. The sign belongs to the relation between the two components. Any seven sites have exactly the same joint state under either sign. Suitable measurements on all eight, with the results brought together, distinguish the signs perfectly.

A phase flip on a single site exchanges the signs. An operator can perform that swap without knowing which sign was there. A swap still leaves two different answers. To make the records **agree**, the device uses the original source to control the operation. It leaves one alternative alone and flips the other, keeping the source intact. This is coherent alignment.

### Which groups matter?

A **revealing set** is a group whose joint states differ in the two alternatives. A measurement can then obtain some information, even if it cannot give a certain answer. A minimal revealing set loses that ability when any member is removed.

Suppose that for each source alternative the entire record is in a pure quantum state. Fix the division into sites. Give the device coherent control from the source and allow any reversible quantum operation on the sites it reaches, acting jointly.

**The device can make the records agree exactly when it reaches at least one member of every minimal revealing set.**

If it misses an entire revealing set, that group retains a difference whatever the device does elsewhere. Conversely, if no such group remains outside, the entire outside state agrees. The two pure records can then be related by a unitary on the controlled systems. [Research note 21](../result/2026-12-14-undoing-a-distinction.md) gives the proof and the extension to partial agreement.

With eight copies, each individual site is a minimal revealing set. The device must reach all eight. With the sign, only the full group reveals anything. The device can reach one member of that group at any of eight places. This difference in the [geometry of access](geometry-of-access.md) is invisible in the number of bits stored.

### What the price measures

The least price of acquiring sufficient control gives one measure of **consequential separation**. If the sites come within reach one at a time, exact alignment becomes possible at the first arrival for the sign and the last arrival for the copies. That prices access alone. The [action needed to change the record](../result/2026-12-14-action-to-undo.md) measures a second expense. Joint control can itself require time, communication and a shared phase reference.

A weak trace in a distant system can make exact alignment costly. For approximate alignment, keep the best overlap obtainable at each budget. This retains the size of the residual difference as well as its location.

### The present frame

Today the device holds the only copy. Tomorrow a second copy may have travelled beyond its reach. Waiting can therefore cost the device its ability to align the records, even while the area it controls grows.

In the finite model with common unitary evolution and no further contact with the source, **every** opportunity to align survives waiting exactly when the earlier controlled region cannot signal to the later uncontrolled region. A particular pair can remain correctable under weaker conditions. [Present frame](frame.md) · [The moving boundary](../result/2026-12-14-undoing-a-distinction.md)

### Lineage

| When | Development | Source |
|---|---|---|
| 15 September 2026 | Two preparations agree at a restricted interface and differ at the full output. | [Finite continuation model](../result/2026-09-15-finite-quantum-continuation-object.md) |
| 18–19 September 2026 | The author asks whether resolution can depend on perspective and horizon, then considers overlap. | User turns U083 and U159 in the September 2026 ChatGPT export, `2026-09-17` |
| 14 December 2026 | Notes 20 and 21 distinguish the price of reading a record from the price of restoring agreement. | [Quantum resolution](../result/2026-12-14-quantum-resolution-and-carried-bits.md) and [alignment](../result/2026-12-14-undoing-a-distinction.md) |

### Status and limits

The operation aligns consequences downstream of the source. Unitary evolution of a closed system preserves inner products, so it cannot turn two distinct complete states into one. A reset can leave a record in its surroundings.

**Interpretation (compiler).** The [robust recovery](robust-recovery.md) question in the earlier Lean work asks whether one decoder can infer an answer across a family of uncertain channels. Here the source controls a physical operation. One site can suffice to align the sign even though no decoder given only that site's state could read it.

Both encodings in the table carry a single fair bit. Giving the eight copies extra [lushness](lushness.md) would count that bit repeatedly. The difference enters later breadth if it changes the distribution of subsequent histories. The [quantum continuation account](../result/2026-12-14-coherent-histories.md) also retains interference wherever a classical history count would discard it.

[A receiver with overlapping marks](../result/2026-12-14-quantum-generativity.md) distinguishes what a record carries from what one fixed measurement can read.

**Book I v5.2 (drafted by Astra 6.3, an AI system).** v5.2 incorporates these quantum-access distinctions into Quantum Omega: `manuscript (05_Access)` §5.4 frames path interference and the contrast between reading one copy and removing every copy, and `manuscript (05_Access)` §5.5 separates the information in the original record, what an overlapping quantum signal carries, and what a given measurement recovers. Appendix A formalises the finest undisturbed partition under a family of permitted later tests (`manuscript (13_Records)` §A.2, `manuscript (13_Records)` §A.3), uses the Holevo quantity $\chi$ for what a receiver's signal carries (`manuscript (13_Records)` §A.4), and proves via Uhlmann's theorem that exact coherent alignment of two pure consequence states is possible precisely when the untouched complement's reduced states agree—equivalently, when the controlled set meets every minimal revealing set (`manuscript (13_Records)` §A.5).

Worked example: [Nine answers in ten](../../examples/nine-answers-in-ten.md).

### In the author's words

> A minimum distance where we can treat futures equivalently depending on scale and horizon? (The author, 18 September 2026 UTC; ChatGPT export, `2026-09-17`, U083)

This was a question. A threshold for perfect discrimination in a specified experiment would leave smaller differences physically meaningful.

### Sources

- The finite quantum continuation formalisation (September 2026 manuscript draft 10), the earlier model.
- [`Quantum-Omega-r2/Quantum_Omega.md`](../../../research/Quantum-Omega-r2/Quantum_Omega.md) and [`Quantum-Omega-r2/Merging.md`](../../../research/Quantum-Omega-r2/Merging.md), physical resolution and interference.
- [`Consequential-Separation-r1/Consequential_separation.md`](../../../research/Consequential-Separation-r1/Consequential_separation.md) and [`Consequential-Separation-r1/Action.md`](../../../research/Consequential-Separation-r1/Action.md), exact assumptions and costs.

[Access, recovery and consequence](../../access-glossary.md)
