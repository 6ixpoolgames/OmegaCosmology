# Can maximum lushness end the game?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-15-when-play-ends.html)

> In a ring with room for K lines, reproduction that keeps each line's expected successors at one and a menu of settings with a least positive one, every course with the most lushness leaves only a 1/K chance that play goes on for ever, though certain continuation is available; if lines that meet make even slightly dependent choices, every best course keeps play going with certainty. At every fixed order above one, the safe course wins for ongoing play.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Needed by:** [What breaks the advantage of concentration?](2026-12-15-concentration-and-radiation.md), [What would it mean for lushness to fail gracefully?](2026-12-15-graceful-failure.md), [Extinction and the work that survives it](2026-12-20-extinction-and-production.md), [Can the physical need to keep producing force a surplus of lushness?](2026-12-20-universal-surplus.md), [Which order should measure lushness?](2026-12-26-which-order-measures-lushness.md)
- **Supports:** [The lushness profile, and volume](../concept/lushness-profile.md), [Persistence and the persistence filter](../concept/persistence.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)

**In brief (paraphrase).** Research note 46 (Astra 6.3, an AI system) asks whether choosing the course with the most lushness can end play for good. In a ring with room for $K$ lines of succession, every allowed operation keeps each line's expected number of successors at one, and certain continuation is always available. **Where lines that meet choose independently, every course that maximises lushness by the volume order leaves only a $1/K$ chance that play goes on for ever. Where their choices are even slightly dependent, every best course keeps play going with certainty.** Neither device scores survival, and the note leaves the ethical question open. This is the verdict for order one, the count of Book I. At every fixed order above one, the safe course wins for ongoing play ([which order measures lushness?](2026-12-26-which-order-measures-lushness.md)).

**What the gamble's lead is made of (compiler).** Every course in this ring does the same work on average: one bit a round. The gamble leads only because its own draws are recorded. That lead is a fixed amount: at most $2(K-1)$ bits on the standard menu, or 18 bits with ten places. So the survivors do not make up for the risk by doing more. The author has since said what the game tests: it is not an argument against the thesis but "an argument against persistence always winning, which the new criticality result addresses" (21 December 2026; `chat, 2026-12-21`, K9; the result is [note 71](2026-12-20-a-recurring-cycle.md)). The thesis ranks by how much can follow, not by how surely one line lasts: "Lushness decides." (H1, below), and a recorded draw "adds its bit" (`chat, 2026-12-15`, H5).

**In the book (15 Dec 2026, compiler).** Book I v5.2 tests its thesis on this ring in `manuscript (11_Reversal)` §11.1–11.3, with the proofs in `manuscript (17_Pressure)` §E.3 and §E.4. It accepts the verdict: the thesis ranks the gamble first. The reason it gives is "what the surviving lines can do, however extensive their future" (`manuscript (11_Reversal)` §11.5). The calculation does not show that, as the paragraph above explains.

Worked example: [The ring](../../examples/the-ring.md).

### What is shown, and under what conditions

**Conditions.** An even number $K\ge2$ of positions around a ring, one occupied at the start. Each round neighbours meet in pairs, the two ways of pairing the ring taking turns. A pair with one line can send it left or right, or put successors in both positions or neither, by fair draws; with $q$ the chance that the number of lines changes, the pair yields $1+h_2(q)$ bits ($h_2$ is the binary entropy). The standard menu offers $q=0$, $1/2$ or $1$. A full pair keeps both lines, each making one fair choice of route. A lost line cannot be restarted. The score is the Shannon entropy of the complete record under the book's volume order (`manuscript (10_The_ethical_step)` §10.5, `manuscript (14_Counting)` §B.5), a constant lead included. The controller may use the whole history.

- **One identity.** Under every policy the expected number of lines stays at one, so $H(n)=n+\mathbb E\sum h_2(q)$. The only breadth a policy adds is the entropy of the draws that decide whether the count changes. The expected number of changes, $J$, is at most $K-1$.
- **An exact tie.** Always routing ($q=0$) keeps one line for ever. Always changing the count ($q=1$) earns the same bit a round, yet ends with no line or a full ring, the full ring with chance $1/K$. "The two policies therefore have identical lushness profiles at every round and radically different survival."
- **Every best course takes the risk.** With a least positive setting $q_0$ and $c=h_2(q_0)/q_0$ ($c=2$ on the standard menu), the lead over certain continuation is at most $c(K-1)$ bits, and reaching it forces survival of exactly $1/K$. Within $\eta$ bits of the best, survival is at most $1/K+\eta/(cK)$: 1.5% for $K=100$ within one bit. With the menu $\{0,1-2^{-30}\}$ the whole lead is about 0.0000029 bits, and still every best course leaves 1%. "The menu is material."
- **The second device.** Let the two route choices in a full pair have correlation $\rho$, so they repeat $d=1-h_2((1+\rho)/2)$ bits. For every adaptive policy the long-run rate is $1-dJ/(2(K-1))$ bits a round. For any $d>0$, any chance of changing the count loses to certain continuation by an unbounded amount, whatever the menu. A rate within $\epsilon$ of the best keeps survival at least $1/(1+2(K-1)\epsilon/d)$.
- **A known deadline.** With $K=2$ and a fixed last round, the best programme takes the risk only in the last $\lfloor\log_2(2+4/d)\rfloor$ rounds. A fixed policy judged over an indefinite horizon never takes it.

