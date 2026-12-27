# The geometry of ethics

*Gradient Ethics · Synthesis of [Studies 1–16](../Withdrawal-r1/Programme.md) · Study 17*

**The best response to every situation can be possible, while no one arrangement can deliver all those responses. The cost of that incompatibility is measurable in lost lushness. An institution earns its cost when it resolves more of that loss than it creates elsewhere.**

Truth can let one rule respond differently to two situations. A right of refusal can make a promise credible before anyone contributes. A restriction can prevent a later decision that would undo the promise. A backup can let the plan survive the loss of its author. Their common effect is on **which responses can be secured together, across situations and through time**.

The following result applies to finite classical histories from one present. It accepts the log-lushness comparison of Book I. It does not assume a premium for any of those arrangements.

## 1. Start with a complete plan

Fix the horizon, physical resources and alternatives. A plan specifies what its participants can actually do with the information, time and authority they possess. Spell out how others respond. If a promise must be credible after a breach, impose that test even if the breach never occurs. If a party can walk away, solve for participation before counting what the joint installation produces.

Each plan, with those responses, induces a law $P$ of complete physical histories. A policy listed on paper creates no fresh draw. Physical lotteries, displaced work, side effects and later adaptations belong to the law. Keep two descriptions when necessary. The plan records powers under interventions. The probability law records what happens under the specified conditions. Two plans can differ in the first and agree in the second.

Use a common tree of recorded histories. Each node $h$ is a prefix. Its children $hx$ are the possible next records, with deterministic padding on finished paths. Keep distinctions in the complete record even if later operators have lost access to them. For each $h$ take the set $K(h)$ of next-record laws supplied by any of the compared plans reaching $h$ with positive probability. Use finite lists initially. The record need only resolve steps at which a comparison is wanted.

## 2. What could be done if every situation could be handled separately?

At each leaf put $U=0$. Work back towards the present using

$$
U(h)=\max_{q\in K(h)}\left[H(q)+\sum_x q(x)U(hx)\right].
$$

The bracket counts fresh distinction now and the remaining distinction that would follow under the best separate responses. The maximisation chooses a next-record law already supplied somewhere in the comparison. It never counts the number of plans as an extra branch.

This calculation deliberately relaxes one requirement. The choices made at different histories need not be compatible with **one** implementable plan. Among other things, it might answer the same unreadable signal differently in two circumstances. $U$ is a common upper bound. There is no assumption that even a highly capable institution can attain it.

For a plan $P$ with actual next-record law $q_P$ at $h$, define the local shortfall

$$
\ell_P(h)= U(h)-H(q_P)-\sum_x q_P(x)U(hx)\ \ge 0.
$$

Give unreachable nodes zero contribution. Then

$$
\boxed{H(P)=U(\varnothing)-\sum_h P(h)\ell_P(h).}
$$

**Proof.** Multiply the local equation by the probability of reaching the history. Each child's $U$ occurs once with each sign. The root remains, the leaf terms vanish, and the sum of the conditional entropies is the entropy of the complete history. This holds even when action changes the distribution of later discoveries, the availability of other policies and the identities of future participants.

The local term also has an exact interpretation in the [geometry of revision](../Geometry-of-Revision-r1/Geometry_of_revision.md). Set $r_h(x)\propto 2^{U(hx)}$. Expanding relative entropy in bits gives

$$
\ell_P(h)=D(q_P\Vert r_h)-\min_{q\in K(h)}D(q\Vert r_h).
$$

The subtraction removes the distance that even the best available local law must bear. If only one law is possible, the shortfall here is zero whatever its shape. If only deterministic settings are possible, the shortfall is the difference between the best continuation and the selected one. There is no licence to choose the likelihoods freely.

## 3. The sign for an institution

Write $L(P)=\sum_hP(h)\ell_P(h)$. For an arrangement $I$ with a nonempty set of implementable plans $\Pi_I$, let $C_I=\min_{P\in\Pi_I}L(P)$. Then

$$
\boxed{H_A^*-H_B^*=C_B-C_A.}
$$

Zero cost is possible exactly when one plan can use a locally optimal law at every history **it reaches**. It need not visit every particularly productive place in the tree. An earlier decision to avoid an expensive situation is already priced through the probabilities and continuations of that decision.

