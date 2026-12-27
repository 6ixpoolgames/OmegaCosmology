# 29 Nov 2026: coerced leads at baseline, accepted overtakes above free-activity threshold

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-11-29-accepted-vs-coerced.html)

> In Experiment 2 of the v4.3 bench (1,152-state exact model), coerced enforcement yields higher whole-field lushness at the preregistered zero-free-activity baseline (pressure on sufficiency), while accepted restraint overtakes once the enforcer's free activity passes 0.1–0.3.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-07

- **Needed by:** [When does restraint earn its keep?](2026-12-14-when-control-pays.md)
- **Challenges:** [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

> In Experiment 2 of the 29 November bench, **Coerced** has the richer whole-field history at the preregistered baseline ($\kappa_E = 0$, putting **pressure on sufficiency**), while **Accepted** overtakes once the enforcer's own free-activity rate $\kappa_E$ crosses $0.1\text{–}0.3$—with the sign matching total event count in all 32 runs (a descriptive observation, not a preregistered test). (compiler summary of Experiment 2)

| Facts | |
|---|---|
| Most mature form | `a source file` (Experiment 2, 29 Nov 2026) |
| Latest form / usage | **Active bench finding** tracked on [Current state](../../current.md); three bench interpretation questions await the author |
| Model & precision | 1,152-state exact model, 34 runs across Families A0 (mirror), A (ideal block), B (breachable block); first-law residual $\le 2.1 \times 10^{-13}$ |
| Preregistered verdict | **Pressure on sufficiency** at $\kappa_E = 0$ (Coerced leads by 19.70 / 22.48 bits); **Separation** appears only for $\kappa_E \ge 0.3$ (in Family B only "in the weaker, calibrated sense the design allowed") |
| Related pages | [The activity confound and sufficiency](../tension/activity-confound-and-sufficiency.md); [29 Nov 2026: invested lead is event count](2026-11-29-invested-lead-is-event-count.md); [Domination and power](../concept/domination-and-power.md) |
| Last updated | 7 December 2026 |

### Setup and exact ranking (Experiment 2)

Experiment 2 (`a source file`) compared an **Accepted** constraint (a paid pulse sets agent $A$'s internal restraint $r$) against a **Coerced** constraint of identical energy and lapse rate (a paid pulse sets enforcer $E$'s monitor $m$, with enforcement resets when $A$ attempts to defect), across $E$'s free-activity rate $\kappa_E \in [0, 1.0]$:

| Family ($n = 1000$, cadence 0.5) | $\kappa_E = 0$ (baseline) | $\kappa_E = 0.1$ | $\kappa_E = 0.3$ | $\kappa_E = 1.0$ |
|---|---:|---:|---:|---:|
| **A (ideal block, identical conduct)** | −19.70 bits | −4.68 bits | +11.71 bits | +34.88 bits |
| **B (breachable enforcement)** | −22.48 bits | −3.04 bits | +18.18 bits | +48.28 bits |

*(Signed as Accepted − Coerced; mirror control A0 tied to $2 \times 10^{-12}$ bits as predicted.)*

### Why the crossover happens—and why it pressures sufficiency

- **When $E$ has nothing else to do ($\kappa_E = 0$):** coercion adds history through $E$'s monitoring attention and paid resets (171.5 vs. 167.2 total events in Family A), so Coerced leads by 19.70 bits (A) and 22.48 bits (B) even when observable conduct is identical.
- **When $E$ has free activity ($\kappa_E \ge 0.3$):** holding the monitor costs $E$ more free-activity history than enforcement adds (337.0 vs. 332.4 events at $\kappa_E = 0.3$), so Accepted overtakes (in Family B only in the weaker, calibrated sense the design allowed: conduct is only approximately matched).
- **Event-count tracking:** across all 32 runs of Families A and B, the sign of whole-field $\Delta\ell$ matched the sign of expected total-event difference—mirroring Experiment 1's activity confound. RESULTS calls this "a descriptive observation, not a preregistered test".

**Later work (15 Dec 2026, compiler).** Research note 44 (Astra 6.3, an AI system) re-ranks these profiles with doing nothing kept. Doing nothing leads both active options from free-activity rate 0.03 in family A (0.1 in family B at spacing 0.5), and accepted restraint leads in no run after physical time 22.5. The crossover above is pairwise; the whole-field verdict is coerced at low free activity and doing nothing above it, unless restraint is required on independent grounds. At rate 0.3, spacing 0.5, accepted less coerced is 11.7046 bits (printed +11.71). See [When does restraint earn its keep?](2026-12-14-when-control-pays.md).

### Excerpts

#### In the 29 Nov 2026 bench report (Interpretation, flagged)

> When E has nothing of its own to do, coercion adds history: E's attention and the paid resets. (`a source file`)

> When E has enough free activity, coercion takes more history from E than the enforcement adds. (`a source file`)

### Waiting on the author

- Whether Experiment 2's crossover ($\kappa_E$-dependent separation) matches the framework's intended reading, and whether *"more activity"* tracking the sign in both experiments is a confound to isolate or part of what physical lushness is supposed to count (v4.3 bench results (29 Nov 2026), [`current.md`](../../current.md)).

### Sources

- `a source file` — Experiment 2 Representation, Ranking, Interpretation, and Limits.
- [`current.md`](../../current.md) ("The open scientific question").
