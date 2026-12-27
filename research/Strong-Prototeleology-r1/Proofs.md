# Proofs · When a lineage has to make its own conditions

[Research note 55](Strong_prototeleology.md) · [Exact arithmetic](verify.py) · [Output](checks.txt)

## 1. A consequence of finite passive lifetime

Fix the pattern or capability whose transmission is being tested. The state includes the operative parts of its surroundings, such as the stores left by earlier activity. Replacement by a different bearer counts. Loss means that no descendant can continue the transmission. It is absorbing for this test. Independent immigrants cannot score as descendants.

At each live state x there is a specified, nonempty menu of passive transitions. It keeps the same external supply and disables a specified route by which activity changes the future conditions of transmission. Grant the passive comparison every remaining available control. The choice of this intervention is empirical. Changing it can change the answer.

For now there are finitely many states and controls. Let $L_0$ be the set of live states. Form $L_{j+1}$ by retaining the states of $L_j$ with at least one passive action supported entirely inside $L_j$. The decreasing sequence stabilises.

* If it stabilises on a nonempty set, a passive policy can stay there with certainty. Test reachability from the states of interest.
* If it empties at step k, no passive policy can guarantee k live transitions from any state. This follows by induction on the number of steps. The finite menus attain their finite-horizon maxima. Thus for some $\epsilon>0$ every passive policy loses transmission within k transitions with probability at least $\epsilon$, uniformly over the earlier history. Survival over j blocks is at most $(1-\epsilon)^j$.

In the second case the greatest expected number V of remaining live periods under passive control is bounded by $k/\epsilon$. Equivalently compute it by starting at zero and repeatedly applying the recursion below. The geometric bound makes the limit finite. Set V to zero at loss. For a live state,

