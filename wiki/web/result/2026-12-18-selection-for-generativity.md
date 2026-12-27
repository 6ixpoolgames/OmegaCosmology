# Can selection favour generative generativity?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-18-selection-for-generativity.html)

> In a finite ring of competing workshop lines, a rule that lets workshops build further workshops can spread from one founder and raise whole-field lushness, although nothing in the model measures lushness. It spreads only if a supplied reserve usually survives; if the reserve usually fails, selection goes the other way. A different source for the same pulses removes the whole gain.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Seventeen stations and sixteen rounds](2026-12-14-local-generativity.md), [Persistence and the persistence filter](../concept/persistence.md), [Generative generativity (compounding)](../concept/compounding-generativity.md)
- **Needed by:** [Can making generators make further generation necessary?](2026-12-18-endogenous-pressure.md), [Can a lineage have to make its own conditions of continuation?](2026-12-18-strong-prototeleology.md)
- **Supports:** [Persistence and the persistence filter](../concept/persistence.md), [Generative generativity (compounding)](../concept/compounding-generativity.md), [Prototeleology](../concept/proto-teleology.md), [The whole field](../concept/whole-field.md)

**In brief (paraphrase).** Research note 54 (Astra 6.3, an AI system) asks whether [generative generativity](../concept/compounding-generativity.md), the ability to build further builders, can spread before anything measures lushness. It puts copies of the workshop line from [note 30](2026-12-14-local-generativity.md) on a ring and retires every line each season. **A rule that builds deeper can spread from one founder and raise whole-field lushness. This needs a stored reserve that usually survives ($\theta > 1/2$). If the reserve usually fails ($\theta < 1/2$), the same switch selects against building.** Selection does not aim at lushness. On 16 rounds it favours depth 10 over depth 9, although depth 10 gives slightly fewer bits. If each pulse pair comes from a random ticket that is kept, reproduction stays the same and the gain in lushness is zero.

### What is shown, and under what conditions

**Conditions.** $N \ge 2$ lines sit on a ring, each with $M = T + 1$ stations over $T$ rounds and one founder workshop at the left. Every round, each station sends two equal pulses: first direction fair, second opposite with probability $1/16$ (ordinary, 1.337290 bits), $1/2$ (operating workshop, 2 bits), or $1/64$ (converting, 1.116115 bits). An inherited depth limit governs how many generations build on fair rightward commands. At handover, a uniform station, round, and port are sampled on each line; two units start a copying switch, with one reserve unit surviving independently with probability $\theta$. A random neighbouring pair competes for two replacement slots (one activation supplies both rules; otherwise each supplies one), and all old lines retire. A blind control assigns the two activation signals in random order while retaining the routing bit.

- **Reserve-controlled slope.** For split probability $x$, $s(x) = \tfrac{1}{2} + (\theta - \tfrac{1}{2})x$, and for expected splits $Q$, $s = \tfrac{1}{2} + (\theta - \tfrac{1}{2})Q/(MT)$ (more generally, slope $r_1 - (r_0 + r_2)/2$). Spreading helps for $\theta > 1/2$ and hurts for $\theta < 1/2$.
- **Compounding and dominance over adaptive rivals.** For any limit $d$ with $T = 4d + 8$, the deeper fair-command line beats every $d$-capped rival—even with full history, adaptive scheduling, and controlled command probabilities—on both $H$ and $s$ (for $\theta > 1/2$). Against a non-building founder, per-round gain rises by 0.33135 bits each round ($g = 1 - h(1/16)$ per extra workshop minus conversion cost $c = 1 + h(1/16) - 2h(1/64)$ with probability $1/2$). At $d = 2$ ($T = 16$), it gains at least 9.715 bits and $1/68$ activation probability ($\theta = 1$).
- **Selection vs maximisation.** On $T = 16$ with $\theta = 1$, depth 10 beats depth 9 in activation while earning 0.04374 fewer bits. Across all $T$, however, the best inherited depth for activation (for $\theta > 1/2$) stays within 0.774 bits of the best fair-command scheduler, even one knowing the deadline.
- **Stepwise origin and full-range mutation.** Under one-step symmetric errors on depths $1 \dots D$ with $T \ge 2D + 2$ and $\theta > 1/2$, stationary mean frequencies strictly increase with depth (including from depth 0); $\theta < 1/2$ reverses the order and blind assignment equalises means. Under a 1% uniform redraw over depths $1 \dots 16$ ($T = 16$), direct assignment earns $> 0.115$ extra bits per season for every finite $N \ge 2$ when $\theta = 1$ (and loses $> 0.115$ when $\theta = 0$), strictly positive by season 3.
- **Preparation control.** Generating the same pair law from a fair direction plus a retained six-bit ticket yields seven fresh bits per pair in every mode, leaving reproduction unchanged while setting the whole-field entropy difference to zero at every season.

