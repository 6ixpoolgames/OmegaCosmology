# What would it mean for lushness to fail gracefully?

*Omega Cosmology · research note 47 · 15 December 2026 · Omega Decision Theory and Gradient Ethics*

**A small error in bits guarantees a small error in bits. For it to guarantee that the game can continue, we have to establish a relation between the two in the available physics.** This note gives two ways of doing that and a family of games in which even the direction of the relation is reversed.

[Note 46](../When-Play-Ends-r1/When_play_ends.md) gives the finite-capacity counterexample. Book I §13 supplies the thesis being tested. A unique way of counting breadth can still be an insufficient way of ordering value.

## 1. A test an optimiser can fail

Fix a common present, the physical records and the feasible policies $\Pi$. Let $S_n$ denote the event that play remains possible through horizon $n$. Admit every genuine successor or route back. Permanent closure is absorbing, so $S_n$ decreases and $s_\pi=\lim_n P_\pi(S_n)$ is the chance of indefinite continuation. For this analysis the event is determined by the stated record. In an application one must justify the event and what an observer can infer about it.

For a finite horizon let $H^*=\sup_\pi H_\pi$ and define

$$
m(u)=H^*-\sup_{\pi:P_\pi(S_n)\le u}H_\pi .
$$

This is the lead of the best programme over the best programme with survival at most $u$. If the latter class is empty the margin is infinite. An optimiser within $\eta$ bits of a proxy that differs from true breadth by at most $\epsilon$ bits **uniformly over the feasible policies** has breadth shortfall at most $2\epsilon+\eta$. Apply the error bound to its choice and to arbitrarily good true competitors. Consequently,

$$
m(u)>2\epsilon+\eta\quad\Longrightarrow\quad
P_{\rm chosen}(S_n)>u .
$$

The factor two is attainable by moving the two scores in opposite directions. Average error on ordinary behaviour cannot substitute for a bound on the programmes the optimiser can reach. The same reasoning applies to rates when those limits exist, with every quantity in bits per unit time. The protection fails at zero margin even for a perfect metric implementation. If the metric itself omits a reason for caring, there is no automatic numerical bound on that omission.

The event is a diagnostic supplied by the proposed foundation. It has earned no separate points in the objective. A rule that simply excludes the lower-survival policies makes a further decision.

## 2. A guarantee from accessible alternatives

Let $P$ be an optimal complete history law and $Q$ an executable alternative that guarantees play. At a fixed horizon set $D=H(P)-H(Q)$. Assume for each sufficiently small $\lambda>0$ a physically available course attains at least

$$
H((1-\lambda)P+\lambda Q)-c\lambda-o(\lambda)
$$

bits. Here the mixture is a mathematical benchmark. The premise requires an actual implementation after counting its effects. For an attainable convex family of laws on one record, $c=0$ suffices. A fixed setup loss for any positive $\lambda$ is a different regime.

Write $s=P(S_n)$. The entropy of the mixture exceeds the weighted mean entropy of its components by the information its history carries about the component label. Just asking whether play continues already reveals

$$
J_\lambda(s)=h_2(s+\lambda(1-s))-(1-\lambda)h_2(s)
$$

bits about that label. Thus optimality implies $J_\lambda(s)\le\lambda(D+c)+o(\lambda)$. At zero the right derivative of $J_\lambda(s)$ is $\log_2(1/s)$, infinite for $s=0$. It follows that

$$
\boxed{s\ge 2^{-(D+c)}.}
$$

When guaranteeing play gives up 0.01 bits and the mixture costs nothing at the margin, an exact optimiser preserves at least 99.309% probability of play. One bit gives 50%. The constant is sharp. In a freely adjustable recorded split with disjoint continuing and closing histories, the optimal mass of the continuing class is its effective count divided by the sum of the two counts. The cost of requiring it is exactly the negative logarithm of that mass.

For a policy within $\eta$ bits of optimality and an implementation bound with no remainder at each $\lambda$ in a range $\Lambda$, the corresponding test is

$$
\eta\ge\sup_{\lambda\in\Lambda}
[J_\lambda(s)-\lambda(D+c)].
$$

Here $D$ is the candidate's actual lead over the continuing alternative. In particular, if $s=0$ and all weights are available, the right side is $\log_2(1+2^{-(D+c)})$. One cannot divide a fixed optimisation error by a vanishing mixing probability and discard it.

