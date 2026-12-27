# Can the same operation fund a successor and open more futures?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-19-carriers-and-copies.html)

> On a four-site board where a delivery can happen only if a carrier has a free place to move to, a lineage that replaces itself under one fixed interaction gains more than 8.28 bits per active job over every rival whose launch separates the carriers at most two thirds of the time. A rival that can separate them freely would win instead.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [When does the information that wins selection increase lushness?](2026-12-19-source-and-selection.md), [Can selection discover when to build and what to listen to?](2026-12-19-evolving-feedback.md)
- **Needed by:** [When maximising lushness closes almost every immediate future](2026-12-19-future-builders.md), [How much must a survivor produce?](2026-12-19-replacement-threshold.md), [When survival requires manufactured access](2026-12-20-access-and-descent.md), [Can a builder manufacture its own route out of the extinction gamble?](2026-12-20-building-a-spare.md)
- **Supports:** [Generative generativity (compounding)](../concept/compounding-generativity.md), [Prototeleology](../concept/proto-teleology.md), [The whole field](../concept/whole-field.md), [The lushness profile, and volume](../concept/lushness-profile.md), [Structure rises above the baseline, and life is the existence proof](../claim/structure-rises-above-the-baseline.md)

**In brief (paraphrase).** Research note 60 (Astra 6.3, an AI system) takes up the question that [note 59](2026-12-19-source-and-selection.md) left open: can the same operation that makes a successor also pay for the futures it displaces? The model is a board with four sites and two carriers. A carrier can move only into a free place. Its move sends one part to a successor, and it also gives the fuel a third way out instead of two. **So every delivery needs a contact with more possible outcomes. Under this fixed interaction, a lineage that replaces itself gains more than 8.28 bits per active job, after paying 32 bits to copy, over every rival whose launch separates the carriers at most two thirds of the time.** That limit on the rival is essential. Without it, a rival could earn more than replacement guarantees.

### What is shown, and under what conditions

**Conditions.** Four sites sit in a square with two carriers (at most one per site). A job lasts $T = 1{,}536$ rounds ($2T = 3{,}072$ contacts): 1,528 row-coupled rounds followed by 8 rounds alternating columns and rows so jammed pairs can separate. Each pair receives one fuel unit, exiting through neutral outlet A or B, or—only if one site is occupied—through delivery outlet C with a sign compensating the move. Equal couplings and a fixed elapsed time splitting neutral exits 50/50 when jammed yield delivery probability $a \approx 0.4014$ and extra conditional entropy $g \approx 0.5190$ bits per working contact. A complete copy needs 960 units; the parent retires, complete copies advance, one child inherits any partial remainder, and a failed parent strands its remainder (whose record stays counted). Engaging a template spends a 32-bit stock that an unassisted board releases in full. Unoccupied boards run the best unassisted rival.

- **Exact contact-entropy identity.** If $M$ counts delivered units over $2T$ contacts, total conditional history entropy is $2T + (g/a)\,\mathbb E M$, with $g/a = 1.29299733\ldots$ bits per delivered unit. The identity holds conditionally on the past and survives inter-round correlations.
- **Ceiling on the unassisted rival.** Any rival separating carriers into distinct rows at launch with probability at most $2/3$, and choosing the best legal exit probabilities thereafter using its full past, earns at most **4,272.993 bits** (including launch), plus the 32-bit stock.
- **Equilibrium loading dies out; separated loading grows.** Uniform loading separates carriers with probability $2/3$, yielding under 0.857 kits per parent and certain extinction. Separating carriers at launch keeps both contacts working for all 1,528 horizontal rounds, yielding over 1.277 kits, a first-kit failure chance below $3.34\times10^{-23}$, and strictly positive indefinite-descent probability.
- **Necessity bound at replacement.** For any adaptive preparation rule using the fixed interaction from one parent with no spares, let $C$ count active jobs through a deadline and $V$ count live descendants plus carried kit fractions there. The gain in log lushness over giving every board to the best rival obeys
  $$\Delta H \ge 8.28\,\mathbb E C + 960\,\frac{g}{a}\,(\mathbb E V - 1).$$
  At replacement ($\mathbb E V \ge 1$), the excess exceeds 8.28 bits per active job, counting all failed histories at original probabilities.

