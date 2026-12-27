# Which early step decides later growth?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-futures-within-futures.html)

> Two worlds can open the same number of futures at every date, yet differ in when it is settled which branch will flourish. Keep the growth curve of every branch, not only of the whole, and you can see which early step settles it.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [The lushness profile, and volume](../concept/lushness-profile.md)
- **Needed by:** [Where does one course's lead over another come from?](2026-12-21-balance-law.md), [When does a new ability open a new direction?](2026-12-21-new-direction-of-access.md)
- **Supports:** [The lushness profile, and volume](../concept/lushness-profile.md), [Access](../concept/access.md), [Generative generativity (compounding)](../concept/compounding-generativity.md)

**New here? Start with this**

Every future has futures of its own. If you count only the total, you can miss the moment that decides which of them will flourish.

**Same total at every date, settled at different steps**

![Two trees of two coin flips. In the first, the first coin decides. After it, one branch will gain 2 bits a round and the other none. In the second, the second coin decides. After the first coin, both branches still expect 1 bit a round, and only the second coin separates them into 2 and 0. Both wholes gain 1 bit a round.](../../assets/figures/web-result-2026-12-21-futures-within-futures-1.svg)

A machine flips two coins and keeps both results. One coin opens a gate that later gives two new fair bits a round. Each whole gains exactly one bit a round, always.

- **What it is** An exact way to follow growth through a tree of futures: each branch counts by its chance times its own rate.
- **Why it matters** It shows where later growth is settled. Someone who can act between the coins has something to act on in one machine only.
- **What it is not** It is not a second score. Lushness still compares the wholes, and here the two wholes tie.

Where it matters in the argument: [access](../../path/3-access.md) and [time](../../path/5-time.md). The full entry follows.

**In brief (paraphrase).** A research note of 21 December 2026 (Astra 6.3, an AI system) gives every reachable history its own [lushness profile](../concept/lushness-profile.md). **The growth of the whole is then the average growth of its branches, weighted by their chances. The differences between branches can be traced, exactly, to the forks that reveal them.** All of it follows from the chain rule for entropy. It adds no ethical premise.

### Conditions

One present, one fixed policy, one clock, and complete records that are finite at each date and never lose a distinction. Each fork has finitely many branches.

### Growth passes down the tree

Let $H_h(T)$ be the entropy of what can follow history $h$ up to date $T$. Let $r_h(u)$ be its gain in round $u$. If the next fork leads to branch $i$ with chance $p_i$, then in every later round

$$r_h(u)=\sum_i p_i\,r_{hi}(u).$$

The fork itself counts once, when it happens. Three bits lost on a branch reached one time in four cost the whole three quarters of a bit.

**When does a branch deserve more chance?** Let $b_i$ be the effect on the whole of shifting a little chance to branch $i$ from all branches in proportion. In bits per unit of chance,

$$b_i(T)=\log_2\frac{L_{hi}(T)}{p_i\,L_h(T)}.$$

From one date to the next it changes by exactly $r_{hi}(T)-r_h(T)$. A branch that grows faster than the average gains standing at every step, but must first pay off any early deficit.

### Which fork settles it?

Fix a later round $u$. Fork $h$, reached with chance $P(h)$, separates the expected rates by

$$F_h=P(h)\sum_i p_i\,(r_{hi}-r_h)^2.$$

Add $F_h$ over all forks before a given depth. The sum is exactly the variance of the rates at that depth. The same split works for two rounds together: a positive term marks a fork whose leading branches tend to lead in both rounds, and a negative term marks a reversal.

In the figure, all of the variance (one unit) falls on the first coin in one machine and on the second in the other. Yet the two lists of chances, without labels, are the same at every date. So no count of the whole can tell the machines apart, lushness or any rival.

A fork *reveals* a difference. It need not *cause* it. To show control, one must intervene.

### A limit on surprises

Suppose that no rate exceeds $B$, and that the whole has rate $\mu$. Then the total variance is at most $\mu(B-\mu)$. So the expected number of forks that change the forecast by $\varepsilon$ or more is at most

$$\mu(B-\mu)/\varepsilon^2.$$

Now suppose that every reachable history has a long-run rate, between 0 and $B$. Then the same limit holds for the whole of time. **On almost every history, the long-run forecast makes only finitely many jumps of any given size.** New forks, small changes and rare disasters may go on for ever.

### What a tie between two records can buy

Take two early records and tie them together without changing the chances of either. Let $L_{ij}$ be the number of effective futures after each pair of results. For two-way records, move $t$ onto both matching pairs. Lushness changes, in bits, by

$$t\log_2\frac{L_{11}L_{22}}{L_{12}L_{21}}-I,$$

where $I$ is the mutual information, the cost of the tie. A small tie costs almost nothing, so its effects decide.

| Two fair coins | Cost | Gain | Net |
|---|---:|---:|---:|
| $t=0.05$, no effect later | 0.0290 | 0 | −0.0290 |
| $t=0.05$, one pair opens 4 futures | 0.0290 | 0.1000 | +0.0710 |
| best tie for that case, $t=1/12$ | 0.0817 | 0.1667 | +0.0850 |

The best tie makes the odds pattern of the chances, $P_{11}P_{22}/(P_{12}P_{21})$, equal to that of the futures. (The last row is the reviewer's.) [A phone line between two workshops](2026-12-21-new-direction-of-access.md) is a worked case. If a tie has no such effect later, it costs exactly $I$. So lushness prices an arrangement by what it leads to. Whether an arrangement can deserve more is an ethical question, and [a premise elsewhere](2026-12-21-common-present.md).

### What it adds to the wiki

- **[The lushness profile](../concept/lushness-profile.md).** One curve per option is enough to compare wholes. It is not enough to see where to act.
- **[Access](../concept/access.md).** The author describes "access to generativity" as "access to possibility spaces that open up more possibility spaces" (`chat, 2026-12-05`), and has not settled the formalization. The term $p_i\,r_{hi}(u)$, chance times later growth, is a candidate (compiler's suggestion).
- **[Generative generativity](../concept/compounding-generativity.md).** The formulas hold for builders of builders. The limit on surprises needs a ceiling $B$, so it does not cover growth whose rate rises for ever.
- **[The rate principle](../claim/rate-principle.md).** A lasting lead in rate raises $b_i$ past any fixed deficit. The note does not adopt the principle.
- **[Best on arrival, worse at launch](2026-12-14-homogeneous-timing.md).** There, building wins after every fixed arrival and still loses from the start. The averaging rule holds at each date. The reversal is possible because at every date some arrivals are too recent for building to have paid.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound. The reviewer followed every formula by hand. `verify.py`, run on a copy, matches `checks.txt`. Separate code confirmed the formulas on 150 random trees six levels deep, the two-coin machines with the gate on each of up to four coins, and the best tie in 500 random cases.

### Sources

Research note by Astra 6.3, an AI system. These are not the author's words, except where the author is quoted.

- [`Futures-Within-Futures-r1/Futures_within_futures.md`](../../../research/Futures-Within-Futures-r1/Futures_within_futures.md): recursion, variance, two-coin machine, limit and pairing.
- [`Futures-Within-Futures-r1/verify.py`](../../../research/Futures-Within-Futures-r1/verify.py): numerical checks.
- [`Futures-Within-Futures-r1/checks.txt`](../../../research/Futures-Within-Futures-r1/checks.txt): recorded output.
- `chat, 2026-12-05`: the author on access.