| Correlation | First round where risking throughout trails safety | Best number of final risky rounds | Chance of a line at the deadline |
|---:|---:|---:|---:|
| 0.1 | 556 | 9 | 0.50097656 |
| 0.01 | 55,453 | 15 | 0.50001526 |
| 0.001 | 5,545,179 | 22 | 0.50000012 |

### Worked example: one line on a ring of two

Take $K=2$. Routing the single line left or right earns one bit a round for ever. Setting $q=1/2$ earns two bits that round: the line stays single with chance a half, or the pair becomes empty or full, a quarter each. Empty, play has ended. Full, the two lines earn two bits a round, exactly what one line earns on average. So trying $q=1/2$ whenever the line is single adds $1+\tfrac12+\tfrac14+\dots=2$ bits, and play survives with chance one half. Now let the full lines' choices agree with probability 0.55 ($\rho=0.1$). A full ring loses 0.0072 bits a round and is full half the time, so the head start is gone by round 556, and certain continuation then leads without bound.

### Limits

**From the note.** The device has "critical reproduction, no external restart, a specified menu of settings and fixed output laws"; critical reproduction "need not hold under other physics." Applied to the universe, it would need every replacement ruled out: "In particular, an extinct player can leave active matter." What decides between the devices is whether successors concentrated together lose fresh generativity persistently: "A single shared bit once is a different matter from shared information in every generation." The result is evidence against ethical sufficiency only if the second foundation independently requires keeping the last chance to continue: "A view that accepts concentrating all future activity into rare, correspondingly richer survivors can accept the first device's verdict. The equations do not decide that dispute."

**What the book leaves out (compiler).** Book I v5.2 does not say that the gamble's whole lead is the fixed record of its own draws. It also states the five conditions in different places. The result needs all of them: each line leaves one successor on average, nothing restarts an empty ring, lines that meet give independent results, the game has no last round, and the settings are the ones on the menu.

**Interpretation (compiler).** An earlier draft, v5.1, already held both halves. Its dying shaft wins though it fails almost surely (`manuscript (09_Every_horizon)` §9.4). Its faulty gate shows that "Even a fully informed optimiser of the second quantity can deliberately reduce the first." (`manuscript (14_Reversal)` §14.1) Note 46 carries both to the continuation of play itself. Neither draft claims that maximising breadth preserves play, and v5.2 says that it can "make eventual extinction almost certain" (the summary of `manuscript (11_Reversal)`). So nothing in the book is refuted. The note has two parts, and they bear on the thesis differently. At the exact tie, v5.1 said that certain continuation and a $1/K$ chance keep equal value (`manuscript (13_Thesis)` §13.1). Book I v5.2 has dropped that clause, and the author has ruled that a tie gets "No verdict" (below). So if [caring that caring can continue](../claim/caring-that-caring-can-continue.md) prefers the first there, the thesis does not contradict it. The strict case is untouched: where the gamble opens more, however little, the thesis ranks it first. That counts against "lasting always wins", which the thesis does not say (K9, above). The [thesis](../claim/thesis-proposal.md) stays argued and open on sufficiency. Related: [a rival certain to stop can stay ahead](2026-12-14-persistence-forces-breadth.md), [identical profiles with different service](2026-12-14-finite-pressure.md), [a bit of breadth buys a doubling time](2026-12-14-persistence-and-lushness.md), and [note 47](2026-12-15-graceful-failure.md) on what can be certified without these gate laws.

**Later work (15 Dec 2026, compiler).** [Research note 50](2026-12-15-value-drift.md) keeps play going and growing and loses something else: where standards can only be copied from a working source, the course with the most lushness can almost surely end with one set of ends and no way to adopt another. There is no tie there; the protecting course trails by an unbounded number of bits.

**Later work (21 Dec 2026, compiler).** [Research note 63](2026-12-20-extinction-and-production.md) lets lines that meet share equipment. With some contacts the gamble's lead then grows every round, by 0.109 bits in one case, and a course that is certain to go on still exists. So the lead is no longer a fixed amount. In [note 64](2026-12-20-building-a-spare.md) a builder can make its own spare, and then the courses with the most lushness keep play going.

### What if you are not sure of the rules?

*Compiler's computation, 15 December 2026. It is not in note 46. A second assistant has recomputed it, but it has had no independent review.*

The author said: "Lushness decides. But no omniscience biases bounded decision making." (15 December 2026; `chat, 2026-12-15`, H1). The first sentence ranks the courses. The second is about a chooser who cannot know everything. It does not say which way this pulls the choice. In this game we can work out one case.

