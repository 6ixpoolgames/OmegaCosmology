# Can a lusher world lose the ability to value anything differently?

*Omega Cosmology · research note 50 · 15 December 2026 · Book I §§2, 13–15 · Book II §4*

**Yes for operative ends.** A world can add a new regulator every generation, produce more fresh consequential distinctions each generation, maximise the entire lushness profile and almost surely lose the ability to adopt any other answer to every conflict in its repertoire. The same initial world permits a policy that retains every answer indefinitely.

The example uses neutral inheritance. Nobody needs to disapprove of a rival end. The price of losing a standard is that nobody left can teach it. The benefit comes from the independent choice of whom to learn from.

There is a qualification at the foundation. In the sense of Book I §1, a relay or gas can be a valuer. The world below acquires more dependencies of that kind. The quantity that falls is its ability to change **what its regulators will work to secure**. Whether the second foundation assigns independent standing to that ability is precisely the disputed question.

## 1. A way of measuring the loss without approving an end

Give a regulator $m$ independently testable conflicts between incompatible results. A complete rule is a vector $G$ specifying which result it will protect in each conflict. For conflict $j$ the route to outcome zero is $S_j$. The regulator takes route $S_j\oplus G_j$. Keep exchanging the routes. Its actions change to preserve the result. Change $G_j$ with the facts held fixed and the result changes. The rule also determines which project gets repaired when only one can be saved. The regulator can transmit it to successors. This is the operational test of [note 36](../Revision-of-Ends-r1/Revision_of_ends.md).

For example, a seed bank can use its last plot to maintain a distinct variety or to maximise this year's yield. A route change exchanges the locations of the two crops. A change of standard reverses which crop the bank saves with the locations held fixed. Either standard can guide a succession of different planting and repair decisions.

Every one of the $2^m$ binary rules on the test domain is eligible. The names of the results are interchangeable. Two rules differ exactly when a feasible conflict and correction distinguish them. This identifies ends at the level of these regulators. It makes no claim about experience, a hidden higher purpose or every possible meaning of value.

Two founding workshops carry opposite answers on all $m$ conflicts. In a generation with $n$ workshops, each successor can take its template for each conflict from any one of the $n$ existing workshops. Templates for different conflicts can be combined freely. Two founders can therefore give rise to a rule neither has ever held. With ten conflicts they make 1,024 distinct rules available immediately.

Given a present $x$, let $\mathcal V(x)$ be the set of rules a designated next regulator can actually acquire and enforce under **some available programme**. Changing a programme can change the choice of source. In the basic device it cannot write an answer for which no operative template remains. If $K(x)$ conflicts still have both answers represented,

$$
|\mathcal V(x)|=2^{K(x)} .
$$

More than a count is at stake. The attainable sets are nested along each history. Every lost direction is a formerly feasible way of changing the response to a conflict. Each retained rule can be installed with certainty under the appropriate programme. Retaining both templates also lets the successors keep the option of changing again.

## 2. What actually happens in a generation

Write $n_0=2$ and $n_t\ge2$ for the number of workshops in generation $t$. Supplies and sites for this schedule are the same for both programmes. A source choice sends an order to a particular physical workshop. That workshop fabricates the corresponding module for the new regulator. The order uses its production branch, determines the path of the part and leaves an orthogonal delivery record. The selected part supplies both the correction standard and the working mechanism that can fabricate another one. Even workshops agreeing on the standard occupy different places and do different work when selected. A fault at one source would affect its orders.

The elementary record is which workshop actually did each job. There is no auxiliary lottery. All the other work, including exercising the correction rules under exchanged routes, is determined by these records and the common initial equipment. Each part can be ordered independently. Sources have the capacity to serve the largest possible order. All replacements are installed before the previous cohort retires.

Here are the four possible production records for one conflict and two successors, starting with sources A and B that disagree.

| Sources selected | Both answers remain available |
|---|---|
| AA | No |
| AB | Yes |
| BA | Yes |
| BB | No |

Independent fair orders give two bits. Guaranteeing that both answers survive leaves two records and at most one bit. The fair policy halves the chance of continued disagreement each generation. Once the answers coincide, the four physical production records still exist. Only their ability to settle a different **end** has gone.

