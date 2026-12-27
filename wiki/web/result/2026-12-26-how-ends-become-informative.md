# Can ends that change separately create the information that makes them productive?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-how-ends-become-informative.html)

> In a two-workshop model with a hidden, drifting coupling, blind projects that return when they work and reopen when they fail reach a 95% fit rate from 75%. The pair then holds 0.531 bits about the coupling; each project alone holds none. Output rises from 6 to 7.6 bits a round. Keeping 7.6 needs a relative change once per 40 rounds and 0.0847 net bits a round. One central controller reaches 70/9, and the price of a replacement is finite.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Who can change what counts as success?](2026-12-14-revision-of-ends.md), [Can a lusher world lose the ability to value anything differently?](2026-12-15-value-drift.md), [What does a last route add that a copy does not?](2026-12-14-last-bearer-and-last-route.md), [Prototeleology](../concept/proto-teleology.md)
- **Needed by:** [Can losing one missed correction cost the power to correct again?](2026-12-26-one-missed-correction.md)
- **Supports:** [Prototeleology](../concept/proto-teleology.md), [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md)

**New here? Start with this**

Two workshops each pick a product at random and know nothing about a hidden fault in their shared equipment. A third machine needs that knowledge to work. Can the knowledge build up in how the two products relate?

**Bits a round, by how failed projects change**

![Three bars for whole-history bits a round. Projects that never change give 6. Each workshop deciding by itself whether to change after a failure gives 7.6. Changing exactly one workshop at a time gives 7.78.](../../assets/figures/web-result-2026-12-26-how-ends-become-informative-1.svg)

The bars are the expected whole-history gain per round, in bits. The 7.78 is 70/9, the best any controller can do in this apparatus.

- **What it is** An exact model in which the match between two ends and their equipment starts at zero and then builds up, with no one choosing a project for its use as a test.
- **Why it matters** It derives the fit between ends and conditions instead of assuming it. It also gives the least rate of change that keeps the fit.
- **What you must accept** That the count is the test, and that the results hold in this apparatus, with the conditions given below.

Where it matters in the argument: [prototeleology](../concept/proto-teleology.md). The full entry follows.

**In brief (paraphrase).** Five working notes of 26 December 2026 (Astra 6.3, an AI system) ask whether independently revisable ends can generate and renew the information that makes them productive. **They show, in one apparatus, that two workshops which choose projects blindly end up holding useful knowledge about hidden equipment in the relation between their projects. Neither project alone holds any of it.** Like most notes of this group, they belong to *Gradient Ethics*, a later volume.

### The apparatus

Each workshop pursues product 0 or 1. Each product engages one shaft. The two shafts turn in fresh fair directions every round. A hidden bit $R$, the supply coupling, is straight or crossed. It starts fair and flips each round with chance $\delta$, here $1/34$.

A third machine must couple the shafts, and it needs to know whether they turn alike. If the workshops engage different shafts, their marks tell it exactly. If they engage the same shaft, it can only guess, and it is right half the time. A fit releases eight fair trials.

A successful coupling keeps both projects for the next round. A failed one releases them. Each workshop then draws a new project by a fair coin. No one chooses a project for its diagnostic value.

**What is counted.** The count is the whole-field log lushness: the entropy of the whole history. All arms share the same sources, draws and records. So the difference between arms is the expected number of released trials.

### The information builds up

Let $c_t$ be the chance that both workshops engage the same shaft. Then

$$c_{t+1}=\delta+(1-2\delta)\tfrac34\,c_t,\qquad c_\infty=\frac{4\delta}{1+6\delta}.$$

At $\delta=1/34$ the chance falls from $1/2$ to $1/10$. The fit rate rises from 75% to 95%. Output rises from 6 bits a round to 7.6. The exact gain over six bits is positive for every $N>1$ rounds and every $0<\delta<1/2$.

The information sits in the pair. Each project alone has zero mutual information with $R$. The pair has $1-h(c_t)$ bits, which grows from 0 to 0.531004. Here $h$ is binary entropy. The ends alone stay uniform over the four pairs, so a census of ends misses all of it.

A control cuts the link between production and the next projects. A second, independent copy of the shaft process runs the latch. The ends keep the same law, but output falls back to six bits. The gain comes from returning what works.

### What revision rate keeps it

Let $q$ be the chance that exactly one project changes after a failure. The limit is $c_\infty=\delta/(2\delta+(1-2\delta)q/2)$.

