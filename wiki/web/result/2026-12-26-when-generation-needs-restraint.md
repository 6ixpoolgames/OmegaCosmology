# When does making another generator require restraint?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-when-generation-needs-restraint.html)

> In a finite model, a workshop that makes a second workshop earns more only if one of the two sometimes holds back. With no one holding back, the pair loses 2 trials a round, while one site alone earns 5. With a costly warning and one site that yields, the best rate is 17/3. Honest warnings, priority and the meaning of the signal are not assumed: the warning protects the sender, and a myopic best-reply process finds the meaning with failure chance at most 2 to the power minus (n-1) after n cycles. The shared receiver is assumed. Orders of entropy above 1 give every policy zero extra long-run rate, because the line can close for good.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Cooperation](../concept/cooperation.md), [Justice (and virtue)](../concept/justice.md), [Prototeleology](../concept/proto-teleology.md), [Can making generators make further generation necessary?](2026-12-18-endogenous-pressure.md), [Can a rival count stay consistent?](2026-12-21-tests-of-the-count.md)
- **Supports:** [Cooperation](../concept/cooperation.md), [Prototeleology](../concept/proto-teleology.md)

**New here? Start with this**

One workshop can build a second. Both then use one receiver that spoils a batch if two loads arrive together. Can the pair beat one workshop with no one ever holding back?

**Net trials per round, after the cost of renewal**

![Three bars on one scale. A pair in which no site ever holds back nets minus 2. One site alone nets 5. A pair in which one site sometimes holds back nets 17 over 3, about 5.67.](../../assets/figures/web-result-2026-12-26-when-generation-needs-restraint-1.svg)

The load costs 36 and a successful load releases 72. A site is ready with chance 1/3. Renewal costs 7 per site.

- **What it is** A finite model in which a second producer makes restraint a physical need.
- **Why it matters** The need comes from the setup and not from a rule of cooperation that the model adds.
- **What you must accept** The shared receiver, the one-way signal and the stated costs. Generativity alone does not produce the need.

Where it matters in the argument: [cooperation](../concept/cooperation.md). The full entry follows.

**In brief (paraphrase).** Study 18 (Astra 6.3, an AI system) asks whether making another generator creates a reason to yield. **In one finite model it does.** Like most notes of this group, it belongs to *Gradient Ethics*, a later volume. It is an existence proof, not a natural law.

### What is shown

A site is ready with chance $p=1/3$. A ready site can send a load to a common receiver at cost $d=36$. One load releases $B=72$. Two loads spoil the batch. A mark costs $s=1$ and is the only way the other site learns anything in time. Installing a site costs $m=7$ per round.

A site **yields** if it sends when it alone is ready and holds back when both are ready. Over all adaptive protocols the best net per round is:

| Pair rule | Best net per round |
|---|---:|
| No site ever yields | $-2$ |
| Some site yields | $17/3$ |
| One site alone | $5$ |

So no policy keeps two sites running unless it sometimes yields. At least $6/23$ of the rules used must yield to reach zero surplus, and more than $21/23$ to beat one site. With the other numbers fixed, a second site both pays and depends on yielding when $69<B<78$.

The stock proof shows that the pair can fund itself. It releases 11 fair trials every two rounds with survival chance at least $1-e^{-3}$ from a stock of 6,106. Its expected rate is above 5.22, and no policy that never yields can exceed 5.

### Without putting it in by hand

| Could be assumed | Status here |
|---|---|
| Kindness or shared aims | Not assumed. Each operator maximises its own expected net. |
| Honest signals | Not assumed. A mark costs 1, binds no one and can be false. A ready first operator earns 35 with the mark and 12 without. An idle one gains nothing. |
| Priority rules | Not assumed. The mark protects the sender's own load. |
| The meaning of the signal | Derived, with premises. Each side best-replies to the other's observed rule, and ties are broken at random. Failure after $n$ cycles has chance at most $2^{-(n-1)}$. |
| The shared receiver | **Assumed.** The conflict comes from it. |
| The channel, the roles and the order | **Assumed.** One site marks first. The other yields. |
| A transfer between operators | **Assumed** for two owners. A fee between 1/3 and 1 makes both better off. |

