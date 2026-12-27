# 29 Nov 2026: the invested arrangement's lead is carried by event count

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-11-29-invested-lead-is-event-count.html)

> On the V42C small-world model, the built helper's lead over building nothing survives removing both enabling links and is carried by extra events, not by more branched sequences: a confirmed activity confound.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-05

- **Challenges:** [Structure rises above the baseline, and life is the existence proof](../claim/structure-rises-above-the-baseline.md)

**In brief (paraphrase).** Experiment 1 of the v4.3 bench took the small-world
model behind chapter 8.5 (options: AA, the built helper; AB, a competing pair;
idle, nothing built) and removed the enabling links. AA's lead over idle
survived every knockout. An exact split of the lead showed it comes from extra
expected events, at *fewer* bits per event. In the terms the handoff insists
on: the history-entropy lead tracks **physical activity**. The bench's own
verdict is "Confound confirmed".

### The question

Preregistered: does AA's lead depend on the mechanism links (pass), or does it
persist under knockout or vanish once event count is separated out (confound)?

### Representation

Three knockout variants (assist removed, capture removed, both), two source
settings, three cadences: 24 runs, all gates passed (normalization drift
3.4 × 10⁻¹²; endpoint check residual 1.3 × 10⁻¹⁴). The baseline V42C batch
reproduces through the new code at T = 4096: on the short source (cadence 0.25),
idle 7449.785276, AA 7547.179023, AB 7485.831181 (AA − idle = +97.3937,
AA − AB = +61.3478), with identical law hashes and state order (`repro_2026-11-28/COMPARE.txt`, 28 Nov 2026); through the Experiment 1 runner all 90 retained checkpoints reproduce (max diff 1.3 × 10⁻⁷ bits), including the maintained-source figures (+119.68 and +108.29 bits) that chapter 8.5 reports.
The lead splits exactly as Δℓ = ΔN̄·β_alt + N̄_AA·Δβ: a count term plus a
per-event term.

### Ranking

At T = 4096, cadence 0.25, source maintained (from the results table):

| Knockout | AA − idle | count term | per-event term | AA − AB |
|---|---:|---:|---:|---:|
| none | +119.68 | +167.31 | −47.64 | +108.29 |
| both links removed | +58.02 | +70.65 | −12.63 | −94.94 |

- AA against idle: the lead survives every knockout; the per-event term is
  negative. **Not a pass. Confound confirmed**, at every cadence and with
  either source.
- AA against AB: removing assist reverses the lead, but with intact links the
  lead is carried by events, not per-event structure. **Confound under (b).**

### Interpretation

The bench's own reading, "flagged; the author's call":

> On this bench, the V42C AA lead over building nothing is an activity
> difference: extra events, mostly late monomer motion, at fewer bits per event.
> It is not a difference in how branched the sequence is. The mechanism links
> are not what produce it. (v4.3 bench results (29 Nov 2026), Experiment 1, Interpretation)

### What it bears on

- **Challenges** the model evidence offered for
  [structure rises above the baseline](../claim/structure-rises-above-the-baseline.md):
  chapter 8.5 says the lead "is carried mainly by the two events the helper
  makes possible". For AA against idle the bench found the lead survives
  removing both. It does not touch the evidence from life, which the author
  ruled is the real evidence.
- Bears on [the furnace and the forest](../tension/furnace-and-forest.md): it
  repeats, on a richer model, the 12 November panel's finding that the bench
  "cannot tell 'more futures' from 'more events'".

**Later work (14 Dec 2026, compiler).** Two models of 13 and 14 December hold the amount of activity equal and still find a lead. In [manufactured access](2026-12-13-manufactured-access.md) both launches jump equally often. In [recursive production](2026-12-14-recursive-production.md) every plan writes the same recorded bits. This entry's finding for the helper model stands. Whether extra activity should count is still for the author.

### Limits

From v4.3 bench results (29 Nov 2026): one model; knockouts change kinetics only, and AB shares the
same links; the matched-activity control stays deferred because its
precondition was not met; the 6.6 bits-per-event figure is cadence-specific.
The net work difference (0.017) is a statement about work, not about entropy
production or lushness.

### Waiting on the author

Three questions from the 29 November bench await the author ([`current.md`](../../current.md)).
From v4.3 bench results (29 Nov 2026): whether "more activity" is a confound here or the point;
whether chapter 8.5's sentence on what carries the lead should change.

### Sources

- `a source file`, Baseline
  reproduction, Experiment 1, Limits.
- `manuscript (08_LIFE_d6)` §8.5.
- `manuscript (HANDOFF)` §8, §16.
- [`current.md`](../../current.md), "The open scientific question".
