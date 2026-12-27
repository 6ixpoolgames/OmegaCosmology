# When does restraint earn its keep?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-when-control-pays.html)

> A hearing that refuses only on a reported conflict beats both immediate answers in a band of odds that exists exactly when its discrimination, scaled by the stakes, exceeds the cost of its slot; but if both sides can draw a fresh recorded ruling, a fair lottery earns its own bit and even a perfect one-bit hearing loses by 0.330 bits at three bits a side; with doing nothing included, the November bench never ranks accepted restraint first after physical time 22.5.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [29 Nov 2026: coerced leads at baseline, accepted overtakes above free-activity threshold](2026-11-29-accepted-vs-coerced.md), [Which discoveries have to reach the decision?](2026-12-14-geometry-of-revision.md)
- **Needed by:** [When the applicants know the rule](2026-12-15-rulings-and-adaptation.md), [When does the power to withdraw create more possibility?](2026-12-23-power-to-withdraw.md)
- **Supports:** [Justice (and virtue)](../concept/justice.md), [Omega Decision Theory (ODT)](../concept/omega-decision-theory.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)
- **Challenges:** [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**In brief (paraphrase).** Research note 44 asks when a court that decides on evidence earns more breadth than one that refuses as often at random. **With definite rulings, a hearing beats both immediate answers only in a band of odds, and only if the gap between its true- and false-positive rates, scaled by the stakes, exceeds what its slot costs. If both sides can draw a fresh recorded ruling, the lottery's own bit counts as breadth, and at three bits a side even a perfect one-bit hearing loses by 0.330 bits.** The note also re-ranks the [November bench](2026-11-29-accepted-vs-coerced.md) with all three options kept: doing nothing leads before accepted restraint overtakes coerced. It proposes a test of ethical sufficiency, not a verdict.

### What is shown, and under what conditions

**Conditions.** A request would use a shared drive to complete $g$ fair binary trials. With probability $p$ the drive is already needed for $g+b$ other trials, which a refusal frees; otherwise a refusal leaves it idle. So granting yields $g$ bits either way, refusing $0$ without a conflict and $g+b$ with one. A report on the conflict exists in both arrangements, positive with probability $t$ in a conflict and $f$ otherwise ($t>f$). Getting it to the decision in time takes a slot that would otherwise complete $c$ bits of work. The score is the Shannon entropy of the complete record; the common circumstance and report cancel.

- **Matching costs information.** At equal refusal rates, matching rulings to cases gains $\sum_{z,a}(P-Q)h_a(z)$ in later work but loses the mutual information $I(Z;A)$, since the random court's rulings are fresh. With the best recorded selector of [note 43](2026-12-14-geometry-of-revision.md) the net gain is the lautum information $D(Q^\ast\Vert P^\ast)$ of Palomar and Verdú.
- **Definite rulings.** A hearing that refuses on a positive report beats permitting by $ptb-(1-p)fg-c$ and refusing by $(1-p)(1-f)g-p(1-t)b-c$. It wins exactly for $\frac{c+fg}{tb+fg}<p<\frac{(1-f)g-c}{(1-f)g+(1-t)b}$, and such a band exists exactly when $c<\frac{bg}{b+g}(t-f)$. The gain peaks where the immediate answer switches, $p=g/(b+g)$.
- **Fresh rulings.** Give both sides a blank for a freshly recorded ruling. The blind side then earns $\log_2(2^g+2^{p(g+b)})$. "Even a perfectly informative hearing loses to a fair lottery by 0.330075 bits" ($g=b=3$, $p=1/2$, $c=1$). With $b=g$ the most a perfect hearing can add is $\log_2\cosh(g\ln2/2)$: 0.670 bits at $g=3$, 1.087 at $g=4$, where a one-bit hearing can win again.
- **Counting the source.** Give both sides one old recorded fair bit. A lottery that reuses it has 6 bits of complete history, a definite hearing 6.5, a freshly drawn lottery 7. Identical ruling frequencies hide a full bit. "One cannot assume a free independent selector."
- **The November bench, re-ranked.** In family A at physical time 500, relative to doing nothing, accepted restraint scores −14.716 bits; the coerced monitor +4.983 at free-activity rate 0, −10.041 at 0.1 and −26.421 at 0.3. Accepted overtakes coerced between 0.1 and 0.3, after doing nothing has taken the lead. Accepted leads in 268 of 32,000 run and horizon pairs, none after time 22.5. "A lushness-only argument must defend the exclusion of doing nothing."

| True positive | False positive | Hearing wins for $p$ from | Best net gain |
|---:|---:|---:|---:|
| 100% | 0% | 33.3% to 66.7% | 0.5 bits |
| 90% | 10% | 43.3% to 56.7% | 0.2 bits |
| 80% | 20% | never | −0.1 bits |

Definite rulings, $g=b=3$, $c=1$. With fresh rulings on both sides every row loses (reviewer's check below).

### Worked example: three bits a side, one bit for the hearing

Take $g=b=3$, even odds and a hearing that costs one bit. Granting always runs the applicant's three trials. Refusing runs nothing when there is no conflict and six trials when there is one: three on average, the same as granting. A definite hearing that refuses exactly on a conflict averages $\frac12\cdot3+\frac12\cdot6=4.5$ trials, 3.5 after its cost, and leads both immediate answers by half a bit. Now let both sides draw a fresh recorded ruling. A fair lottery adds its own bit: $3+1=4$. The hearing's best is to refuse with probability 1/9 when there is no conflict and 8/9 when there is one: $\frac12\log_2 9+\frac12\log_2 72-1=3.670$ bits. The lottery leads by 0.330. Make the lottery reuse a coin already on record and it loses its bit: the hearing leads again, 6.5 bits of complete history against 6.

### Limits

**From the note.** The decision-region formula holds within one experiment; the bench's rate settings are separate experiments, and its grid counts are descriptive, "neither a sample of societies nor a probability distribution over physical laws". The re-ranking reads archived profiles without rerunning the physics, and compares initial pulses, not a policy that may switch. "No human consent or legal entitlement was modelled." The proposed sufficiency test records judgements on matched cases before the results are seen; "Agreement provides evidence for the proposed reading of the cases. It cannot derive the premise that the complete prospects exhaust what matters."

**Interpretation (compiler).** The fresh-ruling case is the last channel of an earlier draft (v5.1, `manuscript (14_Reversal)` §14.3), built as a court: a working relation from case to ruling against a fresh random source. As that draft says, "The breadth rule favours the disconnection." Book I v5.2 leaves the last channel out. The note gives an exact answer to one of its questions, "Have we counted the source in both cases?": with a reused recorded coin the hearing wins. The same accounting priced a veto in [note 36](2026-12-14-revision-of-ends.md) and a stop word in [note 41](2026-12-14-succession-and-the-margin.md): a ruling's or a command's own randomness counts as breadth. On the bench, the v5.1 draft (`manuscript (17_Comparisons)` §B.6) and the November entry report accepted less coerced only, and Book I v5.2 does not use the bench; with doing nothing kept, the count recommends the monitor at low free activity and doing nothing above it, never accepted restraint. [Note 45](2026-12-15-rulings-and-adaptation.md) narrows the lottery's lead once applicants can respond to the rule. The thesis stays argued and open on sufficiency.

**Later work (15 Dec 2026, compiler).** In [research note 51](2026-12-15-corrigibility-and-succession.md) one hearing settles work for a whole term. The stake grows with the term while one ruling's own randomness adds at most one bit, so a hearing two seasons long beats an immediate blind lottery by 6.915 bits over twelve seasons.

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or writes; it reads the archived bench profiles in the mirror), run in a clean folder, and matches `checks.txt` exactly. The archive counts, the identities (on random non-binary cases), the hearing band (on 96,240 exact grid points) and the fresh-ruling figures were recomputed.

- **The headline drops what decides it**: definite rulings for the band, fresh and counted rulings for the lottery's lead, and $g=b=3$, $p=1/2$, $c=1$.
- **Beyond the note:** with fresh rulings on both sides, the 90%/10% hearing that leads by 0.2 bits with definite rulings trails by at least 0.550 at every odds. A one-bit perfect hearing needs symmetric stakes above 3.80 bits, or unequal ones: at $g=3$, $b=6$ it leads by up to 0.187.
- **Doing nothing leads earlier** than the note's table shows: in family A from rate 0.03, after the monitor leads up to 0.01.
- **The band is a standard result:** the testing thresholds of medical decision analysis (Pauker and Kassirer, 1980), with trials as the payoff. What is new is the score.

### Waiting on the author

1. **Settled (15 December 2026).** *Does a ruling's own fresh randomness count as breadth when institutions are compared?* Yes, once, for its own bit. The author: "Consequence is a primitive for a reason. It opens no further future. It adds its bit and that's that." (`chat, 2026-12-15`, H5). So in this model the fair lottery does beat the perfect hearing, by 0.330 bits (compiler). But the lottery gains one bit for one ruling and no more. If one ruling settles the work of a long term, the hearing can gain in every season: in [note 51](2026-12-15-corrigibility-and-succession.md) it leads by 6.915 bits over twelve.
2. **Open.** In the November bench, is doing nothing an admissible course, or is restraint required on independent grounds? If it is admissible, the count never recommends accepted restraint there.
3. **Open.** The note proposes a sufficiency test on matched cases, judged before the results are seen. Should it be run, and on whose judgements?

### Sources

Research note 44 by Astra 6.3 (an AI system). These are not the author's words.

- [`When-Control-Pays-r1/When_control_pays.md`](../../../research/When-Control-Pays-r1/When_control_pays.md): the bench re-ranking, the decision regions, the matched-frequency identity, the hearing band, the fresh-ruling case and the proposed test.
- [`When-Control-Pays-r1/verify.py`](../../../research/When-Control-Pays-r1/verify.py) and `checks.txt`: the checks, including the re-ranking of the 34 archived profile files in historical benchmark `exp2`.
- `chat, 2026-12-15`: the author's answers of 15 December 2026, quoted above.
