# When does restraint earn its keep?

*Omega Cosmology · research note 44 · 14 December 2026 · Omega Decision Theory and Gradient Ethics*

**Two courts can refuse the same proportion of requests. One refuses at random. The other reserves its refusals for cases where permission would close off more of the future. How much better must the second court be at telling the cases apart to justify a hearing?**

There are three separate questions. Where does the ordering of two available courses reverse? Does either course win there? Do the reversals agree with moral judgements formed independently of the calculation? The first two are decision theory. The third tests the ethical thesis.

A restriction can remove a course of action. The stronger use of *excision* in the singleton argument concerns removing independent sources of revision and their means of returning. The same institution can close a course today and preserve the capacity to challenge the rule tomorrow. Keep track of exactly what is removed.

## 1. A reversal we nearly misread

The November experiment gave a 1,152-state apparatus three possible initial interventions. A paid pulse could install restraint in the acting party, install a monitor in another party or be omitted. The labels Accepted, Coerced and Nothing identify these mechanisms. No human consent or legal entitlement was modelled.

In family A the first two interventions give the same conduct law. The monitor also occupies a resource capable of other activity. Here is the complete comparison for three of the tested values of its free-activity rate. The entries are bits **relative to doing nothing** at physical time 500, sample spacing 0.5.

| Other activity rate | Accepted | Coerced | Nothing | Leader |
|---:|---:|---:|---:|---|
| 0 | −14.7163 | +4.9829 | 0 | Coerced |
| 0.1 | −14.7163 | −10.0407 | 0 | Nothing |
| 0.3 | −14.7163 | −26.4209 | 0 | Nothing |

Accepted overtakes Coerced between the last two grid points. **The decision has already changed by then.** If restraint is required on independent grounds, the comparison between enforcement methods remains useful. A lushness-only argument must defend the exclusion of doing nothing. The equal-conduct result applies only to the two active interventions.

I re-ranked the archived profiles at every saved nonzero horizon, retaining all three options. This is a retrospective calculation on the original results. It does not rerun the physics.

* Of 32,000 main run–horizon pairs, Accepted wins 268. Its latest lead is at time 22.5. At 7,744 observations the ordering is Nothing above Accepted above Coerced.
* At the last recorded step of each main run, Coerced wins 17 and Nothing 15. Accepted beats Coerced in eight of these runs and wins none. The two cadences end at different physical times.
* At equal physical time 500 the two cadences disagree on one winner among the sixteen family and rate combinations. In family B at rate 0.03, Coerced leads Nothing by 0.03075 bits at spacing 0.5 and trails it by 1.41431 at spacing 1.0. The sign is resolution-sensitive.
* In **one fixed hand**, family A at rate 0.1 and spacing 0.5, the leader is Accepted at steps 1–3, Coerced at 4–54 and Nothing from 55 through 1,000. These compare three initial pulses at different horizons. There is no permission to change the past pulse at each crossing.

The two pure-swap control runs are separate. The scores for Accepted and Coerced agree at all 2,000 nonzero horizons. The grid frequencies above are descriptive counts. The grid is neither a sample of societies nor a probability distribution over physical laws. No conclusion about the infinite tail follows.

## 2. Which boundaries belong to Omega Decision Theory?

Start with the physical decision process. Fix what can actually vary from this present. Keep the surrounding law, implementation costs and justified counterfactual matching. A restriction on a hypothetical optimiser's own menu can only lower its maximum or leave it unchanged. An implemented law can improve the outcome by changing the actual responses and therefore the continuations of other participants. These are different interventions.

In the finite setting suppose $Z$ is a recorded circumstance with a common distribution $p$ and a definite course $a$ yields conditional log lushness $h_a(z)$ in bits. Include implementation and descendants. The common $H(Z)$ cancels. The region in which $a$ wins among the executable alternatives is

$$
\mathcal R_a=\bigcap_{b\in\Pi}
\left\{p:\sum_z p_z[h_a(z)-h_b(z)]\ge 0\right\}.
$$

This is an intersection of half-spaces for fixed conditional laws. A pairwise tie contributes a decision boundary only where it also lies on the upper envelope. A third policy can hide the entire crossing. The formula concerns physical conditional probabilities within a specified experiment. The different rate settings of §1 are separate experiments.

There is a direct bounded-agent use. Vary the justified matching, omitted effects, resolution and horizon over the range still supported. A strict winner throughout that range has a robust comparison. If some admissible cases change the winner, keep the disagreement visible. In particular, if the estimated lead over every rival is $d_b$ and the adverse error on each difference is bounded by $\epsilon_b$, then $d_b>\epsilon_b$ for every rival suffices. Failure of this test is inconclusive. A ban on acting under unresolved uncertainty would be a further normative rule.

