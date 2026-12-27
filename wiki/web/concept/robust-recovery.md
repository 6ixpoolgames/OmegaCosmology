# Robust recovery

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/concept/robust-recovery.html)

> A single available procedure recovers the specified target to the required standard across every case in a stated family of uncertainties.

*Entry (generated):* **concept** · status **defined** · standing **draft** · updated 2026-12-26

- **Depends on:** [Recoverability and non-erasure](recoverability.md), [Access](access.md)
- **Supported by:** [When survival requires manufactured access](../result/2026-12-20-access-and-descent.md), [Can a builder manufacture its own route out of the extinction gamble?](../result/2026-12-20-building-a-spare.md), [Which lineages can keep repairing the conditions for their own continuation?](../result/2026-12-20-narrowing-margin.md), [When does work create a dependence on its maker?](../result/2026-12-26-work-that-needs-its-maker.md)
- **Mentioned on:** [Chapter 5: What makes a future accessible?](../../argument-v52/05-access.md) (8), [Access, recovery and consequence](../../access-glossary.md) (4), [Two depots](../../examples/two-depots.md) (4), [What changed from v4.3 to v5.1](../../lineage/v43-to-v51.md) (2), [Can a builder manufacture its own route out of the extinction gamble?](../result/2026-12-20-building-a-spare.md) (1), [Concepts](../../concepts.md) (1), [Omega Decision Theory (ODT)](omega-decision-theory.md) (1), [Omega lab-notebook repository: lineage draft](../../lineage/02-omega-repo.md) (1), [Quantum access](quantum-access.md) (1), [The current argument in full (Book I v5.2)](../../argument-v52/index.md) (1), [When survival requires manufactured access](../result/2026-12-20-access-and-descent.md) (1), [Which lineages can keep repairing the conditions for their own continuation?](../result/2026-12-20-narrowing-margin.md) (1)

