# Can the ability to act on a difference have value of its own?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-ability-and-lushness.html)

> In a two-station model a new ability to carry out every instruction leaves lushness equal at every horizon, and under stated premises a strict premium for the bare ability forces either a reversal under a common addition or a premium for synchronised copies.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Needed by:** [What does a last route add that a copy does not?](2026-12-14-last-bearer-and-last-route.md), [Can two different responses beat two copies of the better one?](2026-12-14-quantum-singleton.md), [What does it cost to keep a rival from returning?](2026-12-14-singleton-and-renewal.md)
- **Supports:** [The thesis, second reading: the proposal](../claim/thesis-proposal.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)

**In brief (paraphrase).** An earlier draft of the book, v5.1, said that courses with equal whole-field lushness keep equal value (`manuscript (13_Thesis)` §13.1). Research note 31 tests that equality clause with a case where a new ability is real but breadth does not move. A device gains the ability to carry out every instruction in a class and lose none of its old responses, and its [lushness profile](../concept/lushness-profile.md) is the same at every horizon. The note then asks what someone who gives the bare ability a strict premium must accept. **This is a conditional result. Since the author ruled on 15 December 2026 that an exact tie gets "No verdict" (`chat, 2026-12-15`, J1), the thesis no longer needs it (what changes).**

**In the book (15 Dec 2026, compiler).** Book I v5.2 has dropped the equality clause. Its thesis covers only a strict lead (`manuscript (10_The_ethical_step)` §10.5). It says that the ethical treatment of an exact tie "is left open" (`manuscript (14_Counting)` §B.5); the author's ruling is firmer. The draft names this note as related work (`manuscript (20_References)`, reference [9]) and uses no result from it.

### What is shown, and under what conditions

Two stations hold binary readings $X$ and $Y$. A four-entry table $T$ gives the action requested for each pair of readings, and may arrive after the decision to enable the line. With a gate shut, the second station's remote input reads zero and it replies $T(0,Y)$. Open, it replies $T(X,Y)$. Both arrangements keep the source records and use the same wire, memory, signal time, actuator and resources. The model adds no independent draw.

- **A real ability.** Shut, the station can implement 4 of the 16 tables. Open, all 16. The old four still work. With independent fair readings the best shut success is 1 on 4 tables, 3/4 on 8 and 1/2 on 4; open is 1 on all 16.
- **Equal lushness.** Let $X$, $Y$ and four fresh instruction bits arrive in that order. In both arrangements the whole-field history entropy at the successive stages is $0, 1, 2, 6, 6, 6$ bits, with 64 equally probable complete histories each. Everything after the response is determined by the retained inputs. The laws of the labelled histories and the available interventions differ; the counts do not.
- **Where a difference appears.** If a correct response permits $b$ further independent fair bits, $H_{\rm open}=6+b$ and $H_{\rm shut}=6+\tfrac34 b$, a difference of $b/4$ bits. At $b=0$ the dependence is present and the count has no difference.

**Conditions.** The tie holds for $b=0$, independent fair readings, a uniform instruction source and every record kept. The comparison uses all binary instructions about these two readings. That is a large class of ends and not all grounds for valuing privacy, isolation or the consequences of obedience.

### What the ordinal argument adds

Write $SA^jB^k$ for $j+k$ separate units that receive the same realisation of one source $S$, cannot affect one another, and carry all their effects to a common deadline. The argument uses these premises.

1. Comparisons are complete and transitive on these finite tests, slot-symmetric, and weak and strict comparisons survive appending a common independent experiment.
2. There is a continuously adjustable independent opportunity $E_t$, $0\le t\le1$, with $E_0$ neutral, $E_1=U$ strictly better than dormancy, and strict comparisons open in the settings.
3. **Common addition.** Appending the same further S-driven units to both sides never turns a strict preference into the opposite strict preference. (This is the disputed condition of [the value uncertainty principle](../concept/value-uncertainty-principle.md), restricted to deterministic additions.)

**Proposition (from the note).** If $SA\succ SB$ there is a finite $m\ge1$ with $SA^{mr}\succ SB^{mr}U^r$ for every integer $r\ge1$. A strict preference for A over B on one shared input can therefore pay for one independent opportunity per $m$ synchronised units. No entropy or probability weighting enters the proof.

