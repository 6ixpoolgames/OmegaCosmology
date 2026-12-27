# Proofs · When production changes the conditions for replacement

[Research note 56](Endogenous_pressure.md) · [Exact checks](verify.py) · [Output](checks.txt)

## 1. The apparatus and what changes

Use the line of [note 55](../Strong-Prototeleology-r1/Proofs.md). There are $T\ge16$ rounds, $T+1$ stations, $B=T(T+1)$ station-rounds per line. Each occupied line starts with one workshop at the left. It can convert the next station on its right. The new workshop operates from the next round and can convert the next station in turn. One round permits at most one conversion per line. Depth d permits at most d such conversions. There is no transmitting founder on an unoccupied line.

Each station emits two equal pulses. The first direction is fair. The second goes to the opposite port with probability p in ordinary production, u at a working workshop and v at either site during conversion. Fresh draws are independent conditional on modes. Here $p=1/16,u=1/2,v=1/64$. Every link records a fair command every round. The **inherited** rule with limit d builds on positive boundary commands until its limit is reached. The **full scheduling menu** can instead decide whether to build before each round's fresh pulses. It can use the earlier record and the common randomisers. This larger menu is used for the strongest rivals, the optimisation theorem and the test of what the current environment demands.

There are $2K$ physical places for lines. Every place runs throughout, with ordinary production wherever unoccupied. All lines retire at each handover. Let N be occupied places and M be connected requests, including any lingering connections of vacant lines. At the start $N=M=K$. Each connected line needs one storage position for its two-port charger. There are K positions. A uniform sample of K of the M requests gets storage. The lottery is independent of production and unknown until it ends. An unserved pair discharges before firing. Service preserves each occupied port's earlier charge. Excess energy and unused pulses go to recorded dumps. A request is for a line, so both ports share its status.

As in note 55, two different station-rounds from the same line are sampled uniformly in order after production. The first pair charges the ports, up to one unit each. The second fires them. Each port reaching two units starts one transmission, up to two per parent. Coupled firing pulses always start one. Split firing pulses start none without storage, one with storage if the earlier pair stayed together, and two with storage if the earlier pair split.

If R is the total number of splits on a line, define

$$
q=E[R]/B,\qquad z=E[R(R-1)]/[B(B-1)],\qquad w=z/q.
$$

Here q is the probability of a split on firing, z the probability of a split on both draws and w the conditional probability the charging pair split given that the firing pair split. The formulas hold under adaptive timing. The selected pair of addresses is statistically independent of the entire production record.

A served parent starts $1+\operatorname{Bernoulli}(z)$ copies. An unserved parent starts $\operatorname{Bernoulli}(1-q)$. If $x=M/K-1$ denotes excess requests per storage position, a requester is served with probability $1/(1+x)$. Its mean number of starts before population clipping is

$$
\boxed{\displaystyle m(x)=1-q+\frac{q+z}{1+x}=1+\frac{q(w-x)}{1+x}.}
$$

The criterion for mean replacement is exactly $w\ge x$. This term concerns the conditional mean of starts for one parent in the present environment. Finite survival after a policy change is a separate test in §5.

If the number of starts exceeds $2K$, accept up to that limit in a fixed order independent of any fresh copying errors. Draw a full random permutation of the $2K$ places each season to implement all service lotteries by restriction. Likewise supply the assignment permutations and copying-error records in all comparisons, even where unused. An occupied line can run at most once a season. Clock, drive, ordinary production, commissioning costs, available materials and auxiliary records are common. Idle supplies remain accounted for. There is no extra dispersal, pooling of starts, advance information about service, immigration, or new unrecorded random source. The physical premise is competition for storage under blind allocation. Its justification in a particular material system would have to be tested.

### History accounting

Let W sum the workshop counts at the start of the rounds of one line, D be its actual conversions and $h_2$ be binary entropy in bits. Put

$$
a=u-p=7/16,\quad b=u+p-2v=17/32,\quad
g=h_2(u)-h_2(p),\quad c=h_2(u)+h_2(p)-2h_2(v).
$$

Relative to the common ordinary output, the gain in joint entropy J and the change in expected split count are

$$
J=gE W-cE D,\qquad B(q-p)=aE W-bE D.
$$