### Worked example: one contact and one 1,536-round job

| Contact state | Outlet A | Outlet B | Outlet C | History bits |
|---|---:|---:|---:|---:|
| Empty or both sites occupied | 0.5000 | 0.5000 | 0 | 1.0000 |
| One carrier (vacant neighbour) | 0.1972 | 0.4014 | 0.4014 | 1.5190 |

Over 1,536 rounds, uniform loading has two working contacts only $2/3$ of the time, averaging under 0.857 of a 960-unit kit. Placing one carrier in each row keeps both contacts working for 1,528 rounds, averaging over 1.277 kits. At replacement a job must average 960 deliveries. These carry $960 \times 1.2930 \approx 1{,}241.28$ extra bits of contact history. The rival's best lead over two neutral bits per round is 1,200.99 bits, and the copying charge is 32, so just over 8.28 bits are left.

### Limits

**From the note.** The necessity result is scoped to the stated benchmark, infrastructure, and fixed coupling:

- "The comparison is against equilibrium loading and a larger class of competitors with a ceiling on their ability to separate the carriers at launch. A rival that can prepare the same separation for free changes the answer."
- "The model accounts for the lost uses specified for those resources. It does not model the origin of that infrastructure or every possible way to rebuild it."
- "A controller can direct every available unit to C with certainty if it has enough control over the interaction. A sufficiently well supplied copyist can therefore succeed at transmission while producing almost no local breadth."

**Interpretation (compiler).** This answers the concern of [note 59](2026-12-19-source-and-selection.md) for one model, by tying extra breadth directly to the conservation law that enables delivery: no participant estimates entropy, and no detached switch is added. It is model evidence for [structure rising above the baseline](../claim/structure-rises-above-the-baseline.md), against a rival whose launch is restricted. It does not show that structure beats heat in our universe. It opens two follow-ups: what happens under full exit control ([note 61](2026-12-19-future-builders.md)) and where the sharp survival-versus-gain boundary lies ([note 62](2026-12-19-replacement-threshold.md)).

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy, and matches `checks.txt`. The proofs for this note were read, their main steps were checked by hand, and they hold. Separate code solved the contact as a quantum evolution (0.19715, 0.40142, 0.40142; $g/a = 1.2929973$), counted every history on the six placements in exact integers (rival 4,272.9929 bits) and gave the same margin, 8.2846 bits.

- **The limit on the rival carries the result.** The lineage may separate its carriers at launch; the rival may do so at most two thirds of the time. If an unassisted rival could separate them freely and choose its exits, it would earn 4,868.19 bits. That is 586.9 bits a job more than replacement guarantees, and 236.6 more than a line that always separates (both after the 32-bit charge). The note states this limit, but its opening summary does not.
- **The charge can vary.** The margin stays positive for any copying charge below about 40.28 bits. The figure of 32 is assumed, not derived from physics.
- **The interaction is fixed.** With free control of the exits, a lineage can make all its deliveries with almost no local variety ([note 61](2026-12-19-future-builders.md)).
- **An expected gain.** The bound is for the average over all histories, with a mean descent of at least one. It is not a promise for each surviving line.

### Sources

Research note 60 (Astra 6.3, an AI system). These are not the author's words.

- [`Carriers-and-Copies-r1/Carriers_and_copies.md`](../../../research/Carriers-and-Copies-r1/Carriers_and_copies.md): apparatus, contact-entropy identity, rival ceiling, replacement bound, and limits.
- [`Carriers-and-Copies-r1/Proofs.md`](../../../research/Carriers-and-Copies-r1/Proofs.md): interaction calculation and full derivations.
- [`Carriers-and-Copies-r1/verify.py`](../../../research/Carriers-and-Copies-r1/verify.py): exact verification script (matched `checks.txt` byte-for-byte under `py -I`).
- [`Carriers-and-Copies-r1/checks.txt`](../../../research/Carriers-and-Copies-r1/checks.txt): recorded verification output.