**Judgement J.** For either direction of a comparison and each $m$, at some finite $r$ one strictly prefers $mr$ units of the other type together with $r$ fresh independent opportunities over $mr$ perfectly synchronised first units alone. That rejects a persistent premium proportional to the number of synchronised copies.

**Under premises 1 to 3 and J, $SA\sim SB$.** The ability has no value beyond its effects on what can follow, in this class. Either strict preference would contradict the proposition.

### Two ways to disagree

| Score on one common source | What earns a further premium $\lambda=1/4$ | Which test fails |
|---|---|---|
| $H+\lambda\mathbf 1_{k>0}$ | The ability to carry out every instruction somewhere | Common addition (premise 3) |
| $H+\lambda k$ | Every site with the ability ($k$ receivers) | Judgement J (a premium for synchronised copies) |

A shut line given one fresh binary register with probability $1/64$ of a one gains $0.116115$ bits. Under the first score the open line leads by $0.133885$ before a common receiver is added to both sides and trails by $0.116115$ afterwards. Under the second it keeps its lead however many common receivers are added; four extra sites per independent fair register would exactly offset such registers and five would beat them. The note calls the first rival the more serious: whole-field concern can ask whether any bearer can still do something, and that fact can change when a separate device receives the same signal.

A related result: if the open line is strictly better at $b=0$ and a common independent addition preserves strict preference, raising the shut line's register bias from $1/4$ to $1/4+\delta$ leaves the open line preferred by continuity while the shut line leads in breadth by $h_2(1/4+\delta)-h_2(1/4)>0$. So "lushness decides, the ability breaks ties" cannot be held with continuity and common addition.

### Worked example: independent commands

Give each of $k$ stations a binary command input and an actuator. With the selector locked, all actuators follow the first command; released, each follows its own. For eight stations both wirings have 256 histories and 8 bits, but the locked circuit can realise 2 actuator patterns against 256, and follows all eight commands with probability $1/128$ against $1$ (mean commands followed $4.5$ against $8$). Add a fair mode request that can enable local control: the probability of implementing the requested operation on the actual commands is $129/256$ against $1$, and both histories have nine bits. This is a model of lost control at the outputs only; [note 32](2026-12-14-last-bearer-and-last-route.md) says it does not model lost valuers.

### Limits

**From the note.** The result concerns the capacity to respond, not the goodness of any request. It excludes controllers that create new stochastic transitions, change who can reach later controls or alter the timing of unresolved choices, and coherent quantum alternatives without a record law. On a domain of finite bare lotteries followed by such arrangements, the indifference extends the Shannon ordering only if the conditions of [the placement tie](../claim/placement-tie.md) and its neighbours hold. If a resource budget admits only $K$ units, the replacement chain goes only as far as $K$.

**Interpretation (compiler).** The second foundation is the reason the question is asked. It is not a premise of either proof. Nothing here is derived from it.

**Later work (15 Dec 2026, compiler).** [Research note 52](2026-12-15-replacement-and-reserve.md) gives a reason to call a tie equal without assuming completeness: in large batches, with an interest-free advance, each supply can do the other's whole job. It grants free routing, which is what the shut line here lacks, so it does not settle this case. [Note 53](2026-12-15-follow-up-questions.md) shows equal profiles parting once customers can ask questions that depend on earlier answers.

<span id="what-the-ruling-on-ties-changes"></span>**What the ruling on ties changes (15 Dec 2026, compiler).** The thesis gives no verdict on the two lines at $b=0$. So this case is no objection to it, and a proof that they are equal is no support for it. The result stands for anyone who accepts its premises. It also keeps a use beside the tie. Suppose that someone prefers the open line at the tie, so firmly that a small change does not undo it. Then a shut line with slightly more lushness gives a strict reversal (above), and that would count against the thesis. The proposition shows the price of such a preference: give up the common-addition premise, or accept a premium for synchronised copies.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only, no network or writes), run in a clean folder, and matches `checks.txt` exactly. The proof of the Proposition was followed step by step and holds under its premises.