The two outputs in a conversion would otherwise have come from one workshop and one ordinary station. Apply the entropy chain rule in production order. The population in the next season is determined by the records counted so far. The total log lushness above the common baseline is exactly the expected sum of J over occupied line-seasons. The claims about J require the direct production law. Giving every operation a retained seven-bit random ticket, as in note 55, preserves the reproduction results while cancelling the J differences.

## 2. The pressure created by reproduction

With immediate release of vacant places $M=N$ and $K\le N\le 2K$. Every protected parent leaves at least one copy. If all use one rule, conditional on $N=K+D'$ the next excess count before clipping has the law

$$
D'_{\rm next}=\operatorname{Binomial}(D',1-q)+\operatorname{Binomial}(K,z),
$$

with independent terms. For a mixture, bars below are arithmetic averages across parents. The conditional mean of the next load before clipping is

$$
(1-\bar q)x+\bar z .
$$

In the deterministic population recursion this value lies between x and $\bar z/\bar q$. From $x_0=0$ a single rule gives $x_s=w[1-(1-q)^s]$. Its descendants create the very level of demand at which its own mean reproduction becomes one. A rule with smaller w falls short there. The same replacement ordering holds for any common service probability that falls continuously from one through the relevant thresholds, with a different relation between numbers and service.

For a fixed finite menu, faithful copying and an initially represented competitor with the highest w, write that value as $w_{\max}$. From $x_0=0$ the deterministic recursion stays in $[0,w_{\max}]$. The best type's mass in units of K grows each step by a factor at least $1+q_{\rm best}(w_{\max}-x)/(1+w_{\max})$. Its mass is bounded by two. Summing log growth forces $x\to w_{\max}$. Any fixed type with smaller w eventually declines geometrically. This is the deterministic frequency limit, obtained for fixed times by scaling the counts and using the variance bound below. Taking time to infinity first in a finite population is a different claim. Finite populations with ongoing edits are treated next.

### Finite population estimates

Condition on all inherited types and information available before production. In the population bounds each line can adapt to its own unfolding history and all previous seasons. Common plans and randomisers can be conditioned on first. There is no exchange of current private production records between lines before handover in these estimates.

For a parent's raw output Y take either the child count or the sum of nonnegative child weights bounded by one per child. Conditional on the service assignment, parents act independently. Protected output stochastically dominates unprotected output, also with independent edits of the same parental type on the children. The protected indicators from sampling without replacement have nonpositive pairwise covariance. Hence the variance of the sum is at most the sum of individual variances, at most N and also at most twice the expected sum. These use $0\le Y\le2$.

For exponential bounds we also use that the expectation of the product of the conditional exponential moments is at most the product of their expectations. For a positive exponent each factor is a nonnegative constant plus a nonnegative multiple of the protected indicator. Expand the product. The probability a specified subset is protected is at most the product of its marginal probabilities by sampling without replacement. For a negative exponent use the unprotected indicators instead. In particular a count sum exceeding its mean by r has probability at most $\exp[-r^2/(2N)]$. For one summand the log moment generating function centred at the mean has value and derivative zero at zero and second derivative at most one, the variance bound on $[0,2]$ under exponential reweighting. Multiply and minimise over the exponent.

For any class with $w\le W_0$ and $q\ge1/16$, the positive part of the next load above $W_0$ has conditional second moment at most

$$
(15/16)^2(x-W_0)_+^2+2/K.
$$

Indeed, replace the excess of the conditional mean by its positive part before adding centred noise and squaring. Clipping only helps. From zero initial pressure and $K=10^8$ the root mean square of $(x-W_0)_+$ is at most $e=0.00041$ at every time. Even the latest possible D conversions give $W\ge T+D(D-1)/2$. Thus $aW-bD\ge aT-5/8>0$, which gives the lower bound on q. The fair types have $w\le0.1722$ and every depth-two schedule has $w<0.131$ by §6.

## 3. From dormant founders to recurring pressure

Set $T=16$, $K=10^8$. All K founders start with limit zero. On copying, each accepted child changes the limit up or down one with probability 0.01 each. An outward step at either endpoint stays there. Write P for this reflected transition matrix. Each line uses the inherited fair command rule. Let $V_t$ be the sum of these numerical weights over the population divided by K. The entries in order from depth 0 to 16 are the following integers divided by $10^8$.

