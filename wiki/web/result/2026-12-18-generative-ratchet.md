# Can a population keep raising the generativity it needs?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-18-generative-ratchet.html)

> A population of workshop lines that pays to expand its own storage can still make every fixed depth of building inadequate, again and again, along one history that starts with no active builders. The total of extra bits grows without limit only because supplies grow. In the case with fixed jobs, the average number of builds per line and the bits per line level off.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Can making generators make further generation necessary?](2026-12-18-endogenous-pressure.md), [Can a lineage have to make its own conditions of continuation?](2026-12-18-strong-prototeleology.md), [Generative generativity (compounding)](../concept/compounding-generativity.md), [Prototeleology](../concept/proto-teleology.md)
- **Needed by:** [Can selection discover when to build and what to listen to?](2026-12-19-evolving-feedback.md), [When maximising lushness closes almost every immediate future](2026-12-19-future-builders.md)
- **Supports:** [Generative generativity (compounding)](../concept/compounding-generativity.md), [Prototeleology](../concept/proto-teleology.md), [Persistence and the persistence filter](../concept/persistence.md), [The whole field](../concept/whole-field.md)

**In brief (paraphrase).** Research note 57 (Astra 6.3, an AI system) lifts the fixed ceiling of [note 56](2026-12-18-endogenous-pressure.md). The population can now give up some successors to build new storage places. **Even so, every fixed limit on the depth of building becomes too low for a line to replace itself. This happens along one history that starts with no active builders.** The note shows two ways. In the first, a growing installation makes each job longer. In the second, jobs keep the same distribution of lengths, and competition makes the rare long jobs decisive. In the second case, if builders see the pulse records only after the job, the population reaches the same leading growth of extra bits as the best timetable allowed in the model. All of this needs supplies from outside that never stop.

### What is shown, and under what conditions

**Conditions.** Start with 16 lines and 16 protected storage places ($x = 0$), using the pulse and replacement laws of [note 56](2026-12-18-endogenous-pressure.md) ($m(x) = 1 + q(w - x)/(1 + x)$, replacement $w \ge x$). Each season, one serial installer inspects a random served line and diverts its second start to install one equipment unit until a new protected place is complete, after which the next such start occupies it. Materials and energy are externally supplied; vacancies release immediately, guaranteeing a survival floor. A shuffled control reassigns family sizes randomly across parents before copying.

- **Mechanism 1: expanding crossbar.** Each of $2K$ input lines has $K$ output contacts ($T = K$ rounds, cost $4K + 5$ starts per new place). Founders start disabled; a 1% per-copy switch enables uncapped fair-command building. Almost surely, enabled share converges to 59.46% (50% shuffled), excess load to 15.0146 per 100 places (14.2708 shuffled), and $K/\sqrt{s}$ to 0.09785 (0.09144 shuffled). Any rival capped at row fraction $y$ achieves at most $w \to \tfrac{1}{16} + \tfrac{7}{16}(y - y^2/2)$ even with live pulse access; under direct inheritance, least sufficient depth approaches 22.58% of the row (disabled founders approach 0.99524 starts vs 1.00325 enabled), and eventually every descendant at $2n$ has ancestors who built through $\ge 49\%$ of their row in $> 59\%$ of seasons from $n$ to $2n$. Extra bits per occupied station-round approach 0.04286 (minimum), 0.09851 (direct population), and 0.33135 (line maximum); cumulative excess grows as $S^{5/2}$ (46.66% above shuffled), whereas any fixed cap is at most quadratic.
- **Mechanism 2: fixed job distribution.** Keep the installer (cost 1 start per storage module), supply tracks separately, and draw an independent job length each season ($\ge 16$ rounds, ending with probability $1/16$ per extra round, mean 31), known at job start, with pulse records delayed until construction ends. Parents inherit an integer depth cap starting at 0, with 2% one-step edits biased toward *removal* (shuffled mean cap $\le 1.25$, expected load $< 23.6$ per 100 places). Inherited rules use a supplied timing: build early up to the cap and leave the last two rounds for production. Under direct inheritance, the share below any finite cap tends to 0 almost surely (mean actual builds approach 29), and load approaches 26.2521 per 100 places.
- **Repeated replacement and lushness alignment.** Along one trajectory in Mechanism 2, arbitrarily late finite rules exceed replacement after costs, then every cap up to that depth permanently fails even before costs, and a deeper rule exceeds replacement again—repeating indefinitely with positive-fraction deeper ancestry. At the limiting load, any replacing rule approaches the 375.52-bit maximum per line, and extra whole-field bits divided by $S^2$ match the best schedule that cannot read the pulses during the job (~8.173), strictly above every fixed cap. However, granting *live* pulse readings lets a final-round conversion on a 16-round zero-split history slightly improve replacement while losing breadth, breaking the sharp fixed-cap impossibility.

