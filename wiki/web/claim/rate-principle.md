# The rate principle (conditional): a guaranteed rate beats every finite head start

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/claim/rate-principle.html)

> A steady extra gain that is guaranteed to continue eventually beats any fixed head start. A gain that is not guaranteed, or that shrinks too fast, may not.

*Entry (generated):* **claim** · status **argued** · standing **proposed** · updated 2026-12-26

- **Depends on:** [The lushness profile, and volume](../concept/lushness-profile.md)
- **Needed by:** [Does a perfect copy that arrives late cost nothing?](../result/2026-12-25-copy-that-arrives-late.md)
- **Supported by:** [The one-draw test](one-draw-test.md), [When does a persistent relation force greater lushness?](../result/2026-12-14-persistence-forces-breadth.md), [Can the dying walk beat the persistent circuit in a finite physical system?](../result/2026-12-14-physical-return.md), [What breaks the advantage of concentration?](../result/2026-12-15-concentration-and-radiation.md)

**New here? Start with this**

If one option starts ahead, can a rival that gains a little every step catch up? Sometimes, and this page says when.

**A steady gain passes a lead; a shrinking gain does not**

![Line chart of the bits gained over twelve ticks against a lead of one bit. A steady gain of a quarter of a bit a tick ties the lead at tick 4 and passes it, reaching 3 bits at tick 12. A gain that halves every tick, one half, one quarter, one eighth, adds up to less than one bit and never passes the lead.](../../assets/figures/web-claim-rate-principle-1.svg)

Both rivals gain something at every tick. The steady one adds a quarter of a bit a tick. The other adds half, then a quarter, then an eighth, and so on.

- **What it is** A rule for comparing a head start with a steady gain. If the gain is guaranteed to continue and does not shrink too fast, it beats any fixed lead in the end.
- **Why it matters** The thesis compares options at every horizon. This rule says when a gain that lasts outweighs an early lead.
- **What is open** The author holds that a rate that lasts beats a head start, and the mathematics gives the exact condition. Which real structures have such a rate is open: in some models they do, and in others they do not.

Step by step: [Time: every horizon](../../path/5-time.md). With numbers: [paying off a deficit](../../examples/paying-off-a-deficit.md). The full entry follows.

**In brief (paraphrase).** Compare two options by the records they build up over a horizon. If one option starts with a finite lead, and the other earns a guaranteed rate of extra bits, the rate wins in the end. This page records where that holds, where it fails, and how it ties to the [one-draw test](one-draw-test.md).

**Whose work this is.** The mathematics below is research by Astra 6.3, written up by Sol and checked by Codex (all AI systems), reviewed. It is not the author's. The author's own statements are quoted below, with dates. The author holds that a rate that lasts beats an offset (K6). What is not decided is narrower: whether to accept the [one-draw test](one-draw-test.md), which carries the rule to bounded supplies of draws.

### What it says

Let one option pay a head start of $C$ bits. At tick $t$ its rival gains $d_t$ extra bits of next-step entropy. The rival eventually stays ahead for every finite $C$ exactly when the sum of the $d_t$ tends to positive infinity ([rate and failure](../result/2026-12-13-rate-and-failure.md)). This is the **series criterion**.

| Gain at tick $t$ | Outcome against a fixed deficit |
|---|---|
| A constant $\delta>0$ | Wins at tick $\lfloor C/\delta\rfloor+1$ |
| $1/t$ (zero average gain) | Wins; the sum grows without bound |
| $2^{-t}$ | Never beats a one-bit deficit |

Two further results, each with its conditions:

- **Sudden failure.** If a gate supplies $b$ bits a tick until a random failure time $\tau$, the lead is $-C+b\,\mathbb{E}[\min(\tau,T)]$. An infinite mean lifetime is necessary and sufficient to beat every finite deficit. In a two-particle model the gate fails with probability one, yet each tenfold increase of the horizon adds about 4.04 bits.
- **Bounded supplies of draws.** Under a list of assumptions about the ordering of finite experiments, the [one-draw test](one-draw-test.md) is equivalent to this: a guaranteed $\lfloor an\rfloor$ draws eventually beats a random supply that stays below $bn$ and whose chance of exceeding $\eta n$ vanishes for every $\eta>0$ ([one rare draw](../result/2026-12-13-one-draw.md)).

![Cumulative bits. Installation first ties immediate work at shift 12, with 24 bits each, and leads after that.](../../assets/figures/workshop-v52.svg)