~~~text
203145 549047 1607962 4102978 8828662 16288014
26321361 38043215 50186575 61621070 71676021 80121020
86965823 92293843 96193422 98742184 100000000
~~~

The weights are a proof device. Neither service, production nor inheritance uses them. They were found by balancing the worst expected weighted growth for all loads. Only the following inequalities are needed. With A the weight vector, $\alpha=0.145$ and $h=0.1696$,

$$
\log\left(m_i(x)(P A)_i/A_i\right)\ge\alpha(h-x),\quad
0\le x\le1,\quad i=0,\ldots,16 .
$$

Logs in this population argument are natural. The checker enumerates all 65,536 boundary command words. Given the modes it computes $E R$ and $E[R(R-1)]$ with exact arithmetic. The log on the left is convex in x, since its derivative is

$$
-\frac{q_i+z_i}{(1+x)((1-q_i)(1+x)+q_i+z_i)}.
$$

The code takes one tangent to the difference near its minimum, bounds the logarithm by the series for twice the inverse hyperbolic tangent at $(y-1)/(y+1)$ and checks both endpoints of the tangent. The least certified slack exceeds 0.000008. This covers the entire interval.

For the next raw weight Y divided by K, put $r=E[Y\mid\text{present}]$. Then $r\ge V_t\exp(\alpha(h-x))$. Both r and Y lie in $[a_0,4]$ with $a_0=0.002$, because at least K children start. For $u\ge1/2000$ we have $\log u\ge u-1-10(u-1)^2$. Indeed $(u-1-\log u)/(u-1)^2$ equals the integral of $s/(1+s(u-1))$ from 0 to 1, decreasing in u. Applying the bound to $Y/r$, using $\operatorname{Var}(Y)\le2r/K$, costs at most $20/(a_0 K)$ in expected log growth.

Clipping the raw population to $2K$ costs at most another $8/(a_0 K)$. The mean raw count in units of K is at most $2-1/16$ since every fair type has $q-z\ge1/16$. The variance is at most $2/K$. The inequality $(y-d)_+\le y^2/(4d)$ for $d>0$ bounds expected excess count in units of K by $8/K$. Each rejected child weighs at most one and log is $1/a_0$-Lipschitz on the range.

Sum the resulting expected log growth inequality and use $\log(2/a_0)<7$. Through any $S\ge100000$ seasons the mean expected load satisfies

$$
X=\frac1S\sum_{s<S}E x_s
\ \ge\ h-\frac{28/(a_0 K)+7/S}{\alpha}>0.16815 .
$$

For a uniformly sampled season among these S, with $W_0=0.1722$, the probability of $l\le x\le0.20$ is at least

$$
\frac{X-l-e}{W_0-l}-\frac{e^2}{(0.20-W_0)^2}.
$$

The first term bounds the chance of reaching l by bounding the mean from above given that chance. The second removes overshoots by §2. The probability exceeds 0.84 at $l=1/7$ and 0.45 at $l=0.164$. For any depth-two population the first band has probability at most $e^2/(1/7-0.131)^2<0.0012$. These are expected fractions of seasons. No independence between sampled dates is required. The sizes chosen make the conservative bounds informative. They are not proposed thresholds.

### The complete field

The checker verifies $J_i\ge41-4200(0.1722q_i-z_i)$ for every fair type. Mean load anticipates starts before clipping. Summing the identity for this mean, starting from zero, gives

$$
\left\langle\overline{0.1722 q-z}\right\rangle
\le\left\langle\bar q(0.1722-x)\right\rangle
\le 0.17(0.1722-X+e).
$$

Angle brackets average over seasons and histories. The gap inside the first average is nonnegative for each parent. Since $1+x\le2$, the expected total J per K per season exceeds

$$
41(1+X)-8400\cdot0.17(0.1722-X+e)>41.52 .
$$

Every depth-two policy contributes at most 27.62 bits per occupied line, by building both as early as possible. Its corresponding total is below $27.62(1+0.131+e)<31.25$. Thus the gain exceeds $10KS$ bits on the same records and equipment. The common contribution of unused sites cancels exactly.

## 4. A control with the same variation and no reproductive preference

Keep the same edits, production, storage, acceptance and total number of children. For the control, randomly permute the family sizes, including zeros, over all current parents before assigning the inherited rule. The direct arm draws the same permutation without using it. Thus a family's numerical success is returned to a random parent. The total demand in that handover is unchanged. In the next season different rules can be represented.