- J is the load-bearing step. Given premises 1 to 3, any strict premium for the ability pays at scale for one independent opportunity per $m$ copies, a rate proportional to the number of copies, and J rejects any such rate. The argument is therefore a dilemma between rejecting premise 3 and rejecting J. It is not a derivation of equality independent of J.
- Premise 1 includes completeness, and the proof uses it. Without completeness the argument yields only that neither arrangement is strictly better, which silence would also say. The note does not point out that completeness is where "equal" and "says nothing" separate.
- Once the Proposition applies, premise 3 also excludes bounded and sublinear premia. The note's remark that J "allows bounded benefits" holds for J alone.
- The checks on the replacement chain are index arithmetic over 5,050 steps; the Proposition rests on the argument.
- The headline needs its conditions ($b=0$, a uniform instruction source).

### The author's reply (14 Dec 2026)

Replying to the Lead's summary of notes 31 to 33, which named a premium for perfectly synchronised copies as one of two ways out of the equality argument, the author said (`chat, 2026-12-14`, F1):

> "Copies add lushness in the sense that they are additional deformers on the space with the same policy set. 2 of the same thing is more than one which isn't controversial. The argument is that 2 unique things has the potential to be better than 2 of the same thing."

**Reading (compiler, not the author's).** The statement is compatible with judgement J as J is scoped. J excludes a premium for copies beyond what they bring into the field. On the author's account copies add through their effects, as further [deformers](../concept/deformer.md) acting on the space with the same policy set, so the addition is inside lushness and is not a separate premium. The statement does flag a limit of the note's model. Its copies are perfectly synchronised to one source and so add no new distinguishable histories. Real copies acting from different places deform the space differently and do add lushness. The second and third sentences are the plurality claim: two unique things can add more than two of the same, which fits [plurality over monoculture](../claim/plurality-over-monoculture.md), the [sterile replicator](../concept/sterile-replicator.md) and the [single omega](../concept/single-omega.md). The author has not said whether J is accepted; that is the open point below.

### Waiting on the author

The author's ruling that an exact tie gets "No verdict" (`chat, 2026-12-15`, J1) closes the questions that only served the equality clause. The readings are the compiler's.

1. **Closed (15 December 2026).** *Is the value comparison of two options at a tie complete on these finite tests, so that if neither is better they are equal?* The thesis claims nothing at a tie, so it does not need this.
2. **Open, on its own.** *Premise 3 for copies: if a further receiver that gets the same readings and instruction, can never help the first, and adds no cost or information, is added to both options, should the order of the two ever reverse?* This is a condition on any ranking, not only on ties.
3. **Closed (15 December 2026).** *Judgement J, in the scoped sense: is there no premium for copies beyond their effects in the field?* The argument used J only to exclude a preference at a tie. Where lushness differs, the thesis ranks by lushness, and copies count there through what they add to the field, as the author's reply above says.
4. **Closed (15 December 2026).** *Does "the first place at which a dependence can be exercised" earn a premium once its effects on later possibility are counted?* At a tie the thesis is silent. Where lushness differs, it ranks by lushness alone.

The author's answer about an ability that nobody will use does not reach this case: "If a universe never allows a choice to be utilized, was it really a choice?" (`chat, 2026-12-15`, H3). Here the ability is used. With the line shut the reply is right three times in four, and with it open always. Both histories still hold six bits. So something different does happen, and the count does not show it. There the thesis [is silent](https://omegacosmology.fyi/web/claim/thesis-proposal.html#does-a-tie-mean-equal-value), and that is a real limit.

### Sources

Research note 31 by Astra 6.3 (an AI system). These are not the author's words.

- [`Ethical-Sufficiency-r1/Ethical_sufficiency.md`](../../../research/Ethical-Sufficiency-r1/Ethical_sufficiency.md): the model, the proposition and the two rival scores.
- [`Ethical-Sufficiency-r1/checks.txt`](../../../research/Ethical-Sufficiency-r1/checks.txt): the finite checks.
- `chat, 2026-12-15` (H3) and `chat, 2026-12-15` (J1): the author's answers of 15 December 2026, quoted above.
