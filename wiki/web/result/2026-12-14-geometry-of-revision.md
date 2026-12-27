# Which discoveries have to reach the decision?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-geometry-of-revision.html)

> What a discovery is worth to a choice depends only on how it shifts the relative futures of the alternatives: for two equally likely discoveries the price of choosing blind is minus log2 of the cosine of an angle between the two best allocations, the same angle a pure quantum signal must open to recover the whole gain; in note 38's instrument the party that should control a priority switches with the discovery, and a rule installed in advance captures the whole gain.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [Can a bounded singleton win under uncertainty?](2026-12-14-control-and-adapters.md), [How far can a common decision reach?](2026-12-14-causal-reach.md), [Quantum resolution, and how many bits a register carries](2026-12-14-quantum-resolution-and-carried-bits.md)
- **Needed by:** [When does restraint earn its keep?](2026-12-14-when-control-pays.md), [A correct forecast and a wrong decision](2026-12-15-correct-forecast-wrong-decision.md), [When must a decision remain open to correction?](2026-12-15-corrigibility-and-succession.md), [When the applicants know the rule](2026-12-15-rulings-and-adaptation.md)
- **Supports:** [Excision and excisive policy](../concept/excision.md), [Domination and power](../concept/domination-and-power.md)

**In brief (paraphrase).** Research note 43 asks when it costs breadth to make a decision before a discovery can reach it. A selector installs one of several recorded settings: which end is pursued, say, or who may revise it. If what follows each setting is fixed, the best selector picks each setting in proportion to its effective number of futures, and the price of choosing blind depends only on how the discovery changes those proportions. A discovery that doubles the future under every setting is worth nothing to the choice; one that swaps which setting is better can be worth a great deal. For two equally likely discoveries the price is set by one angle, which is also the least a quantum signal must separate them by to recover the whole gain. **In note 38's instrument the party that should control a priority switches with the discovery. A rule installed in advance captures the whole gain, so whether the power to reassign control must be independently authored is left open.**

### What is shown, and under what conditions

**Conditions.** One present and horizon. A fresh recorded circumstance $Z$ has the same law under every policy. A selector then installs one of finitely many recorded settings $A$. Given $z$ and $a$, what follows has a fixed conditional breadth of $h_a(z)$ bits, an effective count $L_a(z)=2^{h_a(z)}$. The selector may randomise freely, and by Book I's grouping rule its recorded choice counts as breadth.

- **The best selector.** At each $z$, $H(q)+\sum_aq(a)h_a(z)=\log_2S(z)-D(q\Vert q_z^\ast)$, where $S(z)=\sum_aL_a(z)$ and $q_z^\ast(a)=L_a(z)/S(z)$: choose each setting in proportion to its effective count. `manuscript (16_Production)` §D.3 has the case of two settings. In an earlier draft, v5.1, it is the gate whose best design fails once in 65 when 64 destinations lie behind it (`manuscript (14_Reversal)` §14.1; compiler).
- **The price of choosing blind.** A selector that cannot use $Z$ loses $\Delta=-\log_2\sum_a\prod_zq_z^\ast(a)^{p_z}$. It is zero exactly when the vectors of effective counts are proportional across circumstances. Multiplying every future in one circumstance by a common factor changes the total, not the decision; an unchanged ranking can still hide a price.
- **One angle.** For two equally likely circumstances, $\Delta=-\log_2\cos\theta$, where $\theta$ is the angle between the vectors $(\sqrt{q_0^\ast(a)})_a$ and $(\sqrt{q_1^\ast(a)})_a$. Distance does not enter: spacetime decides whether the news can arrive ([note 42](2026-12-14-causal-reach.md)), the angle what its absence costs.
- **Definite choices.** Without a recorded lottery the price is $\mathbb E\max_ah_a(Z)-\max_a\mathbb Eh_a(Z)$, zero exactly when one setting is best in every circumstance. For any set of programmes, the same price computed from an upper envelope of the attainable breadths binds every blind programme.
- **Note 38's instrument.** In [note 38](2026-12-14-control-and-adapters.md)'s circuit a fair recorded $Z$ swaps how often the environment registers the central and the local proposal. The best fixed table uses both through their difference (3.7 bits); a switch driven by $Z$ gives the centre sole control in one circumstance and the local port in the other (3.9). With a recorded lottery over the sixteen tables the gain is 0.00595539 bits per project, an angle of about $5.20^\circ$, and the chance of sole central control moves from 16.27% to 11.51%.
- **A quantum signal.** Let the evidence reaching the selector be one of two states, with $\cos\alpha$ their root fidelity. The full gain needs $\alpha\ge\theta$; for pure signals and a free readout that suffices, while a mixed pair can fail even with $\alpha>\theta$. By the [resolution bound](2026-12-14-quantum-resolution-and-carried-bits.md), opening the angle takes an integrated difference in the interaction of at least $2\hbar\theta=2\hbar\arccos(2^{-\Delta})$: $0.1816\,\hbar$ in note 38's instrument, against $\pi\hbar$ to identify the circumstance outright.
- **At the frontier.** Copies with independent circumstances add. If $m$ sites' settings cannot depend on their own circumstance, the loss is at least $m\Delta$. By note 42, a directory of installed tables that must be readable at every station by a deadline forces this on discoveries made too far out: 1,000 such stations with note 38's instrument cost at least 5.955 bits. An earlier centre that installs the optimal conditional rule at every site loses nothing.