Write $f_t$ for the row vector of type fractions and $\phi_i=z_i-0.1602q_i$. Conditional on the current population and accepted family sizes,

$$
E[f_{t+1}]=f_t P .
$$

For any vector v let $v_c$ denote it after subtracting its uniform mean. The conditional variance of $f_{t+1}v$ is at most $2\|v_c\|_2^2/K$. To see this, write $c_i$ for the permuted family sizes and n for their sum. Each is at most two and $n\ge K$. The contribution of the random assignment is

$$
\frac{N}{N-1}
\left(\frac{\sum_i c_i^2}{n^2}-\frac1N\right)
\operatorname{Var}_{\rm parents}((Pv)_i).
$$

This follows by expanding the square, since sampling two different parents without replacement gives covariance equal to minus the population variance divided by $N-1$. The variance term is at most the squared range of v divided by four. Independent edits add at most the squared range divided by $4K$. Use $\sum c_i^2\le2n$ and $\operatorname{range}(v)^2\le2\|v_c\|_2^2$. The same bound holds before conditioning on the family sizes.

Unroll $f_{t+1}=f_tP+\xi_{t+1}$ with conditionally centred increments. Cross terms vanish by conditioning. The variance of $f_t\phi$ is bounded by

$$
\frac2K\sum_{j\ge0}\|P^j\phi_c\|^2
\le\frac2K\frac{\sum_{k=0}^{15}(\sum_{i=0}^k\phi_{c,i})^2}{\mu(2-4\mu)},
\qquad \mu=0.01.
$$

For completeness, $P=I-\mu L$ where L is the path Laplacian. The sum of squared adjacent differences is at most four times the squared norm. Thus on the centred subspace the sum uses $(I-P^2)^{-1}$, bounded in quadratic form by $L^{-1}/[\mu(2-4\mu)]$. Solving $Lu=\phi_c$ gives consecutive differences equal up to sign to the prefix sums in the display, which gives the stated energy.

The mean $f_0P^t\phi$ is nonpositive. The distribution started at zero remains decreasing across depths because P preserves nonnegative adjacent differences. The checker verifies every prefix sum of $\phi$ is negative. Summation by parts proves the sign. The root mean square of $(f_t\phi)_+$ is therefore below $\sigma=0.0000572$.

Let R be the root mean square of $(x-0.1602)_+$. Its next value squared is at most

$$
[(1-0.088)R+\sigma]^2+2/K,
$$

using the load recursion in §2 and the triangle inequality. Starting from zero, the bound $R\le\sigma/0.088+0.000345<0.001$ is invariant, since $0.000345^2[1-(1-0.088)^2]\ge2/K$. At any date the chance of $x\ge0.164$ is below $0.001^2/0.0038^2<0.07$. The direct arm's frequency above 45% in the narrower band therefore exceeds the control even though they have the same access to variation.

## 5. If connected places take time to release

In a separate comparison, all places can be brought online in parallel from the common supply. An installed contact carries the same ordinary traffic when vacant until disconnected. The disconnect mechanism can release at most eight contacts per season. Write

$$
M_{t+1}=\max(K,N_{t+1},M_t-b_t),\qquad 0\le b_t\le8.
$$

Capacity stays $2K$. Unused connected places take part in the service lottery on the same terms. This slow release is an additional hypothesis about the plant. No discharge probability or growth rate depends on the programme label. In particular, equipment can be made equally slow to release in all arms by setting the same $b_t$.

Begin as in §3 with all limits zero. Allow expansion to capacity. Let $\tau$ be the first time $x\ge0.164$. At this first crossing $N=M$ because only successful starts can raise M.

For the **unnormalised** sum U of the §3 weights, let Y denote the next raw sum. With load below 0.164 the tangent bounds give $E Y\ge(1+0.0008)U$. For $\lambda>0$ the product bound of §2 gives

$$
E e^{-\lambda Y}
\le\exp[-(1-e^{-2\lambda})E Y/2]
\le\exp[-\lambda(1-\lambda)E Y].
$$

Use the chord of the exponential on child weight sums in $[0,2]$ and $1-z\le e^{-z}$. This argument works even if no parent is guaranteed protection.

