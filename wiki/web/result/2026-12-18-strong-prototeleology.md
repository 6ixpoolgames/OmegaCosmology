# Can a lineage have to make its own conditions of continuation?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-18-strong-prototeleology.html)

> Proposes a test for strong prototeleology: switch off one route by which a lineage improves its successors' conditions, and see how long it could still last. If that expected life is bounded, a lineage that lasts for ever must keep improving those conditions. In one workshop model, replacing a line needs several generations of building and at least 18.9 extra bits, but the gain in lushness depends on how the pulses are made.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Can selection favour generative generativity?](2026-12-18-selection-for-generativity.md), [Seventeen stations and sixteen rounds](2026-12-14-local-generativity.md), [Prototeleology](../concept/proto-teleology.md), [Persistence and the persistence filter](../concept/persistence.md)
- **Needed by:** [Can making generators make further generation necessary?](2026-12-18-endogenous-pressure.md), [Can a population keep raising the generativity it needs?](2026-12-18-generative-ratchet.md), [When does the information that wins selection increase lushness?](2026-12-19-source-and-selection.md), [When survival requires manufactured access](2026-12-20-access-and-descent.md), [Which lineages can keep repairing the conditions for their own continuation?](2026-12-20-narrowing-margin.md)
- **Supports:** [Prototeleology](../concept/proto-teleology.md), [Persistence and the persistence filter](../concept/persistence.md), [Generative generativity (compounding)](../concept/compounding-generativity.md), [The whole field](../concept/whole-field.md)

**In brief (paraphrase).** Research note 55 (Astra 6.3, an AI system) proposes a test for **strong prototeleology** and builds a finite workshop model that meets it. Take a capacity that passes from bearer to bearer. Switch off one route by which its activity improves the conditions that successors inherit. Let $V$ be the longest expected life it can then have. **If $V$ has a fixed upper limit, a lineage that lasts for ever must keep renewing its own prospects: on average, each period of life must add at least one period of expected life.** In the model, each line must charge its own empty receivers. At storage survival $7/8$, a line of 16 rounds can replace itself only if workshops build workshops for several generations, and only with a minimum of extra bits. A change in how the pulses are made keeps all the reproduction and can make the effect on whole-field lushness zero or negative.

### What is shown, and under what conditions

**Conditions.** Part 1 considers any stochastic process with a transmissible capacity, an activity, and an intervention disabling it while keeping common supplies intact: $V$ is the best expected remaining lifetime under disabled steps, and $G$ is the extra expected remaining lifetime left by one actual step over the best disabled step from the same present. Parts 2–6 use a 17-station, 16-round workshop line (split laws $1/16$ ordinary, $1/2$ working, $1/64$ converting as in [note 54](2026-12-18-selection-for-generativity.md)). Receivers start empty. Two distinct output pairs are sampled uniformly after production: the first charges the ports (up to one unit each, surviving with probability $\rho$), and the second fires them (two units start one successor). Parents retire.

