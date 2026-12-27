# 12 Nov 2026: probability-shaping panel shows 155-bit spreads and KL rate gap

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-11-12-probability-shaping-panel.html)

> Across 800 starting states and 20 gated laws up to tick 4,096, initial arrangements leave permanent offsets up to 154.60 bits with 384 pairwise reversals—while every gated law trails its matched-activity flat control by an exact KL divergence gap.

*Entry (generated):* **result** · status **shown** · standing **stated** · updated 2026-12-07

- **Supports:** [The lushness profile, and volume](../concept/lushness-profile.md)

> Across 800 starting states and 20 gated laws, starting arrangements separate history entropy permanently by up to **154.60 bits** with **384 pairwise reversals**—yet every gated law has a strictly lower long-run rate than its matched-activity flat control, by an exact KL divergence identity. (compiler summary of the 12 Nov 2026 panel report)

| Facts | |
|---|---|
| Most mature form | Probability-shaping panel (12 Nov 2026) (12 Nov 2026, rev. 2, S. Poole) + v4.3 Handoff (12 Nov 2026) §16 |
| Latest form / usage | **Active empirical benchmark** cited on [Current state](../../current.md) and [The furnace and the forest](../tension/furnace-and-forest.md); first systematic demonstration of the activity confound (the compiler's description) |
| Scale & precision | 800 starting states × 20 laws × 4,096 ticks; forward/backward agreement within $4.42 \times 10^{-10}$ bits; Poisson residual $\le 5.18 \times 10^{-10}$ bits |
| Related pages | [29 Nov 2026: invested lead is event count](2026-11-29-invested-lead-is-event-count.md); [The activity confound and sufficiency](../tension/activity-confound-and-sufficiency.md); [The furnace and the forest](../tension/furnace-and-forest.md) |
| Last updated | 7 December 2026 |

### Permanent offsets and pairwise reversals

The revision-2 probability-shaping panel (`manuscript (PROBABILITY_SHAPING_PANEL_REPORT_2026-11-12)`) evaluated 800 known starting states across 20 gated laws from tick 0 through 4,096, paired with low, middle, and high flat controls sharing identical one-step support:

- **154.60-bit permanent offsets:** every law had one recurrent class, a uniform stationary distribution, and one shared limiting rate—yet the history-entropy spread across starting states at tick 4,096 ranged from **3.97 to 154.60 bits**, persisting permanently as an offset after the endpoint distribution had mixed to within $4.81 \times 10^{-13}$ bits of uniform.
- **384 resolved pairwise reversals:** in the six-bit chain, root `000110` led `100000` by +0.163 bits initially, crossed negative at tick 38, and trailed by −24.72 bits at tick 4,096—showing that immediate row entropy can be outweighed by downstream branching opportunities.

### The exact KL rate gap against flat controls

While the all-one root beat the middle flat control at tick 1 in all 20 laws, 19 reversed within the 4,096-tick window (ticks 107–2,591), and **all 20 gated rates fell below their matched-activity middle flat controls** by 0.00589 to 0.04533 bits/tick. Expanding Shannon entropy yields the exact identity (verified to $1.38 \times 10^{-15}$ bits/tick):

$$h_{\mathrm{middle}} - h_{\mathrm{gated}} = \frac{1}{2^d}\sum_x D_{\mathrm{KL}}\!\left(v(x)\,\|\,\bar v\right)$$

Because the flat control has no state-dependent gating (memoryless), any state-dependent unevenness in local transition probabilities pays a KL penalty in long-run entropy rate—meaning **persistence is paid for in rate** (HANDOFF §16, item 5), and history entropy ordered starts identically to expected physical activity (*"cannot tell 'more futures' from 'more events'"*, [`current.md`](../../current.md)).

**Scope (HANDOFF §16).** The bench "supports 5.5 and 6.6 and must not be cited as showing that organization beats noise"; it does not show "whether organization beats bare fluctuation. Nothing is built, nothing costs anything, and no arrangement is rare." It therefore does not by itself challenge or support [structure rises above the baseline](../claim/structure-rises-above-the-baseline.md).

### Excerpts

#### In the 12 Nov 2026 panel report

> The spread at tick 4,096 ranged from 3.97 to 154.60 bits. Every law has one recurrent class, a uniform stationary distribution and a common limiting rate across its starts. (`manuscript (PROBABILITY_SHAPING_PANEL_REPORT_2026-11-12)`)

> Starting with greater row entropy can be outweighed by the branching opportunities encountered later. (`manuscript (PROBABILITY_SHAPING_PANEL_REPORT_2026-11-12)`)

### Sources

- `manuscript (PROBABILITY_SHAPING_PANEL_REPORT_2026-11-12)` — full panel findings, KL identity, and verification receipts.
- `manuscript (HANDOFF)` §16; [`current.md`](../../current.md).