Take $\lambda=0.0004$ and $r=(1-\lambda)(1+0.0008)$. On a next step still below the crossing there was no population clipping. Iterate the exponential inequality at parameters $\lambda/r^t$ with contributions after crossing set to zero. This gives

$$
P(\tau>s)\le
\exp\{-\lambda[0.002K-1.164K/r^s]\}.
$$

At $s=25000$, $r^s>20000$ and the bound is below $2\cdot10^{-34}$. It includes the possibility of extinction before crossing.

Below the crossing, $N/K\le1+x$ and the conditional mean next occupied count in units of K is at most $1+0.164+0.17(0.1722-0.164)$. The upper tail in §2 bounds the probability of first crossing above 0.1665 in 25,000 attempts by

$$
25000\exp[-K(0.001106)^2/(2\cdot1.164)]<4\cdot10^{-19}.
$$

So the chance of reaching $0.164\le x\le0.1665$ on time exceeds $1-10^{-18}$. An exclusively depth-three population, even with adaptive scheduling, has $z-0.16q<-0.0016$ by §6. Therefore $z-0.164q<-0.00185$. The same upper tail calculation with 0.00185 bounds **any** crossing by that population within the deadline by $10^{-59}$.

### Compare choices at exactly that crossing

For the next 50,000 seasons every permitted release schedule leaves $x\ge0.164-8(50000)/K=0.16$. In the continuation arm accept all starts that fit on already installed places and commission no additional ones. The two arms can both refuse expansion. The upper bound on the withdrawal arm even permits further expansion if desired.

* **Keep the same edits and fair rules.** Now $x\le0.1665$. Since $(1-\lambda)[1+\alpha(h-0.1665)]>1$, the raw exponential bound gives $E e^{-\lambda Y}\le e^{-\lambda U}$. If starts are clipped, at least K lines remain so the correction is at most $\exp(-0.002\lambda K)$. Initially there are at least K lines. At the final date the chance of extinction is bounded by $50001e^{-80}<10^{-29}$.
* **Everyone stops after at most three actual conversions per line.** From the bound at 0.16 and the monotone decrease in $m(x)$, every such parent has conditional mean under $1-0.00137$. Even if all coordinate on previous outcomes and schedule their builds adaptively, survival at the final date is at most $2K e^{-0.00137(50000)}<4\cdot10^{-22}$. Nothing here assumes that today's population size must be preserved.

The time to withdraw can be read directly from this proof. As long as the serviced capacity remains below the three-build threshold, the survival bound is $N_\tau e^{-0.00137 s}$. To make this at most $\epsilon$, it suffices that the time before relief exceed $\log(N_\tau/\epsilon)/0.00137$. The parameters eight and 50,000 exhibit one instance. If vacancies are released immediately, every protected active line has a successor and the aggregate never falls below K. In that case the same claim about extinction would be false.

### Did the surviving ancestry actually build?

Let I mark a parent that executed a fourth conversion. Compare its rule with a coupled one refusing all attempts after three. Until such an attempt they agree. On any completed record the expected number of starts averaged over the still hidden addresses and service lies between $\rho=1/(1+x)$ and $2\rho$, since $\rho\ge1/2$. Halving the credit on the paths with a fourth conversion therefore gives $E[2^{-I}Y_{\rm count}]\le1-0.00137$ by comparison with the capped rule. This factor is used only in the proof. As in [note 55 §7](../Strong-Prototeleology-r1/Proofs.md), multiply it down the ancestry and sum over living descendants. Clipping can only reduce the sum. The probability of even one descendant after 50,000 seasons with at most 24 such seasons in its post-crossing ancestry is below $2^{24} 2K e^{-68.5}<6\cdot10^{-15}$. This is an unconditional bound from the crossing state.

## 6. Exact checks and the menu of actions

A single-line controller can be given access to all its past pulses. At t completed rounds, k completed conversions and s observed splits, let it choose $j=0$ or $1$ for wait or build. The coefficient of $y^l$ in

$$
(1-u+uy)^{k+1-j}(1-v+vy)^{2j}(1-p+py)^{T-k-j}
$$

is the conditional probability of l splits this round. For a given test load x and price L, maximise $L(z-xq)-J$ by backward induction. At the end use the payoff

