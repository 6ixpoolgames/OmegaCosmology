# What a tie can conceal

*Omega Cosmology · Working result · 23 December 2026 · Developed with Sol*

**Knowing whether a future mistake will still be correctable can generate more possibilities even when the opportunity to correct it occurs equally often.** Two systems can have identical complete history entropy at every date and equal ability to answer a particular question at each date separately. They can differ in what they can do across those dates.

[General comparison of response histories](Response.md) · [Checks](checks.txt) · [Code](verify.py) · [Earlier theorem about whole laws](../Common-Surface-r1/One_bit.md)

## 1. Which ties are settled?

At a common finite end suppose every strict entropy lead wins, strict preferences survive sufficiently small perturbations on the same finite alphabet, and impossible labels do not matter. Suppose also that we can test the rule on descriptions in which one atom can be split by an arbitrarily small positive amount.

If $H(A)=H(B)$ and $A\succ B$, split a positive outcome of B of mass $p$ into $p(1-\epsilon)$ and $p\epsilon$. The gain in entropy is $p h_2(\epsilon)>0$, with $h_2$ binary entropy. Continuity of the strict verdict, comparing with a padded zero at the start, still gives $A\succ B_\epsilon$ for small enough $\epsilon$. Strict entropy priority gives the reverse. The same argument excludes $B\succ A$.

A complete weak order must therefore treat the two as indifferent. With a partial order we have ruled out a strict preference. Indifference and incomparability can still differ. The [preceding theorem](../Common-Surface-r1/One_bit.md) provided assumptions giving the required strict priority. This short argument needs only that conclusion and the perturbation conditions. It needs no premise that the split is itself ethically favourable.

The scope is important.

* The result concerns an order on finite probability laws. It does not establish that two causal structures are interchangeable when the lists of their history probabilities coincide.
* With a restricted set of actual interventions a sufficiently small perturbation need never be available. An extension of the comparison rule to geometrical descriptions is doing work.
* A zero limiting gap between indefinite processes, a crossing of profiles, a tie in a reduced model and equal complete scores at a physical end are different questions. This proof concerns the last one.
* A secondary strict criterion that breaks exact ties while conceding every arbitrarily small entropy lead must give up this continuity wherever the perturbation is allowed.

## 2. A distinction about a future distinction

At one present an apparatus has two possible connections. Three independent fair bits are produced and retained in both arrangements.

* $X$ determines which of two settings can operate the high-output device.
* $G$ determines whether the reading of $X$ will arrive before the final setting is due.
* $R$ supplies an unrelated reading at the same cost.

At the first deadline A sees $G$ and B sees $R$. At the second deadline **both** see $X$ if $G=1$, otherwise a blank. They retain their earlier readings. The output selector has no other access to the source. All readings and wiring states after the source are deterministic. We assume matched time, costs and unused capacity. A physical implementation must count any additional fluctuations or side effects.

Both complete histories have three bits from the arrival of the source onward. They can have identical profiles through every stage of the bare experiment. Even the ability to answer $X$ is identical at each separate deadline. Early, neither signal helps at all. Late, both receive a perfect answer half the time and have to rely on the same prior otherwise. This holds for every one-stage response problem about $X$. A does learn something different about $G$ early. That is the distinction under examination.

Now attach the same equipment to both arrangements. At the first deadline choose one of two modes. The choice binds.

1. Run a device generating three fresh fair bits regardless of the later reading.
2. Keep a larger device available. At the second deadline set it to zero or one. If the setting matches $X$, four fresh fair bits are generated. Otherwise the device stays idle.

A physical comparator can receive the source after the setting is locked. No earlier information leaks back. The four draws are genuinely conditional on operation. If the four bits already existed on a retained input tape either way, this would be a different experiment.

| Conditional production in bits | A | B |
|---|---:|---:|
| Always choose the smaller device | 3 | 3 |
| Always choose the larger device and use the best later setting | 3 | 3 |
| Best feasible response to the early reading | 3.5 | 3 |

When the reading will arrive, A chooses four. When the reading will fail, A takes three instead of a gamble worth two. B's early observation is independent of availability. Either choice, conditional on either early answer, produces three bits on average. There is no lottery over policies. The figures are ceilings over actually specified deterministic rules. One A rule strictly beats every B rule.

The full totals are **6.5 versus 6 bits**, a ratio of $\sqrt 2$ in effective counts. A has no extra underlying chance of receiving the late evidence. It can use the distinction between *will be able to revise* and *will have to proceed blind* before it commits.

This is the structure of an appeal before a deadline. Two procedures can offer review equally often. In one, people can find out whether review will be available while they can still choose a fallback. The example establishes the difference in what they can arrange. It makes no assumption about whose appeal should succeed.

## 3. A sharp law for this geometry

Let $X$ have any finite distribution with largest mass $m$. The pair of early signal $S$ and availability $G$ is independent of $X$. At the second deadline the reading is exact or blank as above. Define the physically conditioned forecast

$$
Q=P(G=1\mid S),\qquad E Q=P(G=1).
$$