For ten conflicts after ten such generations the maximum is 200 bits of history. With probability $(1-2^{-10})^{10}=0.990277\ldots$ just one complete rule remains attainable. Fairly permuting the two sources for each conflict every time instead earns 100 bits and keeps all 1,024 rules available. All past orders and their effects count on both sides.

### Physical boundary

For each finite experiment a source address can be selected on a register of orthogonal paths, recorded and used to route a blank part to a copying interaction. A controlled permutation copies a classical template carried on distinct rails. The template survives use. The equipment can be powered, all calls serialised if necessary and clocks padded to the same deadline. This copies orthogonal alternatives. No ability to copy an unknown quantum state is required. A register of path amplitudes with squared moduli equal to the desired probabilities implements an order law. Conditional draws implement a joint law without retaining an extra random seed. [Quantum Omega's history condition](../Quantum-Omega-r2/Histories.md) requires retained records. Coherent unrecorded alternative routes would need a different calculation.

The **write restriction** is substantial. The only input to a new correction template is a functioning source. Old parts and archives can leave the causal reach of the next stages, for example by taking a separate outgoing path while the operating parts move on. Knowledge of the lost answer does not give a controller a fabrication port. Even allowing it to know all earlier orders leaves the restriction in force. If an archive can restore the part, an actuator can install a different response or a new valuer can arise by another route, include that route. Section 7 allows spontaneous restoration.

This is an existence result for a specified physical network. It grants arbitrary joint laws of the source orders as an upper bound. The maximum itself takes only local independent draws. The other explicit programmes can use coordination before the new orders are settled. All programmes have the same physical menu. There is no extra register whose free randomisation earns further breadth. Unlimited generations require continuing prepared resources. Growth is measured per generation. Keeping the generations of a growing network equally short in physical time would require a further construction.

## 3. The maximum itself causes the loss

In generation $t$ there are $m n_t$ orders, each with $n_{t-1}$ possible sources. The chain rule bounds the complete history entropy through generation $T$ by

$$
B_T=m\sum_{t=1}^T n_t\log_2 n_{t-1}.
$$

Choosing every source independently and uniformly, including conditional on the entire past, attains this bound **at every horizon**. Call its law $U$. No other law of the orders can tie throughout. A missed bit cannot be recovered against $U$ at any later date. This is a single policy from the original present. It already allows for everything the successive generations can build in this apparatus.

One conflict under $U$ follows the neutral [Wright–Fisher inheritance law](https://arxiv.org/pdf/cond-mat/0703478#page=45). The number of successors adopting answer one is binomial with parameters $n_t$ and the previous fraction $X_{t-1}$ holding that answer. The use of neutral drift and the importance of [population growth for persistence of variation](https://dwaxman.com/Papers/InvariantNeutrality.pdf) have precedents in population genetics. The order entropy, price of protection and comparisons below refer to this particular decision problem.

Put $v(x)=x(1-x)$. Then

$$
\mathbb E_U[X_t\mid X_{t-1}]=X_{t-1},\qquad
\mathbb E_U[v(X_t)\mid X_{t-1}]=(1-1/n_t)v(X_{t-1}).
$$

Write $Q_T=\prod_{t=1}^T(1-1/n_t)$ and $a_T=-\log_2 Q_T$. Starting from the two founders, $\mathbb E_U v(X_T)=Q_T/4$. Let $u_T$ be the probability that both answers are still present at $T$. The next section proves

$$
Q_T\le u_T\le 2e^3 Q_T .
$$

Therefore loss of every contested direction occurs almost surely for finite $m$ **exactly when** $\sum_t1/n_t$ diverges. When the sum converges, all directions have a positive chance of remaining available together forever. The conflicts are independent under $U$.

* With two workshops throughout, $u_T=Q_T=2^{-T}$.
* With one more workshop each generation, $n_t=t+2$ and $Q_T=2/(T+2)$. Fresh bits per generation grow strictly as $m(t+2)\log_2(t+1)$. Yet the number of conflicts for which a different answer remains available falls to zero almost surely.
* With the population doubling each generation, $Q_\infty=\prod_{j=2}^\infty(1-2^{-j})\simeq0.5776$. For one conflict this is a lower bound on the chance of indefinite disagreement.

**From which present?** In the symmetric model a designated successor's rule has all $m$ bits of entropy seen from the founders, in every generation after the first. When fixation is certain, every final rule has probability $2^{-m}$. After fixation the next rule has zero entropy conditional on the present, and no available order policy can change it. An observer at the start can be maximally uncertain about which compulsory standard later observers will face.

The contrast survives a change of symmetry. Make one workshop transmit answer zero permanently on each conflict. It cannot be replaced. Everyone else can still order from any workshop, and independent uniform orders again maximise the full history law. Now the only eventual winner in the divergent case is the protected rule. Even the uncertainty from the original present about the rule of a late successor tends to zero. Section 4 shows that the probability of keeping both answers is unchanged. At every finite date routes of positive probability still preserve both. An asymptotic result is different from removing every such route at a predetermined date.

## 4. Why more workshops need not save the alternatives

A bound on mean variation alone would be insufficient. One dissenter in a large population can have very little weight and still be able to teach a whole new generation. We need a bound on the probability of any remaining source.

The lower bound follows from $v(x)\le\mathbf 1_{0<x<1}/4$. For the upper bound trace the sources of one conflict backwards from all $n_T$ workshops. Let $A_j$ be the number of distinct workshops in generation $j$ reached by that tracing. At the founders $A_0-1$ is exactly the indicator of both answers surviving.

If there are $k$ lines picking among $n=n_j$ prior workshops, the mean number of distinct sources is $n[1-(1-1/n)^k]$ by summing occupancy probabilities. Put $y=k-1$. Subtracting one gives

$$
\sum_{i=1}^y(1-1/n)^i
\le \min\left\{(1-1/n)y,\ \frac{y}{1+y/(2n)}\right\}.
$$

For the second bound majorise the sum by $\int_0^y e^{-z/n}\,dz$ and use $1-e^{-x}\le x/(1+x/2)$. The latter follows by comparing derivatives. The rational bound is concave. With $b_j=\mathbb E(A_j-1)$ Jensen gives both

$$
b_j\le(1-1/n_j)b_{j+1},\qquad
1/b_j\ge 1/b_{j+1}+1/(2n_j).
$$

If $\sum_{j=0}^{T-1}1/n_j\ge1$, choose the shortest final block $j=k,\ldots,T-1$ with sum at least one. Its sum is at most $3/2$. The reciprocal bound gives $b_k\le2$. The first bound gives $u_T=b_0\le2\prod_{j=0}^{k-1}(1-1/n_j)$. The full product over $0,\ldots,T-1$ is at most $Q_T$ since $n_0=2$. The omitted final block has product at least $e^{-3}$ by $\ln(1-x)\ge-2x$ for $0\le x\le1/2$. If the entire sum is less than one the same comparison gives $Q_T\ge e^{-2}$ and the bound is immediate.

With a permanent workshop included, one line in the backwards construction reaches that same workshop with certainty. The rest select independently and uniformly. This is the same distribution of **the number of distinct sources** as before. Fixing the first of $k$ uniform choices to any named source cannot change that number's distribution by symmetry. Since the permanent line is always included, the probability that the second founder also contributes is still $u_T$.

## 5. How cheaply can every end be kept available?

Use the symmetric model and one conflict. Compare any order law $P$ through $T$ with $U$. The loss in bits against the uniform law is exactly the relative entropy $D_{\rm KL}(P\Vert U)$, with logarithms to base two. If $P$ guarantees both answers remain, it is supported on at most fraction $u_T$ of all order words. Its loss is therefore at least $-\log_2 u_T\ge a_T-\log_2(2e^3)$.

One policy, independent of the deadline, comes within a constant of the lower bound. At fraction $x$ with both answers live, give each complete order vector its uniform probability multiplied by

$$
\frac{v(x')}{(1-1/n_t)v(x)},
$$

where $x'$ is the resulting fraction of answer one. These probabilities sum to one by the variation identity. They give zero weight to losing the last example of either answer. No separate draw of a protected individual is needed. A joint order sampler can use successive conditional probabilities and act on the orders themselves.

The likelihood ratio over a history telescopes to $4v(X_T)/Q_T\le 1/Q_T$. Taking the mean of its logarithm shows that this one policy loses at most $a_T$ bits through **every** horizon. Apply it independently on $m$ conflicts to preserve all of them. Since $U$ gives probability $u_T^m$ to that event, no coordination between conflicts can reduce the necessary leading cost.

| Workshops | Cumulative cost of retaining one contested direction |
|---|---|
| Two throughout | Exactly $T$ bits |
| $n_t=t+2$ | $\log_2((T+2)/2)+O(1)$ bits |
| Double each generation | Bounded for all time |

In the growing linear case the price is asymptotically one bit per population doubling in cumulative leading order. With 256 workshops after 254 generations, one conflict has generated about 239,160 bits under $U$. The probability both answers survive is 1.1613%. The explicit preserving policy has given up **6.5981 bits in total**, against a lower bound of 6.4282.

For any order law giving probability $s_T$ to continued disagreement, group just by this fact. With $h_2$ binary entropy,

$$
D_{\rm KL}(P\Vert U)\ge s_T\log_2(1/u_T)-h_2(s_T).
$$

Thus if $a_T\to\infty$, a policy within $o(a_T)$ bits of the maximum loses the ability to revise almost surely. A small *relative* error in total breadth can still allow perfect protection. The distinction is important for [the test of graceful failure](../Graceful-Failure-r1/Graceful_failure.md).

## 6. Let disagreement generate something no agreement can

Keeping a rival end can open lines of work unavailable to a homogeneous population. Give that case its return. On one conflict let $\tau$ be the generation that first ends disagreement. While both projects are available at the start of generation $t$, their interaction enables additional work worth $g_t\ge0$ fresh conditional bits. For example, a joint test requiring both working designs may commission a new production route. A test enabled before the last order still earns its return. Charge the full net physical difference, including what the same equipment could do after agreement. In this experiment those work records have the specified entropy, do not change the inheritance menu and introduce no other production difference.

Let $G_T=\sum_{t=1}^T g_t$. The unaugmented one-conflict maximum is $B_T$ as in §3. For any policy, let $P$ be its marginal law on orders. Then

$$
H_\pi(T)-B_T\le \mathbb E_P G_{\min(\tau,T)}-D_{\rm KL}(P\Vert U).
$$

This inequality permits feedback from earlier additional work. Conditional order entropy given all previous work is at most the entropy given just the earlier orders. Equality holds when the order law does not use the additional work.

### How much generativity flips the answer?

Suppose $a_T\to\infty$, $G_T/a_T\to\gamma<\infty$ and write $s=\Pr_\pi(\tau=\infty)$. Then

$$
\boxed{\limsup_{T\to\infty}\frac{H_\pi(T)-B_T}{a_T}
\le(\gamma-1)s .}
$$

On histories with finite $\tau$ the scaled benefit vanishes. On surviving histories it tends to $\gamma$. The ratio is uniformly bounded for large $T$ since $G_T$ is nondecreasing. The entropy cost follows from §5 and $s_T\downarrow s$.

The bound is attained at $s=0$ by the original independent draws, and at $s=1$ by the preserving policy. Thus for $\gamma<1$ any fixed programme with positive probability of indefinite disagreement eventually loses by an unbounded margin to the independent course. For $\gamma>1$ every fixed programme with $s<1$ eventually loses by an unbounded margin to the preserving course. At $\gamma=1$ the leading comparison alone cannot decide. If $G_T/a_T\to\infty$, dividing by $G_T$ instead gives the same preservation verdict.

With two workshops, an extra half bit per generation while both answers are live still permits loss to win. With the population growing by one each generation, **any fixed positive net additional rate** while both answers are live eventually pays for protection. Persistent work from a discovery after disagreement has ended would require including that tail as well.

### If the deadline is known

For the unrestricted menu of order laws the exact maximum through $T$ is

$$
B_T+\log_2\mathbb E_U[2^{G_{\min(\tau,T)}}].
$$

Give each order history probability proportional to its uniform probability times that exponential. Subtracting relative entropy against the resulting law proves optimality. It is implementable by conditional sampling with knowledge of the horizon. It need not be one programme for all horizons.

For two workshops earning exactly one additional bit per live generation the expectation is $T+1$. The optimum for that cutoff leaves probability $1/(T+1)$ that both answers are still represented at $T$. This boundary example cautions against identifying a series of horizon-specific optima with the long-run law of a fixed programme.

## 7. Can the lost priority come back?

A permanent inability to innovate is a strong restriction. Remove it in two ways.

**Fixed error.** With two successors, let every transmitted answer flip independently with probability $e\in(0,1/2)$ after orders. Retain the error records. Their conditional entropy is the same under every policy. Independent uniform orders still maximise. From agreement the chance to regain disagreement in one generation is $r=2e(1-e)$. From disagreement the next two answers are independent fair bits. The probability of disagreement obeys $s_{t+1}=r+(1/2-r)s_t$, so it tends to $r/(1/2+r)>0$. No answer stays lost permanently. For a population of fixed finite size, any persistent positive lower bound on restoring the alternative per opportunity likewise defeats permanent closure.

**Improving copying fidelity.** Return to $n_t=t+2$. At transmission $t$, a fixed device makes $2t+1$ copies per answer, each with the same independent error $0<e<1/2$, and installs the majority. No controller has a separate write port or access to intermediate copies before installation. This costs extra equipment, copying time and records. Give it to every programme. Retain each error and the orders, and discard no entropy when taking the majority. The common fresh error contribution is $m n_t(2t+1)h_2(e)$ that generation. The order maximum is unchanged.

With $\rho=2\sqrt{e(1-e)}<1$ the probability of a mistaken majority is at most $\rho^{2t+1}$. Indeed each error pattern in the upper half of the binomial sum has probability at most $[e(1-e)]^{(2t+1)/2}$ and there are at most $2^{2t+1}$ patterns. Consequently

$$
R_T=m\sum_{t>T}(t+2)\rho^{2t+1}\ \longrightarrow\ 0.
$$

All finite priorities have positive probability of reappearing at any finite date. Yet starting from agreement at $T$, **even granting any future order policy**, the probability of ever restoring a different operative answer is at most $R_T$. The first restoration requires a mistaken majority somewhere. With ten conflicts and a per-copy error of 0.1 the bound after generation 20 is about $1.07\times10^{-7}$.

Only finitely many majority errors occur almost surely, since their expected total is finite. Under the maximum-entropy law the order draws and error records are independent. Past the last majority error, the same backwards argument forces eventual agreement almost surely from any remaining finite population. The physical support of alternatives has survived at every finite date. Reliable access to them can vanish.

This accuracy improvement was specified as a common feature of the copier. It was not inferred from a law requiring technology to improve. If a controller can deliberately use a raw erroneous copy as a new standard, or teach the apparatus to invent one, the ceiling no longer follows.

## 8. What would invalidate the ethical conclusion?

**Take away the physical distinction between sources.** If only the answers arrive and nothing else depends on the supplier, the four records after agreement were fictitious. In the two-workshop example agreement would then produce no further breadth. Keeping both answers by a fair permutation would still earn a bit every generation. In fact the argument of §6 now prices agreement at zero and makes continued disagreement necessary for maximising the rate. The location and consequences of the production work are essential.

**Give the successors a further means of authorship.** If every mature workshop can revise its standards from scratch on the same terms, extinction of a template is no longer loss of a value option. The model concerns worlds where which ends can be generated depends on physical inheritance. It tests the sufficiency of the measure even there. It gives no estimate of the actual creative powers of our descendants.

**Change the claim about value.** This result separates three objects.

1. The breadth of the full physical record can grow at its maximum.
2. The breadth of the final winner as seen from the founders can remain at its maximum too.
3. The set of standards that can still be installed from a later present can shrink to a singleton.

The second foundation still has bearers. Their dependence, correction, learning of methods and manufacture of successors continue. Their ability to choose differently about what counts as success can be gone. A requirement to protect that ability is content-neutral across the standards in this test. It nevertheless privileges a kind of relation.

This is a counterexample to a proposed implication from maximum lushness to preserving the space of operative ends. To overturn the larger thesis of Book I by the book's own criterion requires the independent reason to prefer the smaller complete history in this case. Neither the inheritance calculation nor a dislike of the winning end can supply it.

[Verification code](verify.py) · [Numerical results](checks.txt). The script enumerates 44,736 small histories, checks the protection law, independently propagates the neutral and permanent-copy populations, checks the return calculation by counting histories and tests the majority-error bounds. The proofs cover the asymptotic claims.
