# When contingent gains eventually win at every order

*Study 26 · [Programme](../Withdrawal-r1/Programme.md) · [Exact test on whole records](Geometry.md) · [Rates and persistent regimes](Rates.md) · [Checks](checks.txt) · [Code](verify.js)*

**A recurring opportunity can justify a continuing cost even when some histories pay the cost forever and never benefit.** What matters is how often the opportunity occurs under the different ways of weighting the *whole* histories and how much further production it restores when it occurs. We can bound the lead at every order with one inequality.

There are three separate questions.

1. At each fixed order, does A eventually win?
2. Does one finite horizon work for every order and every later comparison?
3. Can A eventually repay any bounded initial deficit at every order simultaneously?

The third implies the second and the second implies the first. Neither converse holds. A fixed surplus may settle the comparison without paying a larger debt. A [permanent choice of regime](Rates.md) can defeat the second conclusion even when every fixed order has a strictly positive limiting rate advantage.

## 1. One comparison through time

Fix one present, the complete policies A and B including adaptation, the resources, the resolution and the endpoints. Compare them on the same region at each horizon $n$. Each finite law is a law of retained distinguishable consequences. At $q>0$ use log Hill breadth $H_q(P)=\log_2(\sum_i P_i^q)/(1-q)$ with the Shannon limit at one. Write

$$
M_n=\inf_{0<q<\infty}\left[H_q(A_n)-H_q(B_n)\right].
$$

The endpoint limits are included automatically in this infimum. A positive $M_n$ means strict victory with a common margin. A zero value can still permit strict victory for every finite positive order. A common answer to question 3 is exactly $M_n\to+\infty$. An extra bank of $b$ independent fair bits supplied to B increases its log breadth by $b$ at every order.

[The geometric test](Geometry.md) calculates $M_n$ without selecting any order, for arbitrary finite laws. The following theorem gives a predictive lower bound using the operation of the machinery.

## 2. A sufficient law of accumulation

Suppose the policies retain a common input tape $x$ with law $p_n(x)>0$. Conditional on the tape, their output counts are $2^{a_n(x)}$ and $2^{b_n(x)}$, with equally likely descendants in each case. The counts include displaced work, checking, damage, reserves and any other consequential production. A common tape is a property to establish. It is not permission to move random outcomes onto a tape if physically they were never generated. The input can be correlated over time.

Set $D_n(x)=a_n(x)-b_n(x)$. For each order define the normalised weights

$$
\mu_{n,q}(x)\ \propto\ p_n(x)^q\,2^{(1-q)a_n(x)}.
$$

These are obtained by summing the $q$th powers of A's complete history weights over each tape. The actual input law is still $p_n$. The exact difference is

$$
\Delta_n(q)=\frac{1}{q-1}\log_2\mathbb E_{\mu_{n,q}}2^{(q-1)D_n},
\qquad \Delta_n(1)=\mathbb E_{p_n}D_n.
$$

Indeed the expectation is the ratio of B's power sum to A's. In particular the order used to assess a lead changes the weight of the circumstances in which it arises.

Now identify a sequence of opportunities $E_j$ on the tape. Let $g_j\ge0$ be additional log production when opportunity $j$ occurs and $c_j\ge0$ the cost charged whether it occurs or not. Index opportunities in the order in which their outcomes become known. Assume the following bounds for the actual policies.

- On every tape, $D_n\ge -B_n+\sum_{j\le m(n)}(g_j\mathbf1_{E_j}-c_j)$. The allowance $B_n$ can include installation and obligations still unpaid at the cut. A single extra outcome cannot be charged to two different gains.
- Given the preceding opportunity outcomes, every $\mu_{n,q}$ assigns probability at least $\rho_j$ to $E_j$ on each positive prefix. The lower bounds are common across the tested horizons and orders. They can be zero. Dependence among events is allowed.

Then

$$
\boxed{
M_n\ \ge\ -B_n+
\sum_{j\le m(n)}
\left[-\log_2\!\left(1-\rho_j(1-2^{-g_j})\right)-c_j\right].
}
$$

If the right side eventually stays above zero there is a common horizon. If it tends to infinity, every bounded offset is beaten. The rate per tick can tend to zero. For example, a constant positive contribution at the square-numbered ticks alone pays every fixed debt, with a lower bound proportional to $\lfloor\sqrt n\rfloor$ at bounded $B_n$.

**Proof.** For a fixed law $\mu$, $\log_2\mathbb E_\mu 2^{sD}/s$ is increasing in $s$ by convexity of the log moment function and its value zero at the origin before division. Evaluate the secant at $s=-1$ to lower bound it for $s=q-1>-1$. This step holds the already chosen $\mu_{n,q}$ fixed. The tape bound gives

$$
\Delta_n(q)\ge-B_n-\sum_j c_j-
\log_2\mathbb E_{\mu_{n,q}}\prod_j2^{-g_j\mathbf1_{E_j}} .
$$

The last factor has conditional mean at most $1-\rho_j(1-2^{-g_j})$. Apply this inequality backwards through the product. It holds for every order, proving the bound.

### What the condition costs

A lower bound on ordinary frequency alone is generally insufficient. To check a proposed $\rho_j$, sum A's terminal powers inside the event and its complement given the prefix. A future process expanding only after a failure can change that ratio. When A's input and output factor over independent rounds, all other rounds cancel. The example below derives the exact bound from four calls. The [finite-state result](Rates.md) gives another route when uniform bounds on individual opportunities are poor.