### One programme for the whole future

The same survival floor holds for fixed policies under the volume comparison when the lead $D$ has a finite limit and the physical mixture premise holds in the limit. For each $\lambda$ require one fixed alternative for all horizons, and an actual limiting entropy difference from $P$ to which the comparison applies. First let the horizon grow with $\lambda$ fixed, then take the derivative. This avoids switching to a different optimum every year.

There is also a diagnostic for the cheap-mixture premise. In note 46's 100-position example with the tiny lead, the marginal cost constant would have to be at least $\log_2 100-0.000002899\ldots$, about 6.644 bits per unit of mixture weight. Splitting histories according to a fair draw that was already counted can select which course to follow without providing the entropy gain of the benchmark mixture. The ability to name both programmes does not make their convex mixture accessible.

## 3. A guarantee from physical capacity

Let $C_n$ be the logarithm of the number of possible complete records through $n$ under the admitted alternatives, at the same resolution. Assume $C_n\to\infty$. Suppose that after permanent closure the remaining record is determined. For any fixed policy and any earlier horizon $m$,

$$
H_\pi(n)\le H_\pi(m)+P_\pi(S_m) C_n,\qquad n>m.
$$

Condition on the entire prefix. Closed prefixes add no entropy. Each other prefix can add at most $C_n$ bits. Divide by $C_n$, let $n$ grow first and then $m$. Hence

$$
\boxed{\limsup_n H_\pi(n)/C_n\le s_\pi.}
$$

A durable policy using nearly all the physical record capacity can therefore protect play through the ordinary breadth comparison. If an executable policy uses at least 99% asymptotically and another policy matches it up to $o(C_n)$ or does better, the latter must permit indefinite play with probability at least 99%. A bound on the number of possible histories can be very loose. The issue is how much of it an actual policy fills.

If prefixes already closed by any fixed $m$ can still add up to a fraction $\beta<1$ of capacity asymptotically, the bound becomes $\beta+(1-\beta)s_\pi$. This follows by conditioning on the same prefixes. It allows background activity. If the fraction reaches one, this particular guarantee disappears. The algebra cannot settle whether apparently residual activity is itself a continuation of the game.

Note 46 fills roughly $n$ bits per $n$ rounds. Its admissible records include histories sustaining $K$ bits per round after filling the ring. A fixed positive probability of doing so need not be large. The estimate is consistent with the surviving fraction $1/K$.

## 4. When a high fraction of the feasible optimum forces low survival

Compare a different physical budget. Begin with one active site, $Z_0=1$. Each active parent has two labelled child positions. Any subset can be activated. The only fresh records are the actual occupation flags. Empty histories stay empty. Impose only

$$
\mathbb E Z_j\le1\quad\text{at every generation}.
$$

Allow arbitrary joint laws of the flags, with dependence on the entire past. A controller may redistribute production between sites and histories. This is an expected work budget. It permits up to $2^j$ actual sites in generation $j$. It is a relaxation of critical local reproduction and does not assert this supply in nature.

**The sharp maximum asymptotic number of bits per generation at survival $s$ is**

$$
\boxed{F(s)=s+(2-s)h_2\!\left(\frac{1-s}{2-s}\right).}
$$

It falls strictly from two to one. For example, 99% of the achievable maximum requires survival of **at most 22.18%**. This runs in the opposite direction from §3. The difference is the gap between the feasible optimum in expectation and the capacity available on rare individual histories.

### The optimiser

At each active parent generate two independent fair occupation bits. Expected population remains one. The conditional entropy of each of the two child flags reaches the one-bit maximum. No policy with this mean budget can exceed $2n$ bits through generation $n$. A missed bit at any earlier generation cannot be recovered against this rule, because no generation has more than two bits available in expectation. Every different law has a persistent strict deficit once it differs.

The chance $s_n$ of reaching generation $n$ from one parent satisfies

$$
s_0=1,\qquad s_{n+1}=1-(1-s_n/2)^2=s_n-s_n^2/4 .
$$

Thus $s_n\to0$. The controller that maximises every horizon also ends the game almost surely. At 1,000 generations survival is about 0.396%. At the same time, one uniformly chosen child per active parent ensures survival and earns one bit per generation. Every difference concerns who can generate the next generation. There is no additional noise source to remove from the account.

