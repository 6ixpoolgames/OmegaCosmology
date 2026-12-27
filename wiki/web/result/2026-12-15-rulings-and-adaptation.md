# When the applicants know the rule

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-15-rulings-and-adaptation.html)

> If an applicant can file a smaller job that frees the drive for other work, a hearing that verifies the facts induces it and beats a fair lottery by 0.085 bits, reversing note 44; if the same applicant returns, fair lotteries backed by a one-round suspension for a full filing in a conflict beat hearing every case by 0.580 bits over two rounds, with the same law of rulings and no one ever suspended; hidden random inspection does better still.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-25

- **Depends on:** [When does restraint earn its keep?](2026-12-14-when-control-pays.md), [Which discoveries have to reach the decision?](2026-12-14-geometry-of-revision.md)
- **Needed by:** [When does the power to withdraw create more possibility?](2026-12-23-power-to-withdraw.md)
- **Supports:** [Justice (and virtue)](../concept/justice.md), [Omega Decision Theory (ODT)](../concept/omega-decision-theory.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)

**In brief (paraphrase).** Research note 45 lets the applicants respond to the rule that [note 44](2026-12-14-when-control-pays.md) held fixed, where a fair lottery beat the best hearing. **Give the applicant a smaller job that frees the drive for another project, and a hearing that verifies the facts induces it and beats the lottery by 0.085 bits. Let the same applicant return for a second case, and fair lotteries backed by a one-round suspension for a full filing in a conflict beat hearing every case by 0.580 bits: the rulings have the same law, and no one is ever suspended.** What applicants can do, what they know when they commit and whether they return decide the sign.

### What is shown, and under what conditions

**Conditions.** One applicant can use a shared drive; with probability 1/2 another project needs it too, a fresh, retained conflict flag. A full job completes three of the applicant's fair binary trials. A shared job completes two, and in a conflict lets the other project run four; a refusal lets it run all six. The applicant files whatever maximises its own expected trials, with no private randomiser. Without a hearing the gate can verify neither the filing nor the conflict; a hearing can condition its grant probability on both, at the cost of the slot's one bit. Every enabled trial and fresh ruling is a recorded fair bit; common terms are subtracted.

- **One case.** Any blind grant probability above zero draws the full filing, so the best blind law is a fair lottery: 4 bits. A hearing that grants a full filing with probability 8/9 when there is no conflict, refuses it in a conflict, and grants a shared filing in a conflict half the time draws sharing and scores 4.084963, the most any always-hear programme can, by the identity of [note 43](2026-12-14-geometry-of-revision.md). It leads by 0.085 bits, but only if sharing recovers more than $\log_2(448/9)=5.637$ of the 6 bits; at 5 it loses. If more than 11.3% of applicants would share anyway, the lottery wins again; a small job made compulsory at no cost would beat both (4.585).
- **Two cases, one rule.** The facts reach the gate too late for the current ruling but in time for the next, and the institution keeps one eligibility flag. With fair lotteries throughout, a full filing in a conflict means refusal next round, then reinstatement. The applicant shares in a first-round conflict when its discount $\delta>1/3$, so no one is suspended. The lead survives an extra whole-field cost below 0.580 bits; if only a granted full filing can be detected, sharing needs $\delta>2/3$.
- **Blind to the current case.** With sharing induced, the best blind grant probability is 0.739, worth 4.937 bits a case; over $T$ cases the optimum is $(T-1)\times4.936752+4$ for $\delta>0.4925$.
- **Hidden inspection.** Inspect half the cases at random. Announce the schedule before filing and applicants file in full on the rest: 4.042 bits a case. Hide it until after filing and they share there too: 4.511. With a schedule already on record the best inspects about 31% of cases (4.633). A fresh inspection switch scores 5.566, but its own bit is counted; the note says that is no finding that it pays for itself.
- **Preparation only.** If applicants can only prepare for the ruling, using a 90% clue to the conflict, the hearing wins only in a middle band of what preparing earns (by 0.064 bits at three extra trials; it loses at one and at five). Announce the ruling before preparation and note 44's lottery lead survives.

| Committed programme | First round | Last round | Two rounds |
|---|---:|---:|---:|
| Independent fair lotteries | 4 | 4 | 8 |
| Best hearing every time | 4.084963 | 4.084963 | 8.169925 |
| Same fair lotteries with future eligibility | 4.75 | 4 | 8.75 |

Bits after common terms. Under both lottery rules each of the four grant and refusal sequences has probability 1/4.

### Worked example: a rule that is never used

