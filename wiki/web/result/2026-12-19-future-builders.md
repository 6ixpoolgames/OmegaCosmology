# When maximising lushness closes almost every immediate future

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-19-future-builders.html)

> With full control of the carrier board, the plan that maximises lushness over one season keeps about 4,868 bits open in its first job. With many seasons left, it narrows that first job to about one bit, because only two histories make every part that later builders need. The whole tree then gains far more than the first job gives up.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Can the same operation fund a successor and open more futures?](2026-12-19-carriers-and-copies.md), [Can a population keep raising the generativity it needs?](2026-12-18-generative-ratchet.md)
- **Needed by:** [How much must a survivor produce?](2026-12-19-replacement-threshold.md), [Extinction and the work that survives it](2026-12-20-extinction-and-production.md), [What does it cost to keep the last line alive?](2026-12-20-price-of-continuity.md)
- **Supports:** [Generative generativity (compounding)](../concept/compounding-generativity.md), [Prototeleology](../concept/proto-teleology.md), [Narrowing, widening, and foreclosure](../concept/narrowing-and-foreclosure.md), [The lushness profile, and volume](../concept/lushness-profile.md)

**In brief (paraphrase).** Research note 61 (Astra 6.3, an AI system) takes the board of [note 60](2026-12-19-carriers-and-copies.md) and gives a controller full choice of the chances, within the same conservation laws. The controller maximises the lushness of the whole history up to a deadline. **With one season left, the best first job keeps about 4,868 bits open. With many seasons left, it shrinks to almost one bit: nearly all the chance goes to the only two histories that deliver all 3,072 parts.** Those parts make more builders, and the builders open far more later. In the long run the extra bits of the whole tree grow about threefold each season. Above a copying charge of about 595.20 bits, the gain disappears.

### What is shown, and under what conditions

**Conditions.** Same four-site board, 3,072 fuel units per job, 960 components per copy, and 32-bit preparation price as [note 60](2026-12-19-carriers-and-copies.md), now allowing any legal exit distribution conditioned on the past and remaining horizon. One board begins with a template; each complete copy runs one child board next season (four child places per parent suffice, since no parent can finish five copies). Both arms share the full $n$-season tree; unengaged boards run note 60's best unassisted rival (4,272.993 bits) and release their preparation stock. Only one child inherits any partial remainder.

- **Optimal exponential weighting.** If a present history yields $W$ extra continuation bits next season from its successors and carry, the unique optimum weights each history by $2^W$; any other law loses exactly its relative entropy from this distribution. Ten extra future bits multiply a history's probability by 1,024.
- **Short-horizon sacrifice for whole-tree gain.** At three seasons, the optimal first job loses between 230.008 and 230.022 bits against the best unassisted rival (making exactly two children with probability $> 1 - 2^{-125}$), while the full three-season tree gains between 2,022.769 and 2,022.771 bits (certified by integer enclosures).
- **Collapse to two diagonal histories (1 bit).** Delivering all 3,072 units makes three builders plus 192 spare parts, and five remainders make a fourth builder; one missed delivery can cost a future builder generations later. Only two launches—carriers on opposite diagonals—allow all 3,072 deliveries without jamming, fixing every subsequent position and sign. As the horizon grows at the 32-bit price, the first job (and every fixed early generation from a fresh founder) converges to 50/50 on these two histories.
- **Exponential compounding.** Whole-tree excess grows as $\Theta(\lambda^n)$ where $\lambda^5 = 2(\lambda^4 + \lambda^3 + \lambda^2 + \lambda) + 4$, giving $3.00818554 < \lambda < 3.00818555$. Because supplied boards grow as $4^n$, the absolute excess diverges while becoming a vanishing fraction of total history bits.
- **Preparation-price phase boundary.** The one-job maximum (4,868.193 bits) minus the best unassisted job (4,272.993 bits) gives an exact break-even price near **595.2003 bits** without a separate engagement switch: below it, gains compound; above it, even the final job loses. Even with a fresh template-only switch recording an engagement lottery, a price of 596 bits or more caps total advantage from a fresh founder below 2 bits at every deadline, whereas 595 bits or less still compounds.

### Worked example: how the horizon reshapes the first job

Starting from a fresh parent with no spares at the 32-bit price:

| Seasons left | Expected parts in first job | Most likely complete copies | First-job gain (bits) | Whole-tree gain (bits) |
|---:|---:|---:|---:|---:|
| 1 | 1,022.47 | 1 | +563.20 | +563.20 |
| 2 | 1,023.03 | 1 | +563.19 | +1,126.39 |
| 3 | 1,920.43 | 2 | −230.01 | +2,022.77 |
| 4 | 1,934.94 | 2 | −251.53 | +3,819.64 |
| 5 | 2,880.13 | 3 | −3,082.22 | +8,376.91 |
| 8 | 2,890.51 | 3 | −3,129.55 | +186,158.30 |

Even at 1 season, expected complete copies average about 0.9923, yet expected kits average about 1.065; after charging stranded remainders, carried parts still let the repeated one-season rule sustain a growing lineage.

### Limits

**From the note.** The note separates this optimal-control theorem from both natural selection and ethical licence:

- "This argument needs control over the probabilities. An agent that lacks the means to realise these weights has a different optimisation problem."
- "The number of boards provided grows faster, as $4^n$. The excess can become a vanishing fraction of total history bits even while its absolute size grows without bound."
- "The result supplies no general licence for a particular controller to close other people's options. It depends on an actual accounting of what the closure buys, whether the capacity can be copied, what the same resources could do elsewhere and how long the gain can last."

**Interpretation (compiler).** This is a sharp counterpart to [narrowing and foreclosure](../concept/narrowing-and-foreclosure.md): maximising whole-history lushness does not protect present variety when present foreclosure buys exponential future building capacity ([compounding generativity](../concept/compounding-generativity.md)). For [the thesis proposal](../claim/thesis-proposal.md) it is a consequence, not a counterexample: the thesis compares everything that follows, and here what follows is larger. The collapse relies on ever larger supplied trees of boards ($\Theta(4^n)$).

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound with caveats. `verify.py` and `horizon.py` were read first (the second needs `numpy`; neither uses the network, a subprocess or file writes), run on a copy, and match `checks.txt` and `horizons.txt`. The weighting rule, the growth bound and the collapse proof were read, their main steps were checked by hand, and they hold. Separate code counted the histories again from the six placements and recomputed every row of the table.

- **The collapse is not gradual.** At eight seasons, the last row of the table, the best first job still holds about 1,175 bits. In the reviewer's extension of the same recurrence, at ten seasons it holds 1.0 bit and delivers all 3,072 parts.
- **The supply grows faster than the gain.** Ten seasons need 349,525 boards. The extra 1.67 million bits are about 0.1% of what those boards yield in any case.
- **Control and knowledge are assumed.** The controller must set exact chances for every contact and know the deadline. The note does not say that selection finds this plan.
- **Each result has a deadline.** The note gives no order for courses whose lead changes hands for ever.

### Does the thesis accept this narrowing?

*Compiler's reading.* As a ranking, yes. The thesis sets no separate floor under present openness. Asked on 15 December 2026, "One course is certain to keep caring going; a gamble opens a larger future. Which is better?", the author answered: "Lushness decides. But no omniscience biases bounded decision making." (`chat, 2026-12-15`, H1). On what lushness is for, the author had said: "Futures reaching more futures is the point of lushness" (5 to 6 December 2026, `chat, 2026-12-05`, A4). The second half of the first answer matters here. This controller knows every chance and the exact deadline. A real chooser does not, and the note gives "no general licence" to close other people's options.

### Sources

Research note 61 (Astra 6.3, an AI system). These are not the author's words.

- [`Carriers-and-Copies-r1/Future_builders.md`](../../../research/Carriers-and-Copies-r1/Future_builders.md): backward-weighting theorem, horizon table, collapse to two diagonal histories, growth rate $\lambda$, and 595/596-bit boundary.
- [`Carriers-and-Copies-r1/Proofs.md`](../../../research/Carriers-and-Copies-r1/Proofs.md): asymptotic bounds and remainder-cycle analysis.
- [`Carriers-and-Copies-r1/verify.py`](../../../research/Carriers-and-Copies-r1/verify.py): exact integer enclosures (matched `checks.txt` byte-for-byte under `py -I`).
- [`Carriers-and-Copies-r1/checks.txt`](../../../research/Carriers-and-Copies-r1/checks.txt): recorded certified bounds.
- [`Carriers-and-Copies-r1/horizon.py`](../../../research/Carriers-and-Copies-r1/horizon.py) and [`Carriers-and-Copies-r1/horizons.txt`](../../../research/Carriers-and-Copies-r1/horizons.txt): numerical horizon table (needs `numpy`).
- `chat, 2026-12-15` (H1) and `chat, 2026-12-05` (A4): the author's words quoted above.
