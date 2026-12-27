# What the derivations of lushness have in common

*Omega Cosmology · Research audit and finite theorem · 22 December 2026 · With Sol*

**Within the class of rankings specified in the proof, every strict disagreement with lushness implies a reversal when both alternatives gain the same fresh fair bit on the same arbitrarily rare event.** Neither policy can use the bit. Conversely, ruling out all such reversals fixes every strict Shannon comparison. This gives us one test on which to concentrate the argument.

[Proof and scope](One_bit.md) · [Numerical checks](checks.txt) · [Code](verify.py)

## 1. What, exactly, must cancel?

A recorded condition $C$ selects the circumstances in which a policy acts. Both policies face the same distribution of $C$. A second process sees $C$ and nothing else. It generates its own record $Z$ but has no influence on the policy, its operation, resources or later opportunities. Neither policy can affect it. Include every record. At a common end the joint laws have the form

$$
P_a(c,x,z)=p(c)P_a(x\mid c)K(z\mid c).
$$

These are causal stipulations about the entire comparison. Observing a factorisation at one instant cannot establish them. The case where $K$ is independent of $C$ is much easier. Here the processes can share a cause.

**Should the distribution of what happens elsewhere change which policy we prefer?** It can change which side of a fork already has the most variety. It can change the chance of a general shortfall. It cannot change the extra work performed by either policy on any given branch.

For Shannon breadth the answer follows by direct calculation. Appending the second record adds $\sum_c p(c)H(K_c)$ to both. Citing that calculation to justify the same answer as an ethical principle would assume the aggregation rule under examination.

The 11-and-9 subdivision in the previous discussion is an instance of the [sealed-room principle](../Value-Uncertainty-r1/Value_uncertainty.md) already in the research. It supplies no independent support for that principle. The [earlier closure example](../Consequence-and-Closure-r1/Consequence_and_closure.md) showed that even the chance that anything remains open can reverse its verdict. The [common-present argument](../Common-Present-r1/Universal_law.md) likewise found the first-order condition at independence before the later reduction to nearly fair tables.

## 2. What depends on what?

| Route | Result | What carries the weight |
|---|---|---|
| [Observer and grouping](../Observer-Relativity-r1/Observer_relativity.md) | Probability weights the amount remaining to resolve. | Interpret a difference of complete scores as the outstanding question. Incidental details cannot increase that amount. |
| [Neutrality of placement](../Neutrality-r1/Neutrality.md) | A fair opportunity has the same standing on events of equal chance. | How much else happens on those events supplies no further distributive claim. |
| [Independent records](../Uniqueness-of-Lushness-r1/Uniqueness_of_lushness.md) and [local ordering](../Local-to-Whole-r1/Local_to_whole.md) | Independence, or a smaller local symmetry under regularity, determines the order. | The pattern in which common and uncommon outcomes are paired cannot supply the particular premium a rival needs. |
| [Relative betterments](../Relative-Betterments-r1/All_relative_betterments.md), [ordinal calibration](../Ordinal-Exchange-r1/Ordinal_exchange.md) and [relations](../Relation-and-Observer-r1/Relation_and_observer.md) | Which readings distinguish more, under specified consistency conditions. | A distinction private to a source does not reprice what travels through a reading. Applying this order to the worlds supplying it requires another argument. |
| [Replacement](../Replacement-and-Reserve-r1/Replacement_and_reserve.md) and [completion](../Direction-and-Exchange-r1/Exchange.md) | A service can be exchanged at a rate measured by entropy under the stated contract. | Pricing the complete future by the exchange presumes that a small mean residual cost can be neglected in the ethical comparison. A peak reserve can still be expensive. |
| [Rare opportunities](../One-Draw-r1/One_draw.md) and [conditional abundance](../One-Field-r1/One_field.md) | A reversal of the order forces a failure of one of the stipulated comparisons at scale. | The situation in which an almost-never-used device operates cannot give it a fixed premium over a regular supply. |

These are different theorems. The new reduction concerns their **common consequence when a rule ranks finite whole laws by lushness**. It does not claim they use the same axiom or that a signal theorem alone implies an ethical ranking.

## 3. One small comparison

A fair recorded switch selects left or right. The entries below are the numbers of independent fair bits generated after the switch. Both settings operate on both branches.

| Setting | Left | Right | Whole bits | Inverse collision count |
|---|---:|---:|---:|---:|
| A | 1 | 4 | 3.5 | 64/9 |
| B | 2 | 2 | 3 | 8 |
| A with one sealed bit on left | 2 | 4 | 4 | 64/5 |
| B with the same bit on left | 3 | 2 | 3.5 | 32/3 |

The inverse collision count is the reciprocal of the chance that two draws give the same complete history. It first prefers B, then A. After the addition exchange the names of the two equally likely cases **in the description of B**. Both now offer two bits in one case. In the other A offers four against three. A rule on anonymous probability laws that favours a larger uniform menu at an otherwise identical branch must prefer A here.

The proof generalises this manoeuvre to an arbitrary finite rational pair. The exchange of cases is legitimate for a ranking on unlabelled probability lists. If different causal roles survive that relabelling, the rule has a second object of concern. That possibility is considered in §5.

## 4. Attack the common condition

Keep the Shannon ranking of every reading. Give the complete field the score

$$
V_\lambda=(1-\lambda)H+\lambda H_2,\qquad H_2=-\log_2\sum_x p_x^2,\qquad 0<\lambda<1.
$$