### Worked example: seventeen stations over sixteen rounds

On $T = 16$, $M = 17$ with $\theta = 1$, fair-command depth rules show broad alignment and the depth-10 overshoot:

| Depth allowed | Joint production bits | Activation probability |
|---:|---:|---:|
| 1 | 638.51917 | 55.44003% |
| 2 | 645.36728 | 56.30752% |
| 8 | 661.33158 | 58.43492% |
| **9** | **661.39613** | 58.45740% |
| **10** | 661.35239 | **58.46038%** |
| 16 | 661.26837 | 58.45588% |

Varying reserve survival via independent waits of probability $3/4$ (two lines, $T = 16$) flips the stationary whole-field gain over blind transmission between two waits ($\theta = 9/16$) and three ($\theta = 27/64$):

| Reserve available | One-step (10%, depths 1–7) | 1% redraw (depths 1–16) |
|---|---:|---:|
| Certain ($\theta = 1$) | +0.56889 bits | +0.44940 bits |
| Two waits ($\theta = 9/16$) | +0.07056 bits | +0.05659 bits |
| Half ($\theta = 1/2$) | 0 | 0 |
| Three waits ($\theta = 27/64$) | −0.08849 bits | −0.07135 bits |
| Never ($\theta = 0$) | −0.58186 bits | −0.47796 bits |

### Limits

**From the note.** The mechanism does not determine its own sign or physical basis: "The critical physical questions concern the return on an additional route, which programme receives the benefit, and how the underlying distinctions are produced." On the ticket control, the note repeats the preparation warning inside an evolving population: "A conclusion about selection for whole-field breadth requires a physical account of the source of the alternatives." It also fences off broader claims: "The model gives no autonomous origin of its circuitry, victory over all thermal competitors, universal increase in generativity, derivation of wanting or ethical obligation."

**Interpretation (compiler).** Note 54 supplies a population-level bridge between [local compounding generativity](2026-12-14-local-generativity.md) and the [persistence filter](../concept/persistence.md). Because $\theta$ is supplied externally, selection remains conditional on an imposed environment—a gap that [note 55](2026-12-18-strong-prototeleology.md) and [note 56](2026-12-18-endogenous-pressure.md) narrow (the lines then charge their own receivers, and create their own shortage). Both the depth 9/10 reversal and the ticket control reinforce [the whole-field account](../concept/whole-field.md): selection tracks a local switch, not lushness directly.

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy, and matches `checks.txt`. The derivations were read, their main steps were checked by hand, and they hold: the switch law, the entropy accounting, the bound of 0.774 bits, the ordering of the stationary means and the bound for random redraws. Separate code recomputed the depth table, the ten stationary differences (by solving the two-line chain directly) and the margin over a depth-two rival; all agree to the digits shown. The interactive page was not audited.

- **The reserve is supplied.** The sign of selection depends on an outside number, $\theta$, being on one side or the other of $1/2$.
- **What grows is a supplied system.** Contacts, counters, clocks, storage and copying machinery are there from the start, every season is restocked, and the ring never goes extinct. In the long run the gain is a fixed number of bits per season for the whole ring, not a rate that rises from season to season.
- **The rival is limited.** The comparison is with random assignment of the same successes and with shallower rules, not with a source of heat.
- **The source decides the lushness claim.** The retained-ticket control keeps every law of reproduction and removes the gain, so the claim rests on how the pulses are physically made.

### Sources

Research note 54 (Astra 6.3, an AI system). These are not the author's words.

- [`Selection-for-Generativity-r1/Selection_for_generativity.md`](../../../research/Selection-for-Generativity-r1/Selection_for_generativity.md): ring apparatus, reserve threshold, depth 9/10 mismatch, stepwise/redraw theorems, ticket control.
- [`Selection-for-Generativity-r1/Proofs.md`](../../../research/Selection-for-Generativity-r1/Proofs.md): joint-entropy accounting and large-season bound.
- [`Selection-for-Generativity-r1/verify.py`](../../../research/Selection-for-Generativity-r1/verify.py): stdlib-only verification script.
- [`Selection-for-Generativity-r1/checks.txt`](../../../research/Selection-for-Generativity-r1/checks.txt): recorded verification output.
- [`Selection-for-Generativity-r1/Explore.html`](../../../research/Selection-for-Generativity-r1/Explore.html): interactive calculation companion.