Under a fair lottery, an applicant with no conflict files in full: a grant runs its three trials, a refusal nothing. In a conflict, a shared filing gives six trials whether it is granted (two of its own, four of the other project's) or refused (six of the other's). So the first round averages $\frac14\cdot3+\frac12\cdot6=3.75$ trials, plus the lottery's bit: 4.75. Without the rule the applicant files in full in a conflict too, and a grant there runs only three: 4 bits. The extra 0.75 is three trials on the conflict-and-grant branch, with probability 1/4. The applicant shares because filing in full in a conflict gains half a trial now (1.5 against 1) and forfeits the last round's 1.5 expected trials, which at $\delta=1/2$ outweighs the gain. In the last round nothing is at stake, so it files in full: 4 bits. Two rounds: 8.75, against 8.170 for hearing every case. "An observer who studies only the verdicts, even across the full two-round distribution, misses the entire effect of the rule."

### Limits

**From the note.** "The example offers no general warrant for arbitrary decisions or sanctions." The two-round result needs an actual delayed route by which the facts reach the gate; including them in the record is not enough. It is finite-horizon, with no appeal to an infinite future or to changing programmes halfway. "If the applicant never returns, has an untraceable replacement identity, or cannot believe the commitment, the stated incentive can disappear." The job packing is a substantive assumption, and the thresholds belong to this apparatus. "If another system can induce the same conduct at lower cost, include it."

**Interpretation (compiler).** Note 45 narrows note 44: the lottery's lead needed applicants who could not respond. It makes exact a warning in an earlier draft, v5.1: "A destination table can miss the entire contribution of control." (`manuscript (14_Reversal)` §14.2) It also answers that draft's other question about the last channel, what can respond to the new source: here, the applicants. Book I v5.2 does not use this warning and leaves out the last-channel case. The count credits a sanction that is never carried out, and one the institution would not choose at the time: once a full filing has happened, suspending the applicant lowers the last round from 4 bits to 3. The rule pays only because it binds (the commitment problem of economics), as the permanent charter did in [note 41](2026-12-14-succession-and-the-margin.md); and as in [note 39](2026-12-14-coordination-and-refusal.md), institutions identical in ordinary operation differ in what they would do. The count does not say whether deterring by a credible threat is just. The thesis stays argued and open on sufficiency.

**Later work (25 Dec 2026, compiler).** First worked studies of punishment now exist. [When does a promise to repair beat punishment alone?](2026-12-25-promise-to-repair.md) and [When does a second chance beat exclusion?](2026-12-25-second-chance.md) compare rules by what people then build. [What happens to cooperation when power is unequal?](2026-12-25-when-power-is-unequal.md) shows where a ruling stops binding.

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no files, network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. Every headline number was recomputed: the two-round scores and grant sequences by explicit enumeration of complete histories, the always-hear bound by brute force, the inspection optima by a direct search beside the note's dual bounds.

- **The headline drops what decides it**: a shared job recovering more than 5.64 of 6 bits for the one-case reversal; for the two-round result, a returning applicant with $\delta>1/3$, a physically committed rule, a free delayed check (it must cost under 0.58 bits, where a hearing costs 1 a case), and the lottery's own bit counted as breadth.
- **"Without anyone ever being penalised"** holds on the equilibrium path. Off it, the suspension costs a bit when carried out, so the rule must bind the institution as well as the applicant.
- **The inspection optima are suprema:** at the best rate the applicant is indifferent.

### Waiting on the author

1. **Settled (15 December 2026).** *Does a ruling's own fresh randomness count as breadth?* Yes, once for each ruling. The author: "Consequence is a primitive for a reason. It opens no further future. It adds its bit and that's that." (`chat, 2026-12-15`, H5). So the lottery scores here stand as given (compiler).
2. **Open.** The count ranks fair lotteries with a never-used suspension above hearing every case (8.75 against 8.17 bits) and credits the threat with the difference. Is that the order the author's judgement gives? If not, what reason, consistent with the two foundations, separates them? The author's reply on abilities that are never used (H3, quoted under [note 53](https://omegacosmology.fyi/web/result/2026-12-15-follow-up-questions.html#answered-by-the-author-15-dec-2026)) does not settle this. The suspension is never used, but applicants respond to it, so it changes what follows and the count sees it (compiler).

### Sources

Research note 45 by Astra 6.3 (an AI system). These are not the author's words.

- [`Rulings-and-Adaptation-r1/Rulings_and_adaptation.md`](../../../research/Rulings-and-Adaptation-r1/Rulings_and_adaptation.md): the filing choice, the one-shot reversal, voluntary sharing, the two-round rule, random inspection, the finite-horizon optimum and the preparation check.
- [`Rulings-and-Adaptation-r1/verify.py`](../../../research/Rulings-and-Adaptation-r1/verify.py) and `checks.txt`: the finite checks.
- `chat, 2026-12-15`: the author's answers of 15 December 2026, quoted above.