$$
L\,\frac{s}{B}\left(\frac{s-1}{B-1}-x\right).
$$

Subtract $g(k+1)-cj$ each round and take the best expected continuation. To maximise only $z-xq$, set $L=1$ and omit the subtraction. Earlier history cannot improve the conditional optimum. Randomisation merely mixes available choices. This is also a proof that one can take a finite menu of deterministic tables for the maximum w. A random mixture's w is a q-weighted average of the component values.

The checker uses integer coefficients with a common denominator and brackets binary entropies by rational logarithm intervals. It rounds g down and c up in the maximisation to obtain rigorous lower bounds on J at replacement. Some consequences for $T=16$ are

| Pressure x | Test | Bound |
|---:|---|---:|
| 0.131 | Maximum $z-xq$, at most two builds | below −0.0000978 |
| 0.160 | Maximum $z-xq$, at most three builds | below −0.001624 |
| 0.160 | Minimum J required, price 2200 | above 22.98 bits |
| 0.200 | Minimum J required, price 2800 | above 36.59 bits |
| 0.240 | Minimum J required, price 4000 | above 62.13 bits |
| 0.250 | Minimum J required, price 4500 | above 72.15 bits |
| $w_*$ below | Minimum J required, price 80000 | less than $2\cdot10^{-9}$ bits from the maximum |

A rule building in the first seven rounds has $w>0.20$. Thus all the tested bands in §§3–5 include a feasible schedule with strictly positive mean growth. The full menu is used to test what is possible. The inherited cohort uses only its own fair-command schedules. In particular, no claim is made that each occupant at a high load can spontaneously change into the seven-round rule.

## 7. The policy maximising the whole history with immediate release

Give every line the full timing menu, keep common records and run for any specified number of complete seasons. Let A be the schedule that builds each round except the last two. Its one-line scores are $J_*,q_*,z_*,w_*=z_*/q_*$. This section concerns choosing a schedule. The experiment with inherited limits does not have this free choice.

### A one-round deviation

If a conversion has j rounds left after it, its contributions to J and the expected number of splits, relative to skipping this conversion with the remaining timetable unchanged, are $gj-c$ and $aj-b$. The line has room even using every remaining round. Both increments are positive precisely for $j\ge2$. A therefore maximises J and q separately. For any one deviation with positive loss $\Delta q$,

$$
\Delta J\ge 0.63B\,\Delta q.
$$

Check the ratios $|gj-c|/|aj-b|$ for j equal to zero, one and two and the limit $g/a$. The ratio is monotone from two onwards. These bounds apply conditional on any past.

A also maximises z. At a given history with s previous splits, compare two current actions followed by A. Their remaining counts have means $U_1,U_0$ and sums of squared individual split probabilities $F_1,F_0$. Their difference in expected final $R(R-1)$ is

$$
(aj-b)\left[2s+U_1+U_0-
\frac{(u^2-p^2)j-(u^2+p^2-2v^2)}{aj-b}\right].
$$

The fraction lies strictly between zero and one by the same four checks. Either remaining mean exceeds one half already in the current round. Hence the difference has the same sign as $aj-b$. Backward induction proves the claim even against schedules responding to earlier events.

### The value of an additional occupied place

At the start of a season, if $K\le n\le2K$ lines are occupied, let $F_s(n)$ be the expected excess bits under A for s further seasons. By §2 the next count under A is the clipped sum of K, the extra starts on K protected lines and successes on $n-K$ unprotected lines. Couple the experiments at n and $n+1$ by a single additional unprotected trial. It follows inductively that

$$
0\le F_s(n+1)-F_s(n)\le J_*+(1-q_*)J_*+\cdots+(1-q_*)^{s-1}J_*\le J_*/q_*.
$$

An extra active line can affect many future seasons. This bound pays for all of them.

Changing the present decision away from A can help an unprotected parent because fewer splits increase its chance of leaving one copy. For a protected parent such a deviation cannot help, since A maximises the two-start probability at that history. Under the common assignment each parent is unprotected with probability at most one half. Conditional on the assignment, with all later decisions following A, other lines' future draws are independent. The most a deviation can gain in later seasons is

$$
\frac{J_*}{2q_*}\,\Delta q
\ \le\ \frac{gB}{4(p+a/2)}\,\Delta q
\ <\ 0.59B\,\Delta q .
$$

