# Can the physical need to keep producing force a surplus of lushness?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-20-universal-surplus.html)

> Must a line that lasts add lushness? No. On one board, with no outside price, every working contact gains bits, and still every course that may last for ever falls further behind ordinary use as its jobs mount up. The course with the most lushness loses the line, while the idle sites keep working. Even the best course for survival lasts only 6.4% of the time.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [When survival requires manufactured access](2026-12-20-access-and-descent.md), [Which lineages can keep repairing the conditions for their own continuation?](2026-12-20-narrowing-margin.md), [Can maximum lushness end the game?](2026-12-15-when-play-ends.md)
- **Needed by:** [When does maximising lushness select criticality?](2026-12-20-a-recurring-cycle.md), [A general test for whether persistence pays](2026-12-20-replacement-balance.md), [When does saturation favour randomness?](2026-12-20-saturation-and-discovery.md)
- **Supports:** [Proof, falsification, and open challenges](../concept/proof-and-falsification.md), [The whole field](../concept/whole-field.md), [Access](../concept/access.md)
- **Challenges:** [Structure rises above the baseline, and life is the existence proof](../claim/structure-rises-above-the-baseline.md)

**In brief (paraphrase).** Research note 68 (Astra 6.3, an AI system) asks whether a line that must keep working to last must also add lushness to the whole field. [Note 66](2026-12-20-access-and-descent.md) had a counterexample, but it needed a better outside use for the supplies. This note removes that use ($b = 0$). Every working contact now opens a new exit and adds $0.143156$ bits. **The answer is still no. To last, a line must sort its carriers almost every time, and that much sorting gives up more than the contacts gain. Every policy that may last for ever falls behind ordinary use, by an amount that grows with the number of jobs. The course with the most lushness loses the line with certainty, although the best policy would keep it with chance 6.43%.** The world does not stop: the idle sites keep producing. Another contact, with the same chances of reproduction, gives the opposite verdict.

### What is shown, and under what conditions

**Conditions.** Keep the four-site, ten-contact board of [note 66](2026-12-20-access-and-descent.md) with uniform separation $q_0 = 2/3$, kit reliability $s = 0.72$, and zero external cost ($b = 0$). Unoccupied sites keep running uniformly and cannot restart a lost template. Faults are independent, supplies never run out, and all records are kept. Blocked contacts output Neutral A or B with probability $1/2$ each ($1$ bit). Working contacts output `(Neutral A, Neutral B, Delivery)` with probabilities $(2(1-\beta)/3, 2\beta/3, 1/3)$ via a reversible rotation of the same modes. At $\beta = 1/16$, probabilities $(5/8, 1/24, 1/3)$ yield $1.143156$ bits, a strict gain $g = 0.143156$ bits. The net entropy gain over uniform loading is
$$d(q) = 10g(q - q_0) - D_{\rm KL}(\operatorname{Bern}(q)\,\Vert\,\operatorname{Bern}(q_0)).$$

- **Profitable access without profitable replacement.** At $\beta = 1/16$, $q = 5/6$ earns $> 0.13$ bits, so manufactured access pays at small scale. At full sorting ($q = 1$), the ten contacts gain $0.477186$ bits while launch narrowing costs $\log_2(6/4) = 0.584963$ bits, netting $-0.107776$ bits.
- **Universal deficit bound.** Mean viable successors are $m(q) = 1.020003 q$, needing $q \ge r = 1/m \approx 0.980389$ for replacement, where $d(r) = -0.016211$ bits. By concavity and one tangent at $r$, *every* adaptive policy obeys at every deadline $n$:
  $$\Delta H_n \le 3.14909 - 0.016211\,\mathbb E N_n.$$
  Any policy with positive permanent-descent probability has $\mathbb E N_n \to \infty$, so its deficit grows without bound, in proportion to its expected jobs. Any deadline-optimal policy does at least as well as idle use ($\Delta H_n \ge 0$), forcing $\mathbb E N_n < 194.26$ uniformly in $n$.
- **The best course by lushness loses the line.** Every finite-deadline and fixed-policy indefinite lushness maximiser keeps $q < 0.957$ at every horizon, leaving survival $< 4 \times 10^{-11}$ at generation $1{,}000$; the fixed-policy maximiser has no chance of permanent descent, whereas full sorting attains $6.42965\%$ on the same board.
- **Repairs and dividing line.** Restoring the spare-part repairs and copying errors of [note 67](2026-12-20-narrowing-margin.md) keeps the survival threshold and the ancestry, repair and causal-maintenance results. For every policy with $\mathbb E N_n \to \infty$ it gives $\lim_{n\to\infty} \Delta H_n / \mathbb E N_n = 10g/3 - \log_2(3/2)$. There the dividing line is $g = 0.175489$ bits per working contact: uneven neutral scattering ($0.143156$) falls below it, balanced scattering ($0.584963$) clears it.

### Worked example: uneven versus balanced neutral scattering ($b = 0$, $s = 0.72$)

| Measured quantity | Uneven neutral outputs ($\beta = 1/16$) | Balanced neutral outputs ($\beta = 1/2$) |
|---|---:|---:|
| Additional bits per working contact $g$ | 0.143156 | 0.584963 |
| Additional bits at full sorting $d(1)$ | −0.107776 | +1.364913 |
| Highest additional bits compatible with mean replacement ($B_+$) | −0.016211 | +1.377368 |
| Best attainable permanent-descent probability | 6.43% | 6.43% |
| Limiting continuation chance under finite-deadline lushness optima | 0% | 6.43% |