## 3. The contribution of judgement at fixed rates of restraint

[Ashby's requisite variety](https://ashby.info/Ashby-Introduction-to-Cybernetics.pdf#page=112) constrains how much disturbance a regulator can absorb. Different organisations can realise the same responses. Lushness asks a further question about what is generated by using those responses.

Let $q_z(a)$ be the physical conditional law of the recorded decision $A$. Compare it with an executable independent selector that uses the same overall frequencies $\bar q(a)=\sum_zp_zq_z(a)$. In both cases hold the continuation given $z,a$ fixed. Write $P(z,a)=p_zq_z(a)$ and $Q(z,a)=p_z\bar q(a)$. The exact advantage of matching decisions to circumstances is

$$
\boxed{H_{\rm responsive}-H_{\rm independent}
=\sum_{z,a}(P-Q)(z,a)h_a(z)-I_P(Z;A).}
$$

*Proof.* The joint history contains $Z,A$ and their subsequent consequences. Both alternatives have identical $H(Z)$ and $H(A)$. In the responsive case the joint entropy of the two is smaller by their mutual information. Subtract the conditional continuations to finish.

The information used to regulate the world may repeat information already in the world. For the comparison above, every bit of duplication must earn back a bit in the continuation. This is an accounting identity. It imposes no extra physical charge for observing, making a copy or caring. If the rival has to obtain its independent variation from a seed already recorded elsewhere, include that seed. One cannot assume a free independent selector.

For a binary conflict present with probability $p$, let restraint gain $b>0$ bits when a conflict exists and lose $g>0$ when it does not. Let $t$ and $f$ be probabilities of restraint in the two cases. Then the first term is

$$
p(1-p)(t-f)(b+g).
$$

For an additional constant cost $c$ outside the table, the sign flips exactly when this term crosses $I_P(Z;A)+c$. If other records differ, use their actual conditional differences.

### An exact link to information theory

For the optimal recorded selector of [note 43](../Geometry-of-Revision-r1/Geometry_of_revision.md), $q_z^*(a)\propto2^{h_a(z)}$. Write $P^*$ for its joint law and $Q^*$ for the product of its marginals. The matched-frequency advantage is precisely

$$
D(Q^*\Vert P^*).
$$

Indeed $h_a(z)=\log_2 q_z^*(a)+k(z)$. The first term of the boxed identity then equals $D(P^*\Vert Q^*)+D(Q^*\Vert P^*)$. Subtraction cancels ordinary mutual information. The reverse divergence is [lautum information, introduced by Palomar and Verdú](https://palomar.home.ece.ust.hk/papers/2008/PalomarVerdu_TransIT2008_lautum.pdf). The interpretation here is specific to the physical selector.

A better independent rival can adjust the overall rates. If $q_B^*(a)\propto 2^{\mathbb E h_a(Z)}$ is its optimum, the gain against that rival is

$$
D(Q^*\Vert P^*)-D(\bar q^*\Vert q_B^*).
$$

This distinction is the same one exposed by the third option in §1. A successful control comparison need not establish optimality.

## 4. How good must a hearing be?

Consider a shared apparatus. A request would use its one available drive to complete $g$ independent binary trials. Granting the request always does this. Sometimes the drive is already required to complete $g+b$ other trials. Refusing the request leaves the drive available for them. If there is no competing use it leaves the drive idle. All trials use identical fair registers. No value is attached to which group runs them.

A conflict is already determined and recorded with probability $p$. The report on that conflict exists in both arrangements, but it takes a scarce slot to get it to the decision in time. Otherwise the slot completes work yielding $c$ bits. Later records include the circumstance and report in either arrangement. A definite decision conditioned on them supplies no additional random bit. The report is positive with probability $t$ during a conflict and $f$ otherwise, with $t>f$. The apparatus can act immediately or wait for the report and use any of the four deterministic binary response tables.

| Choice | No conflict | Conflict |
|---|---:|---:|
| Permit | $g$ | $g$ |
| Restrain | $0$ | $g+b$ |

The entries are obtained by enabling the corresponding number of prepared trials, leaving unused registers blank. Controlled Hadamard gates followed by recorded readouts implement them. Common control settings, the task queue and any deterministic copies add no further conditional breadth. The construction models one procedural decision. The competing projects and hearing slot are specified resources.

Without review the answer changes at $p=g/(b+g)$. Review followed by restraint on a positive report gains

$$
ptb-(1-p)fg-c
$$

against permission, and

$$
(1-p)(1-f)g-p(1-t)b-c
$$

against restraint. The other tables either repeat an immediate answer or reverse an informative signal. The latter cannot beat both immediate answers when $t>f$.

Thus a hearing strictly wins exactly in the interval

$$
\boxed{\frac{c+fg}{tb+fg}<p<
\frac{(1-f)g-c}{(1-f)g+(1-t)b}.}
$$

The first advantage increases with $p$ and the second decreases. The lower of the two is greatest at the original switch point $p=g/(b+g)$. A winning interval exists exactly when

$$
\boxed{c<\frac{bg}{b+g}(t-f).}
$$

This gives the minimum discriminatory power the procedure must have to earn its cost anywhere in this family. It also tells us where to look for the greatest value of further evidence. With asymmetric consequences the point of greatest value can be far from even odds.

For $g=b=3$ and $c=1$ the results are

| True positive rate | False positive rate | Range where hearing wins | Peak net gain |
|---:|---:|---:|---:|
| 100% | 0% | 33.33% to 66.67% | 0.5 bits |
| 90% | 10% | 43.33% to 56.67% | 0.2 bits |
| 80% | 20% | None | −0.1 bits |

The displayed endpoints are ties. Within one physical present $p$ is fixed by the evidence available at the decision. Varying it describes how the prescription changes across cases. If the report is already a recorded source of variation on both sides, count its entropy only once. In particular, do not also subtract the mutual information of §3 against an imaginary fresh lottery.

## 5. A result that cuts against the intuitive reading

Keep the same case, including the one-bit hearing cost. Equip **both** sides with a blank for a freshly recorded decision, adjustable by a physical rotation and readout as in note 43. Keep the decision to purchase a hearing a fixed installation choice made before the trial. The hearing is perfect.

Take $g=b=3$ and $p=1/2$. Subtract the common circumstance and the one bit the hearing slot could have produced. Without a hearing the two conditional expected scores are both three. A fresh fair decision yields four bits. With a hearing the optimal restraint probabilities are $1/9$ without conflict and $8/9$ with conflict. The total is

$$
\frac12\log_2(8+1)+\frac12\log_2(8+64)-1
=3.669925\ldots
$$

**Even a perfectly informative hearing loses to a fair lottery by 0.330075 bits.** The hearing itself can randomise optimally. The best possible assignment of control changes in response to a different physical source of histories.

In the symmetric case $b=g$ the maximum gross value of a perfect hearing anywhere in the probability range is

$$
\log_2\cosh(g\ln 2/2).
$$

Subtract the two log sums at arbitrary $p$ to obtain this expression minus $\log_2\cosh(g(p-1/2)\ln 2)$. The maximum is at even odds. At $g=3$ the ceiling is 0.669925 bits. At $g=4$ it is 1.087463 bits and a one-bit hearing can again win.

The distinction is experimentally vulnerable. Give all sides a common already recorded fair bit. A lottery that simply reuses it has six bits of complete history including the circumstance, the old bit and the spare work. A definite informed hearing has 6.5 and a freshly generated lottery has seven. Identical ruling frequencies conceal a full bit of difference. If the hearing can use the same spare source to produce independent work as well as decide, recompute the comparison. If a separate fresh recorded switch can randomise whether to buy a hearing, that is a third implementation. With otherwise unchanged branches, its optimum buys hearings in about 44.3% of cases in this example. No free choice of apparatus has been assumed.

## 6. What this establishes about justice

The earlier account of justice emphasised notice, evidence, review and recovery from error. There is now a precise example in which evidence, error rates and opportunity costs determine whether a procedure should be used under the lushness criterion. The same calculation supplies a case where a familiar reason for hearing a claim fails to prevail.

A useful test of ethical sufficiency would record judgements about matched cases **before** exposing the results. Hold the consequences fixed while changing identities. Separately vary evidence quality, harm from false restraint, prospects of repair, alternative uses of the hearing slot and whether the adjudicator has genuine fresh randomness. Include the least restrictive feasible alternative and doing nothing. Compare the location and direction of the predicted reversals as well as the verdict at one example. Do not adjust the physics after learning the judgements.

A judgement reversal unsupported by any difference in the complete prospects is a problem for ethical sufficiency. Agreement provides evidence for the proposed reading of the cases. It cannot derive the premise that the complete prospects exhaust what matters.

This is a contribution to the comparison stage of Omega Decision Theory. The independent questions of which implementations are real, whether the evidence justifies imposing a restriction, and how to proceed on an unresolved frontier remain with the rest of the theory.

[Verification code](verify.py) · [Checks](checks.txt). The numerical checks enumerate the four hearing rules, validate the allocation identities, count the binary histories directly and re-rank all 34 archived profile files. The archive is read in place. Run `python -I -B verify.py --theory-only` to reproduce the model checks without the private data.


**Replication scope.** The public script runs the theoretical checks by default. The archived profile tables used in the original check log are outside this edition. Repeating that part requires the original profiles and the --bench option.