Compare A and B with equal mean availability and the same law of $X$. Retain all common source states and charge for the actual implementation. Initially take equal base entropy. A continuation can use a binding early choice and a later answer. Its added conditional history entropy depends on $X$ and the two responses, lies between zero and $b$ bits, and has no other access to private signals or the identity of the system. Both systems have the same finite action menus. The response rules are deterministic. The class permits a direct conditional source for each required amount.

Let $V_A(K)$ denote the largest added entropy attainable by an A response for an announced continuation $K$. Define $V_B$ likewise. The envelope across common continuations is

$$
\boxed{\sup_K[V_A(K)-V_B(K)]
=b(1-m)\max_{0\le s\le1}
\left\{E(Q_A-s)_+-E(Q_B-s)_+\right\}.}
$$

Here $(u)_+=\max(u,0)$. In particular, one family of two-mode devices tests **every** possible lead in this class. A threshold $s$ means the larger device becomes preferable once the chance of receiving the evidence exceeds $s$.

**Proof.** For $b>0$ divide the added entropies by $b$. For each fixed early choice $a$, let $u_a$ be the best production without a reading and $v_a$ the best with a perfect reading. One may ignore a reading, so $v_a\ge u_a$. The blind responder can use the action best for the most likely state of $X$. This recovers at least that state's entire contribution to $v_a$. The rest has total probability $1-m$. Hence $v_a-u_a\le1-m$.

At forecast $q$ the best normalised production is

$$
F(q)=\max_a \{u_a+q(v_a-u_a)\}.
$$

It is piecewise linear and convex. Its slopes lie between zero and $1-m$. Write it as its starting affine function plus terms $c_s(q-s)_+$ at the interior slope changes. Each $c_s$ is the nonnegative jump of slope, and their sum is at most $1-m$. The affine terms cancel in the comparison by equal means. This proves the upper bound, since the maximum on the right is at least zero.

For any $s$ offer one mode with fixed conditional production $b[m+(1-m)s]$. The second produces $b$ exactly when the later answer identifies $X$. Its expected normalised production at $q$ is $m+(1-m)q$. The better mode attains the constant plus $(1-m)(q-s)_+$ after normalisation. This proves sharpness. For $b=0$ both sides vanish.

For ideal finite probability laws, any desired amount of extra entropy can be implemented by whole fair bits and one binary draw with suitable bias for the fractional part. With only a restricted supply of devices the expression remains an upper bound. The example in §2 attains it with integer counts.

### What the law identifies

If B has no forecast beyond the prior $\gamma=P(G=1)$, the maximum occurs at $s=\gamma$. The largest advantage is

$$
\frac{b(1-m)}2 E|Q_A-\gamma|.
$$

In §2 this is $4(1/2)(1/2)/2=1/2$ bit. No other permitted continuation of the same capacity can produce a larger lead. If the first choice can wait until availability is known, both forecasts reduce to the same zero-or-one variable. The advantage vanishes.

Equality under every continuation in this class holds exactly when the distributions of $Q_A$ and $Q_B$ agree, provided $m<1$ and $b>0$. Indeed the right derivative of $E(Q-s)_+$ is $-P(Q>s)$. Equal curves recover the same entire distribution. Dominance of the curve at every threshold gives weak advantage under every continuation, with strict advantage for at least one device if a threshold separates the curves. Crossing curves supply a device in each direction.

The result gives a precise meaning to a difference in the probability of later access **as seen before the decision that needs it**. No probability distribution over future purposes or weighting over deadlines has been specified.

## 4. Where the ethical argument changes

The earlier [one-bit test](../Common-Surface-r1/One_bit.md) asked whether a common addition can reprice a comparison when neither side can affect it. Here the additional mechanism has the same **rule** for both systems but its operation depends on what their responses achieve. The two comparisons are compatible.

The [response result](Response.md) takes the same question through any finite sequence of deadlines. It distinguishes three ways the geometry can change.

* A distinction can branch into alternatives.
* Histories can merge **for a particular later response**. The available records then no longer distinguish them. Their earlier separation remains part of the history.
* A commitment can remove the last route by which a distinction could still affect an outcome, even while a record of it survives elsewhere. Later evidence may restore the distinction for another action while arriving too late for this one.

This requires the probabilities, which records can reach which actions, and when responses become binding. An unlabelled tree of chance forks alone misses the example. No ethical labels need be written onto its nodes. The calculation is classical and uses jointly recordable alternatives. It makes no claim about the physical collapse of a quantum state.

The school contracts in Chapter 4 already distinguish the chance to revise from a result delivered too late. [The earlier tie example](../Ethical-Sufficiency-r1/Ethical_sufficiency.md) showed that identical complete profiles can conceal a difference in instantaneous response. Here even every separate decision problem concerning the target at each single deadline can agree. The remaining difference is how the opportunities fit together across time.

No extra premium has been assigned to corrigibility. The theorem locates where it can generate breadth, bounds what it can buy and exhibits a case in which it buys nothing. If the later device is never available, the unrealised advantage does not enter the completed history as an extra half bit. If the later device already belongs to the physical future, include it from the outset. At an actual terminal tie the theorem supplies no new moral tiebreaker.