### The upper bound, including adaptive policies

Write $s_n=P(Z_n>0)$ and $B=\mathbb E\sum_{j=0}^{n-1}Z_j\le n$. In each surviving tree mark the first surviving path in a fixed ordering. This marking is determined by the complete history through $n$.

Assign comparison probabilities to the marked trees by first drawing a flag with probability $s_n$. On a positive flag choose a fair left or right step in each generation of a distinguished line and force that child to exist. On a negative flag force no path. Draw all remaining occupation flags independently with probability $p$ of activation. Actual trees use the positive flag exactly on survival, with their canonical path. The comparison law is allowed to place mass on additional marked trees. By nonnegativity of relative entropy, the expected negative logarithm of its probability on the actual records bounds the actual entropy above.

The expected number of marked steps is $ns_n$. The expected numbers of unforced occupied and empty positions are $B-1+\mathbb E Z_n-ns_n$ and $B+1-\mathbb E Z_n$. The root accounts for the one. Therefore for $0<p\le1/2$,

$$
\begin{aligned}
H_n &\le h_2(s_n)+ns_n-B\log_2[p(1-p)]+ns_n\log_2p\\
&\quad +(1-\mathbb E Z_n)\log_2[p/(1-p)]\\
&\le h_2(s_n)+n\{s_n-(1-s_n)\log_2p-\log_2(1-p)\}.
\end{aligned}
$$

Set $p=(1-s_n)/(2-s_n)$, taking the endpoint by continuity. This proves $H_n\le h_2(s_n)+nF(s_n)$, and hence the stated upper rate. The derivative for $0<s<1$ is $\log_2[2(1-s)/(2-s)]<0$.

### Attainment without a second record of the path

For $0<s\le1$ close in the first generation with probability $1-s$, otherwise choose one child fairly. After survival, from $k$ parents give a particular next vector with $m\ge1$ occupied children probability

$$
\frac{m}{2k}p^{m-1}(1-p)^{2k-m},\qquad p=\frac{1-s}{2-s}.
$$

Give the empty vector probability zero. This is a direct law on child flags. For the calculation one can equivalently choose a distinguished child position uniformly and fill the others with probability $p$. The distinguished position is not an extra physical record.

The conditional mean next population is $1+(2k-1)p$. Starting from one, its mean on surviving histories rises to $1/s$. Hence the unconditional budget is respected and survival is exactly $s$.

The conditional entropy of the unmarked next vector at $k$ is

$$
\log_2(2k)+(2k-1)h_2(p)-\mathbb E[\log_2 Z_{j+1}\mid Z_j=k].
$$

Subtract the last term because every occupied child is equally likely to be the auxiliary distinguished one given the vector. The logarithms telescope over generations. The endpoint contribution is bounded in expectation by $\log_2(1/s)$. Dividing by the number of generations and weighting by the initial survival probability gives $s+(2-s)h_2(p)$. The zero-survival endpoint is the unconstrained optimum above.

This attainment argument uses the full allowed class of joint laws. A local controller with no common communication before the next generation need not implement the intermediate points. The two endpoint policies require only local operations.

## 5. What survives of the stack?

The mathematical derivation of breadth, the physical identification of alternatives, and the ethical claim that the ordering exhausts what matters carry separate burdens.

* If the proposed class of worlds forces a margin of the kind in §§1–3, the comparison itself can protect continued play. The scope and error budget of that claim can be stated.
* If an optimizer can use the mechanisms of §4 or note 46, small breadth error gives no general protection. In some hands increasingly accurate optimisation rules out high survival.
* If continued caring has independent standing even when whole-field breadth favours losing it, a decision rule can protect that standing explicitly. That is a substantive amendment to the scalar thesis. The earlier work on physical alternatives and bounded judgement remains usable.

The strongest question for our physics is whether **concentrating productive capacity on a decreasing fraction of histories can preserve the full expected growth of future distinctions**. Answer it with an actual resource and dependence bound, including background dynamics and replacement routes. Merely declaring the game infinite supplies no such bound.

[Verification code](verify.py) · [Numerical checks](checks.txt). The script checks probability grids, 1,875 finite tree profiles, 80 normalisations and entropy identities for the unmarked transition law, and long-run rate bounds. The general results follow from the proofs.
