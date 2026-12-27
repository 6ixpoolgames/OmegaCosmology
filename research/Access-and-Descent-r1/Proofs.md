# Derivations for access and descent

[Note 66](Access_and_descent.md) · [Note 67](Narrowing_margin.md) · [Verification](verify.py) · [Output](checks.txt)

The comparison uses joint Shannon entropy in bits for all retained physical records. Effective breadth in this record family is two to that power. Write $\log$ for base two and $\ln$ for the natural logarithm.

## 1. The physical hand and the two comparisons

Use the four sites, two carriers, inlet fuel, charge compensation at launch and signed products of [note 60, §§1–2](../Carriers-and-Copies-r1/Proofs.md). Here there are **five horizontal rounds**, two contacts per round, two delivered units per kit and no carry. Each job has at most five specified child sites. For a finite horizon of n jobs along a line, give everyone the same full five-child installation of $(5^n-1)/4$ boards, supplies, clocks and controlled couplings. At the last handover births are recorded. Further jobs lie outside this deadline.

On a full or vacant edge the two neutral exits are equiprobable. On an edge with one carrier the two neutral exits and the signed delivery exit are equiprobable. These are fixed contact laws. A sector with d exits can send its single inlet to the uniform superposition by a unitary within the conserved sector. For example couple the inlet to the normalised sum of the other exits through angle $\arccos(1/\sqrt d)$. This uses sector-dependent couplings. It differs from the single fixed coupling of note 60. Release keeps products in distinct modes. The final sites and the signed products recover the earlier positions. The measured distinctions include all unused products. Contacts within a sector offer no probability control.

The only continuous control is at launch. There are two blocked and four separated placements. A working template can prepare probability $q\in[q_0,1]$ of separation, $q_0=2/3$, uniform within each group. The initial column has amplitudes $\sqrt{(1-q)/2}$ and $\sqrt{q/4}$ on the respective placements and compensating registers. Extend the column to a unitary. The sorter is the coupling enabling $q>q_0$. A board without it releases uniformly. The controller commits before seeing that launch. Other records can inform the decision. There is no new record for arbitrarily choosing a setting.

When blocked all ten discharges are neutral. When separated the carriers stay in their respective rows and every edge has a vacancy. Each contact then delivers independently with conditional probability $1/3$. The complete number J of kits on a separated job has generating polynomial
$$
f(z)=\mathbb E z^J
=\frac{6144+26880 z+21504 z^2+4320 z^3+200 z^4+z^5}{59049}.
$$
Indeed the count with k deliveries is $\binom{10}k2^{10-k}$ and $J=\lfloor k/2\rfloor$. Let
$$
\nu=f'(1)=83653/59049,\qquad D=5,\qquad p_+=1-f(0)>0.
$$

The exposed units assemble in slot order. At season t each candidate copy independently retains its enabling connection with probability $s_t$. A failed copy stays physically recorded and cannot start a child. Generate the same independent survival flags at **all** potential child slots whether used or unused. They are not visible until the job is over. Their law is common and their entropy cancels by the chain rule. Later jobs use fresh supplies. Conditional on the past and q, the number of live children has generating function
$$
1-q+q f(1-s_t+s_t z),\qquad m_t(q)=\lambda_t q,\quad \lambda_t=\nu s_t .
$$

Every original bearer retires. Each successor has the same capacity to sort and assemble, subject to the settings specified in §9. A site with no template can produce but cannot engage a new template. Before production an available template can decline engagement and leave the site idle. An engaged job pays b bits in foregone output of an ancillary supply. An idle job instead uses that supply for its ordinary discharge. One fair switch gives $b=1$. Biased switches give other prices. Each price specifies a separate hand for all policies. These are actual alternative records. No conversion from work to bits is assumed.

Distinguish the two controls.

* To measure **causal maintenance**, disable only the sorter. Copying, all available supplies and the option of retirement remain. For lifetime the best disabled programme always engages at $q_0$.
* To measure **manufactured access**, compare with the complete installation working at its best without engaging any template. Each idle site keeps all ordinary outputs including the b bits.

The output of a job before charging for engagement is
$$
F(q)=11+h_2(q)+Lq,\qquad L=1+10\log(3/2).
$$
The launch contributes $1+q+h_2(q)$ and the contacts $10+10q\log(3/2)$. Define $d(q)=F(q)-F(q_0)$, $C=d(1)=1.3649125016\ldots$ and $B=\max d(q)=1.3773678502\ldots$. The maximum is at $q_*=2^L/(1+2^L)$. A fully separated launch surrenders $\log(6/4)$ bits at launch. The ten contacts recover $10\log(3/2)/3$ bits. The net additional output is $C-b$. Supplying a full independent random ticket for every prospective contact would change this calculation.

Let $X_t$ count available templates with $X_0=1$. Let $Y_t\le X_t$ engage, chosen before that season's fresh work. Let $N_n=\sum_{t<n}Y_t$ count jobs. A sum over jobs below runs only through this deadline. Conditional on the previous records, the chain rule and expectation of child counts give
$$
\boxed{\Delta H_n=\mathbb E\sum_{\rm jobs}[d(q)-b],\qquad
\mathbb E X_n-1=\mathbb E\sum_{\rm jobs}[\lambda_tq-1]
-\sum_{t<n}\mathbb E(X_t-Y_t).} \tag{1}
$$
The sums permit distinct, history-dependent controls. Within a generation the active sites can be processed in order with earlier results available. An additional common source can be conditioned on and counted in both arms. No benefit is assigned to surviving. No failed history has been discarded.