The result survives each row that is not marked as assumed. It does not follow from generativity alone. If each new site has its own receiver, nothing forces a reason to yield. Under one owner the same pattern is an automatic controller, and no ethical relation is needed.

### Why the orders of entropy disagree

Count whole histories: every readiness draw and every fair trial. Order 1 is the Book I count. It averages over histories. The pair survives with a positive chance and then makes 5.5 trials a round, so its extra rate is 5.5 times the chance of surviving.

Orders above 1 give the likeliest histories the most weight. The likeliest are those where nothing is ready for the first $k$ rounds. The stock runs out and the line closes for good, with at most 6,106 bits left. The weight of those histories does not shrink as the horizon grows. So every policy gets zero extra rate, including the best one. Orders below 1 give the rich histories weight and score the full 5.5.

Recomputed in a smaller version (stock 400, 600 rounds): order $1/2$ gives 5.50 bits a round, order 1 gives 4.31 and keeps falling toward 5.5 times the survival chance, order 2 gives 0.17 and falls like $1/T$. The bound is a limit. For stock 6,106 and order 2 it falls below 5.5 per round only after about 1,200 rounds.

This is a result about whole-history lushness. It is not about cost and not about how much a limited record can hold. It repeats the split of [the three-branch test](2026-12-21-tests-of-the-count.md), where orders above 1 follow the poorest branch. Here the poorest branch is permanent closure. It does not choose the order. It shows that where closure has positive chance and nothing restarts the line, orders above 1 register no sustained surplus. The author said the order is variable with the geometry. This geometry has closure.

### What is new

[Note 56](2026-12-18-endogenous-pressure.md) made competition for storage force deeper construction. Here a second producer changes which responses can sustain the larger system. Slotted-Aloha games already study simultaneous transmission. No priority is claimed. [Cooperation](../concept/cooperation.md) keeps game theory outside the framework. This note is one finite case inside it.

### Where this came from

The author's message of 25 December 2026 (U228, `chat, 2026-12-13`) gave the direction. It followed Astra's question whether the pursuit of generativity manufactures the conditions in which ethical behaviour is needed. The author replied:

> Let's tackle that then. Can we derive that generativity produces the conditions that make ethical behaviour necessary to sustain it without putting cooperation in by hand?

The same message asked for more on Rényi entropy. The next message (U229) added: "Higher orders might be the better measure we need to investigate. I'm not married to Shannon." The model, the proofs and the choice of the receiver are Astra's.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound for the finite results, with the premises above. The tables, thresholds and selection law were recomputed with separate code, including all 1,024 two-stage protocols. The stock bound and the order-by-order rates were recomputed in a scaled model.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Generativity-and-Restraint-r1/Restraint.md`](../../../research/Generativity-and-Restraint-r1/Restraint.md): the one-round bounds, the incentives and the thresholds.
- [`Generativity-and-Restraint-r1/Selection.md`](../../../research/Generativity-and-Restraint-r1/Selection.md): how the signal gets its meaning.
- [`Generativity-and-Restraint-r1/Renewal.md`](../../../research/Generativity-and-Restraint-r1/Renewal.md): the stock proof and the entropy accounting.
- [`Generativity-and-Restraint-r1/Renyi.md`](../../../research/Generativity-and-Restraint-r1/Renyi.md): the orders of entropy.
- [`Generativity-and-Restraint-r1/verify.py`](../../../research/Generativity-and-Restraint-r1/verify.py) and [`Generativity-and-Restraint-r1/checks.txt`](../../../research/Generativity-and-Restraint-r1/checks.txt): checks and recorded output.
