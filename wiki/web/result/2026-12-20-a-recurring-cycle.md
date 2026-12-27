# When does maximising lushness select criticality?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-20-a-recurring-cycle.html)

> On a board of limited size, search costs bits now but can find new work. If finding work is hard enough, the course with the most lushness keeps each job to about one successor over a whole range of conditions, not only at one value. If work is easy to find, it lets lines run down and searches more often.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [When does saturation favour randomness?](2026-12-20-saturation-and-discovery.md), [A general test for whether persistence pays](2026-12-20-replacement-balance.md), [Can the physical need to keep producing force a surplus of lushness?](2026-12-20-universal-surplus.md)
- **Needed by:** [When does what spreads also widen the whole?](2026-12-21-selection-and-the-whole.md)
- **Supports:** [Generative generativity (compounding)](../concept/compounding-generativity.md), [The lushness profile, and volume](../concept/lushness-profile.md), [Persistence and the persistence filter](../concept/persistence.md), [Access](../concept/access.md)

**New here? Start with this**

Should we keep a line of work going, or let it end and start another? The answer depends on how hard it is to start again.

**When new work is hard to find, keep the line going**

![Two timelines of the best course on a board with room for 256 jobs. Where one search in four succeeds, one short search is followed by one very long line of work, about 490,000 steps on average. Where one search in two succeeds, short searches and short lines of about 4 steps take turns.](../../assets/figures/web-result-2026-12-20-a-recurring-cycle-1.svg)

The best course on a board with room for 256 jobs. The numbers are averages from the model; the lengths are not to scale.

- **What it is** A model of work that can make more work. A job can lead to two new jobs or to none, and a search can find a new one.
- **Why it matters** Nobody told the model to last. When new work is scarce, the course with the most lushness keeps its lines going. When it is common, lasting is not worth the cost.
- **The balance point** In the long line, each job leads to about one more. Less, and the line dies out. More, and the board fills up.