## 2. An inequality for every surviving ancestry

Fix positive $s_t$. To a generation-n descendant i assign weight
$$
W(i)=\prod_{t<n} [\lambda_t q_t(i)]^{-1},
$$
where $q_t(i)$ is the launch used by that descendant's ancestor at t. A live parent's expected total outgoing weight equals its incoming weight if it engages, and is zero if it retires. This follows by conditioning just before its job. Summing over parents gives $\mathbb E\sum_i W(i)\le1$ even with shared ancestors and adaptive scheduling. Therefore for $u>0$,
$$
\Pr\{\exists i\text{ at }n\text{ with }\sum_{t<n}\ln(\lambda_tq_t(i))\le-u\}\le e^{-u}. \tag{2}
$$
Taking $u=2\ln n$ gives a summable series. With probability one the bound on cumulative deficit thus holds for all large n, simultaneously for all descendants present. It is a joint bound before conditioning on survival.

At constant $\lambda>1$ put $a=q_0\lambda<1$. If k ancestors used the sorter, the product cannot exceed $\lambda^k a^{n-k}$. On indefinite descent,
$$
\liminf_n\min_{i\ {\rm alive}}\frac{k(i)}n
\ge \frac{\ln(1/a)}{\ln(1/q_0)} .
$$
The test counts actual departures from uniform launch, including arbitrarily small ones. A stronger statement follows directly from (2). The geometric mean of the probabilities q along every such ancestry is at least $\lambda^{-1}e^{-2\ln(n)/n}$ for all sufficiently large n. Merely enabling unused sorters cannot meet this test. In a changing environment put $M_n=\prod_{t<n}\lambda_t$. Whenever $M_n$ grows polynomially, for each fixed $\epsilon>0$ the number of ancestors using $q\le1-\epsilon$ is eventually at most $(\ln M_n+2\ln n)/[-\ln(1-\epsilon)]$ on every surviving line.

## 3. What persistence forces and what it permits

For constant s suppose $\lambda=\nu s>1$. Always $a=q_0\lambda<1$. Write
$$
r=1/\lambda,\qquad
B_-=C\frac{r-q_0}{1-q_0},\qquad
B_+=d(\max\{r,q_*\}).
$$

