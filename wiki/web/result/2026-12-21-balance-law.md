# Where does one course's lead over another come from?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-balance-law.html)

> Two courses start from the same present. One opens more futures in the end. An exact account traces that lead through every fork: how much each fork opens at once, and which branches each course makes likelier. A shift towards a branch helps only if that branch goes on to produce more.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [When does what spreads also widen the whole?](2026-12-21-selection-and-the-whole.md), [Which early step decides later growth?](2026-12-21-futures-within-futures.md)
- **Supports:** [The whole field](../concept/whole-field.md), [The lushness profile, and volume](../concept/lushness-profile.md), [Access](../concept/access.md)

**New here? Start with this**

You can make one branch of the future likelier. Does that open more? It depends on what that branch goes on to produce.

**The same shift towards the left, three results**

![Course A goes left three times in four; course B goes left once in four. If the left branch makes 2 bits per round and the right branch 0, A gains 1 bit per round. If the left makes 0 and the right 2, A loses 1 bit per round. If each makes 1, there is no difference.](../../assets/figures/web-result-2026-12-21-balance-law-1.svg)

The two courses differ in the same way in every row. Only what the branches make has changed. A lead of one bit per round doubles the relative count of futures every round.

- **What it is** An exact account of the gap between two courses, fork by fork, for any finite length of time.
- **Why it matters** To gain growth by steering, three things must hold. The courses must reach different places. The places must differ in what they make. The shift must favour the productive ones.
- **What it is not** It does not say that nature seeks more futures.

Where it matters in the argument: [lushness is not the same as lasting](https://omegacosmology.fyi/path/7-thesis-and-refutation.html#an-objection-answered). The full entry follows.

**In brief (paraphrase).** A balance law for the whole field (Astra 6.3, an AI system) compares two courses, A and B, from one present. **Their gap in log [lushness](../concept/lushness.md) is a sum over forks. Each fork adds what it opens at once, and the change it makes in access to later futures. A second formula limits how much growth a course can gain by steering alone.**

### What is shown, and under what conditions

**Conditions.** Finitely many histories, one common end, and one nested record for both courses, costs included. At a history $h$, let $a$ and $b$ be the chances that A and B reach it. Let $p_i$ and $q_i$ be their chances of the next outcome $i$. Let $H^A_h$ and $H^B_h$ be the entropy still to come.

**The account.** Give each history the weight $o_h=2ab/(a+b)$. Then

$$\log_2\frac{L_A}{L_B}=\sum_h o_h\,(I_h+R_h),$$

$$I_h=H(p)-H(q),$$

$$R_h=\sum_i(p_i-q_i)\,\bar H_{hi}.$$

$I_h$ is the immediate change at the fork. $R_h$ is the change in access: each shift of chance, times what is still to come there. $\bar H$ is the average of the two courses' later entropies, weighted by $a$ and $b$ at that branch.

If only one course reaches a branch, the average uses that course alone, and the weight below the branch is zero. The whole loss is counted once, where the branch closes.

**The limit on steering.** Now take the growth in one later round. Cut the histories at some earlier depth. Let $D$ be the difference in growth inside the histories that both courses reach, weighted by $o_h$. The rest, $\Delta r-D$, is due to steering. Let $O=\sum_h o_h$ be the overlap at the cut. Let $F$ be the variance of growth between branches. Then

$$|\Delta r-D|\le 2\sqrt{(1-O)\,F}.$$

If the branches grow at the same rate under both courses, then $D=0$. A gain of $k$ bits per round then needs $(1-O)F\ge k^2/4$, and also the right direction.

### Worked example

In the first row of the figure, $O=3/4$ and $F=1$. The limit is $2\sqrt{1/4}=1$ bit per round, and A reaches it. In the second row the size is the same and the sign is reversed. In the third row $F=0$.

Now let the productive side change every round. The gains then cancel in pairs. One early choice cannot be aimed again at each later date. The note's limit for several dates together shows this: it gives zero for each pair of rounds.

### What is a fact and what is a convention

*This section is the reviewer's, not Astra's.*

**The total is a fact. The share of each fork is not.** Two choices affect the shares.

1. **The weights.** Many other weights are also exact, for example

    $$o_h=\frac{ab}{\alpha a+(1-\alpha)b},\quad 0<\alpha<1,$$

    with $\bar H$ averaged to match. The note uses $\alpha=1/2$, which treats A and B alike. So does the weight $\sqrt{ab}$, with another average. In one case a lead of 2.5 bits is 1.75 of access and 0.75 inside the branch for the note's weights. One-sided weights give 2 and 0.5, or 1 and 1.5.
2. **The record.** Add a label at the start that says which course is running. The label adds no entropy to either course. But the overlap drops to zero, and the whole gap moves to the label. The account is then true but empty.

So a fork's share holds for one record and one set of weights. To call it a cause, you need an actual intervention at that fork.

### How much is deep?

**The first formula is good bookkeeping.** It follows from the chain rule of entropy by a cancellation at every fork. A close relative is a standard tool in machine learning, the performance difference lemma. What it adds here is a clean rule for branches that open or close.

**The limit says more.** It rules something out: two courses that overlap almost completely cannot differ much in growth by steering alone, unless the branches differ greatly. The example reaches the limit, so it cannot be improved in general.

### How it relates to the selection formula

[The selection formula](2026-12-21-selection-and-the-whole.md) also splits a change in lushness exactly. Neither formula contains the other. Both belong to the same family. The selection formula makes one cut and is one-sided: it uses the old course's later entropy and the new course's chances. The balance uses the symmetric weights at every fork. It also covers a branch that the old course could not reach. Its shares do not depend on which course you start from, but the two choices above remain.

### What it means for the wider argument

- **[The whole field](../concept/whole-field.md).** A choice at one fork is worth what it opens at once plus what it does to access everywhere below.
- **[Growth inside each branch](2026-12-21-futures-within-futures.md).** That result studies one course. This one compares two.
- **No tendency.** The note calls the result "a law of the measure". It is a theorem about lushness, not a law of nature. The note itself says: "No tendency for nature to maximise that measure follows." It uses no ethical premise and gives no ethical verdict.

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. The reviewer followed the proofs by hand. `verify.py`, run on a copy, matches `checks.txt`. It does not test the first formula as printed, or the limit for several dates. Separate code did, the formula on 3,000 random pairs of courses with branches that open and close.

### Sources

Working theorem by Astra 6.3, an AI system. These are not the author's words.

- [`Universal-Law-r1/Balance.md`](../../../research/Universal-Law-r1/Balance.md): both formulas, proofs, example and scope.
- [`Universal-Law-r1/verify.py`](../../../research/Universal-Law-r1/verify.py) and [`Universal-Law-r1/checks.txt`](../../../research/Universal-Law-r1/checks.txt): numerical checks.