The second term gives some extra standing to avoiding concentration. The rule is anonymous, continuous, smooth on positive laws and additive on independent products. It counts uniform alternatives in the same units, strictly favours every genuine split, and favours every equalisation of two unequal probabilities. These properties follow from the corresponding properties of both terms. It requires no named good or recipient. It distinguishes the worth of a complete field from the information a test supplies.

### One extra bit can expose a small premium

Let a single retained selector choose one of $M\ge 2$ equally likely cases. On each of $T$ rounds A supplies 1, 4 and then 2 bits respectively in the first, second and every other case. B supplies 2 in every case. The selector persists. All draws are fresh and the complete history is retained. Both policies have the same stipulated budget for the devices, with unused capacity deterministically idle. This is a probability model. A physical example must also account for any different waste or ancillary histories.

A has a Shannon lead of $T/M$. For a rule using $H_2$ the A-minus-B lead with $j$ common extra bits on case one is

$$
D_2(j)=\log_2\frac{M-1+2^{-j}}{M-2+2^{T-j}+2^{-2T}}.
$$

Indeed the chance of a collision is $M^{-2}$ times the sum of the inverse conditional counts. The Shannon lead is independent of $j$.

For $M=100$, $T=10$ and $\lambda=0.03$, the mixed score prefers B with $j=0$ and A with $j=1$. A single fair bit triggered just one per cent of the time reverses that score. The original devices work identically throughout.

### A persistent disagreement for any positive premium

At fixed $M$ with $j=0$, $D_2(0)/T\to-1$. With one common bit **per round** on the first case, $j=T$ and $D_2(T)/T\to0$. Thus the respective mixed-score rate differences are

$$
\frac{1-\lambda}{M}-\lambda,\qquad \frac{1-\lambda}{M}.
$$

Choose $M>(1-\lambda)/\lambda$. The signs are strictly opposite. For every positive premium below one, however small, the trigger can be made arbitrarily rare. All branches keep producing. A fixed one-off bit cannot change this limiting rate. The finite example and the rate example make different claims. The long-duration result presumes the indicated supply for as many rounds as considered.

The criterion changes its mind because the branch on which the extra bit appears is exactly where A was weakest. This is a coherent concern about the joint field. It survives anonymity and inclusion of every history. It remains a proposal for what should matter, with no independent demonstration of ethical superiority.

## 5. Attack the input to every law-only derivation

A second rival accepts the probability weighting and challenges what is being ranked. Suppose all usable future responses must pass through a single selected port. Choose the port before a fair routing bit $I$ arrives. A readout includes $I$ in either case.

* A produces four fresh bits. The matching port supplies all four, the other their parity.
* B produces three fresh bits. Either port supplies all three.

The recorded sources persist through the end. Routing is deterministic and all further uses depend on the selected output. All four bits in A affect even the parity output. Every pair of A histories can be distinguished by some permissible selector setting. Both branches individually offer a setting reading all four. No advance setting does so in both branches.

| Quantity in bits | A | B |
|---|---:|---:|
| Complete history | 5 | 4 |
| Best information entering the common response channel | 3.5 | 4 |
| Best information if the choice can wait for the routing bit | 5 | 4 |

Every early setting matches half the time. Independent randomisation known to the reader cannot improve this. The accessible amount for A is $1+(4+1)/2$. With fresh independent inputs at each step an adaptive selector using earlier outputs still matches half the time. The gap accumulates if no other channel becomes available. Evaluate deterministic settings or condition on a common external seed, counting any retained seed identically in the full comparison.

More generally a feasible plan $\gamma$ specifies responses $\gamma_i$ for the branches $i$ that could occur. With a retained branch index, the difference between pricing separately best responses and the best jointly feasible response is

$$
\sum_i p_i\max_{a\in\Gamma_i}u_i(a)
-\max_{\gamma\in\Gamma}\sum_i p_i u_i(\gamma_i)\ge0.
$$

Here $\Gamma_i$ is the projection of the finite feasible set $\Gamma$ to branch $i$, and $u_i$ can be usable information in that branch. For all positive $p_i$ the gap vanishes for **every** collection of local tests exactly when $\Gamma$ contains every combination of its component choices. Sufficiency follows by taking the component maximisers. For a missing tuple $a$, set $u_i(b)=1$ for $b=a_i$ and zero otherwise. Every feasible plan misses at least one positive term. These tests can be implemented in a routing model with one fresh bit available at only the specified port in each case.

This is a constraint on simultaneous use, not on the existence of individual consequences. The complete record can be richer even when the response channel is poorer. Choosing response capacity as the ethical target would give that channel special standing. A defender of whole-field lushness can decline to do that. The example blocks a derivation of a universal benefit to action from separate local possibilities. It does not establish ethical priority for the rival. Compare [the earlier issue of agency at equality](../Ethical-Sufficiency-r1/Ethical_sufficiency.md).

## 6. Implication for Book I

Keep the measurement argument in Chapter 6. Its target is the resolution of a complete record. In Chapter 10 make the distributive commitment explicit. Once all effects are counted, does an opportunity have an additional claim because of what else happens in the history receiving it? The sealed bit isolates this question while holding the changed apparatus, users and consequences fixed. A yes can arise from an impersonal concern about concentration.

The next independent question is what an opportunity must be able to do to have standing in the first place. If every consequential distinction counts, a single feasible plan need never read them together. If the argument for that standing relies on what can be used, it must respect deadlines and the combinations of responses available from the actual present. Deriving the logarithm again on anonymous outcome lists cannot settle either commitment.