Concavity gives $d(q)\ge C(q-q_0)/(1-q_0)$. Sum this chord bound using (1). For the opposite direction, if $r\le q_*$ use $d(q)\le B$. If $r>q_*$ take the tangent $d(q)\le d(r)+d'(r)(q-r)$ and note $d'(r)<0$. In both cases
$$
\boxed{
(B_--b)\mathbb E N_n+\frac C{\lambda-a}(\mathbb E X_n-1)
\le\Delta H_n\le
(B_+-b)\mathbb E N_n+\frac{\max\{0,-d'(r)\}}{\lambda}.
} \tag{3}
$$
Voluntary retirement only strengthens the lower bound and weakens the attainable upper value. A positive probability of indefinite descent entails $\mathbb E N_n\to\infty$. Thus $b<B_-$ forces an eventual surplus for every such programme. At $b>B_+$ any such programme eventually loses without bound against the all-idle alternative. The same implications hold for sequences of deadlines with diverging expected numbers of jobs. They need no selection of fortunate runs.

Both bounds are sharp as limiting thresholds.

* If $b<B_+$, a fixed q with $q>r$ and $d(q)>b$ exists by continuity. It yields growing mean population, positive probability of indefinite descent by §4 and positive excess at every deadline.
* The lower edge can be approached with no free mixing device. Repeat a block of k fully sorted generations followed by l uniform ones. Choose $l=\lfloor k\ln\lambda/\ln(1/a)\rfloor-1$ for sufficiently large k. The mean multiplication $\rho=\lambda^k a^l$ belongs to $[1/a,1/a^2)$. The independent blocks give positive survival by the generating function argument below applied to the block offspring. Both endpoints of the chord are exact. For one block, expected jobs S are at least $\lambda^k$ when $l\ge1$. At any whole number of blocks the extra bits per expected job equal $B_--b+C(\rho-1)/[(\lambda-a)S]$. This approaches $B_--b$ with increasing k. In particular a price strictly inside the gap allows a persistent programme losing to idle along arbitrarily late block deadlines and another beating idle.

More generally the two bounds use the lower and upper attainable average gains at mean replacement. The work of this particular sorter is what gives them their signs. Neither a child count alone nor a choice of the word “capacity” fixes them.

## 4. The chance of continuing and the optimum at a fixed reliability

Define $g(x)=1-f(1-x)$, the probability that a separated job has at least one successful continuation when each kit succeeds with probability x. For fixed q the survival probabilities obey $p_0=1$, $p_{n+1}=qg(sp_n)$. This map is strictly concave, starts at zero and has derivative $\lambda q$ at zero. The iterates from one decrease to its greatest fixed point. This point is positive exactly when $\lambda q>1$. The same argument applies to a block with genuinely variable offspring. At all dates $q=1$ dominates every setting and retirement in number of children by using a common uniform draw for separation, followed by the same products and damage. It therefore gives the best possible survival $p_\infty$ even against history-dependent programmes. At $s=.72$ this is only $0.06429650\ldots$.

This coupling also gives a **robust** result. Suppose the controller does not know the exogenous reliability schedule, only $s_t\ge s_*$ at every date. Independent damage can be coupled with the constant worst reliability by common uniform draws. The one rule $q=1$ guarantees at least the survival probability for $s_*$ and the constant schedule realises the bound. It guarantees strictly positive survival exactly when $\nu s_*>1$. If additionally $b<C$, its per-job excess is positive on the entire range. For a common failure that can erase the whole population every generation with fixed positive probability the conclusion fails.

### Optimise the full physical record

Let $v_n$ denote the maximum excess over idle from one available template with n generations remaining. Idle subtrees cost nothing relative to themselves. Conditional on a handover, optimise each working child's subtree independently. Earlier records cannot raise the conditional upper bound for the other sites. The product programme attains it. Thus
$$
v_0=0,\quad v_{n+1}=\max\{0,\max_q[d(q)-b+\lambda q v_n]\}.
$$
Assume $0\le b<B$ and $\lambda>1$. Engagement wins strictly even at the last job. The unique optimal setting at continuation value v is
$$
Q(v)=\frac{2^{L+\lambda v}}{1+2^{L+\lambda v}} .
$$
This counts all discharge and damage outcomes within their actual controls. The probabilities of the faults cannot be tilted.

For $b<B_+$ the fixed profitable growing rule of §3 implies $v_n\to\infty$. Hence $Q(v_n)\to1$. The exact survival of the reoptimised tree satisfies $s^{\rm opt}_0=1$ and
$$
s^{\rm opt}_{n+1}=Q(v_n)g(s\,s^{\rm opt}_n).
$$
For any $q'\in(r,1)$ its late terms dominate iterations of $q'g(sx)$ starting from a positive value. Those converge to the positive fixed point, which increases to $p_\infty$ as $q'\uparrow1$ by continuity and uniqueness. The opposite bound comes from full sorting. Thus the optimised continuity probability tends to the largest physically attainable one.

When $B_+\le b<B$, we have $r>q_*$. At $v_c=-d'(r)/\lambda>0$ the maximizing setting is r. The update there gives $v_c+B_+-b\le v_c$. By monotonicity $v_n\le v_c$ throughout. Thus every finite optimum uses at most r and is dominated by the critical process at r, which dies with probability one. When $b>B$ retirement is strictly optimal. At $b=B$ retirement and the single-job maximiser tie. If $\lambda\le1$ no programme can persist indefinitely.

These are statements about optima recomputed for each deadline. The fixed-rule comparison can differ. For instance if $C<b<B_+$ the most fertile stationary rule loses bits per job while a deadline-dependent optimum can use nearly full sorting early and exploit later opportunities. Section 8 separately proves a fixed-rule result.

## 5. Replacement in a changing environment

Consider a prescribed sequence of controls $q_t\ge q_0$ and reliabilities $s_t>0$. Use independent sites and no voluntary retirement. Let $P_{t,n}$ be the chance that a single template at t leaves at least one at n. With $P_{n,n}=1$,
$$
P_{t,n}=q_t g(s_tP_{t+1,n}),\quad
m_t=q_t\nu s_t,\quad W_0=1,\quad W_n=\prod_{t<n}m_t.
$$
The identity below is especially useful when the means approach one. Put
$$
\eta(x)=\frac1{g(x)}-\frac1{\nu x},\qquad 0<x\le1.
$$
The numerator of $\eta$ after taking a common denominator is $\nu x-g(x)$. For j possible kits, $jx-[1-(1-x)^j]$ lies between zero and $\binom j2 x^2$, by counting the overlap of independent successes. At $j=2$ it equals $x^2$. Moreover $p_+x\le g(x)\le\nu x$. These facts give fixed bounds
$$
0<\frac{\Pr(J=2)}{\nu^2}\le\eta(x)\le\frac{\mathbb E\binom J2}{\nu p_+}<1.
$$
Divide the recursion by its linear part and telescope reciprocals to obtain
$$
\boxed{\frac1{P_{0,n}}=\frac1{W_n}+
\sum_{t<n}\frac{\eta(s_t P_{t+1,n})}{q_t W_t}.} \tag{4}
$$
The chance of indefinite descent is positive exactly when $\sum_{t\ge0}1/W_t<\infty$. This proves the test without a branching-process limit theorem. It extends to independent changing single-type laws with bounded family sizes and uniform positive bounds on the corresponding reciprocal corrections. For arbitrary feedback, full sorting gives an attainable upper bound on survival, so (4) with $q_t=1$ decides whether *any* admissible strategy can persist.

Write $M_n=\prod_{t<n}\lambda_t$ for the expected number at n under full sorting. Take
$$
\lambda_t=1+\frac{\gamma}{t+6},\quad s_t=\lambda_t/\nu,\quad 0<\gamma\le2.
$$
All probabilities are below one. The logarithm of the product is $\gamma\ln n+O(1)$ by summing the first-order expansion with a summable quadratic error. Thus $M_n=\Theta(n^\gamma)$ and (4) requires $\gamma>1$.

| $\gamma$ | $M_n$ | $\sum_{t<n}M_t$ | Best survival to n |
|---:|---:|---:|---:|
| 1 | $(n+6)/6$ | $n(n+11)/12$ | $\Theta(1/\ln n)$ |
| 2 | $(n+6)(n+7)/42$ | $n(n^2+18n+107)/126$ | Decreases to a positive limit |

For $\gamma=2$, $\sum_{k\ge n}M_n/M_k=n+7$. Applied from t=n, (4) bounds the infinite tail survival between $1/(n+7)$ and one. Propagate this interval back to zero with the increasing maps $g(s_tx)$. [The checker](verify.py) takes n=50,000 and rounds outwards at each step on a grid of $2^{-80}$. The resulting perpetual survival lies between **0.44765439 and 0.44780290**.

A simple time-dependent routing mechanism produces these schedules. At each potential child address provide $t+6$ inlet paths with a uniform recorded position, five passing through a protected connection. The remaining paths transmit with probability $1/\nu$. Give a protected path transmission probability $(1+\gamma/5)/\nu$. Both lie in $[0,1]$. Use fresh independent records even on idle addresses. The number of protected paths stays fixed while the number of other paths grows. This example deliberately sets the unprotected reliability at the replacement boundary. The general product test does not require that tuning. It does require independent losses and the stated control of routing.

## 6. A causal measure of the conditions inherited

Apply the disabled-route test of [note 55](../Strong-Prototeleology-r1/Proofs.md). A bounded passive lifetime across all population sizes was sufficient there. Here passive lifetime is unbounded, and its increase can be calculated. We give the argument for constant $\lambda>1$ and the schedules of §5. In each case $0<\underline a\le a_t=q_0\lambda_t\le\bar a<1$.

Let $V_t(x)$ be the maximum expected remaining number of live generations, including the present, when sorting is disabled from t on and there are x templates. Under the best passive law all x try at $q_0$. Let $p_{t,k}$ be the probability of any descendant k generations later from one such parent. Put $A_{t,k}=\prod_{i=t}^{t+k-1}a_i$. By (4) applied from t, or just the mean for the upper bound,
$$
c A_{t,k}\le p_{t,k}\le A_{t,k}
$$
for a fixed $c>0$. For the lower bound multiply (4) by $A_{t,k}$. The sum of the remaining products is bounded by a geometric series in $\bar a$. Thus
$$
V_t(x)=\sum_{k\ge0}[1-(1-p_{t,k})^x],\qquad V_t(0)=0 .
$$

For $x\ge1$ let $k_0$ be the first k with $x A_{t,k}\le1$. It follows that
$$
V_t(x)=k_0+O(1)
$$
uniformly, and even the second moment of the deviation of the random passive lifetime from $k_0$ is uniformly bounded. In fact the probability of surviving to $k_0+j$ is at most $\bar a^j$. For $1\le j\le k_0$ the chance of loss by $k_0-j$ is at most $\exp(-c\bar a^{1-j})$. Both tails have finite second-moment bounds independent of x and t. At constant reliability,
$$
V_t(x)=\ln x/\ln(1/a)+O(1).
$$
At varying reliability $V_t(x)=O(1+\ln x)$ for $x\ge1$.

Define $G_t$ at the present before production, with the engagement decision already specified. It is the expected next passive lifetime under the actual step less that under the best disabled step, each starting with $X_t$ templates. When empty set it to zero. Since the best disabled step spends one generation in expectation,
$$
G_t=\mathbb E_t V_{t+1}(X_{t+1})-V_t(X_t)+\mathbf1_{X_t>0}.
$$
This comparison resets future controls to passive after the tested step. It uses no entropy reward.

### Why noise cannot pay the bill indefinitely

The conditional variance of $V_{t+1}(X_{t+1})$ is bounded uniformly in the population. If $Y_t=y>0$ engage, couple their children below by y passive trials and above by $Dy$ places. The bound below uses the same uniform draw for the separation decision even when a controller adapts. The lower variable $V_{t+1}(X'_{\rm passive})$ has expectation $V_t(y)-1$. Its variance is at most that of the passive lifetime from y, by conditioning. The upper value $V_{t+1}(Dy)$ lies within a fixed additive constant of $V_t(y)$ by the crossing-index estimate. Shifting the starting date by one and multiplying the population by D changes the product at the crossing by a bounded factor. This bounds the squared deviation of the intervening variable about $V_t(y)$ in expectation. When y is zero the next value is zero.

Write $Z_n$ for the sum of the centred next lifetimes. Its increments have conditional mean zero and bounded second moments. Stopping at the first absolute crossing of $\epsilon 2^j$ through $2^j$ steps bounds the crossing probability by $K/(\epsilon^2 2^j)$ from the second moment of the stopped sum. Summing over j gives $Z_n/n\to0$ almost surely. Hence on indefinite descent,
$$
\boxed{\frac1n\sum_{t<n}G_t=1+\frac{V_n(X_n)}n+o(1).} \tag{5}
$$
Before conditioning on any survival event, $\sum_{t<n}\mathbb E G_t=\sum_{t<n}\Pr(X_t>0)-V_0(1)+\mathbb E V_n(X_n)$ exactly.

For the polynomial schedules $\mathbb E X_n\le M_n=O(n^2)$, so $\Pr(X_n>n^4)=O(n^{-2})$. Thus $V_n(X_n)/n\to0$ almost surely. Every indefinitely continuing population earns mean causal gain **exactly one passive generation per generation**. Its absolute size can still grow without bound. For any fixed reliability every surviving programme earns at least one in the lower limit.

With constant q and $m=\lambda q>1$, on survival $\ln X_n/n\to\ln m$. To see this directly, $X_n/m^n$ has mean one and its successive centred increments have second moments $\operatorname{Var}(\text{children})/m^{n+2}$ from a single founder. The sum of their expected absolute sizes is finite by the square root bound. Therefore the ratio converges almost surely and in mean to a nonnegative variable of mean one. The chance that this variable is zero is a fixed point of the offspring generating function by splitting at the first generation. It is below one and therefore equals the extinction probability by strict convexity. This proves the claimed growth on survival. For full sorting at $s=.72$, (5) consequently gives
$$
1+\frac{\ln\lambda}{\ln(1/a)}=1.05135518\ldots
$$
generations of passive lifetime earned per generation. The active population improves the conditions it would leave to successors if the sorter stopped working.

## 7. The price of survival as the margin shrinks

Now take any schedule with $\lambda_t\to1$. Summing (1), and using $q\le1$ and nonnegative numbers retired, gives
$$
D_n:=\mathbb E\sum_{\rm jobs}(1-q)
\le 1+\sum_{t<n}(\lambda_t-1)_+\,\mathbb E Y_t .
$$
If $\mathbb E N_n\to\infty$ this implies $D_n/\mathbb E N_n\to0$. Split at a date after which the remaining coefficients are arbitrarily small. No bound on the rate of population growth is required. By concavity,
$$
0\le\mathbb E\sum_{\rm jobs} h_2(q)
\le \mathbb E N_n\,h_2(D_n/\mathbb E N_n).
$$
Using $d(q)=C+h_2(q)-L(1-q)$ in (1) therefore proves
$$
\boxed{\frac{\Delta H_n}{\mathbb E N_n}\longrightarrow C-b.} \tag{6}
$$
This is a whole-installation ratio of unconditional quantities. The argument applies even to policies changing with the deadline when their expected number of engaged jobs diverges. On the schedules in §5, lines that die out almost surely can also meet that expectation condition. The converse from high breadth to actual survival fails.

Here is the general content of this step. Suppose a bounded action set has maximum mean child count $\lambda_t\to1$. A fixed deficit $\epsilon$ below that maximum can occur in only a vanishing fraction of expected jobs under the same divergent-work hypothesis. This follows by summing $\lambda_t-m_t$ in (1). If every action arbitrarily close to the maximum has net conditional history gain tending uniformly to the same number, (6) holds with that number. Two equally effective methods with different complete outputs could violate this last premise. The carrier calculation supplies it instead of postulating it.

## 8. Which policy maximises the complete history?

For the schedules of §5 set $S_n=\sum_{t<n}M_t$. Then $D_n\le1+\sum_{t<n}(\lambda_t-1)M_t=M_n$ and $\mathbb E N_n\le S_n$. The inequality $x h_2(y/x)\le y\log(e x/y)$ for $0<y\le x$ and the continuous limit at zero give a uniform estimate for all policies at large n,
$$
-LM_n\le\Delta H_n-(C-b)\mathbb E N_n
\le M_n\log(e S_n/M_n).
$$
The error is $O(n^\gamma\log n)=o(S_n)$. Full sorting earns precisely $(C-b)S_n$. Hence for $b<C$ it attains the leading term of the largest possible gain. This is an absolute comparison through identical deadlines.

For the **indefinite comparison of fixed programmes**, $x_t=\mathbb E X_t/M_t$ is nonincreasing, since $\mathbb E X_{t+1}\le\lambda_t\mathbb E X_t$. Any departure from full sorting or engagement on histories of positive probability at a finite date makes it strictly less than one thereafter. The resulting programme loses a fixed positive fraction of $S_n$ in expected jobs as $n\to\infty$. For $b<C$ this implies a difference tending to $+\infty$ in favour of full sorting. Up to events of probability zero its control is the unique fixed optimum. Individual finite deadlines can still favour a different last job.

At $b>C$ equation (6) implies that any fixed programme with positive indefinite survival loses without bound to idle. At equality the leading term vanishes. In the continuous menu the best finite-deadline gain then has order $n^\gamma\log n$. The upper bound is above. For the lower bound take $q=1-1/n$ throughout a given large n. At least a fixed positive fraction of $S_n$ expected jobs remains since $(1-1/n)^n$ is bounded below. Each job earns $h_2(1/n)-L/n$. This does not determine the fixed-policy order at equality.

### Finite-deadline optimisers

For $b<C$ the exact optimum at each finite deadline also has survival tending to the best attainable chance. Let $v_{t,n}$ be the optimal excess with one template at t and deadline n. Section 4 applies with continuation $v_{t+1,n}$ and coefficient $\lambda_t$. Full sorting gives $v_{t+1,n}\ge(C-b)(n-t-1)$ since $\lambda_i\ge1$. Thus for the optimal separation $q_{t,n}$,
$$
1-q_{t,n}\le 2^{-L-(C-b)(n-t-1)}.
$$
In a coupling with full sorting, each candidate job can be blocked by an independent failed separation of this probability. For any fixed l, the probability of blocking a specified ancestral path before the last l jobs is at most $K 2^{-(C-b)l}$ by the union bound. This applies to a path chosen from the full tree without consulting those independent blocks.

Under full sorting, on indefinite survival the population tends to infinity almost surely. Each visit to a positive population of size at most j has conditional probability at least $f(0)^j$ of being its last live generation. The probability of surviving arbitrarily many such visits is zero, for each fixed j. At generation $n-l$ each surviving template has at least a fixed positive chance of continuing another l steps under the final l optimal controls, by $q\ge q_0$, $s_t\ge1/\nu$ and $p_+>0$. The subtrees are independent. With full sorting until $n-l$, the chance of reaching n with these final controls therefore tends to the best infinite survival probability. For the lower bound, restrict to populations at $n-l$ above j, bound the probability of no successes by $(1-c_l)^j$, then send j to infinity. Now select one successful path when available and impose the earlier separation blocks. The preceding union bound applies. Sending l to infinity proves the result.

This step concerns the exact optimum. A programme matching just the leading growth of log lushness can retire at the last handover and destroy the terminal survival probability.

## 9. Can the filter find the setting?

Start with sorting off. In this inheritance experiment the physical policies are fixed by a transmitted bit. On gives $q=1$ and off gives $q=q_0$. Each live child's setting flips with chance $e_t=c/(t+6)$, $0<c\le1$, independently after handover. One implementation has $t+6$ register positions including the controlling bit. With probability c a disturbance hits one uniformly chosen position, otherwise none. Each generation uses a new register with one additional position. All random choices of occurrence and location are made and retained in every arm, including on idle slots. These flags condition copying. No participant queries a history score. The working switch, spare positions and the growth of the registers are supplied.

Let $A_t,B_t$ be expected on and off counts starting with $(0,1)$. Write $\alpha=q_0$. Conditional child counts yield the exact equations
$$
\begin{aligned}
A_{t+1}&=\lambda_t[(1-e_t)A_t+\alpha e_t B_t],\\
B_{t+1}&=\lambda_t[e_t A_t+\alpha(1-e_t)B_t].
\end{aligned}
$$
With $P_t=\prod_{k<t}\lambda_k(1-e_k)=\Theta((t+1)^{\gamma-c})$ the scaled means $a_t=A_t/P_t$, $b_t=B_t/P_t$ obey
$$
a_{t+1}=a_t+\alpha r_t b_t,\quad b_{t+1}=\alpha b_t+r_t a_t,\qquad r_t=e_t/(1-e_t).
$$
The first sequence is nondecreasing and positive after the first step. Iterating the second gives
$$
b_t\le\alpha^t+a_t\sum_{j<t}\alpha^{t-1-j}r_j
\le\alpha^t+K a_t/(t+1).
$$
For the last bound split at $t/2$ and use geometric decay on the early half. Thus $a_{t+1}\le(1+K'/(t+1)^2)a_t+\alpha^{t+1}r_t$. The products of the multiplicative factors are bounded by the exponential of a convergent series and the additive terms are summable. Consequently
$$
A_t+B_t=\Theta((t+1)^{\gamma-c}),\qquad
B_t/(A_t+B_t)=O(1/(t+1)).
$$
The second expression is a ratio of expectations. For a path of switches copied once each time without differential reproduction, the off probability is $1/2+\tfrac12\prod_{j<t}(1-2e_j)\to1/2$. The updates alone do not explain the change in representation.

### Survival has positive probability exactly when $\gamma-c>1$

For sufficiency there is positive probability of an enabled child at the first handover. Follow only enabled children of enabled parents after that. This process is a lower bound with independent retention $s_t(1-e_t)$ and full sorting. Apply (4) to get positive survival if $\gamma-c>1$.

For necessity, fix deadline n. Write $x_{ti}$ for the two expected type counts and $p_{ti}$ for the chance that a single parent of type i at t reaches n. At n both probabilities are one. Let $y_{ti}$ be the expected number of that parent's children with descendants at n. If $z$ is the chance of an individual kit succeeding through damage, copying and later descent, then $p_{ti}=q_i g(z)$ and $y_{ti}=q_i\nu z$. As in §5,
$$
y_{ti}-p_{ti}\ge k y_{ti}^2,\qquad k=\Pr(J=2)/\nu^2>0 .
$$
The independence used here is the actual conditional independence of different child branches in the inheritance experiment. Define $R_t=\sum_i x_{ti}p_{ti}$. Then $R_0$ is the probability of reaching n and $R_{t+1}=\sum_i x_{ti}y_{ti}$. By the weighted square inequality,
$$
R_{t+1}-R_t\ge k R_{t+1}^2/(A_t+B_t),\qquad
\frac1{R_t}-\frac1{R_{t+1}}\ge\frac{k}{A_t+B_t}.
$$
Summing proves extinction if $\gamma-c\le1$. In particular expected counts can grow without bound even though every realised population eventually dies with probability one.

For $\gamma=2,c=1/2$, put $z=t+6$. Then $(1+2/z)(1-1/(2z))\ge1+4/(3z)$. For a product starting at t with factors $1+\beta/(i+6)$ and $\beta>1$, the sum of its reciprocals is $(z+\beta-1)/(\beta-1)$. This follows by subtracting two consecutive terms of $(i+6+\beta-1)$ divided by the product so far, then dividing by $\beta-1$. Thus the reciprocal sum from season one is at most 22 for the all-on subtree. Equation (4) gives survival at least $1/22$ from an enabled template there. The original off founder therefore has probability at least $q_0g(s_0/(12\cdot22))>0.003361887$ of permanent descent. The number is a conservative bound. The finite computations in [checks.txt](checks.txt) do not substitute for it.

On indefinite survival, (2) forces only $O(\ln n)$ off seasons along **every** surviving ancestry through n. Equation (5) gives one generation of causal gain per generation in the limit. Equation (6) gives the full-record gain per expected job even with the changes to inheritance. For $\gamma=2,c=1/2,b=1$ the expected number of jobs, and hence the total excess, grow as $\Theta(n^{5/2})$. The freely controlled optimum grows as $\Theta(n^3)$. The filter aligns the work required for persistence with a positive gain. It need not attain all available lushness.

## 10. Manufacture the extra starts out of the job's own output

Here the part that makes a difference is a spare from the same deliveries as the kits. This is a second realisation of the declining margin. Keep the contacts and complete record of §1. Use $z_t=t+13$ instead of $t+6$ for both the address register and the copying register. The first t is zero.

Each complete kit retains its connection with independent fixed probability $s_*=1/\nu$. A failed connection is the only damage to that kit. At this reliability the sorted job gives exactly one expected start **before** repair. If there are an odd number of deliveries and at least one kit, the unused final delivery can replace the first kit's broken contact. Its charge stays with the part. It cannot fix a second kit and is spent on this job. Unused parts still count. A uniform address among $z_t$ positions identifies the contact needing repair. Of these, w are connected to the spare, with $0\le w\le13$. The connection choice is committed before the address is known. The job can diagnose the first fault and route the final part through a connected path. There is no redirection to another child or carry to a later job.

The same fault, location and copying records run on every potential site, used or unused. Assignment and replacement are deterministic given the record. As in note 60 the threshold, wiring, coupling to a contact, preserved signed products and ability to organise the assembly are specifications of the machine. The stock has no alternative route for a spare to do fresh work within the deadline. This makes the repair's opportunity cost beyond the already charged engagement zero. Another use for an odd unit would have to be included.

On a separated job the probability of both a kit and a spare is
$$
u=\sum_{k=3,5,7,9}\binom{10}k 2^{10-k}/3^{10}=24404/59049.
$$
Condition on the delivery count. One extra live child occurs exactly when there is a spare, the first kit's link failed and the address is connected. Before copying errors the mean on a sorted job is therefore
$$
\lambda_t=1+\frac{w\kappa}{t+13},\qquad
\kappa=u(1-s_*)=\frac{600436016}{4939625997}=0.121554955\ldots .
$$
This derives the coefficient from the common work, the failure mechanism and the reach of a repair. The expanding register, uniform addresses and critical unassisted reliability are still inputs. If bare reliability is strictly below $1/\nu$ the vanishing correction cannot rescue the process indefinitely. If strictly above, sorting alone already allows positive survival without repair under a faithful setting.

### Which earlier arguments survive?

Write $K_t$ for the actual number of viable children from a separated job, including repair. Use $g_t(x)=\mathbb E[1-(1-x)^{K_t}]$ instead of $g(s_t x)$. Children are independent **after** handover. No independence of the repairs within a family is required. On a separated board we have $K_t\le J$, $\mathbb E K_t=\lambda_t$, $\Pr(K_t>0)\ge p_+s_*$, $\Pr(K_t=0)\ge f(0)$ and $\Pr(K_t=2)$ bounded below by the chance of four deliveries and two intact links. The correction
$$
\frac1{g_t(x)}-\frac1{\lambda_t x}
$$
has a uniform positive lower bound by §5 and an upper bound $\mathbb E\binom J2/(p_+s_*)<1$. The latter inequality is checked with integers. Thus (1)–(2), (4)–(6) hold with these substitutions for use of the connected paths. When a policy can also decline a repair, use the actual mean in (1) and the maximal mean as the upper bound in (2) and §7. In §6 the passive comparator still uses all paths. If actual paths are declined, the comparison bounding the conditional variance below can use y trials with uniform release and no repairs. Each trial has probability at least $q_0p_+s_*$ of producing a child. Thus with probability $1-O(1/y)$ at least $q_0p_+s_*y/2$ children are present by the variance bound for independent indicators. On that event the passive lifetime differs from $V_t(y)$ by at most a constant by the crossing-index estimate. On the exceptional event the squared difference is $O((1+\ln y)^2)$, still giving a uniform second-moment bound. The conditional variance proof uses only bounded output, the passive product bound and the coupling by separation. In §9 replace each $q_i g(z)$ by $q_i g_t(z)$ and $q_i\nu z$ by $q_i\lambda_t z$, with z now the chance of success from a viable child after copying. The proof is unchanged using the uniform bounds just given.

For full sorting with faithful transmission of the setting, survival is possible precisely when $w\kappa>1$. For a disabled founder and blind symmetric switching at probability $c/(t+13)$, $0<c\le1$, the exact condition is
$$
\boxed{w\kappa>1+c.} \tag{7}
$$
At $c=0$ a disabled founder remains disabled, so the faithful case starts enabled. For $c=1/2$ the comparison uses the same disabled founder on both sides. In either comparison the off state still attempts the ordinary launch and can pass the switch on. Eleven or fewer connections cannot do better than twelve.

There is a direct positive bound for $w=13,c=1/2$. In the always-on subtree keep only children whose on setting is copied intact. Its mean factors obey
$$
(1+13\kappa/z)(1-1/(2z))\ge 1+1.019/z,\qquad z\ge13 .
$$
From generation one the product bound in §9 gives survival at least $0.019/(14+0.019)$ from a single enabled child. From the initial disabled parent, separation, at least one kit, an intact first link and a switch to on have joint probability $q_0 p_+ s_*/26$. Multiplying gives a lower bound above $0.00002197$. This proves positivity without using a rounded estimate of a long-run probability.

### A single stock and a fixed policy comparison

Provide thirteen physical connections. Allow a controller to retire templates, leave some connections unused or reduce q from one when enabled. A disabled template can engage only at $q_0$. The update errors are imposed by the device and act on the inherited bit, not on the chosen q. They cannot be inspected in advance or bypassed. All arms can observe past records. There is no extra output for idle wires. With a cap of twelve selected addresses per job, even a controller selecting a different set every time before the address is reported has at most the twelve-address success law. Uniformity makes the physical identity of the selection irrelevant to the child law. That strongest capped process dies by (7).

On the unrestricted hand, always engage, sort whenever enabled and use all connected repair opportunities. Couple any rival to this policy on common child addresses, contact draws and settings. On any common engaged site a separation for the rival can be shared by the maximal policy. The latter also keeps any repair the rival made. All surviving common children have the same inherited setting. Thus the maximal policy has every live address the rival has, with independent additional subtrees available when it gets extra children. It maximises survival at every deadline. Under an unknown fixed set of at least w connected addresses, the same procedure of sending the spare wherever the wiring permits works across all such sets. Equation (7) with the minimum w supplies the worst-case positivity test. This is robustness in continuation probability. It is impossible to guarantee continuation on every outcome since a job can deliver no kit.

With $w=13,c=1/2$ let $\delta=13\kappa-1/2>1$. The maximal policy has $\mathbb E X_t=\Theta((t+1)^\delta)$ by §9. The same order holds from any single child of either type starting at any fixed finite date, with different constants. Since no rival exceeds the maximal population in this coupling, §7 gives $D_n=O(n^\delta)$ uniformly and the excess differs from $(C-b)\mathbb E N_n$ by $O(n^\delta\log n)$. Any fixed rival forgoing a job or a child with positive probability at a finite date loses $\Omega(n^{1+\delta})$ expected jobs by the missing subtree. To see this choose a particular missing address with positive probability at that date. Its fresh descendants in the maximal process are independent of the earlier event conditional on its type. For a forgone job, the maximal job has a positive chance of producing such a child. For $b<C$ the maximal policy therefore beats this rival in the indefinite comparison. Choices affecting no physical outcomes can tie. The same proof works at twelve connections since $12\kappa-1/2>0$, though even the maximal policy then dies almost surely.

For this inherited process, (6) gives $\Delta H_n=\Theta(n^{1+\delta})$ at $b=1$ on thirteen connections. The corresponding exponent on twelve is $1+12\kappa-1/2$. Offers to discard damaged histories have not entered this comparison. The power calculation includes the large families in histories that later die.

### Did a surviving line actually require repairs?

For a descendant i count $R(i)$ on its unique path back to the founder. Add one only if the child on that path had a broken connection and was actually restored by a spare. A repaired sibling earns no mark. In an auxiliary probability calculation retain each such repaired edge independently with probability $v\in(0,1)$. Keep every other edge. This thinning is a proof device and adds no physical history bits.

If the real tree has even one descendant with $R(i)\le k$, choose one using the real record. It remains on the thinned tree with conditional probability at least $v^k$. The thinned tree has exactly the same offspring calculation with $\gamma=w\kappa$ replaced by $v\gamma$. Thus for $v\gamma-c<1$ the upper bound in §9, or (4) for the faithful case, gives
$$
\Pr\{\exists i\text{ at }n\text{ with }R(i)\le k\}
\le v^{-k}\Pr(\text{thinned tree reaches }n)
\le K v^{-k} n^{-(1+c-v\gamma)}.
$$
Take $k=\lfloor r\ln n\rfloor$ for $r|\ln v|<1+c-v\gamma$. The bounds are summable along $n=2^j$. Every later descendant has a preceding ancestor at the last power of two and the marks never decrease. This proves almost surely on continuation
$$
\liminf_{n\to\infty}\min_{i\text{ at }n}R(i)/\ln n\ \ge r.
$$
At $v=1/2$, take $r=1$ for thirteen connections and $c=1/2$, or $r=0.65$ for nine faithful connections. The first inequality has strict slack since $1.5-13\kappa/2>\ln2$. Thus every surviving ancestry eventually uses indefinitely many real repairs, even though the chance of making a repair at a given job tends to zero. This conclusion is about causes in an ancestry. It does not say each of those repairs was indispensable to every other surviving family.

## 11. Reproduction and scope

Run [verify.py](verify.py) with Python 3.10 or later and the standard library. [Recorded output](checks.txt) includes exact counts, bounded calculations and separately labelled numerical illustrations. The sign checks normalise log arguments to $[1,2]$ and use the odd expansion of $\ln x$ in $z=(x-1)/(x+1)$ through power 55 with remainder at most $2 z^{57}/(57(1-z^2))$. Fixed survival roots are bracketed by rational bisection on the polynomial. The two-type probability and finite Bellman traces are floating point. The proofs of the limits use inequalities.

Every deadline is a comparison on a common supplied tree, with unused equipment active, damage independent across addresses and all final products accessible as records. Infinite statements require continued supply. Replacing independent failures with shared ones, granting arbitrary control over exits, permitting multiple jobs to pool parts, erasing records, feeding idle assembly back into lost lines, or imposing a fixed cap on descendants changes the problem. The apparatus models an inherited capability. The survival of all possible valuers, felt desire, and ethical sufficiency would each require further arguments.