| Rule | Tables | Bits when $Z=0$ | Bits when $Z=1$ |
|---|---:|---:|---:|
| Centre alone | 2 | 3.9 | 3.4 |
| Local alone | 2 | 3.4 | 3.9 |
| Both, through their difference | 2 | 3.7 | 3.7 |
| One exceptional pair | 8 | 3.5 | 3.5 |
| Constant | 2 | 3 | 3 |

Bits after common terms. The environment marks the central proposal, the local one or their difference with chances 0.1, 0.6, 0.3 when $Z=0$ and 0.6, 0.1, 0.3 when $Z=1$.

### Worked example: a gate whose better side switches

Two settings. In one circumstance the first is followed by two fair bits and the second by none: effective counts four and one. In the other they swap. A selector told the circumstance picks the better setting 80% of the time, leaving five effective histories, as the v5.1 gate with four destinations does best opening four times in five (compiler). A blind selector can do no better than an even split, which leaves four. The price is $\log_2(5/4)=0.322$ bits, and $\cos\theta=0.8$. A pure signal whose two states overlap by 0.8 is then enough. No receiver can tell the circumstances apart more than 80% of the time, yet the selector recovers the whole gain; matching every time would give only two conditional bits, against $\log_25$. At half that angle the best match rate is 0.658 and 0.079 bits are lost.

| Signal angle | Best match probability | Loss in bits |
|---:|---:|---:|
| $0^\circ$ | 0.5000 | 0.321928 |
| $18.435^\circ$ | 0.6581 | 0.079088 |
| $36.870^\circ$ | 0.8000 | 0 |

### Limits

**From the note.** The continuations are fixed; where the allocation, residual states or extra apparatus change what follows, the envelope version applies. The two hands differ: "A controller able to randomise already generates considerable breadth without the discovery", which makes the machinery for responsiveness harder to justify. An advantage at one date "never supplies free access to the optimum at another". A directory built asynchronously, or one listing conditional programmes, escapes the frontier bound. "A permanent charter can capture the entire advantage here." Whether the capacity to reassign control must itself be independently authored remains open.

**Interpretation (compiler).** The count prices responsiveness, not independence. Note 38 found that which party should control a priority depends on the circumstance, not on centralisation; note 43 adds the exact price of not knowing the circumstance in time. Any arrangement that must fix the setting early pays it, centre or council, and any that conditions on the news where it arrives avoids it, a centre's conditional rule included. So, as with [note 41](2026-12-14-succession-and-the-margin.md)'s charter, the count ties an independently authored revision with a chartered conditional response. The thesis stays argued and open on sufficiency.

**Later work (15 Dec 2026, compiler).** [Research note 51](2026-12-15-corrigibility-and-succession.md) follows this price over a long term. Where one final award settles who runs a facility, any course close to the best must let a fallible report decide who does almost all the work, whether or not the award's own randomness counts as breadth. A rule installed in advance still captures the whole gain, so the second question below stays open.

**Later work (15 Dec 2026, compiler).** A [worked test](2026-12-15-correct-forecast-wrong-decision.md) uses this note's best recorded selector. A reading that looks worth 0.5 bits against a rival with a fixed gate is worth 0.0409 against a rival that may set its gate by a recorded draw.

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only, no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. The reviewer rebuilt the sixteen tables as state vectors, searched numerically for the blind optimum, optimised over every two-outcome readout in the binary example and confirmed that the mixed counterexample misses its targets. Nothing disagreed.

- **The headline omits** that the futures after each setting are fixed, that the settings are recorded, and that the angle suffices only for pure signals.
- **"Indispensable" means needed for the exact optimum.** The price can be tiny: 0.0065 bits in the note's own table, 0.006 per project in note 38's instrument.
- **The selector's randomness counts as breadth.** The blind lottery in note 38's instrument scores 7.51 bits after common terms, against 3.7 for the best fixed table; responsiveness adds 0.006 bits there with a lottery and 0.2 without.

### Waiting on the author

1. **Settled (15 December 2026).** *Should a recorded lottery over who controls a decision count as breadth?* Yes. The author says of a recorded draw that nothing responds to: "Consequence is a primitive for a reason. It opens no further future. It adds its bit and that's that." (`chat, 2026-12-15`, H5). A draw that something does respond to still adds its own bit (compiler). So in note 38's instrument, responsiveness is worth 0.006 bits a project, not 0.2.
2. **Open.** A rule installed in advance captures the whole gain. An earlier draft, v5.1, sets one thing against the singleton: "the continued ability of independent valuers to pursue and revise their own ends" (`manuscript (14_Reversal)` §14.4). Is it met by responsiveness to what they discover, or does it need authorship of the revision? This is note 41's third question, with responsiveness in place of freedom from override. The author's reply on other ends (H4, quoted under [note 50](https://omegacosmology.fyi/web/result/2026-12-15-value-drift.html#waiting-on-the-author)) says that carers who mind change the field. It does not say whether authorship counts apart from such effects (compiler).

### Sources

Research note 43 (Astra 6.3, an AI system). These are not the author's words.

- [`Geometry-of-Revision-r1/Geometry_of_revision.md`](../../../research/Geometry-of-Revision-r1/Geometry_of_revision.md): the identity, the price and its angle, the certificate, note 38's instrument, the quantum signal, the frontier and the scope.
- [`Geometry-of-Revision-r1/checks.txt`](../../../research/Geometry-of-Revision-r1/checks.txt): the finite checks.
- `chat, 2026-12-15`: the author's answers of 15 December 2026, quoted above.