For repeated identical opportunities the displayed contribution is positive precisely when

$$
\rho>\frac{1-2^{-c}}{1-2^{-g}},\qquad g>0.
$$

This is a threshold for the certificate. Failure of the test alone does not prove defeat. It becomes exact in the following family.

## 3. A reserve that can lose forever

A machine receives one of four equiprobable calls each round. Three calls need a fragile connection and one does not. A sound machine has five positions for independent fair trials. On any of the three exposed calls, four positions fail without protection. A bypass restores three of those four at a running cost of one trial on **every** call. Installation also diverts eight trials from a common initial reserve. All calls are retained. The schedules, apparatus, resources and endpoint are common. At each cut the machine has paid the stated costs. There is no further effect of the idle or failed positions.

| Call | Maintain bypass A | Run without it B | A minus B |
|---|---:|---:|---:|
| Each of three exposed calls | 3 | 1 | +2 |
| One unaffected call | 4 | 5 | −1 |

The inputs themselves contribute two bits per round under both policies. Independent rounds and a fixed policy give additive log breadth at each order. On the all-unaffected tape B wins by $8+n$ bits at every horizon. There is no pathwise guarantee.

Under A the ratio of tilted exposed to unaffected mass is $3\cdot 2^{q-1}$. Thus every order gives the exposed calls weight at least $3/5$, attained in the support limit. Use $g=3,c=1,\rho=3/5$. The bound gives

$$
M_n\ge -8+n\log_2(20/19).
$$

It is exact. At order zero A produces $3\cdot 8+16=40$ distinct records per round and B produces $3\cdot2+32=38$. That gives the matching limit from positive orders.

| Comparison | First strict win that persists |
|---|---:|
| Shannon, $-8+1.25n$ | 7 |
| All positive finite orders | 109 |

The common margin at round 108 is about $-0.00794$ bits, so some sufficiently low positive orders still prefer B. At 109 it is $+0.06606$. Both programmes are fixed at the start.

**A family with an exact physical threshold.** Allow an exposed call with ordinary probability $p$ and a sound one otherwise, represented by equiprobable microtickets, all retained. Let A produce $a$ bits on exposure and $a+d$ on sound calls, $d\ge0$. B produces $a-g+c$ and $a+d+c$ respectively. Assume nonnegative feasible whole counts. The exposed share under A is $p/[p+(1-p)2^{(1-q)d}]$. Its minimum is $\rho=p/[p+(1-p)2^d]$. The same bound is again attained at order zero. A can pay every fixed installation cost across all orders exactly when

$$
\frac{p}{1-p}>2^d\frac{1-2^{-c}}{2^{-c}-2^{-g}}
\quad\text{for }0<c<g,\quad 0<p<1.
$$

This is obtained by solving the preceding threshold for the odds. In the four-call machine the boundary is $p=8/11$. Shannon requires only $p>1/3$. At the same $p$, increasing $d$ makes the unaffected histories relatively richer. The extra descendants there can change the verdict despite unchanged physical failure frequency. The microtickets must be real recorded distinctions. Treating biased binary calls as equiprobable subcases without an actual record would change the model.

## 4. Trust can fail and recover repeatedly

[Study 25](../Invariant-Relations-r1/Trust.md) analysed a single detected reversal of the reported condition followed by permanent checking. It also found a selective false programme that can outperform accuracy in a different regime. The following extension tests recovery from recurring failures. It is a specified maintenance protocol, not a new derivation of the behaviour of that study's Bayesian dispatcher.

Keep the fair site inputs and the nine or twenty-five trials of the accurate programme. In the other programme an unchecked low site triggers a false high, producing eight extra trials. The next $k$ rounds use a compulsory inspection circuit, routing correctly but losing one trial per round. The device then returns to unchecked operation. The timer and decisions are deterministic given the recorded sites. Include the same physical provision for the timer in both policies. The comparison assumes no further reset cost or effect on the source.

Let $T_n$ be the number of triggers and $S_n$ the number of low sites, including those during inspection. Every low site either triggers or falls within one of $k$ subsequent rounds. Therefore $T_n\ge S_n/(k+1)$. At most $k$ inspections remain outstanding. For $k>8$ the accurate programme's realised lead satisfies

$$
D_n\ge(k-8)T_n-k\ \ge\ \frac{k-8}{k+1}S_n-k .
$$

Under the accurate reference at every order the low-site probability is at least $1/(1+2^{16})$. Independent rounds under the tilted reference give the theorem directly. For any fixed $k>8$, truthful reporting eventually wins at every positive finite order with a positive common linear margin. The bound is conservative. It charges the full outstanding debt even on tapes with no debt. A trigger on the last round after only high sites still beats accuracy by eight bits.

When $k\le8$, every complete episode earns the false programme at least as many trials as accuracy and a late trigger can earn strictly more. Thus the other programme wins at every finite positive order at each positive horizon. This sharp integer switch prices the downstream cost of detecting an unreliable instruction. It gives no unconditional premium to a label such as honesty.

## 5. Scope

The argument compares complete **recorded** histories in the declared region. It applies to compatible orthogonal quantum records with Born weights. A later coherent recombination can invalidate the use of classical histories. See [the joint test](../Causal-Records-r1/Histories.md). The asymptotic examples assume resources renewed on the stated schedule. At a finite deadline only the accumulated margin to that date is available. The result compares policies and leaves the [ethical sufficiency of the comparison](../Common-Surface-r1/Common_surface.md) open.
