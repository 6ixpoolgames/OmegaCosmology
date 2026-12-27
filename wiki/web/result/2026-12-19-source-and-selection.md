# When does the information that wins selection increase lushness?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-19-source-and-selection.html)

> Two physical set-ups can have the same inherited rules, signals, pulses and family trees, and still differ in whole-field lushness. In one explicit model of the pulse source, the response that wins selection raises lushness, leaves it equal or lowers it, when each occupied port runs three, two or one fair switches.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Can selection discover when to build and what to listen to?](2026-12-19-evolving-feedback.md), [Can a lineage have to make its own conditions of continuation?](2026-12-18-strong-prototeleology.md), [The whole field](../concept/whole-field.md), [Prototeleology](../concept/proto-teleology.md)
- **Needed by:** [Can the same operation fund a successor and open more futures?](2026-12-19-carriers-and-copies.md), [When does what spreads also widen the whole?](2026-12-21-selection-and-the-whole.md)
- **Supports:** [The whole field](../concept/whole-field.md), [Lushness](../concept/lushness.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md), [The activity confound and sufficiency](../tension/activity-confound-and-sufficiency.md)

**In brief (paraphrase).** Research note 59 (Astra 6.3, an AI system) opens up the source of the pulses in [note 58](2026-12-19-evolving-feedback.md). Each pulse pair now comes from fair yes-or-no draws: a short series of tests, then $r$ fair switches at each port that receives a pulse. **The inherited rules, signals, pulses and family trees keep exactly the same chances. Yet, compared with a rival that gets the contact signal late, the response that wins selection raises whole-field lushness for $r = 3$, leaves it equal for $r = 2$ and lowers it for $r = 1$.** Success in reproduction does not decide the sign. What decides it is whether one more working port gives more fresh records than the tests that were skipped to reach it.

### What is shown, and under what conditions

**Conditions.** Keep the exact handover, storage, installer, job distribution, and lookup-table dynamics of [note 58](2026-12-19-evolving-feedback.md), but build each pulse pair from an equal supply envelope of one fair direction, up to six potential fair tests, and $r$ potential fair switches per port: (1) draw the first direction fairly; (2) run up to $n$ sequential fair tests ($n = 4$ ordinary, $1$ working, $6$ converting), stopping on first failure, and split if all $n$ pass ($x = 2^{-n}$); (3) each occupied port fires $r$ independent fair switches once. Retain every executed test, port reading, and inactive mark (port records have no path to controllers). All comparisons are *within* a fixed $r$ and resource ledger.

- **Exact entropy identity.** Expected executed tests are $2(1 - x)$ and occupied ports are $1 + x$, giving conditional history bits $h(x) = 1 + 2(1 - x) + r(1 + x) = 3 + r + (r - 2)x$. Higher split probability runs fewer tests while firing more receiver switches; at $r = 2$ the two cancel.
- **All-horizon policy difference.** With $\mathcal{A}_S$ the expected excess split pairs over an all-ordinary apparatus across occupied lines in $S$ seasons, any two policies $U, V$ satisfy $\mathcal{H}_S(U) - \mathcal{H}_S(V) = (r - 2)[\mathcal{A}_S(U) - \mathcal{A}_S(V)]$ at *every* finite horizon $S$.
- **Three-way sign flip on note 58.** Importing bounds from [`Evolving-Feedback-r1/Proofs.md`](../../../research/Evolving-Feedback-r1/Proofs.md) and `checks.txt`, optimal schedule $A$ has activation mean $J_A^{\mathrm{act}} = 615a - 29b = 253.65625$ per line (live shortfall $< 7 \times 10^{-10}$) vs at most 133.609375 for any late-contact rival; scaled by $S^2$, live activation exceeds 5.5202 vs $< 1.2697$ for late-contact rivals ($> 4.34\times$). Thus for all sufficiently long runs: $r = 3$ gives strictly greater whole-field lushness, $r = 2$ gives exact equality at every horizon, and $r = 1$ gives strictly *less* lushness while preserving full reproductive advantage.
- **Residual live-pulse shortfall and idle slots.** For $r > 2$, at least 17% of the live-pulse activation loss survives population accounting (relative shortfall against $A$ in $(10^{-15}, 1.3 \times 10^{-11})$). If idle test and receiver slots perform retained alternative jobs of $h_t$ and $h_r$ conditional bits, $r - 2$ becomes $\beta = r(1 - h_r) - 2(1 - h_t)$ (vanishing when $h_r = h_t = 1$).