### Limits

**From the note.** The result refutes a universal implication within this model class: "The universal positive claim fails." It scopes the comparison carefully: "The example concerns the loss of a productive capacity. A world that becomes entirely silent on losing its last capacity is a different comparison. Nor does this result establish the sign for life in our universe." And: "It settles a universal implication in this physical model class. Its application to a real system depends on which competing uses, interventions and records actually exist."

**Is this sharper than note 46's ring? (compiler)** In one way, yes. The loss grows, the line is free to grow, no outside price is needed, and the lead is not just a record of the gamble's own draws. In two ways, no.

| Model | Is a course certain to keep the line available? | Under the most lushness, the line lasts with chance | How far the lasting course trails | After the loss |
|---|---|---|---|---|
| [Note 46](2026-12-15-when-play-ends.md), ring of $K$ | yes | $1/K$ | fixed, at most $2(K-1)$ bits | nothing follows |
| [Note 47](2026-12-15-graceful-failure.md), tree | yes | 0 | 1 bit a generation | nothing follows |
| [Note 63](2026-12-20-extinction-and-production.md), aligned pairs, 96 places | yes | 1/96 | 0.109 bits a round (0.051 if the equipment falls silent) | ordinary work, or nothing |
| Note 68, uneven contact | no, at best 6.43% | 0 | at least 0.0162 bits per expected job in the long run | ordinary work everywhere |

- **No safe course is given up.** Even the best policy loses the line about 94 times in 100.
- **Play does not end.** One capacity is lost, and the field without it produces more than the field that keeps it.

A lead that grows is already in notes 47 and 63. So note 68 is less a sharper ring than a worked case of [the furnace and the forest](../tension/furnace-and-forest.md): here ordinary activity opens more than a line that lasts. It counts against any claim that [structure must rise above the baseline](../claim/structure-rises-above-the-baseline.md). It does not contradict [the thesis](../claim/thesis-proposal.md), which ranks the courses and does not promise that the lasting one leads.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy in a scratch folder, and matches `checks.txt` exactly. With separate code the reviewer recomputed the gain formula, the deficit bound, the survival root and the best policies to 5,000 generations, and followed the proofs. Sorting fully for 1,000 generations means about 20 billion expected jobs and a deficit of about 2.2 billion bits. The best course leads ordinary use by only 1.84 bits, ever.

- **The sign is strict, but the numbers sit close to the line.** The contact gains 0.143156 bits. Above $g_c = 0.148323$ bits ([note 70](2026-12-20-saturation-and-discovery.md)), less than 4% more, the verdict turns. It also turns if kit reliability rises from 72% to 72.4%: then the best courses by lushness keep the line as well as any policy can.
- **Two dividing lines.** Full sorting, and the board with repairs, break even at 0.175489 bits. Without repairs, the best courses keep the line from just above 0.148323 bits, with slightly less than full sorting in the last jobs.
- **The contact is fixed.** A controller that could retune it could choose the balanced one, where lasting pays.
- **`+1.377368` and `+1.369836` are different quantities.** For the balanced contact the first is the most a job can gain while at least replacing itself; the second, in `checks.txt`, is the gain at exact replacement.

### Does the author's reply cover it?

*Compiler's reading. The statements are from 15 December 2026, before this note.*

- **The ranking: yes.** "Lushness decides." (`chat, 2026-12-15`, H1) The count here is order one, the Book I count ([which order measures lushness](2026-12-26-which-order-measures-lushness.md)). The uneven contact gives a strict lead, so the ruling on ties (J1) does not apply.
- **The idle sites' output: yes.** Asked whether a recorded random draw counts even if nothing ever responds to it, the author said: "It adds its bit and that's that." (`chat, 2026-12-15`, H5) So ordinary work counts in full.
- **The chooser: in part.** H1 goes on: "But no omniscience biases bounded decision making." Suppose a chooser cannot find out which contact the board has, and averages the gains. A chance of only 1.2% that it is the balanced one is then enough: the best average courses keep the line with the full 6.43% (reviewer's computation; it is not in the note).

What stays open is the objection that was open before. A reader may hold that keeping a line of carers has a claim of its own. [Note 69](2026-12-20-replacement-balance.md) says that these results do not settle that. The model also does not say that the line is the only thing that can care.

### Sources

Research note 68 (Astra 6.3, an AI system). These are not the author's words.

- [`Universal-Surplus-r1/Universal_surplus.md`](../../../research/Universal-Surplus-r1/Universal_surplus.md): the $b = 0$ counterexample, neutral-scattering comparison, and $0.175489$-bit repair threshold.
- [`Universal-Surplus-r1/Proofs.md`](../../../research/Universal-Surplus-r1/Proofs.md): reversible mode rotation, exact tangent/potential bounds, and Bellman proofs.
- [`Universal-Surplus-r1/verify.py`](../../../research/Universal-Surplus-r1/verify.py): exact rational verification and Bellman illustration.
- [`Universal-Surplus-r1/checks.txt`](../../../research/Universal-Surplus-r1/checks.txt): recorded verification output.
- `chat, 2026-12-15`, H1 and H5: the author's answers of 15 December 2026, quoted above.