$$
V(x)=1+\max_{a\ {\rm passive}} E_a[V(X')\mid x].
$$

This is a lifetime calculated from the passive physics. No criterion for what a participant prefers has entered. The construction works with more general states whenever a bounded V satisfying this equation exists. A working state can omit read-only history registers if they cannot affect the transitions or the passive menu.

For the actual transition at time t let $G_t$ be its conditional expected next V minus the best passive conditional expected next V, measured at the **same present**. Take $G_t=0$ after loss. Write $I_t$ for the live indicator. Then

$$
E[V(X_{t+1})\mid\mathcal F_t]=V(X_t)-I_t+G_t,
$$

$$
\boxed{\displaystyle
\sum_{t<S} E G_t=\sum_{t<S} E I_t - V(X_0)+E V(X_S).}
$$

Here $\mathcal F_t$ can include all preceding choices and observations. The gain measures the consequences left by one step if the active route is disabled immediately afterwards. It can be negative. The best passive alternative can change with the state.

In particular the expected number of steps with $G_t>0$ is at least $(\sum E I_t-V(X_0))/V_{\max}$. A stronger path statement follows. Subtract the conditional mean from each next V and sum to obtain $M_S$. Cross terms have zero mean by conditioning, so $E M_S^2\le S V_{\max}^2$. The probability of staying live through S steps while $\sum G_t < S-V(X_0)-\eta S$ is at most $V_{\max}^2/(\eta^2 S)$ by the second moment bound. This is a joint probability, with no division by the probability of survival.

Along $S=j^2$, the tail of the sum of those deviation bounds tends to zero. Bounded increments fill the gaps between squares. Thus $M_S/S\to0$ almost surely. On indefinite continuation, almost surely,

$$
\liminf_{S\to\infty} S^{-1}\sum_{t<S}G_t\ge1,\qquad
\liminf_{S\to\infty} S^{-1}\#\{t<S:G_t>0\}\ge 1/V_{\max}.
$$

This establishes recurrent positive causal effects whenever indefinite continuation has positive probability under these hypotheses. For systems that eventually fail with certainty use the finite statements. The result has no content about fresh history entropy until the physical cost and effects of the active route are specified.

## 2. The line and its two empty receivers

Use the stations of [note 30](../Local-Generativity-r1/Local_line.md) and direct pulse records of [note 54](../Selection-for-Generativity-r1/Selection_for_generativity.md). A season has T rounds, $M=T+1$ stations on a line, $B=TM$ station-rounds per line. An occupied line begins with one founder workshop at the left. An unoccupied line has only ordinary stations. Both produce throughout. Only a working parent can transmit a construction rule.

The workshop prefix can convert the next station at most once each round. The child works from the next round. During conversion its parent and the new site use the conversion law. Every link produces a fair command in every round. The inherited depth-d rule converts on a positive boundary command until d conversions have occurred. In bounds on **all** policies, let a controller order conversion or waiting before a round's pulses, using the previous record, the current commands and supplied randomisers. No extra command entropy is available. In this experiment the common command records exist even if overruled. The controller has no access to future draws or the later selection of output addresses.

Every station-round supplies two equal pulses. The first goes left or right with equal probabilities. The second takes the other port with probability x. Its split indicator is independent of the first direction. Draws are fresh given the modes. The three values of x are

$$
p=1/16\quad\text{(ordinary)},\qquad
u=1/2\quad\text{(working workshop)},\qquad
v=1/64\quad\text{(conversion)}.
$$

Store all outputs. At handover, sample two distinct addresses in uniform random order, independently of production. Call them A and F. Discharge A to two initially empty ports. Each stores at most one unit and any excess goes to an accounted dump. Each stored unit lasts to firing independently with probability $\rho$. Then discharge F. Each port with at least two units starts one transmission. Record all unused pulses, losses and transfers. The switch gates an already supplied copying operation. It does not power the next season. Two addresses have to be served in sequence, with adequate time and storage supplied on identical terms.

For the intervention add **one ordinary pair per line in every arm**. The comparison routes this independent pair into the charging contact in place of A and sends the displaced pair to the dump. Both records always remain. This leaves a parent's production and firing signal unchanged at the point of intervention. Later population sizes can differ.

Write $K$ for the number of splits among the B main pairs,

$$
q=\frac{E K}{B},\qquad z=\frac{E[K(K-1)]}{B(B-1)},\qquad
w=z/q=P(A\text{ splits}\mid F\text{ splits}).
$$

All these probabilities may be conditional on the state before the line runs. The formulas follow by sampling without replacement, including for adaptive policies. Counting both ports means that even a dependence of port orientation on earlier events cannot bias which receiver is sampled.

If F stays together exactly one successor starts. If F splits, the number that start is the number of occupied ports that retained their charge. With Y the number of starts,

$$
P_2=P(Y=2)=\rho^2 z,\qquad
P_0=P(Y=0)=(1-\rho)(q-\rho z),
$$
$$
\boxed{\displaystyle m=E Y=1+q[\rho(1+w)-1].}
$$

The probability of a usable reserve at a uniformly selected port given a split at firing is $\rho(1+w)/2$. Thus the half-reserve threshold in note 54 follows from the lineage's own earlier outputs. With the ordinary charging intervention $w=p$. For $\rho=7/8$ the original threshold is $w>1/7$. The intervention gives $m=1-9q/128$.

A line whose law is copied faithfully into independent daughters with no population cap is a branching process. Iterating $P_0+P_1 x+P_2 x^2$ from zero gives extinction by successive horizons. The limit is the least fixed point in $[0,1]$. For $P_2>0$ it is $\min(1,P_0/P_2)$. In particular $m=1$ with $P_0>0$ still gives certain extinction. This is the standard [Galton–Watson calculation](https://galton.uchicago.edu/~lalley/Courses/312/Branching.pdf#page=4). The unlimited process is an idealisation. Section 6 uses a hard capacity.

## 3. Whole-field accounting

All lines have the same clock, link records, randomisers, address draws, reserve-loss trials for both ports and copying-error trials for both potential successors. Generate and retain these even on empty lines or unused attempts. Production laws are primitive draws of the recorded model. Inactive sites continue ordinary production. Conditional on the retained past and these auxiliary inputs, modes are determined as each round is reached. Include failed transmissions and rejected excess offspring. No extra stochastic transformation is hidden in the copying step.

Let $W$ sum the numbers of workshops at the start of all rounds, D count conversions and $h$ denote binary entropy. Define

$$
a=u-p=7/16,\quad b=u+p-2v=17/32,\quad
g=h(u)-h(p),\quad c=h(u)+h(p)-2h(v).
$$

Relative to the common contribution of an entirely ordinary line, expected extra bits J obey

$$
J=gE W-cE D,\qquad B(q-p)=aE W-bE D.
$$

One pulse direction contributes one bit and the split indicator contributes $h(x)$. A conversion replaces two outputs for that round. The formula follows by the chain rule, conditioning in physical order. It holds even when a controller responds to past pulses. The all-ordinary contribution is an accounting constant. In direct comparisons the populations start identically and the same number of lines run throughout. If $\mathcal H_S$ is joint entropy in bits through S seasons and $\mathcal H_S^{\rm base}$ is the common contribution,

$$
\mathcal H_S-\mathcal H_S^{\rm base}
 =\sum_{t=0}^{S-1} E\!\sum_{\text{occupied }i} J_{ti}.
$$

There is no second contribution for observing which programmes are present. That information already follows from the record. Here and below a bit means a bit of log lushness in the retained history model. An entropy of the law is distinct from the surprise of one realised history.

## 4. A uniform limit on shallow controllers

Expose the B split indicators in causal order. Let $x_i$ be their probabilities conditional on the earlier draws and current modes. Put $A_*=\sum x_i=Bp+aW-bD$ and $Z=K-A_*$. A direct expansion with conditional expectations gives

$$
E Z=0,\qquad E Z^2=\sum E x_i(1-x_i)\le E A_*,\qquad E Z^2\le B/4 .
$$

The first j conversions cannot occur earlier than rounds 1 through j. For $T\ge16$,

$$
T+D(D-1)/2\le W\le T+ DT-D(D+1)/2\le B/2 .
$$

In particular $A_*\ge Bp+aT-5/8\ge Bp$ by minimising over integer D. Under a limit $d\le T/8$ a looser upper bound is

$$
A_*\le U=Bp+aT+(aT-b)T/8,\quad
U/B \le c_0=p+a/8+(a-a/8-b/8)/17=0.135799632\ldots .
$$

The following step accounts for an adaptive controller building after seeing earlier successes. Pathwise $K^2\le U K^2/A_*$. Expand $K^2/A_*=A_*+2Z+Z^2/A_*$. With $E K=E A_*$,

$$
w\le \frac{U+U/(Bp)-1}{B-1}
\le c_0+\frac{c_0+c_0/p-1}{271}
<0.140629<1/7.
$$

Thus $m\le\beta<0.999879$ for every capped policy at $\rho=7/8$, using $q\ge p$. This allows arbitrary scheduling, including responding to earlier production.

For the unrestricted fair rule, $E W=T+T(T-1)/4$, $E D=T/2$, so $q=11/64-3/(64M)$. Nonnegative variance gives $w\ge(Bq-1)/(B-1)\ge0.16605166\ldots>1/7$. This one fixed storage law separates the two classes for **all** $T\ge16$. Both inequalities have slack. For any proposed finite cap d, choose $T\ge\max(16,8d)$.

The unrestricted line also produces more bits than every such capped line. A capped one earns at most $gT(d+1)$. Subtraction gives an advantage at least $T[g(T/8-1/4)-c/2]>0$. At $T=16$ this exceeds 9.715 bits. All rivals have the same clock and production opportunities.

## 5. The least breadth compatible with replacement at sixteen rounds

The previous section bounded depth. Here **all** depths and timings are allowed. At $T=16$ the following inequality holds for every permitted causal policy,

$$
\boxed{\displaystyle J\ge 18.90428 + 2287.27(m-1).}
$$

Here is a finite proof by backward induction. For a price L in bits, maximise $L(m-1)-J$. The price is used to prove an inequality. It is absent from the physical dynamics. After t rounds let k be the number of completed conversions and s the number of splits so far. For $B=272$ the terminal payoff is

$$
V_{16}(k,s)=L\left(\frac{7s(s-1)}{8B(B-1)}-\frac{s}{8B}\right).
$$

A decision $j\in\{0,1\}$ waits or builds. There are $k+1-j$ working workshops, $2j$ stations in conversion and $M-k-1-j$ ordinary sites. If the next round gives l splits, its probability $P_{k,j}(l)$ is the coefficient of $x^l$ in

$$
(1-u+ux)^{k+1-j}(1-v+vx)^{2j}(1-p+px)^{M-k-1-j}.
$$

Use

$$
V_t(k,s)=\max_j\left\{-g(k+1)+cj+
\sum_l P_{k,j}(l)V_{t+1}(k+j,s+l)\right\}.
$$

Earlier records cannot improve on this maximum. They can pick a decision but cannot change its conditional production law or the later address draw. A random mixture cannot exceed its best component. Conversely the decisions attaining this maximum give a causal table. Omitting the running bits, taking $L=1$ and restricting k gives the best possible excess reproduction at each depth.

[The checker](verify.py) uses integer polynomial coefficients and a common denominator at each time. It encloses natural logarithms with the first 18 terms of the series for $2\operatorname{atanh}((x-1)/(x+1))$ on $1\le x\le2$. The omitted positive tail is bounded by a geometric series. Rounding g down and c up at eleven decimal places gives an upper bound on the maximum. At $L=2287.27$ this maximum is below $-18.90428$.

For the converse generate two decision tables with prices 2287 and 2288 by this same integer rule. Choose the latter with probability 0.14595327 from a common recorded randomiser and otherwise the former. The checker evaluates the resulting surplus and workshop and conversion totals. The surplus is strictly positive and the expected gain is below 18.90431 bits. Thus the infimum of J with $m\ge1$ lies between **18.90428 and 18.90431 bits**. A near-critical rule need not have an appreciable survival probability.

The inequalities are about expected contributions under the complete history law. A single lucky run can continue for many seasons with low production. A founder allowed to work but prevented from building adds $16g=10.6033589\ldots$ bits. The lower bound at replacement exceeds this by 8.3009 bits.

### Population version

For any inequality $J\ge h+L(m-1)$ with $L\ge0$, write $N_t$ for the number of occupied lines. The next population can be no larger than the number of starts. Sum the inequality over parents and seasons, conditioning before each run. With no immigration,

$$
\boxed{\displaystyle
\mathcal H_S-\mathcal H_S^{\rm base}
\ \ge\ h\sum_{t<S} E N_t+L(E N_S-N_0).}
$$

This permits copying errors, changing policies, overflow and low-output generations financed by earlier expansion. Starting resources enter once. The bound holds before conditioning on survival. It need not hold separately on an outcome selected after the fact.

## 6. Finite space and the origin of a building lineage

Maintain C available lines every season. Every active parent retires after its attempt. Start a new line for each successful copy up to C, resolving overflow by a fixed order with no access to future draws. The remaining lines run ordinary production. Conditional on parental types the trials are independent across lines. No dead line spontaneously produces a successor. Fresh working sites, storage, drive and timing are provided for the requested number of seasons.

### Faithful copying

For the unrestricted fair parent put $r=P_0/P_2<1$. Without overflow the conditional expectation of $r^{N_{t+1}}$ given n parents is $r^n$. At a cap, cutting the excess raises this by at most $r^C$ when $n>0$. Thus from one founder, with $\lambda=1-r^C/(1-r)>0$,

$$
E[1-r^{N_t}]\ge(1-r)\lambda^t,\quad
P(N_t>0)\ge(1-r)\lambda^t,\quad
E N_t\ge\lambda^t .
$$

The multiplicative step uses $1-r^n\ge1-r$ for live states. The last bound uses $1-r^n\le n(1-r)$. For $T=16,C=128$ the checker verifies $1-\lambda<5.4\cdot10^{-12}$ and survival above 0.1928 at a billion seasons. At the same capacity every depth-two policy has $E N_t\le\beta^t$ with $\beta<\lambda$. The first-season breadth lead from §4 therefore remains positive in the **increment** of the full joint entropy at every finite season. This compares unconditional laws starting with one occupied line.

### Start with depth zero and allow symmetric one-step errors

Use $C=2048$, $T=16$. The founder can operate but cannot build. Each successor inherits its parent's limit modified independently by +1 or −1 with probability 0.01 each. Otherwise the limit stays unchanged. Outward edits at 0 and 16 stay at the endpoint. The same error law is used in the controls. The step itself has no preferred direction before endpoint clipping.

Here is a certificate that needs no estimate from rare simulated survivors. Let $x_d$ be the following integers divided by $10^8$, in order from 0 through 16.

~~~text
1410917   2025280   3346920   5442451   8172485   11142555
13869439  16014267  17483803  18375925  18865993  19117149
19242081  19304483  19335982  19351462  19357819
~~~

Let $\bar x_d=(98x_d+x_{d-1}+x_{d+1})/100$ with reflected endpoints. Direct rational substitution gives, for every d,

$$
m_d\bar x_d-P_{2,d}\bar x_d^2\ \ge\ x_d+10^{-9}.
$$

The vector was found by iteration and rounded down with slack. Its derivation has no bearing on the certificate. To verify the inputs, the checker computes the first two factorial moments and independently propagates the entire split count distribution at every depth. It sums over fair boundary outcomes and uses the coefficient law from §5.

For a population of types $d_i$ let $\Phi=1-\prod_i(1-x_{d_i})$. The left side of the inequality is the expected value of this function on the children of one parent. Independence multiplies the complementary factors. Before capping, the conditional expected next value is at least the present value. Overflow costs at most $(1-\min x)^C$ because C lines remain in that case. Hence

$$
P(N_t>0)\ \ge\ E\Phi_t\ \ge\ x_0-t(1-\min x)^{2048}
>0.01387\quad(0\le t\le10^9).
$$

Moreover $\Phi\le(\max x)N<0.194N$ for a nonempty population. The inequality in §5 now gives

$$
\mathcal H_S-\mathcal H_S^{\rm base}>1.35S-2287.27
\quad(1\le S\le10^9).
$$

Two comparisons start with the same dormant founder and equipment.

1. With the independent ordinary charging pair, $q\ge p$ implies $m\le1-9/2048$ for every policy. Survival by season 10,000 is bounded above by $(1-9/2048)^{10000}<8\cdot10^{-20}$. Since $J\le gB/2$, the whole expected excess over the ordinary lines through **any** horizon is bounded by $(gB/2)2048/9$. This and the initial price sum to less than 23,000 bits.
2. Keep the original charging circuit and permit **any** schedule with at most two conversions along a line. The exact recursion gives $m<1-0.001444$ and $J\le48g$. Even allowing these rivals their best schedule immediately, their cumulative upper bound plus the initial price is below 24,500 bits.

At 20,000 seasons the transmitted rule starting at depth zero therefore earns over **4,000** and **2,500** extra bits respectively, including the unsuccessful paths. The bound against each control stays positive for all later finite horizons. After a billion seasons the lower bound need no longer grow as written, but each active contribution remains positive here since $W\ge T+D(D-1)/2$ and $gW-cD>0$ at $T=16$. The controls were bounded for their entire remaining life.

A hard cap with no immigrants entails eventual extinction. Each parent's failure probability is bounded below by a positive constant here, and the chance of losing all parents in one season is at least that constant to the power C. Long retention and indefinite survival must be distinguished. The accumulated lead at fixed C does not imply a strictly positive limiting difference in bits per season.

## 7. What actually happened in the ancestry of a survivor?

A gain in the expected sum of occupancies could have been generated by branches that died out. The following bound uses the transmission history of each present line.

Let $I=1$ if a parent **actually completed** at least three conversions within its season and zero otherwise. Its third conversion requires a workshop made by another workshop to build again. Let $R_j$ count such seasons along the ancestry of line j after S handovers. Count a season at most once, whatever the number of conversions. No counter value or unused permission contributes.

Here is a simple argument valid at any threshold d for which the capped policies have mean offspring at most $\beta<1$. Set I to mark exceeding d, and take $\rho=7/8$. Couple an unrestricted policy to one that agrees until it would convert beyond d and then waits. On paths without that attempt they agree throughout. Once the attempt is made, the unrestricted parent has conditional mean at most $2\rho$ and the capped one at least $\rho$. These bounds hold at every completed production record by the empty-receiver law. Both hold conditional on the record up to the decision because the selector and losses are still hidden. Consequently

$
E[Y\,2^{-I}]\le \beta
$

uniformly before each line starts. This proves recurrence of actual use where the probability of survival permits the comparison. A sharper bound is possible on the sixteen-round line.

Use the recursion of §5 with **no** running payoff and terminal value

$
V_{16}(k,s)=t^{\mathbf 1\{k\ge3\}}
\left[1+\frac{7s(s-1)}{8B(B-1)}-\frac{s}{8B}\right],
\qquad t=0.973 .
$

The letter t here denotes a proof parameter. The apparatus does not use it. The integer recursion gives $\sup E[Y t^I]=0.998573229176\ldots < b_*=0.998574$ over **all** permitted controllers. The threshold counts the conversions of the parent in the current season. Its descendants can have any allowed programme.

Each accepted child inherits the weight of its ancestral line multiplied by $t^I$. Overflow can only decrease the sum. Conditional expectation and induction from one founder give

$
E\sum_{j\ {\rm present\ at}\ S} t^{R_j}\le b_*^S .
$

One present line with $R_j\le r$ contributes at least $t^r$. Therefore

$
P(\exists\,j\text{ present with }R_j\le r\mid N_S>0)
\le \frac{b_*^S}{t^r P(N_S>0)} .
$

This explicitly pays for conditioning on survival. A very rare survival event could make the bound useless. For the dormant founder of §6 we have an independent lower bound of 0.01387 on the denominator's survival factor at both horizons below.

| Seasons | Maximum count r in the exceptional event | Conditional probability of even one such surviving line |
|---:|---:|---:|
| 20,000 | 375 | less than $8.4\times10^{-7}$ |
| 1,000,000 | 50,000 | less than $3\times10^{-24}$ |

Ancestors can be shared between survivors. The bound covers them together and requires no independence of the different surviving ancestries. It forces repeated construction among those ancestries. It does not bound their realised surprise or require every construction to be individually profitable.

## 8. The sharp large-line result

Now let the storage survival probability vary. Write

$$
P=A_*/B,\qquad \bar p=p+a/2=9/32,\qquad
f(x)=\rho x^2-(1-\rho)x .
$$

Pathwise $p\le P\le\bar p$ for $T\ge16$. Uniformly over all policies $q=EP$ and $z=E P^2+O(B^{-1/2})$. For a direct bound, sampling without replacement changes $E(K/B)^2$ by at most $1/[4(B-1)]$. Also $|x^2-y^2|\le2|x-y|$ on the unit interval and $E Z^2\le B/4$. Therefore

$$
|m-1-E f(P)|\le e_T=\rho\left(\frac1{\sqrt B}+\frac1{4(B-1)}\right).
$$

No independence of the controller's successive decisions was assumed.

### High losses

If $\rho\le 32/41=1/(1+\bar p)$, every policy has $m<1$ even at the endpoint for $T\ge16$. Indeed the greatest possible $A_*$ is $U_*=B\bar p-bT+5/8$. An early conversion with j rounds left earns $aj-b$. Taking all rounds except the last two maximises their sum. The moment inequality of §4 gives

$$
w\le [U_*+U_* /(Bp)-1]/(B-1)<\bar p .
$$

For the last step it suffices that $bT>5/8+\bar p/p-1+\bar p$, true at these T. With fixed T the ceiling is uniform across all histories.

### Intermediate losses

If $32/41<\rho<16/17$, then $f(p)<0<f(\bar p)$. Let

$$
L_*=\frac{f(\bar p)-f(p)}{\bar p-p}>0,\quad
\alpha=\frac{-f(p)}{f(\bar p)-f(p)},\quad
\ell=c-gb/a>0.
$$

As f is convex, its chord bounds it from above on the interval, even when the programme concentrates its construction on rare histories. Hence

$$
m-1\le f(p)+L_*(q-p)+e_T .
$$

Using the exact identity $J=(g/a) B(q-p)-\ell E D$ and $D\le T$ gives the explicit certificate

$$
\boxed{\displaystyle
J\ge B\,\frac{g\alpha}{2}
+\frac{gB}{aL_*}(m-1)-\frac{gB}{aL_*}e_T-\ell T .}
$$

The last two costs grow at most linearly in T. Apply the population inequality of §5 for changing policies, overflow and mixtures. The boundary term is counted once, so any family with many expected occupied seasons per initial line must meet the same limiting lower bound per occupied station-round. Here the limit requires both growing T and a negligible initial population relative to the expected sum of occupancies.

The asymptotic bound is sharp. A working founder that never builds has $P\to p$ and $J/B\to0$. A policy converting every round has $P\to\bar p$ and $J/B\to g/2$. Give the latter any fixed probability slightly larger than $\alpha$, with the former used otherwise. Their average excess reproduction is strictly positive for all sufficiently large T. Taking the probability down towards $\alpha$ proves

$$
\lim_{T\to\infty}\inf_{\text{permitted policies with } m\ge1}\frac{J}{B}
=\frac{g\alpha}{2}.
$$

The same limit holds with $m>1$. At $\rho=7/8$, $\alpha=4/35$ and this is $2g/35=0.03786913905\ldots$ bits per station-round. An occupied line is the unit here. Unoccupied lines have already been counted in the comparison and their common contributions cancel. Each station-round uses two pulses.

Since $W\le T(1+D)$, this also forces $E D\ge(\alpha/2)(T+1)-O(1)$ at replacement. A uniformly bounded depth cannot suffice. The bound allows a substantial fraction of shallow lines, and the gain on every single round need not increase.

### Low losses

If $\rho\ge16/17=1/(1+p)$, a working founder that never builds gives $q=p+a/M$ and $w\ge(Bq-1)/(B-1)>p$ for $T\ge16$. Thus it can replace itself while $J/B=g/M\to0$. The infimum tends to zero since $J\ge gT+\min_D[gD(D-1)/2-cD]$.

All statements about H in these sections use the specified fresh pulse law. The retained-ticket controls in the [main note](Strong_prototeleology.md) show the exact scope of that premise.