Take the ring with two places. The safe course keeps one line. The gamble tries to split the line until it splits or ends. As in [note 48](2026-12-15-concentration-and-radiation.md), each line also sends one signal a round. There are two possible worlds.

- **Separate channels.** After $N$ rounds the gamble leads by $2(1-2^{-N})$ bits. The lead never passes 2.
- **One shared bank of two modes.** The gamble leads by $(2+d)(1-2^{-N})-Nd/2$ bits, with $d=2-\log_23=0.415$. The safe course is ahead from round 12, and gains 0.208 bits a round in the long run.

Now let $p$ be the chooser's doubt: the chance that the channels are shared. Average the two leads.

| Doubt $p$ | The gamble's best average lead (bits) | Safe course ahead from round |
|---:|---:|---:|
| 1/2 | 1.65 | 22 |
| 1/10 | 1.89 | 99 |
| 1/100 | 1.98 | 966 |
| 1/1,000 | 2.00 | 9,640 |

In the exact tie, where the gamble changes the count every round, it has no early lead to lose. Any doubt of this kind at all then favours the safe course from round 2.

The reason is simple. If the channels are separate, the gamble gains a fixed amount. If they are shared, it loses a little in every round. So over enough rounds even a small doubt decides. The same holds in a larger ring, though the rounds differ. With ten places, the gamble's lead is at most 18 bits on the standard menu. In the shared bank, note 48 shows that its loss grows without end.

**Limits.**

- The chooser compares averages over the worlds that they think possible. That is a rule for choosing. The thesis ranks courses and does not supply it.
- The horizon must be long, or unknown. If the last round is known and near, the gamble leads.
- Doubts can also favour the gamble. In [note 49](2026-12-15-building-channels.md)'s world, concentrated work wins at a steady rate, 0.031 bits a cycle in one case. In [note 47](2026-12-15-graceful-failure.md)'s tree, a course that almost surely ends beats a lasting line by one bit a generation. A chooser who thinks such worlds possible must weigh those doubts too.

So in this game, this kind of doubt pulls towards the safe course. It does not prove that the safe course is the better one.

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. The reviewer recomputed the absorption laws in exact fractions, the finite optima by separate backward induction, the second device's limiting pair rate for an arbitrary adaptive policy, and the deadline table. All agree; each derivation followed is valid.

- **The headline names only the capacity.** The $1/K$ result also needs critical reproduction, no restart, independent choices, an indefinite horizon and a menu with a least positive setting.
- **The lead is a bounded offset.** Every policy in the first device earns one bit a round; the risk-taker's whole advantage is at most $c(K-1)$ bits. It decides only because the volume order counts a constant lead.
- **The menu decides how much risk, not whether.** Any setting strictly between 0 and 1 beats certain continuation. In a reviewer's sketch (not in the note), continuous settings that shrink fast enough keep survival near one yet gain without bound, though very slowly.
- **The second device's protection is a limit.** The horizon at which safety pulls ahead grows like $4/d$, and with a known deadline the gamble returns.

### Answered by the author (15 Dec 2026)

The note left two questions.

1. At the exact tie, one course keeps play going for certain and the other with chance $1/K$. Are they equal in value, as the v5.1 draft said (§13.1)? Does the tie say nothing? Or does caring that caring can continue prefer the first?
2. Does the second foundation accept concentrating future activity into rare, correspondingly richer survivors? Or does it require keeping the last chance to continue, even where breadth favours the gamble?

> "Lushness decides. But no omniscience biases bounded decision making." (`chat, 2026-12-15`, H1)

**Reading (compiler).** This settles the second question. The foundation asks for the larger future, and not for the last sure chance. So on the author's reading, note 46 is no evidence against sufficiency. A reader who takes the foundation to mean the last sure chance still has the objection, and no calculation removes it.

The first question has its own answer. Asked whether an exact tie means equal value or no verdict, the author said: "No verdict" (15 December 2026; `chat, 2026-12-15`, J1). So the thesis does not call certain play and a $1/K$ chance of it equal. It says nothing about that pair, which is [a limit](https://omegacosmology.fyi/web/claim/thesis-proposal.html#does-a-tie-mean-equal-value) and not an objection. The silence is narrow. With the menu $\{0,1-2^{-30}\}$ the gamble leads by about 0.0000029 bits, and then the thesis ranks it first.

The author's second sentence keeps the order apart from what a chooser with limited knowledge should do. The section above works out one case.

### Sources

Research note 46 (Astra 6.3, an AI system). These are not the author's words.

- [`When-Play-Ends-r1/When_play_ends.md`](../../../research/When-Play-Ends-r1/When_play_ends.md): the two devices, the identity, the theorem on best courses, the rate formula, the deadline and the scope.
- [`When-Play-Ends-r1/checks.txt`](../../../research/When-Play-Ends-r1/checks.txt): the finite checks.
- `chat, 2026-12-15`, H1, and `chat, 2026-12-15`, J1: the author's answers of 15 December 2026, quoted above.
- `chat, 2026-12-21`, K9: the author on what the game shows, 21 December 2026.