### Worked example: rare long jobs driving the ratchet

In Mechanism 2 (geometric job length, mean 31 rounds, delayed pulse readings), higher inherited depth limits tolerate slightly higher excess demand by handling rarer long jobs, driving demand toward the uncapped ceiling of 26.2521 per 100 places:

| Inherited depth limit | Excess requests tolerated per 100 places (inherited timing) |
|---:|---:|
| 0 | 7.8875 |
| 14 | 22.3497 |
| 40 | 25.9591 |
| 62 | 26.2079 |
| 110 | 26.2511 |
| No fixed limit | 26.2521 |

### Limits

**From the note.** Open-endedness relies on continued external supply: "Infinite limits describe continued supply. Every specified finite run can be accommodated with finite resources, exactly in the first experiment and with arbitrarily small truncation error in the second. No unbounded growth follows for a closed finite stock." The physical source caveat holds again: "Replace direct pulse preparation by a full random ticket retained at every operation, and all reproduction results survive while the advantage in joint entropy disappears." And the manuscript boundary stays sharp: "The universal claim that whatever persists must maximise lushness remains unsupported. Neither result derives felt desire or a duty to continue."

**Interpretation (compiler).** Note 57 upgrades [compounding generativity](../concept/compounding-generativity.md) from separate finite comparisons to a single developing population whose expansion and competition make each fixed depth cap inadequate in turn. It does not show a gain per line that rises for ever. In Mechanism 2 the *permitted* depth grows without limit, but the average number of builds per line tends to 29 and the extra bits per line to 375.52; only the number of lines keeps growing. In Mechanism 1 the extra bits per station-round stay below 0.332, while the stations and rounds in a season increase. Mechanism 2 leaves two concrete questions tackled immediately in [note 58](2026-12-19-evolving-feedback.md): discovering the two-round stopping rule and allowing everyone live pulse readings.

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy, and matches `checks.txt`. The convergence, ordering and ancestry arguments were read, their main steps were checked by hand, and they hold. Separate code recomputed the fixed point of the crossbar (59.46%, 15.0146, 0.09785, shuffled 0.09144), the fraction 22.58%, the factor 1.4666, and for the fixed jobs the load 0.262521, the 375.52 bits and the coefficient 8.1731.

- **The limits are slow.** In the reviewer's simulation of the crossbar for 40,000 seasons, the installation reached only about 25 places, and the mean load in the second half was 0.140, below its limit of 0.150 (shuffled: 0.133, limit 0.143). In the large-population equations for the fixed jobs, the load was 0.2608 after 10,000 seasons and 0.2625 after 400,000.
- **Supplies do the growing.** The powers $S^{5/2}$ and $S^2$ count complete seasons of an installation that is restocked and enlarged. The note says that nothing of the kind follows for a closed finite stock.
- **The match with the maximum is narrow.** It is a match of leading terms, against other schedules for the same apparatus, with the two-round stopping rule supplied and live pulse readings withheld.
- **No trap.** Protected lines always survive in both mechanisms. "Needed" means needed to replace a line at the load reached.

### Sources

Research note 57 (Astra 6.3, an AI system). These are not the author's words.

- [`Generative-Ratchet-r1/Generative_ratchet.md`](../../../research/Generative-Ratchet-r1/Generative_ratchet.md): the paid-expansion installer, expanding crossbar, fixed job-distribution ratchet, repeated replacement theorem, lushness comparison, and live-pulse exception.
- [`Generative-Ratchet-r1/Proofs.md`](../../../research/Generative-Ratchet-r1/Proofs.md): exact pressure recursion, almost-sure concentration and likelihood-ratio comparison proofs, and shuffled-control bounds.
- [`Generative-Ratchet-r1/verify.py`](../../../research/Generative-Ratchet-r1/verify.py): stdlib-only exact verification script.
- [`Generative-Ratchet-r1/checks.txt`](../../../research/Generative-Ratchet-r1/checks.txt): recorded verification output.