*Figure 7.1, Book I v5.2 draft (LLM-written), 15 Dec 2026: installation earns back its cost at the end of shift twelve.* One laboratory supplies two fair draws every morning. Another needs four mornings to install its equipment, and then supplies three. It falls 8 bits behind, ties at shift 12 (24 bits each) and is 12 bits ahead at shift 24 (`manuscript (07_Replacement)` §7.1, §7.2). An earlier draft, v5.1, told the case with two workshops. In its terms, the second has the higher rate and an offset of minus 12 bits (`manuscript (09_Every_horizon)` §9.3).

The figure shows the constant-gain row of the table above in a worked case: a finite deficit repaid by a steady extra bit per shift.

### In Book I v5.2

*The draft was written by Astra 6.3, an AI system.* Section 8.4 states the principle with its condition (`manuscript (08_Preparation)` §8.4).

- *A steady advantage.* "For a fixed deficit D and a continuing advantage r greater than zero, choose any time greater than D/r. The advantage has paid the deficit."
- *The series criterion.* An option beats every finite deficit exactly when "the accumulated excess tends to positive infinity". A gain in every shift is not enough: half a bit, then a quarter, then an eighth never recovers one bit.
- *A machine that surely stops.* On day ten, only one machine in ten still runs. Every machine stops in the end, and yet the sum of the gains grows without bound (`manuscript (16_Production)` §D.3).
- *A deadline.* Then only the gains that fit before it count.

The rule that compares whole totals is in §10.5 and Appendix B (`manuscript (14_Counting)` §B.5). The book no longer uses the word *volume* for it, except in the Glossary.

### Conditions it needs

- The comparison counts the same records at the same physical horizon, with failure and its consequences included.
- Capacity is bounded. A machine that fires once at a random date and delivers $2^{t+1}$ draws can earn $2n$ expected bits by horizon $n$ and exceeds the bound.
- A fixed-size world has a ceiling. In the finite-ring version each doubling of the ring adds only about 0.43 bits; some finite ring clears any fixed deficit, but the ring must be large enough, and its internal moves fast enough (a ratio above 9.86146 at the stated contrast).
- A gain that decays on a schedule raises a question the note does not answer: what supplies the clock.

### What it does not say

