# Can two different responses beat two copies of the better one?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-quantum-singleton.html)

> On a fixed three-rail apparatus scored by the entropy of orthogonal records, two contacts at 30 and 60 degrees beat the best single contact by 0.2362 bits and the best identical pair by 0.0475 bits per cell, a gain that disappears if identical copies may choose from a menu containing both directions; a centre that sets both contacts against the local target beats every rule that still listens to it.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [Can the ability to act on a difference have value of its own?](2026-12-14-ability-and-lushness.md), [What does a last route add that a copy does not?](2026-12-14-last-bearer-and-last-route.md)
- **Needed by:** [Who can change what counts as success?](2026-12-14-revision-of-ends.md)
- **Supports:** [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md), [Deformer](../concept/deformer.md), [Sterile replicator](../concept/sterile-replicator.md), [Excision and excisive policy](../concept/excision.md)

**In brief (paraphrase).** Research note 35 separates two effects of adding a second contact: another opportunity to act, and a different response when both opportunities arrive. A finite quantum apparatus puts a price on each. The same apparatus lets a singleton try to silence both contacts by destructive interference, and lets a centre take over both. **The results hold for fixed directions, a fixed detector and an entropy-of-records score, and they bear on the plurality question only through those conditions.**

### What is shown, and under what conditions

One excitation sits on a parked rail or on two working rails. Two local regulators have successive contacts. Each contact $i$ has a committed command $C_i$ and a fair local target $X_i$ set later. Its projector is a rank-one projection $A$ or $B$ in the working plane, and a flip $D_i=C_i\oplus X_i$ is copied onto an actuator on the range of the projector. A terminal detector $Z$ reads the route. The score is the entropy of the joint law of the orthogonally retained records. No term refers to the number, identity or intentions of the controllers.

- **Exact optimum.** The best entropy is $4+J(K)$ with $J(K)=\log_2(1+2^K)$ and $K=1+g(A,Z)/4+g(B,Z)/2+g(A,B)/4$, where $g(\cdot,\cdot)$ is the binary entropy of the overlap between two settings. It is attained by one circular state, and the upper bound allows arbitrary correlated preparations.
- **A second identical copy adds.** One contact at 30 degrees gives 1.867640 bits above the four input bits. Two at 30 degrees give 2.017658, which already beats every single contact at a preassigned position. The best single contact gives 1.936752.
- **A different second response adds more.** One contact at 30 degrees and one at 60 degrees to a detector at 0 give 2.172977. The best identical pair, both at 45 degrees, gives 2.125514. The gain is 0.047463 bits per cell over the best identical pair and 0.236226 over the best single contact. It arises entirely in the row where the two contacts disagree: changing only the second copy's direction adds exactly $g/4$, with $g=h_2(1/4)=0.811278$.
- **It is a menu effect.** If both copies choose independently inside any common interval of directions of total width 10 degrees, even adapting the second choice to the first recorded answer, the entropy is at most 2.163268. The exhibited pair beats that class by at least 0.009709 bits per cell. If both copies may choose from a menu containing both directions they can reproduce the same experiment, and the different pair has no strict advantage by virtue of its origin. Different responses can also do worse: at 0 and 15 degrees the live contribution is only $1+3h_2(\sin^2 15^\circ)/4$.
- **Silencing both by interference.** Two non-parallel contacts have no common dark state, so exact suppression forces the carrier onto the parked rail and costs the whole 2.172977 bits per cell. With a tolerance of 1% of working weight on the single-contact board the bound is 1.591945. If the suppressor has a permanent off switch the best it gets is $\log_2 3$ extra, and the gap of the pair over it is 0.5880148 (at least 0.4913720 at 1% tolerance).
- **A centre that takes over reverses the direction.** If the centre can set both contacts and prescribe a different command on each path, it beats every rule in the class that still depends on a late local target. The three values of $K$ are 2.172977 (two rules still depend on the target), 2.497993 (one) and 2.839638 (none), an advantage of 0.3416449 bits. A controller that installs the same two tables in two places does equally well.
- **A late axis.** In a separate apparatus a responsive arm gets 2 bits per cell and a precommitted arm gets $1+h_2((1+1/\sqrt3)/2)=1.7440076$, a gap of 0.2559924, which a controller with local access to the setting recovers.

**Conditions.** Real fixed directions in one plane, a fixed contact order and detector, the actuator a classical copy, and counted distinctions only in orthogonal terminal modes. The second contact's gain requires non-commuting responses: with identical settings it meets a state already definite in its own basis and adds nothing.

### Worked example: the numbers in the table

| Installed contacts on the same board | $K$ | Bits above the four input bits |
|---|---:|---:|
| Neither | 1 | 1.584963 |
| One at 30 degrees | $1+g/2$ | 1.867640 |
| Best single fixed contact (45 degrees) | 1.5 | 1.936752 |
| Two at 30 degrees | $1+3g/4$ | 2.017658 |
| Best identical fixed pair (45 and 45) | 1.75 | 2.125514 |
| One at 30 degrees, one at 60 degrees | $1+g$ | 2.172977 |

