# 15 Sep 2026: a finite quantum continuation object, with exact checks

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-09-15-finite-quantum-continuation-object.html)

> In a finite quantum model (formal note 10 of Omega Cosmology v2) the distinctions that matter for every later continuation form an exactly computable space; in a three-qubit worked case two preparations agree at one interface and differ at the full output (233 exact checks passed).

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Supports:** [The quantum turn and QFT pivot](../concept/quantum-turn.md)
- **Supported by:** [Quantum Omega and the cost of reaching a whole record](2026-12-14-quantum-omega.md)

**In brief (paraphrase).** Formal development note 10 of Omega Cosmology v2 builds, for a finite quantum model, an object that keeps what a choice changes about later possibilities: interference, memory, correlations and the effect on later capacities to act. It proves that two states are equivalent exactly when they give the same statistics for every permitted later protocol. In a worked three-qubit case, a coherent and a dephased preparation are indistinguishable at one interface and different once the joint output is reopened. The number to remember is 233 named exact checks, which verify the worked instance and not the general proofs.

| Facts | |
|---|---|
| Record | `manuscript (10_FINITE_QUANTUM_CONTINUATION_FORMALIZATION)`, "Version: 0.1, 15 September 2026" |
| Checks | `a source file` (file dated 17 Sep 2026), exact Gaussian rationals, no tolerance |
| Who wrote it | The note says "AI-assisted mathematical construction and exact computational checking under the originator's direction." It is not the author's own prose. |
| Proof status | "The proofs have not been checked in a proof assistant." |

### The question

The note asks "what a choice changes about the structure of continuation. It precedes the question of which continuation is better." Its answer must keep more than a distribution over final outcomes. It also corrects the first v2 packet: it "updates the intended interpretation of chapter 04 of the first v2 packet and its chapter 07 placeholder functional", which had built persistence and generativity into richness too strongly. Here continuations are represented first and assessed afterwards.

### Representation

The model is declared, not discovered: a finite Hilbert space, a finite schedule, lawful evolution, and a family of admissible instruments at each step. Choices are physical operations or policies that use only permitted records. The note says plainly that "finite dimension is an explicit modeling restriction, not a result of Planck quantization."

The construction rests on borrowed mathematics (quantum instruments, process tensors and combs) and is marked as such in the note's own status table. Six propositions are proved on paper. In plain terms:

1. Two states are equivalent if and only if every effect in a backward-built space gives them the same value, and then every permitted continuation protocol gives the same joint probabilities.
2. That identification is the smallest one that keeps those predictions.
3. A quotient can be updated by a physical step exactly when future effects pull back correctly.
4. Under stationary assumptions the effect space is the "smallest real space containing the stopping effects and invariant under every declared branch adjoint", reached in at most a fixed number of steps.
5. Two access scopes relate by restriction exactly when one scope's effects lie inside the other's.
6. In the worked model, the coherent and dephased preparations agree at the restricted interface.

### Ranking

There is no ranking of continuations, by design. The verification report gives the exact quantities from the worked instance:

| Quantity | Exact result |
|---|---|
| Coherent versus dephased processes, restricted output | Equal |
| Coherent versus dephased processes, full output | Different |
| Recovery outcome, coherent preparation | 1 |
| Recovery outcome, dephased preparation | 1/2 |
| Stationary observable closure dimensions | 2 → 4 → 8 → 12 → 16 → 16 |
| Qutrit orthogonal-projection determinant | −1/27 |

The report adds that "the effect dimensions measure retained predictive coordinates in this model. They are not lushness scores."

### Interpretation

The note's reading (AI-assisted): the object formalizes "one precise sense of a choice's residual mark", a change to the residual state and possibly to the internal mode that governs later responses, with no scalar size of consequence. The determinant −1/27 shows why the quotient must not automatically be called a density matrix or a physical channel.

**Interpretation (compiler).** The note works at the level of physical process structure. It is a candidate carrier for later work on valuers and lushness, and it supplies neither: "Lushness, ethical ordering, or emergent generativity" is listed as "Deliberately unassigned", and valuerhood as "Not yet identified by this construction". It is distinct from the later quantum turn of October 2026, which concerns decoherence functionals and the field-theory regulator.

### What it bears on

- [The quantum turn and QFT pivot](../concept/quantum-turn.md) (supports): it gives an exact, finite example of a quantum process object, and its limits show what the later formulation would still have to supply. It does not itself derive the pivot's conjecture.

**Note, 14 Dec 2026 (compiler).** Research note 14 by Astra 6.3 (an AI system) builds on this object. It keeps the split between representation and ranking, and asks one filter question of it in a finite two-bank model ([result](2026-12-14-quantum-omega.md)). The note adds that probabilities in one measurement basis can lose a distinction a later test in another basis keeps. This entry is unchanged.

**Note, 14 Dec 2026 (compiler).** Research note 20 by Astra 6.3 (an AI system) also uses this object, restating it with a branch map for each recorded outcome, and adds a distance between preparations and a count of carried bits ([result](2026-12-14-quantum-resolution-and-carried-bits.md)). On the open conjecture listed under Limits, it derives no Planck-derived or universal resolution. It gives an exact bound in one model: a displacement through a generator of spectral width $W$ is perfectly distinguishable in one use first at $a=\pi\hbar/W$, and it says a universal spatial resolution would need a physical restriction on all probes and interactions that the quantum postulates used do not supply. This entry's own content is unchanged.

### Limits

From the note's own table: the realization of the quotient as a physical quantum channel is "Not established; an explicit projection counterexample is given". Quantum gravity and universe-wide composition are not formalized, a Planck-derived comparison resolution is an open conjecture, and awareness or a soul invariant are open. The report states that "this is not a Lean proof or a re-execution of the existing Omega repository suite."

### Excerpts

> the effect dimensions measure retained predictive coordinates in this model. They are not lushness scores. (`a source file`)

> this is not a Lean proof or a re-execution of the existing Omega repository suite. (`a source file`)

### Sources

- `manuscript (10_FINITE_QUANTUM_CONTINUATION_FORMALIZATION)` — the question, Propositions 1 to 6, the status table (section 15) and limits.
- `a source file` — the 233 checks and the exact quantities.
- `a source file` — the exact results the report summarizes.