- **Pathwise prototeleology theorem.** If $V$ is uniformly bounded across reachable states, every indefinitely continuing lineage must earn an average of at least one period of $G$ per live period, with probability one on continuation. With finitely many states and choices, boundedness of $V$ can be decided without reference to lushness: repeatedly remove every state from which each passive choice has some chance of leaving the set, and see whether any state is left.
- **Self-charging replacement threshold.** Let $w$ be the conditional probability that the charging pair split given a firing split. Expected successors on a split firing are $\rho(1 + w)$, so at $\rho = 7/8$ replacement requires $w > 1/7$. On 16 rounds, fair depth 3 falls short (0.999656) while depth 4 succeeds (1.001142); with adaptive timing depth 3 can suffice (1.000828), but no depth-2 schedule replaces itself. For any fixed $d$ on lines with at least $\max(16, 8d)$ rounds, every $d$-limited programme falls short while the unrestricted fair rule succeeds.
- **Minimum generativity and phase boundaries.** Backward induction over all causal schedules on 16 rounds at $\rho = 7/8$ requires 18.90428–18.90431 extra bits per occupied line above ordinary production (at least 8.3009 bits above a non-building founder's 10.60336 bits), tending to 0.037869 extra bits per station-round on long lines. On long lines, all strategies fail for $\rho \le 32/41$; positive extra bits are required for $32/41 < \rho < 16/17$; and a non-building founder suffices for $\rho \ge 16/17$.
- **Origin from depth 0 and realized ancestry.** In 2,048 slots starting from one depth-0 founder with 1% symmetric stepwise edits, survival past $10^9$ seasons exceeds 1.38%. Conditioned on survival at $10^6$ seasons, the probability that any surviving line has $\le 50{,}000$ seasons of actual three-generation building in its ancestry is $< 3 \times 10^{-24}$. Replacing only the charging contact with an independent ordinary output drops survival at 10,000 seasons below $8 \times 10^{-20}$; by 20,000 seasons, the intact link leads in whole-field entropy by $> 4{,}000$ bits against the ordinary charger and $> 2{,}500$ bits against any depth-2 strategy.
- **Three physical preparations.** Direct preparation gives the positive gains above; retaining a full six-bit ticket per station-round makes the whole-field difference zero; and using tickets only in ordinary production while leaving workshop/conversion spare registers blank makes the same transmission mechanism *reduce* whole-field breadth.

### Worked example: self-charging at storage survival 7/8

On the 17-station, 16-round line with $\rho = 7/8$, fair-command depth limits cross the replacement threshold $w > 1/7 \approx 14.286\%$ between depths 3 and 4:

| Depth limit (fair commands) | Earlier split given firing split ($w$) | Mean successors | Indefinite-descent probability (unlimited sites, faithful copying) |
|---:|---:|---:|---:|
| 0 | 8.779% | 0.995749 | 0 |
| 2 | 12.565% | 0.998101 | 0 |
| 3 | 14.006% | 0.999656 | 0 |
| 4 | 15.149% | 1.001142 | 6.51% |
| 9 | 17.202% | 1.004316 | 19.37% |
| 10 | 17.216% | 1.004338 | 19.45% |
| 16 | 17.205% | 1.004320 | 19.39% |

### Limits

**From the note.** The three-preparation comparison sharpens the boundary between survival and lushness: "The control exposes why observations of reproduction alone cannot establish an increase in lushness." The apparatus still presupposes its own hardware and drive: "The workshops manufacture the charge needed for handover. This does not establish the origin of the machinery or a victory over a thermal competitor." And the manuscript boundary is explicit: "The result gives no universal preference for the continuation of every other capacity, and no inference to felt desire or an obligation."

**Interpretation (compiler).** Note 55 upgrades [proto-teleology](../concept/proto-teleology.md) to a quantitative, pathwise criterion ($G$ against bounded passive $V$) and removes the external reserve of [note 54](2026-12-18-selection-for-generativity.md). Yet the third preparation (tickets only in ordinary production) shows that strong prototeleology does not entail higher whole-field lushness—the physical source of distinctions must be checked separately, as in [note 59](2026-12-19-source-and-selection.md).

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy, and matches `checks.txt`. The theorem, the receiver law, the ceiling on shallow rules, the survival certificate and the ancestry bound were read, their main steps were checked by hand, and they hold. Separate code recomputed the best possible mean at depths 0 to 3 (0.995749, 0.996804, 0.998556, 1.000828), the minimum at replacement (18.9042 bits) and the weighted bound behind the ancestry claim; a simulation of 400,000 lines at each of depths 0, 3, 4 and 16 agrees with the table. The companion widget was not audited.

- **The theorem is an accounting identity.** Once $V$ is bounded, the conclusion follows by adding up expected remaining life. The content is in the premise, and the premise depends on which route the test switches off. Another choice can give another answer.
- **Replacement is not survival.** The minimum of 18.90428 bits is for a mean of one successor. A line whose mean is exactly one still dies out with certainty.
- **One outside setting decides the case.** Storage survival $\rho = 7/8$ is chosen inside the range $(32/41, 16/17)$ where building is needed; [note 56](2026-12-18-endogenous-pressure.md) replaces it with a shortage that the lines create.
- **The finite population dies out in the end.** The leads at 20,000 seasons are expectations before any outcome is known. The lead stays, but the difference per season tends to zero.

### The author's answer (21 December 2026)

Asked whether this test should define *strong* prototeleology in the later books, the author said: "Mark it existence proof. I don't think it's at the bar of natural law." (`chat, 2026-12-21`, K1). So the note counts as an existence proof: in a model, a lineage can depend on renewing its own conditions. It is not a law of nature. The author set that bar on 3 May 2026: "We won't bring up teleology unless we can rigorously derive it" (quoted in full in [prototeleology](../concept/proto-teleology.md)). Which route counts as the activity to switch off is still a choice that the test leaves open (compiler).

### Sources

Research note 55 (Astra 6.3, an AI system). These are not the author's words.

- [`Strong-Prototeleology-r1/Strong_prototeleology.md`](../../../research/Strong-Prototeleology-r1/Strong_prototeleology.md): strong-prototeleology test, self-charging model, minimum-breadth bound, survival/ancestry bounds, three-preparation control.
- [`Strong-Prototeleology-r1/Proofs.md`](../../../research/Strong-Prototeleology-r1/Proofs.md): finite-time identity, pathwise proof, backward-induction integer bounds, ancestry proofs.
- [`Strong-Prototeleology-r1/verify.py`](../../../research/Strong-Prototeleology-r1/verify.py): stdlib-only verification script.
- [`Strong-Prototeleology-r1/checks.txt`](../../../research/Strong-Prototeleology-r1/checks.txt): recorded verification output.
- [`Strong-Prototeleology-r1/visuals/replacement-threshold.html`](../../../research/Strong-Prototeleology-r1/visuals/replacement-threshold.html): interactive replacement-threshold widget (unlinked in the note).