- It does not say that organised structure has a guaranteed rate. In one model [every line that may last falls behind ordinary use](../result/2026-12-20-universal-surplus.md), and with another contact it gains. [A general test](../result/2026-12-20-replacement-balance.md) gives the sign. More is in [the furnace and the forest](../tension/furnace-and-forest.md).
- It does not say a real civilisation has an infinite mean lifetime. The survival law of real civilisations is left open.
- It does not say the lead survives every choice of records. A uniform index kept in the record can tie the two histories exactly, and a disadvantage in the omitted records that grows logarithmically can erase the two-track gain.
- It does not choose the count. [In one case](https://omegacosmology.fyi/web/result/2026-12-21-tests-of-the-count.html#where-the-count-still-matters), lushness and its Rényi rivals each give a lead by rate, in opposite directions. A consistency test for signals favours lushness. For whole histories, order one is the only order whose shares stay fixed whatever is recorded later; other orders suit other jobs ([which order measures lushness](../result/2026-12-26-which-order-measures-lushness.md)).
- It does not say rate beats offset by definition. In a finite world under one law, a lead is a lasting offset ([lushness profile](../concept/lushness-profile.md)). In a medium that keeps growing, the same lead can become a growing amount or a rate ([a copy that arrives late](../result/2026-12-25-copy-that-arrives-late.md)). The rate principle itself stands.

**Interpretation (compiler).** The principle is the infinite-horizon extension that the profile's "rate first, then offset" rule needs, and the research makes the extension's price visible: each condition above is one the ranking must either accept or reject.

### What about a machine that is certain to break?

*Compiler's computation, 21 December 2026. Checked by a script; no independent review.*

It loses to any rival whose gain lasts. Take a machine that adds at most $b$ bits a shift while it runs, and that is certain to break in the end. At shift $t$ its expected gain is at most $b$ times the chance $S(t)$ that it still runs, and $S(t)$ falls to zero. So its average gain per shift also falls to zero. A rival that gains a steady $r>0$ more bits a shift passes it, however small $r$ is and however large the machine's head start:

$$rn-\sum_{t=1}^{n} b\,S(t)\;\to\;+\infty.$$

| The rival's lasting gain, bits a shift | The machine ($b=1$, $S(t)=1/t$) is ahead or level until shift |
|---:|---:|
| 0.1 | 43 |
| 0.05 | 104 |
| 0.01 | 715 |

The machine in [note 2](../result/2026-12-13-rate-and-failure.md) beats every *fixed head start*, because the sum of $1/t$ has no limit. It does not beat a *rate*. Two limits matter. The gain while it runs must stay bounded. And there must be time: if everything stops before the rival catches up, the machine is still ahead. The author: "Rate beats offset means unless that machine fails right at the end by design, anything else with persistent rate will beat it" (21 December 2026; `chat, 2026-12-21`, K6).

### In the author's words

> "Rate vs offset is a simple rule of thumb comparison. Rate always beats offset as long as rate can persist long enough. Volume covers the interaction of both even in the non simplistic case of either or." (11 Nov 2026 UTC; Claude export, 2026-10-10, U1865)

> "If universal heat death is indeed inevitable, the only thing anything ever buys is an offset. This is the current default assumption we have of the universe. Life's richness is that offset" (5 to 6 Dec 2026; `chat, 2026-12-05`, A6)

Each is the author's position on its date. The research above was not written to restate either.

### How it is argued

The series criterion and the survival law are proved in the research notes and checked by scripts against finite transition matrices. The step from "bounded supplies of draws" to a ranking rule needs the assumptions listed on the [one-draw test](one-draw-test.md) page. **Interpretation (compiler):** the first part is mathematics; the second is a judgement about bounded supplies, which the author has not made.

### History

| When | How the claim stood | Source |
|---|---|---|
| 11 Nov 2026 | The author's rule of thumb: rate beats offset if it persists long enough | Claude export, U1865 |
| 13 Dec 2026 | Series criterion, failure law and the equivalence with the one-draw test derived by Astra 6.3, conditional on the stated assumptions | [rate and failure](../result/2026-12-13-rate-and-failure.md); [one rare draw](../result/2026-12-13-one-draw.md) |
| 14 Dec 2026 | Research note 13 finds an analogue for a closure risk: reliable opening beats every fixed positive risk eventually exactly when the conditional breadth gap tends to positive infinity | [persistence and lushness](../result/2026-12-14-persistence-and-lushness.md) |
| 14 Dec 2026 | Research note 15 gives the exact criterion for beating every almost surely extinct rival: $\liminf H_A(n)/n>0$, so a logarithmic gain beats every fixed offset but not every process that stops. A $\log_2 n$ pulse does beat every rival with the same particle budget, exactly decoherent histories and a countable complete history law, given unbounded empty room and a prepared start ([returning pulse](../result/2026-12-14-returning-pulse.md)); this is not a guarantee against every process that stops, and rivals that keep branching are not covered | [persistence forces breadth](../result/2026-12-14-persistence-forces-breadth.md); [physical return](../result/2026-12-14-physical-return.md) |
| 15 Dec 2026 | Book I v5.2 states the series criterion and its warning in the main text, and treats a deadline separately | `manuscript (08_Preparation)` §8.4 |
| 21 Dec 2026 | The author restates the rule: only a machine that fails "right at the end by design" escapes it, and "anything else with persistent rate will beat it" | `chat, 2026-12-21`, K6 |

### Waiting on the author

- Whether to extend the rule to bounded supplies of draws, which comes to the same as accepting the [one-draw test](one-draw-test.md).
- Which survival law, if any, the comparison should assume for real systems.

### Sources

- `manuscript (08_Preparation)` §8.4; `manuscript (07_Replacement)` §7.1, §7.2; `manuscript (14_Counting)` §B.5; `manuscript (16_Production)` §D.3 (Book I v5.2, LLM-written draft).
- [`Rate-and-Offset-r1/Rate_and_offset.md`](../../../research/Rate-and-Offset-r1/Rate_and_offset.md), [`Abrupt-Failure-r1/Abrupt_failure.md`](../../../research/Abrupt-Failure-r1/Abrupt_failure.md) — series criterion, failure law, finite rings.
- [`Rare-Bonuses-r1/Rare_bonuses.md`](../../../research/Rare-Bonuses-r1/Rare_bonuses.md), [`One-Draw-r1/One_draw.md`](../../../research/One-Draw-r1/One_draw.md) — the equivalence.