Moving from one contact to two identical ones raises the live contribution from $1+g/2$ to $1+3g/4$, a gain of $g/4$. Changing the second contact's direction raises it to $1+g$, a further $g/4$.

### How it bears on the author's reply about copies (14 Dec 2026)

Replying to the Lead's summary of notes 31 to 33, the author said (`chat, 2026-12-14`, F1):

> "Copies add lushness in the sense that they are additional deformers on the space with the same policy set. 2 of the same thing is more than one which isn't controversial. The argument is that 2 unique things has the potential to be better than 2 of the same thing."

**Reading (compiler, not the author's).** The note sits on the author's side of the first two sentences and gives the third a precise, narrower form.

- **Supports the first two sentences.** A second contact with the same setting is an additional [deformer](../concept/deformer.md) on the same board with the same policy set. It raises the live contribution from $1+g/2$ to $1+3g/4$ and the entropy from 1.867640 to 2.017658 bits, and every identical pair beats every single contact. These copies are not perfectly synchronised in the sense of [note 31](2026-12-14-ability-and-lushness.md): each meets its own fresh target, so the compiler's earlier reading, that judgement J excludes only a premium beyond what copies bring into the field, is not contradicted here.
- **Supports the third sentence, as a potential.** Two contacts with different responses (30 and 60 degrees) record 2.172977 bits against 2.125514 for the best identical pair, a gain of 0.047463 bits per cell. "Has the potential" is the right strength, since a different pair at 0 and 15 degrees does worse than an identical pair.
- **Refines it.** The gain comes from how the two responses interact (the disagreement row, $g/4$), not from the copies being unique as such. It is also a gain against a restricted reachable set. If identical copies may each choose from a menu holding both directions they reproduce the experiment and the margin is zero. What is shown is that two things with different reachable responses can beat two with the same, and the note declines to let a lineage count or a diversity count stand in for the calculation.
- **Where it does not reach.** It departs from nothing the author said. The note counts only orthogonally recorded outcomes, and the author spoke of lushness on the space. The compiler cannot say whether the two measures coincide. The takeover result also treats "different" as "contrary to the local target", which an entropy-of-records score rewards. The author has not said that contrariness adds value.

### Limits

**From the note.** The result concerns a constraint on reachable operations, independent of the objective, and no claim attaches to ten degrees as a natural constant. A duplicate record of yesterday's command adds zero conditional entropy, while a second physical bearer can meet a different situation tomorrow, which is why neither a lineage count nor a diversity count can replace the calculation. Further working dimensions can leave a common kernel for the suppressor. Section 7, on what reaches an imperfect receiver, uses a separate model with marks, and its bound on the remaining effect shrinks to 0.02408 bits at mark overlap 0.5 and to about $2\times10^{-4}$ at 0.9.

**Interpretation (compiler).** The takeover advantage is the score's reward for making both contacts disagree on every run. It is not a measure of the value of central control, and the note's own conclusion is that the productive singleton "remains a live challenge". The gain of different responses is stated for responses, not for lineage or number of kinds.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (it needs NumPy, and has no network, subprocess or write), run in a clean folder with the GPU-torch Python and matches `checks.txt` exactly. All table values were rebuilt independently from the projector construction and agree to six decimals. The upper bound was tested on 12,000 random pure states over four detector settings and never exceeded.

- The exhibited pair is not the best distinct pair. A grid search finds one near 37 and 63.5 degrees at 2.1894 bits, 0.0638 above the best identical pair. The note says "exhibited", so this is not an error.
- The adaptive part is covered only by the analytic ten-degree bound. No script exercises a second choice that depends on the first answer.
- The tolerance bound in section 4 is derived for the single-contact case with $c^2=1/2$ and does not apply to the 30 and 60 degree board. The off-switch variant is a separate bound.
- "Different responses beat both" holds only under the common-menu restriction. Allow identical copies the whole menu and the margin is zero.
- The takeover reversal rewards contrariness under an entropy-of-records score, as the note says.

### Waiting on the author

1. The thesis's value comparison uses the whole field. Does the author accept entropy of orthogonally recorded outcomes as the measure for this question, with only terminal records counted?
2. Is the second copy here, with its own fresh target, an example of the copies the author described, or is a copy that meets a different local target already outside what was meant?
3. On the takeover: if a centre that prescribes contrary commands to every site beats every rule that listens to a local target, but a coordinated plurality with the same tables ties it, is the case against independent revision made, or only the case for coordination? (Since 15 December 2026 the thesis gives no verdict at [an exact tie](https://omegacosmology.fyi/web/claim/thesis-proposal.html#does-a-tie-mean-equal-value), so a tie makes no case against independent revision; compiler.)

### Sources

Research note 35 by Astra 6.3 (an AI system). These are not the author's words.

- [`Quantum-Singleton-r1/Quantum_singleton.md`](../../../research/Quantum-Singleton-r1/Quantum_singleton.md): the apparatus, the optimum, the table, suppression, takeover, the late axis and imperfect receivers.
- [`Quantum-Singleton-r1/checks.txt`](../../../research/Quantum-Singleton-r1/checks.txt): the finite checks.