| Response to failure | $q$ | Bits a round |
|---|---:|---:|
| Keep both, or flip both together | 0 | 6 |
| Each decides alone, half the time | 1/2 | 7.6 |
| One workshop, picked at random, changes | 1 | 70/9 |

The last row is the best any controller can do on this apparatus, even with the full history. The marks reveal the coupling only when the two shafts turn differently. That has chance one half whatever the projects. So no present sacrifice speeds up learning.

With $m$ the long-run rate of relative changes, the best output is

$$H^*(m)=\min\{70/9,\ 6+64m\}.$$

To sustain 7.6 bits, the pair must change at least once per 40 rounds. It must also gain at least 0.0847 net bits a round about the drifting coupling. This is $h(0.1)-h(0.075)$. The gross inflow is 0.1353 bits, and 0.0506 are discarded by revision. The independent rule meets both bounds at 7.6. If each change displaces $w$ bits elsewhere, the best net gain is $6+\max(0,64-w)/36$. At $w=64$ every rate ties, and the count gives no verdict.

### What a replacement costs

Replace the second workshop with one that has the same project distribution. Keep the first project. The pair is still uniform, but the new pair relates to the equipment at chance. The fit rate falls from 95% to 75%. The first-round loss is 3.2 trials.

The loss is finite. Under the independent rule the total deficit tends to $136/25=5.44$ bits, with zero deficit in the long-run rate. With optimal control it is $136/45$. A one-bit record of whether the two old projects agreed restores the 95%. This holds when no other timely evidence about $R$ exists, such as a log or a fresh test.

### Two other ways the match arises

A single workshop can learn from its own returns. A returning project predicts a drifting drive with 95% accuracy at $\delta=1/38$, from blind founders. A project can also make its environment. Castings leave moulds in a mixed store, so the current end predicts the next mould with error 1/20 at $N=4$ and $\nu=1/74$.

### Limits

- The count is whole-field. It does not say what one party gets.
- A central controller reaches the optimum by itself. The note shows how the match can arise and renew. It does not show that separate valuers are needed.
- A sensor with timely access to both shafts would change the result. So would a cheap way to inspect shafts separately.
- The latch cost, the eight-trial reward and the drift rate are set by the apparatus. A physical case needs its own costs.
- A quantum register of surviving evidence gives $6+2D$ trials, with $D$ the trace distance between its two states. This prices one physical ability. It does not decide any question of identity.

### What is new

[Who can change what counts as success?](2026-12-14-revision-of-ends.md) took the match between an end and its equipment as given. [Can a lusher world lose the ability to value anything differently?](2026-12-15-value-drift.md) shows ends that are copied settle on one set. This note shows ends that are revised separately can build the match, and it prices the revision. [The last bearer and the last route](2026-12-14-last-bearer-and-last-route.md) shows a copy that agrees on every ordinary run need not be a substitute. Here a replacement agrees on the project law yet loses the relation.

### Where this came from

The message that prompted the study is U220 in `chat, 2026-12-13`. The author gave a question and a direction:

> "Let's tackle that then. Can we derive that independently revisable ends generate and renew the very information that makes them productive without putting it in by hand?"

The apparatus, the proofs and the numbers are Astra's. The replacement note answers a later message, U221, and is covered on [One missed correction](2026-12-26-one-missed-correction.md).

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the results are sound. The joint law over 400 rounds, the information terms, the revision frontier and the mould forecast were rebuilt with separate code and agree. A search over 20,000 random policies never beat the frontier. The balance and bounds were also followed by hand. The count's link to released trials is an assumption of the apparatus, not a theorem.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`End-Renewal-r1/Renewal.md`](../../../research/End-Renewal-r1/Renewal.md): the two workshops, the filter, the strongest controller.
- [`End-Renewal-r1/Balance.md`](../../../research/End-Renewal-r1/Balance.md): the output frontier and the information balance.
- [`End-Renewal-r1/Replacement.md`](../../../research/End-Renewal-r1/Replacement.md): the replacement and the quantum register.
- [`End-Renewal-r1/Returns.md`](../../../research/End-Renewal-r1/Returns.md) and [`End-Renewal-r1/Tools.md`](../../../research/End-Renewal-r1/Tools.md): the single-workshop filter and the moulds.
- [`End-Renewal-r1/verify.py`](../../../research/End-Renewal-r1/verify.py) and [`End-Renewal-r1/checks.txt`](../../../research/End-Renewal-r1/checks.txt): checks and recorded output.
