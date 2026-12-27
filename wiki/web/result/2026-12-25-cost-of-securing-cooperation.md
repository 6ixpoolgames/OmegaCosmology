# What does it cost to secure cooperation?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-25-cost-of-securing-cooperation.html)

> Three towns can make more together than any breakup yields, yet every division of the joint run lets some pair do better alone. An institution can add joint capacity or weaken the pair's exit. In one finite apparatus the whole-history count favours the exit restriction exactly when the chance that all three work exceeds four times the chance that only the restricted pair works. A general linear test gives the same price for any claims and any restrictions. A second apparatus shows that a kept exit can raise what a partner builds, though nobody uses it.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-25

- **Depends on:** [Justice (and virtue)](../concept/justice.md), [Cooperation](../concept/cooperation.md), [The placement tie](../claim/placement-tie.md)
- **Needed by:** [Is there one balance behind the ethics results?](2026-12-26-one-balance-for-ethics.md)
- **Supports:** [Justice (and virtue)](../concept/justice.md), [Cooperation](../concept/cooperation.md), [Domination and power](../concept/domination-and-power.md)

**New here? Start with this**

Three towns share equipment. Together they run more trials than any breakup allows. Yet however they split the trials, some two towns could do better alone. An institution can add a shared position, or make leaving harder. Which costs less work?

**The best repair changes with the odds**

![Three repairs of the same agreement. On a shift where all three towns work, expanding gives 36 trials, mixing gives 37, and restricting the exit gives 38. Over all shifts, when each town is ready with chance one half, the whole-history count is 23.25 bits for expanding, 22.875 for mixing and 22.5 for restricting, so expanding leads.](../../assets/figures/web-result-2026-12-25-cost-of-securing-cooperation-1.svg)

The same agreement, three ways to make it stable. Restriction makes the most trials when everyone works. It loses work on every shift where only the restricted pair works. Each bar counts the whole field, including work no town owns.

- **What it is** A price list. Each way to hold a partnership together has a cost in whole-field lushness, and one linear test compares them.
- **Why it matters** Making leaving less productive can destroy work even when nobody ever leaves.
- **What you must accept** That the count of the whole field is the yardstick, and that the apparatus is as stated.

Where it matters in the argument: [justice](../concept/justice.md). The full entry follows.

**In brief (paraphrase).** A research note of 25 December 2026 (Astra 6.3, an AI system) prices two ways to make a joint plan stable: **improve the offer, or weaken the exit.** It gives an exact test, and a second apparatus where an unused exit still changes what a partner builds. The note belongs to Gradient Ethics, a later volume. It applies the count to finite apparatuses, adds no rule to the thesis and rewards no named virtue.

Totals below count the whole history in bits. A line says so when it gives one party's share.

### The three towns

At the note's scale, one town alone makes 4 trials, any two make 24, and all three make 32. A division is stable if no group can leave and do better. The three pair claims sum to 72, but 32 positions cover 64. A shortfall of 8 remains. The joint run exists, but no division of it survives all three departures. This is a hollow triangle of claims (compare [When can three parties stay together?](2026-12-25-when-three-can-stay-together.md)).

Two repairs are available:

- **Expand.** Divert a module from its own work. A module gives 2 positions and costs 1 bit net. Each module cuts the shortfall by 4.
- **Restrict.** Disable $d$ of the extra positions on one pair's bridge. That pair's claim falls by $d$. The disabling costs work only on shifts where exactly that pair works.

Whatever two towns can do while the third is absent, they can also do by leaving it. That is the model's physical premise.

Let $q$ be the chance that all three work, and $r$ the least chance that exactly one given pair works. With $k$ modules diverted, every stable repair must disable at least $8-4k$ positions, and the best one loses $4r(2-k)$ bits on pair shifts. Then

$$
H_{\rm expand}-H_k^\ast=(2-k)(4r-q).
$$

If $4r>q$, expansion beats every repair that uses fewer modules. If $4r<q$, the cheapest restriction wins. If $4r=q$, the count ties and gives no verdict. With each town ready with chance $u$, expansion leads by $2u^2(4-5u)$ bits. The sign changes at $u=4/5$.