> **Robust recovery** requires a procedure that works across the specified uncertainties using the information actually available to it. (Compiler's paraphrase of the finite recovery definition)

| Facts | |
|---|---|
| Defined in | Original Omega repository, finite recovery layer, 23 June 2026 |
| In Book I | v5.2, with the two depots used below (`manuscript (05_Access)` §5.2): "Find one procedure that meets that standard throughout the range." |
| Object recovered | A specified answer in the decoding model. A specified fact in the later repair model. |
| Related concepts | [Recoverability](recoverability.md), [access](access.md), [Gradient Ethics](gradient-ethics.md) |
| Updated | 26 December 2026 |

### What it means

A seed bank used two labelling conventions. At one depot a white label meant spring wheat. At the other it meant winter wheat. Each depot's records are perfectly intelligible. The collections arrive together and the packing list that identified the depot of origin is missing.

A curator who sees only a white label cannot give a certain answer. A manual containing both conventions does nothing to resolve the problem. The missing fact is which convention applies to this packet.

**Illustration (compiler).** The depot story gives a physical interpretation of a two-channel example in the original Omega repository. A channel is a rule connecting an input to its possible outputs. One channel reports a bit faithfully. The other always flips it. Each can be decoded exactly. No rule that sees only the reported bit can decode both with certainty.

Worked example: [Two depots](../../examples/two-depots.md).

### The argument

The order of the two requirements matters.

| Guarantee | What the person making the decision needs |
|---|---|
| For every fault there is a remedy | Someone who knows the fault can select a remedy |
| One procedure works across all allowed faults | The procedure can work from the evidence available in each case |

The second allows the remedy to vary with the evidence. Reading a depot stamp and consulting the corresponding manual is a single procedure. The stamp opens a route from the packet back to the right convention. A stamp recorded only in a distant archive helps if the curator can consult it in time.

The Lean definition fixes a target, an observation and a required probability of success. One deterministic decoder must meet that threshold for **every source under every allowed channel**. An average over familiar cases can conceal complete failure on one of them.

### The false backup

The curator may learn exactly which variety was lost. Can the grower plant it next spring? A later part of the repository asks whether a specified condition can be restored in a given number of permitted steps. That is a question about the existence of a repair path. A path alone gives no guarantee that anyone can identify and follow it under uncertainty. Learning the fact later does not always bring back the power to act on it. In one model, a replacement that learns its one missing bit a tick late still has over a 10% chance of never regaining contact ([result](../result/2026-12-26-one-missed-correction.md)).

**Phantom recoverability** occurs when the representation used for a decision credits a recovery that fails in the system it represents. For example, the inventory lists a surviving duplicate catalogue, but opening it requires the only key held at the failed depot. A decision that relied on the duplicate may now destroy the last usable record.

In the formal example, an automated rule refuses an action that would destroy the capacity for correction. Change the description so that the damaged state already qualifies as repaired. The same rule now permits the action. The procedure can be applied exactly while its description of the world is wrong.

### Worked example

**Extension (compiler).** Let a fair bit specify the variety and a second independent fair bit specify the depot. Both pieces of information exist in both arrangements. The curator sees only the label. In one arrangement both depots use the same convention. In the other they use opposite conventions.

| Quantity | Common convention | Opposite conventions |
|---|---:|---:|
| Equally probable histories of variety and depot | 4 | 4 |
| Best chance of identifying the variety from the label alone | 1 | ½ |
| Log lushness before planting | 2 bits | 2 bits |

The label is fixed by the two earlier bits, so it adds no fresh breadth. The half chance in the table averages over the two depots. The rule that always follows the first depot's convention is right every time there and wrong every time at the second depot. It fails the worst-case test.

Now suppose this curator plants the packet. Only a correct identification permits a trial. Each trial produces eight equally likely new outcomes. Everything else in this model is deterministic.

Under a common convention the trial adds three bits. Under opposite conventions it adds three bits on half the histories, an average of 1.5. The totals are **5 and 3.5 bits**. The curator's access differed at the label. The [lushness profiles](lushness-profile.md) separate only at the trial. With a single fixed outcome they would remain equal even though the curator's chances still differ.

This example tracks the declared histories. It settles neither the cost of standardising the depots nor the [whole-field comparison](whole-field.md).

### Lineage and results

| Date | Result in the original repository |
|---|---|
| 23 June 2026 | `RobustRecoveryAt` and `identity_flip_each_recoverable_not_robust` distinguish a common decoder from separate remedies. |
| 6 July 2026 | `RecoverableUpTo` and `NonrecoverableContraction` specify allowed steps, a target and a deadline. |
| 6 July 2026 | `true_gate_refuses_collapse` and `phantom_gate_licenses_collapse` show how a false recovery claim can change permission. |

### Status and limits

The finite definitions and counterexamples belong to the [original research programme](../../lineage/02-omega-repo.md). Lean treats two separate tasks here. A decoder infers an answer from a signal. A repair path restores a condition. Neither result assigns a universal price to lost [access](access.md), derives a change in lushness or chooses which capacities others ought to preserve.

**Interpretation (compiler).** The [geometry of access](geometry-of-access.md) helps locate the missing route. A grower can receive one shipment after the return route closes. Repeating the exchange may already be impossible. [Quantum access](quantum-access.md) asks a further question about the physical control needed to undo a record.

In the [two-site service](../result/2026-12-14-recovery-and-policy.md), a second way back into operation actually lowers joint history entropy under one output law.

### In the author's words

> Irreversibility was actually a key component of the older (more philosophical) version of this framework. We need to fix the theory in a way where it falls out, not patch it in ad hoc (The author, 6 May 2026 UTC; ChatGPT export, `2026-05-06`, U105)

This remark concerns irreversibility in an earlier version of the framework. It is quoted for context, not as an endorsement of this page's reading of recovery or of its definition.

### Questions

#### Does better recovery always leave more futures?

No. A backup can make a record far harder to lose and add no new history at all (`manuscript (06_Recovery)` §6.3, an earlier draft). Better repair can even lower the count. In [one two-site model](../result/2026-12-14-recovery-and-policy.md), a second way to repair raises working time from 50% to 60% and leaves about 0.019 bits fewer in each round. The sign depends on what the restored service does:

| At work | In repair | The better repair |
|---|---|---|
| Outputs often agree | Signals are independent | trails by about 0.019 bits a round |
| Outputs are independent | Signals are independent | ties |
| Outputs are independent | Signals often agree | leads by about 0.010 bits a round |
| Outputs often agree, and work starts more work, three generations deep | Signals are independent | leads by about 0.006 bits a round |

The count can also miss recovery completely. If the right treatment gives one certain harvest and the wrong one a certain failure, both curators stay at two bits for ever (`manuscript (08_Observers)` §8.5, an earlier draft).

**What stays open.** No general rule says when recovery pays in breadth. **What would settle it (compiler):** a condition, for a wide class of services, on how much further variation the restored work must start. In this model each extra working round must earn back about 0.189 bits.

### Sources

The depots are in `manuscript (05_Access)` §5.2 (Book I v5.2, LLM-written draft). The question above uses `manuscript (06_Recovery)` §6.3 and `manuscript (08_Observers)` §8.5 (v5.1, an earlier LLM-written draft). v5.2 leaves both passages out.

The paths below start at earlier record `OmegaProper`.

- `Recovery/Robust.lean` and `Recovery/Examples.lean` for the decoder and the identity and flip example.
- `Decision/RecoveryFrame.lean` and `Decision/RecoveryAwareCorridorPhantom.lean` for repair paths and false permission.
- `Trajectory/RecurrentSupportPerturbationBudget.lean` for the effect of cutting a return route.

[Access, recovery and consequence](../../access-glossary.md)