The middle inequality follows from $W\le B/2$ and $c/g>b/a$ in the ratios in §1. The cost this season exceeds the bound. Work backwards through decisions and then seasons. **A maximises the complete joint entropy at every finite season horizon**, for all $T\ge16$ and positive integers K, in the immediate-release apparatus. This upper bound allows controllers to see earlier records from other lines as well, provided the service and output address draws remain hidden. It compares all permitted timings with the same storage allocation and admission rule.

### Competition is slightly different

At $T=16$, A has $w_*=0.251576005770\ldots$ and $J_*=73.995002182598\ldots$. The checker finds $0<\sup(z-w_* q)<4.5\cdot10^{-15}$. There is a real difference. Follow A until the last round and convert in that round only if **no split has occurred** so far. At that history the bracket in the preceding factorial-moment calculation, less $(B-1)w_*$ for the pressure test, is negative. Multiplying by $-b$ gives a strict improvement in $z-w_* q$, while J decreases. The rare history has positive probability. Exact identity of the optima would be false.

The replacement bound in §6 concerns a single line at the indicated pressure. It also bounds all competitors at any higher sustainable pressure since $m(x)$ decreases. If A is in the deterministic menu of §2, the eventual maximum w is at least $w_*$. The actual fair-copying population of §3 need never reach this pressure.

## 8. Why the disagreement becomes small on long lines

The argument below does not require an exact dynamic programme. Expose the split indicators in order, with predictable conditional probabilities $p_i$. Put $U=\sum p_i$ for A, $P=\sum p_i$ for an arbitrary controller, $G=U-P$ and $Z=R-P$ under that controller. Thus

$$
U=B(p+a/2)-bT+5/8,\qquad L=Bp\le P\le U,\quad E Z=0,\quad
E Z^2=E\sum_i p_i(1-p_i).
$$

The variance sum is also maximised pathwise by A. Replacing $u,p,v$ by their Bernoulli variances in $a,b$ yields a ratio strictly between one and two. Write $V_*$ for A's variance sum and $\nu=V_*/U\le1$. The identity $J_*-J\le5E G$ follows from the same four ratios in §7. All these claims allow an adaptive controller to concentrate conversions in selected histories.

Suppose the controller can replace itself at $x\ge w_*-\delta$, with $\delta\ge0$. Then $E[R^2]\ge(U+\nu-(B-1)\delta)E R$. Expand $R=P+Z$ in that inequality and use $E Z^2\le V_*$. This gives

$$
E[G(2R-P-\nu)]\le (B-1)U\delta.
$$

Except on $R<0.6 P$ the factor multiplying G is at least $L/5-1\ge L/8$. Everywhere it is at least $-U-1$. To bound the exception, multiply the successive conditional inequalities

$$
E[\exp(-s X_i+(1-e^{-s})p_i)\mid{\rm past}]\le1
$$

for the split indicators $X_i$. On the exceptional event the product is at least $\exp[(1-e^{-s}-0.6s)L]$. Taking $s=0.4$ and using $1-e^{-s}\ge s-s^2/2$ bounds its probability by $\exp(-B/200)$. No independence of the scheduling decisions is used. Consequently

$$
\boxed{\displaystyle
J_*-J\le\frac{40}{L}
\left[(B-1)U\delta+(U+1+L/8)(U-L)e^{-B/200}\right].}
$$

At the pressure generated by A in the deterministic limit, $\delta=0$. The absolute gap in bits per occupied line tends to zero, including when the rival uses a different policy for every T. For $T=64$ the bound is below 0.00015 bits. At sixteen rounds §6 is much sharper. With a fixed pressure shortfall the first term can be extensive. Thus pressure actually reached, physical resolution and the available menu remain essential qualifications.

## Reproduction

Run the following inside this directory with Python 3.10 or later.

~~~text
python -I -B verify.py
~~~

The [checker](verify.py) uses the standard library. It checks the inequalities with rational enclosures, the finite scheduling extrema by integer recursion, the command histories by enumeration and some small population continuation values by direct probability summation. Exponential upper bounds are certified by lower Taylor sums for the reciprocal denominator. The displayed decimals in [checks.txt](checks.txt) are rounded. Population outcomes in the text are mathematical bounds, not outputs of a simulation or laboratory measurements.