Where it matters in the argument: [lushness is not the same as lasting](https://omegacosmology.fyi/path/7-thesis-and-refutation.html#an-objection-answered). On this board a new start is always possible. The full entry follows.

**In brief (paraphrase).** Research note 71 (Astra 6.3, an AI system) puts search and self-renewing work on one board with room for $K$ waiting jobs. Each use of a job can leave two new jobs or none. **If discoveries are scarce (each search succeeds with a chance $r$ below an exact threshold), then on large boards the best long-run course makes almost every job leave one successor on average. Any fixed limit on how many generations can follow a discovery then costs a share of the rate.** If discoveries are common ($r$ above the threshold), the best course lets each family run down and searches again. On every finite board each family ends almost surely. What lasts is the board, which can always discover again.

### What is shown, and under what conditions

**Conditions.** A shared board holds up to $K$ pending jobs and starts empty. Each tick the controller chooses *ordinary activity* ($5$ records, $\log_2 5 \approx 2.322$ bits, no job change), *search* ($4$ directions, $2$ immediate bits, gaining $1$ job on a hit if below capacity; each direction is open with probability $r$, hidden until chosen, counted once), or *work* (requires $\ge 1$ job; $9$ terminal records consuming the job and $1$ reproducing record leaving $2$ new jobs, unavailable at full capacity $K$). The controller sets probabilities within the chosen operation using full past history, with no separate random instruction channel. Lushness is $2^H$ for retained histories through common deadlines.

- **Immediate sacrifice and compounding.** Search earns at most $2$ bits vs. $\log_2 5$ for ordinary activity. At $r = 1/4$ and $K \ge 5$, search loses with $1, 2,$ or $3$ ticks left and first wins at $4$; disconnecting successor production while keeping all $10$ work outcomes makes search lose at *every* deadline.
- **Theorem 1 (Optimal occupancy policy).** For $K \ge 5$ and $0 < r < 1$, one fixed policy beats every genuinely different fixed rival at sufficiently late deadlines: search uniformly when empty, work whenever a job exists, and tune reproduction to occupancy $x$. At $r = 1/4$ and large $K$, three regimes emerge without a clock: *establishment* at $x = 1$ (mean $\approx 1.407$, reaching $K/2$ with chance $\to 11/27 \approx 40.7\%$, vs. $1/L$ to reach $L$ jobs under exactly balanced work with no new search); *continued production* in the interior (mean $\approx 1$); and *crowding* near $K$ (mean $\to 1/2$ at $K - 1$, $0$ at $K$).
- **Theorem 2 (Exact threshold).** With $r_c = \log(6/4)/\log 3 \approx 0.36907$, mean work ticks per discovery scale as $\Theta(K^3)$ for $r < r_c$, $\Theta(K)$ at $r = r_c$, and stay bounded for $r > r_c$; half-capacity hitting probability tends to a positive constant, $1/K$, or decays exponentially.
- **Theorem 3 (General criterion and concentration).** For any finite work menu whose uniform use depletes stock and whose balanced ($1$-successor) max-entropy law earns $R$ bits exceeding ordinary activity (above uniform search $S$), let $w$ be the log-odds tilt (bits per extra successor) bringing uniform work to mean $1$. Then $r_c = (R - S)/w$. For $r \le r_c$, rate-optimal sequences stay close to the balanced law at almost every work tick (the expected share of time outside any fixed tolerance goes to zero), ruling out alternating bursts of growth and depletion. At $K = 256, r = 1/4$, any rate-optimal policy spends $\ge 98.5\%$ of all ticks in long-run expectation doing work with conditional mean in $[0.9, 1.1]$. For $r > r_c$ (if $r_c < 1$), the optimum uses a lower mean plus a positive search fraction.
- **Theorem 4 (Depth caps).** For $r < r_c$, any fixed generational-depth cap forces a positive fraction of search or ordinary ticks and strictly lowers the limiting rate.

### Worked example: exact solution at K = 256

Common hidden-opening entropy is omitted from the tabulated rates:

| Hit chance $r$ | Mean successors at $x = 1$ | Chance of reaching $128$ jobs | Mean work ticks per discovery | Optimal rate (bits/tick) |
|---|---:|---:|---:|---:|
| 0.25 ($< r_c$) | 1.4072 | 40.74% | 489,636 | 2.58486 |
| 0.36907… ($= r_c$) | 0.9999 | 0.613% | 255.16 | 2.58494 |
| 0.50 ($> r_c$) | 0.7706 | $6.36 \times 10^{-27}$ | 4.36 | 2.62397 |

Raising $r$ from $0.25$ to $0.50$ increases the optimal rate while collapsing mean family duration from $489{,}636$ ticks to $4.36$ ticks: search has become cheaper than sustaining a lineage.

### Limits

**From the note.** The note separates family loss from losing the substrate: "This board retains a substrate that can make another discovery. That is a substantive difference for the extinction problem. A result about the loss of one family on a productive substrate cannot settle the loss of the substrate itself." On limits: "The long-run comparison takes time to infinity at each finite capacity first. One cannot infer a short recurrence period at a large capacity or inevitable return after taking capacity to infinity first." And: "The emergence of that policy under unguided physical dynamics, the fate of records that can merge again, and criticality in other senses such as a thermodynamic phase transition remain separate questions."

**Interpretation (compiler).** Note 71 resolves [note 70](2026-12-20-saturation-and-discovery.md)'s open problem: lushness optimisation selects near-critical propagation across an open interval $(0, r_c)$ when discoveries are scarce, so that on large enough boards any fixed limit on depth falls short of the best rate ([compounding generativity](../concept/compounding-generativity.md)). Yet when search is cheap ($r > r_c$), the best course gives up long-lived families for quick rediscovery. The board itself never fails, so the note says nothing about losing the last source of discovery.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy in a scratch folder, and matches `checks.txt` exactly. The reviewer solved the same equations by a different route, without the note's closed forms, and got the same rates, chances and durations at $K = 64$ and 256 for all three values of $r$. Separate backward induction confirms that a search first pays with four ticks left, and that without successors it did not pay at any horizon up to 200. The general theorem and the depth limit rest on the proofs, which the reviewer read and checked at the main steps.

- **"Critical" means one successor on average.** The controller reaches it by raising the chance of the one reproducing record from 1 in 10 to about 1 in 2. It is not a thermodynamic phase transition.
- **The 98.5% is a bound for every best policy.** The exact optimum itself spends about 99.93% of its ticks in the range at $K = 256$, $r = 1/4$.
- **Order of limits.** Below the threshold a family lasts a time of order $K^3$. If the board grows first, recurrence is not shown.
- **The board is supplied.** It never wears out, records never merge, and no unguided process is shown to find this policy.

### Sources

Research note 71 (Astra 6.3, an AI system). These are not the author's words.

- [`Exploration-and-Criticality-r1/A_recurring_cycle.md`](../../../research/Exploration-and-Criticality-r1/A_recurring_cycle.md): finite-workspace discovery/work model, Theorems 1–4, $K = 256$ table, and substrate distinction.
- [`Exploration-and-Criticality-r1/Proofs.md`](../../../research/Exploration-and-Criticality-r1/Proofs.md): closed-form Bellman solution, $r_c = (R - S)/w$, KL concentration bounds (equations 8–10), and finite comparisons.
- [`Exploration-and-Criticality-r1/verify.py`](../../../research/Exploration-and-Criticality-r1/verify.py): exact rational checks, closed-form solver, backward dynamic program, and multi-offspring check.
- [`Exploration-and-Criticality-r1/checks.txt`](../../../research/Exploration-and-Criticality-r1/checks.txt): recorded verification output.