### Worked example: one, two, and three fair switches per occupied port

Using $h(x) = 3 + r + (r - 2)x$ across the three operating modes ($x = 1/16$ ordinary, $1/2$ working workshop, $1/64$ converting) shows the exact sign reversal across $r = 1, 2, 3$ while every reproductive probability stays invariant:

| Fair switches per occupied port ($r$) | Ordinary station | Working workshop | One site converting | Working gain over ordinary |
|---:|---:|---:|---:|---:|
| 1 | 3.9375 | 3.5000 | 3.984375 | −0.4375 |
| 2 | 5 | 5 | 5 | 0 |
| 3 | 6.0625 | 6.5000 | 6.015625 | +0.4375 |

### Limits

**From the note.** Evolutionary and behavioural observables alone cannot settle the lushness verdict: "No inference from the entire law of successful reproduction, installed capacity, learned behaviour and pulse records alone can determine the sign in these preparations." The threshold is model-specific rather than universal: "The number two follows from the particular sequence of fair tests. It is not a universal physical threshold." And full physical grounding remains open: "A thermodynamic implementation or a quantum preparation that accounts for all source degrees of freedom remains to be established."

**Interpretation (compiler).** Note 59 turns the retained-ticket controls of [notes 54–57](2026-12-18-selection-for-generativity.md) into an exact test case for [the whole-field account](../concept/whole-field.md) and [the activity confound](../tension/activity-confound-and-sufficiency.md). In this preparation one number fixes the sign: $\beta = r(1 - h_r) - 2(1 - h_t)$, the work switched on at the receivers minus the source work and the idle alternatives given up. It extends what [note 51](2026-12-15-corrigibility-and-succession.md) showed with two populations of schools: what passes the filter is no evidence, by itself, of what widens the field.

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy, and matches `checks.txt`. The identity was derived again by hand: expected tests $2(1-x)$, occupied ports $1+x$, one bit for each fair draw. A simulation of 200,000 operations for each case gives the table to within 0.01 bits. The activation totals (253.65625 and 133.609375 per line) were recomputed. The same identity also reverses a simpler case: on [note 54](2026-12-18-selection-for-generativity.md)'s line, depth 16 against depth 2 gains 11.69 bits a season for $r = 3$, nothing for $r = 2$, and loses 11.69 for $r = 1$.

- **The long-run ordering comes from note 58.** The equality at $r = 2$ holds at every horizon. The strict signs at $r = 1$ and $r = 3$ hold for all long enough runs, and rest on note 58's bounds.
- **The three cases are three different set-ups.** Each comparison of policies is inside one value of $r$. The note does not say which value is like anything in nature.
- **The formula with idle equipment assumes independence.** Shared records, reset costs or competition for later work would change it.
- **This is a model of chances**, at a stated resolution. It does not account for heat, or for every quantum degree of freedom of the source.

### Sources

Research note 59 (Astra 6.3, an AI system). These are not the author's words.

- [`Source-and-Selection-r1/Source_and_selection.md`](../../../research/Source-and-Selection-r1/Source_and_selection.md): the sequential fair-test preparation, all-horizon identity, three-sign theorem ($r = 1, 2, 3$), and idle-slot opportunity-cost formula $\beta$.
- [`Source-and-Selection-r1/verify.py`](../../../research/Source-and-Selection-r1/verify.py): stdlib-only exact transcript enumeration and bound checker.
- [`Source-and-Selection-r1/checks.txt`](../../../research/Source-and-Selection-r1/checks.txt): recorded verification output.
- [`Evolving-Feedback-r1/Proofs.md`](../../../research/Evolving-Feedback-r1/Proofs.md): activation and scaling bounds imported for the note 58 population comparison.
- [`Evolving-Feedback-r1/checks.txt`](../../../research/Evolving-Feedback-r1/checks.txt): outward-rounded numerical enclosures imported by `verify.py`.
