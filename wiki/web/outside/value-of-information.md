# Value of information (Blackwell and Howard)

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/outside/value-of-information.html)

> Blackwell's 1951-1953 comparison of experiments and Howard's 1966 information value theory, under which free information never lowers expected utility and is worth zero unless it can change the decision; uncited in Book I v5.2 and linked here (compiler) to Chapter 12.

*Entry (generated):* **outside** · status **compared** · standing **stated** · updated 2026-12-16

- No typed links yet.

> **Value of information** (statistical decision theory, 1951–1966): free information can never harm an expected-utility maximiser, and an experiment has positive decision value only if some outcome changes the optimal action.
> [Wikipedia](https://en.wikipedia.org/wiki/Value_of_information); key papers: [Blackwell 1951](https://projecteuclid.org/euclid.bsmsp/1200500222), [Blackwell 1953](https://doi.org/10.1214/aoms/1177729032), [Howard 1966](https://doi.org/10.1109/TSSC.1966.300074).

| Facts | |
|---|---|
| Field | Statistical decision theory and decision analysis |
| Originator | David Blackwell (1951, 1953); Ronald A. Howard (1966) |
| Relation to the framework | Compared (uncited in v5.2; compiler's link) |
| First appearance in the sources | Not cited in the sources; linked to Book I v5.2 (15 December 2026) by the compiler |
| Last updated | 16 December 2026 |

### What it is

David Blackwell (1951, "Comparison of Experiments", *Proceedings of the Second Berkeley Symposium*, pp. 93–102; 1953, *Annals of Mathematical Statistics* 24(2), 265–272) showed that one statistical experiment is at least as valuable as another for every decision maker and every utility function if and only if the second can be obtained by garbling the first. Ronald A. Howard (1966, *IEEE Transactions on Systems Science and Cybernetics* 2(1), 22–26) formulated information value theory in decision analysis, defining the value of clairvoyance and of imperfect evidence as the gain in expected payoff from being able to condition one's choice on the report. In both formulations, costless information is never harmful, and information that cannot alter the chosen action has zero value.

### How the framework uses it

Book I v5.2 does **not** cite Blackwell or Howard; this link is the **compiler's**. In `manuscript (12_The_last_word)` §12.1 and `manuscript (12_The_last_word)` §12.2, the draft states the same decision-theoretic rule in plain prose. Giving a school an early examination result while keeping every earlier option open on the same terms can only improve its best decision for a fixed purpose (`manuscript (12_The_last_word)` §12.1). In `manuscript (12_The_last_word)` §12.2, the text states the zero-value rule directly: "If no result can change the best action, and the investigation has no other effect, the information buys nothing for this decision."

Since 21 December 2026 [a working theorem](../result/2026-12-21-what-all-ends-share.md) uses both ideas, and shows that a signal which is better for every decision also removes more bits.

### Where the framework differs

The compiler notes two points where Chapter 12 steps outside standard single-agent value-of-information calculations (compiler):

- **Physical cost and third-party incidence:** classical value of information often compares experiments before pricing delay, or prices delay against one agent's payoff. `manuscript (12_The_last_word)` §12.1 and `manuscript (12_The_last_word)` §12.2 stress that waiting can consume a scarce term or shift the cost of delay onto a second pupil who has no voice in the choice.
- **Whole-field lushness rather than fixed utility:** Howard evaluates evidence for one decision maker with a fixed utility function. Omega evaluates arrangements by the breadth of consequential histories across the whole field, where a physical investigation itself creates records and alters what remains reachable.

### Lineage

| When | How it was used | Source |
|---|---|---|
| 15 Dec 2026 | Plain-prose statement of non-negative value of costless information and zero value when no result changes the action (uncited; compiler link) | `manuscript (12_The_last_word)` §12.1, `manuscript (12_The_last_word)` §12.2 |

### Sources

| Source | Supports |
|---|---|
| `manuscript (12_The_last_word)` §12.1, `manuscript (12_The_last_word)` §12.2 | Prose statements of the value-of-information rule and its delay and third-party limits |