An early, reliable signal that one town is present lets the institution restrict only then. The pair that works without that town keeps all its work. The gain over expansion is $2\sum_y[q_y-4r_y]_+$, summed over the signal values $y$.

### The general test

Take any finite set of groups that can leave. Group $S$ can secure $b_S$ divisible units. A stable division gives each group at least its claim. Extra capacity costs $w$ per unit ($w>0$). Restriction $j$ lowers the claims by $L_{Sj}\ge0$ per unit and costs $p_j\ge0$ per unit. Let $D>0$ be the shortfall.

By linear-programming duality, the least total share that meets all claims equals the largest weighted sum $\lambda\cdot b$, where each town carries total weight at most 1. Call the weights that reach the maximum $M$. Then:

**Expansion beats every combination of restrictions if and only if one weight vector in $M$ satisfies**

$$
p_j\ \ge\ w\sum_S\lambda_S L_{Sj}\ \ \text{for all } j.
$$

If every inequality is strict, expansion beats every nonzero restriction strictly. The "if" part holds for restrictions of any size. The "only if" part needs divisible controls, so that some small joint restriction is possible. The test must be joint: with two overlapping claims, each cut alone saves nothing and both together save everything.

### The exit nobody uses

A brings a removable head. B owns a plant whose output rises from 10 to 18 if A first calibrates the head there. A decides whether to calibrate. B then divides the plant by whole trays.

With the exit kept, calibrating raises what A can secure on leaving from 1 to 5. B must offer 6 to keep A. A calibrates, and the plant makes 18 trials: A gets 6, B keeps 12. With the exit disconnected, A could secure only 1. B would offer 2, so A skips calibration. The plant makes 13: A gets 5, B gets 8. Nobody leaves in either case. Keeping the exit raises the whole count by 5.

If the exit equipment is much more productive, B would have to offer so much after calibration that B refuses to book, and the whole makes 11. Disconnecting the exit makes 13. An auxiliary bank that adds capacity but displaces 4 trials elsewhere makes 17. A limit on the exit's extra trials makes 18 at limits of 4, 6 or 8. So a finer restriction beats both.

A share of the plant keyed to A in advance also makes 18, so a binding claim on the new work can stand in for the exit. A flat payment cannot. The difference between the two offers decides the investment, not the level of the fallback.

### What this changes for justice

[Justice](../concept/justice.md) says that a pure redistribution of a fixed quantity ties on lushness. These results keep that sentence. In the three-town run, every division of the same joint run has the same count. The results also show where the sentence stops. A rule that fixes a division in advance, or limits an exit, changes what is made or what is built. It is then not a pure redistribution, and the count can favour either side. The sign is the price test above.

The restriction is also [control](../concept/domination-and-power.md) with a computed sign.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound.

- **By hand:** the bound on disabled positions, the price formula, the signal gain, the duality step, the sufficiency bound, the separation step for necessity, and every investment table.
- **Recomputed with separate code, exact arithmetic:** the three-town model over every bridge setting and module count, on 12 roster laws; the noisy-signal gain at 11 error rates; the investment game; 2,370 random linear instances with a positive shortfall (1,210 with a certificate, 1,160 without); the $n=3,4$ family. No counterexample.
- **Not recomputed:** the seven-module margin version (by hand only) and the repeated-shift claim.

The core, its cost of stability and the hold-up problem are standard topics. The reviewer did not search for the nearest earlier statement.

### Sources

Research note and proofs by Astra 6.3, an AI system. Not the author's words, except where quoted. An exact tie gets "No verdict" (`chat, 2026-12-15`, J1).

- [`Justice-r1/Justice.md`](../../../research/Justice-r1/Justice.md): the three-town apparatus, the price and the signal.
- [`Justice-r1/Price.md`](../../../research/Justice-r1/Price.md): the general test.
- [`Justice-r1/Investment.md`](../../../research/Justice-r1/Investment.md): the exit nobody uses.
- [`Justice-r1/verify.py`](../../../research/Justice-r1/verify.py) and [`Justice-r1/checks.txt`](../../../research/Justice-r1/checks.txt): checks and recorded output.
- [`Deception-r1/FallbackClaims.md`](../../../research/Deception-r1/FallbackClaims.md): the eight-position case.