The sign formula compares attainable ceilings. For two given policies use their actual $L$. For guarantees against independent opposition minimise the worst loss of a complete plan, with the opposing responses taken **after** fixing the plan. If several equilibria are possible, state the selection rule or report the range. Giving the institution its favourite equilibrium without a means to select it is an extra assumption.

There is a useful sharp price before paying for a change. Suppose a new route is optional, and all old plans remain feasible with unchanged effects. Its gross value is the reduction in minimum loss. If securing it displaces a fixed $c$ bits of independent work, it wins exactly when that reduction exceeds $c$. For general costs put them straight into the histories. A new power that other people know can be exercised may destroy an earlier commitment. That can remove old plans from the feasible set even when the old physical movements remain possible.

The attribution to particular dates depends on the tree and the common comparison class. Refining the tree or adding a third alternative can shift the upper bound and individual shortfalls. It cannot change the difference between two unchanged complete scores. The benchmark alone gives the decision maker no additional options.

### A direct prediction before solving both sides

Suppose a proposed reform has one demonstrated implementation with total shortfall $a$. Evidence about the existing regime proves that every feasible plan must lose at least $d$ against the same bound. The reform wins against **every** existing plan if its additional fixed cost is below $d-a$. No optimal reform or optimal incumbent needs to have been found. A demonstration that the reform improves one badly chosen implementation would yield no such guarantee.

For example, two equally likely calls require opposite settings. A correct setting releases ten trials. The call and an independent disturbance are drawn and retained either way. On the old connection the setting must be fixed without knowing the call, so $d=5$. On the new connection a local switch follows the call except when the disturbance reverses the instruction, one time in ten. The same local switch can also hold a fixed setting, so the common separate-response benchmark can answer correctly on either call. This implementation has $a=1$ and beats every old plan for any extra fixed cost below four bits. The same calculation applies to an agent receiving a signal and to a local agent gaining the authority to act on a signal they already had.

## 4. The stronger conclusions

The identity alone would leave the hard part inside the optimisation. Four further results make predictions about the geometry.

1. [Which demands can be met together?](Conflicts.md) For finite plans the minimum loss equals the least cost of giving up enough demands to break every minimal incompatibility. In the case of separately priced tasks, one arrangement wins weakly at **every** productivity weighting precisely when it can fulfil every bundle the other can fulfil. An arbitrarily large bundle can be the first one that separates them.
2. [Which future uses could reverse the verdict?](Continuations.md) At an interface with bounded additional production the largest lead has an exact formula. If every complete prefix is readable and arbitrarily large finite conditional production is available, winning weakly under every common continuation is equivalent to inclusion of the actual attainable history laws.
3. [What if others can oppose the plan?](Guarantees.md) A guarantee must survive all relevant replies to the same choice. There is an exact extension even when the later apparatus cannot identify the strategy someone chose. A change to incentives can alter the replies themselves.
4. [The sixteen studies](Studies.md) locate the incompatibilities in the earlier results. [A joint experiment](Joint.md) puts truthful evidence, enforceable restraint, voluntary entry and continuity in the same apparatus. The value of each reform depends on which others have already been made.

## 5. How far the unification goes

The balance holds separately at every finite horizon. For a fixed policy the resulting sequence is its profile. A new optimum at each horizon can require a different initial commitment. A long-run claim needs a common admissible programme or a separate existence argument. With continuous menus take suprema and infima and use the same telescoping identity. An arbitrarily small shortfall need not be attained. The finite conflict calculation then needs approximation or additional compactness.

The result determines the price of **specified** differences in consequential power. It does not infer those powers from a passive record, prove that every physically conceivable continuation can be built, select an equilibrium, extend classical grouping through coherent interference, or settle [why this ordering is ethically sufficient](../Common-Surface-r1/Common_surface.md). Two arrangements can tie even if their distributions of control differ. The conditions that would make such a difference productive now have a common mathematical description.

[Which part of the geometry selects lushness?](Assessment.md) compares the universal ordering and a concrete choice of institution under two measures of breadth.

[Reproduce the checks](verify.py) · [Results](checks.txt)
