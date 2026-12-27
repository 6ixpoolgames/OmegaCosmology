# Proofs · A population can raise its own requirement for generativity

[Research note 57](Generative_ratchet.md) · [Numerical certificates](verify.py) · [Output](checks.txt) · [Predecessor](../Endogenous-Pressure-r1/Proofs.md)

## 1. A paid increase in storage

Time s counts completed seasons. Initially $K_0=N_0=16$ and the construction account is empty. There are K protected chargers, up to $2K$ lines and $K\le N\le 2K$ occupied lines. All parents retire. There is no immigration. Define $x=N/K-1$. Each occupied line has one request. Vacancies release their claims immediately.

A line has $T+1$ stations and T rounds, $T\ge16$. One workshop starts on the left. Only the rightmost workshop can convert a neighbour, one step to the right per round. A new workshop can build from the next round. The number D of conversions on a line equals the depth reached. W in the following two displays counts workshop positions at the starts of rounds, summed through the season. A station emits a pair of equal pulses. The first direction is fair and the second differs with probability

$$
p=1/16\quad\text{(ordinary)},\qquad
u=1/2\quad\text{(working)},\qquad
v=1/64\quad\text{(each of two sites converting)}.
$$

Draws are fresh given modes. All outputs are retained. With $B=T(T+1)$ pairs, R splits and binary entropy $h_2$, put

$$
a=u-p=7/16,\quad b=u+p-2v=17/32,\quad
g=1-h_2(p),\quad c=1+h_2(p)-2h_2(v).
$$

For a fixed length the firing split probability q, double split probability z and extra bits of joint history J obey

$$
q=E R/B=p+(aE W-bE D)/B,\qquad
z=\frac{E[R(R-1)]}{B(B-1)},\qquad
J=gE W-cE D .
$$

For variable T take expectations of these three quantities **after** the fixed-length normalisation. One transmitted rule gets one trial, regardless of length. Write $w=z/q$. Use $H=p+a/2=9/32$.

Two different addresses sampled uniformly in order after production supply the charge pair and firing pair. Give K uniformly chosen parents storage, independently of production. The assignment and sampled addresses are hidden until all moves have been made. Each of two ports stores at most one earlier unit if served, zero otherwise. Two units at firing start one successor. Record excess energy and unused signals. A served parent starts one plus a Bernoulli variable of mean z. An unserved parent starts a Bernoulli variable of mean $1-q$. Thus the expected count **before communal use or clipping** is

$$
m(x)=1-q+\frac{q+z}{1+x}=1+\frac{z-xq}{1+x}.
$$

The replacement test is $m(x)\ge1$. It is an absolute expected number of starts. An arbitrarily small subpopulation can be tested at the resident load without changing the apparatus. A different question asks whether the descendants actually survive.

### The construction account

The installer inspects exactly one randomly chosen served parent per season. If it has two starts, it receives one opportunity. Let $C(K)$ be the number of installation units required to add one protected place with its associated equipment. Let $L\in[0,C(K)]$ be units already installed towards it.

* If the account is incomplete, convert the second start to one unit. That start has no descendants. Increment L.
* If the account is full, use the next such second start to occupy the new row. Keep both starts, increment K and reset L to zero.
* No other event changes K or L. All other starts have their usual use. Accept up to twice the new K in an order drawn independently of rules. A full permutation implements any required restriction.

A spent start gates a supplied unit of assembly work in place of copying. A new row cannot run on that signal alone. Work stock, assembly time, drive and materials are charged to a common supply. The construction budget models a serial installer. The origin of the drive remains open.

Write $I_s$ for the inspected twin indicator, $h_s$ for the diverted start, $k_s=K_{s+1}-K_s$, $O_s$ for rejections and $F(K+1)-F(K)=C(K)+1$. Exactly

$$
I_s=h_s+k_s,\qquad
F(K_s)+L_s=F(K_0)+\sum_{j<s}I_j,\qquad
K_{s+1}\le N_{s+1}\le 2K_{s+1}.
$$

Each served parent contributes at least one child. On the step that adds a place the inspector has the extra child to fill it. This proves the lower inequality, including when all other lines fail to contribute an extra child. The mechanism rules out global extinction. It makes extinction of particular ancestries possible.

Use bars for arithmetic means over parents conditional on the current state. With $\xi_s$ the centred raw total divided by K, the exact pressure equation is

$$
(1+k_s/K)x_{s+1}
=(1-\bar q_s)x_s+\bar z_s+\xi_s-\frac{h_s+k_s+O_s}{K}.
$$

No pressure sequence or rate of growth has been supplied. A diverted start relieves current demand. Opening a new place also relieves it, including the denominator effect. If $K=N$ and every extra start instead instantly brings its own protection, $x=0$ is invariant. Expansion by itself is insufficient.

### Population limits used below

An admissible policy may depend on all prior seasons, shared plans and fresh private data as specified in each experiment. Condition on any common plan before independent line trials. No current private observations are exchanged between lines. New random bits outside the common sources are excluded. All schedules being compared have the same installer, allocation and admission rules.

1. **Growth.** Conditional on the present, $E I_s=\bar z_s$. Each split has conditional chance at least v, so any two fixed addresses both split with probability at least $v^2$. Thus $\bar z_s\ge v^2$. The averages of $I_s-\bar z_s$ tend to zero almost surely. For example the conditional exponential bound for a centred draw of range one is $\exp(t^2/8)$, from the upper bound $1/4$ on tilted variance. Iterating and summing the resulting exponential tails proves the assertion. Consequently K eventually exceeds a positive constant times $\sqrt{s}$ for the first cost below and times s for the second. The constants can be chosen deterministic. The upper bounds of those same orders follow from $I_s\le1$.
2. **Concentration.** For raw offspring counts, or counts whose children lie in any fixed set of types, conditional fluctuations divided by K tend to zero almost surely. Given allocation the parental contributions are independent in $[0,2]$. Preassign independent edit draws to potential children. Service stochastically increases the count for any given set because the first child has the same edit law and the second can only add to it. For positive exponential moments expand each factor as a nonnegative constant plus a nonnegative multiple of the service indicator. Each product of distinct indicators has expectation at most the product of its means by sampling without replacement. Use unserved indicators for negative moments. The two tails at deviation $\epsilon K$ sum to at most $2\exp(-\epsilon^2 K/4)$ by the same variance argument. On the deterministic eventual lower bounds on K these probabilities are summable. This proves the claim simultaneously for countably many fixed sets and tolerances.
3. **Clipping.** For distinct addresses the event of a split on firing but none on charging has probability at least $v(1-u)$, in either temporal order. The expected raw count divided by K is at most $2-\bar q+\bar z\le 2-v(1-u)$. Thus almost surely clipping occurs only finitely often. The installer changes at most one family in a season. Its fraction tends to zero. In particular
   $$
   x_{s+1}=(1-\bar q_s)x_s+\bar z_s+o(1).
   $$
4. **Shuffled control.** Randomly permute the accepted family sizes over the current parents before assigning rules and making copying errors. The direct arm draws and records the same permutation without using it. The total at that handover is unchanged. The expected type fractions in the control are exactly the current fractions multiplied by the editing matrix. Deviations for any fixed set are $o(1)$ almost surely. Conditional on the family sizes, exposing a permutation one entry at a time changes the conditional expectation of a count by at most four, by coupling two choices through one swap. Independent child edits have range one. Iterating the bounded exponential estimate again gives summable tails. The control preserves the marginal opportunity to edit and removes the association of inherited rule with family size.

These arguments concern a single process starting at finite K. No deterministic infinite starting population is used.

## 2. The expanding crossbar

Each of the $2K$ possible input lines has a founder station and one contact station for each of K protected outputs in a full switching array. A signal crossing one link a round traverses its row in $T=K$ rounds. All contacts emit even if another contact is ultimately used. A subsequent selection and routing interval is supplied. This fixes a physical reason for the changing production region. Other routing architectures need not have this cost or this length.

An extra row of protection adds one charger and $2(K+1)(K+2)-2K(K+1)$ stations. Charge one assembly unit per charger or station including its local links. Thus

$$
C(K)=4K+5,\qquad F(K)=2K^2+4K.
$$

A copied switch is initially off in every founder. Independently flip it with probability $\mu=1/100$ per copy, equally in both directions. When off, the founder works alone. When on, build on a fair positive command at the frontier without a depth limit. All links issue fair commands in either case. Neither type sees how many rounds remain.

For an enabled line the opportunities to act give independent fair bits $U_j$ because each frontier is selected before that round's fresh commands. Thus

$$
D=\sum_{j=1}^{T} U_j,\qquad W=T+\sum_{j=1}^{T}(T-j)U_j.
$$

The variance of the latter sum is $O(T^3)$. For a disabled line $D=0,W=T$. Conditional on the commands the pulses are independent. The two types' $(q,z,J/B)$ converge respectively to

$$
(h,h^2,g/4),\qquad (p,p^2,0),\qquad h=p+a/4=11/64.
$$

For the z limit, conditional split means divided by B converge in mean square and the diagonal correction is $O(1/B)$.

### A two-dimensional limit, including the effect of selection

Let f be the fraction enabled, $q(f)=p+f(h-p)$, $z(f)=p^2+f(h^2-p^2)$ and $W(f)=z(f)/q(f)$. From here $W(f)$ denotes a **load**, distinct from the earlier workshop sum. Write $m_j(x)=1+j(j-x)/(1+x)$ for $j=p,h$. By §1, almost surely

$$
x'=(1-q(f))x+q(f)W(f)+o(1),
$$
$$
f'=G_x(f)+o(1),\qquad
G_x(f)=\mu+(1-2\mu)\frac{r(x)f}{1+(r(x)-1)f},\qquad
r(x)=\frac{m_h(x)}{m_p(x)}
=1+\frac{(h-p)(h+p-x)}{1+p^2+(1-p)x}.
$$

The first recursion has step size at least p and targets in $[p,h]$. All limiting loads lie there. On this interval $r>1$ and decreases with x. The map $G_x$ is increasing in f and decreasing in x. It crosses the diagonal once at $\phi(x)\in(1/2,1-\mu)$ given by

$$
\frac{2\phi-1}{\phi(1-\mu-\phi)}=\frac{r(x)-1}{\mu}.
$$

Indeed the derivative on the left is $[1/\phi^2+(1-2\mu)/(1-\mu-\phi)^2]/(1-\mu)>8$ for this $\mu$. The sign of $G_x(f)-f$ is positive below its root and negative above. Write subscripts $-,+$ for the lower and upper limits along one path. Monotonicity and continuity imply

$$
f_-\ge \phi(x_+),\qquad f_+\le\phi(x_-),\qquad
x_-\ge W(f_-),\qquad x_+\le W(f_+).
$$

For example $f_-\ge G_{x_+}(f_-)$ gives the first inequality. For the load bounds use the positive minimum step size. On the needed ranges $W'<0.086$ and $|r'|<0.134$. Hence $x_+-x_-\le0.15(x_+-x_-)$. Both sequences converge. Solving the scalar equation $f=\phi(W(f))$ gives

$$
f_* = 0.594608334974\ldots,\quad
x_* = 0.150145860103\ldots,\quad z_* = 0.019148895305\ldots .
$$

The last displayed value is $z(f_*)$. From the account, $K_s/\sqrt{s}\to\sqrt{z_*/2}=0.09784910655\ldots$ almost surely. Partial installations cost $O(K)$ and drop out of the squared-size limit. The shuffled recursion has $f'=\mu+(1-2\mu)f+o(1)$, giving $f\to1/2$ and $x\to W(1/2)=137/960$. Disabling the switch throughout gives $x\to p$. All three settings can add storage.

This proof also indicates the tolerance to changing the geometry. The same load and frequency limits hold when the service apparatus grows fast enough for the concentration estimates, its length tends to infinity and the number of production rounds equals the number of links. The exact speed of adding rows affects the clock and the total bits.

## 3. What an incoming rival must actually do

Give a rival the earlier pulse record, all previous seasons, common randomisers and arbitrary scheduling before each round's new pulses. Let $P=B^{-1}\sum_i p_i$ be the average of its predictable split probabilities. The differences of actual indicators from these probabilities are orthogonal by conditioning. Consequently $E(R/B-P)^2\le 1/(4B)$ and, uniformly over these rivals,

$$
q=E P,\qquad z=E P^2+O(B^{-1/2}),\qquad
J/B=(g/a)(q-p)+O(T^{-1}).
$$

The last remainder uses $D\le T$. The earliest and latest possible conversion times give

$$
T+D(D-1)/2\le W\le T+DT-D(D+1)/2\le B/2.
$$

In particular $aW-bD\ge aT-5/8>0$. If $D\le d$ on every history with $d/T\to y\in[0,1]$, then

$$
p\le P\le p+a(y-y^2/2)+o(1)=Q(y)+o(1)\le H+o(1).
$$

Since $q\ge p$, $w=z/q\le Q(y)+o(1)$. Building in the first d rounds attains that limiting bound. Thus along the actual trajectory the smallest hard cap allowing a mean start count of at least one, divided by K, converges almost surely to

$$
y_* = 1-\sqrt{1-2(x_*-p)/a}=0.22583386\ldots .
$$

For the upper bound take a fraction strictly above this number. The lower bound excludes every fraction strictly below. There is no rounding assertion at exact equality. In particular $137/960<Q(0.215)=0.14645078125<x_*$. A single fractional cap separates the two environments. Every fixed cap has $w\to p$ and limiting mean $0.99523724\ldots$. The enabled rule's limit is $1.00324714\ldots$. The accounting loss of one possible child across the population is $o(1)$ per parent, including for a test parent by uniform inspection. The signs with strict margins survive this cost. For the direct population, rejection probabilities also vanish.

The cap bounds the depth allowed on **every** history. An average depth is a different quantity. A programme can concentrate construction on a subset of histories.

### Sharp cost in log lushness

The chord bound $P^2\le(p+H)P-pH$ gives for any replacing policy at loads tending to $x_*$

$$
\liminf J/B\ \ge\
\frac{g}{a}\frac{p(x_*-p)}{p+H-x_*}
=0.04285901718\ldots .
$$

For attainability, mix a founder operating alone with a programme building every round except the last two. Their limiting P values are p and H. The chord is exact at both. Choose the probability of the latter just above $p(x_*-p)/[(H-p)(p+H-x_*)]$ and let the slack tend to zero after taking large lengths. A common retained randomiser can implement arbitrarily close rational mixtures. The resident mean per occupied station-round tends to $f_* g/4=0.09851321251\ldots$. The maximum tends to $g/2=0.33135496669\ldots$. The three quantities answer different questions.

### A statement about every surviving ancestry

Fix any $0<\eta<1/2$. Mark a parental season if $D\ge\eta K$. In the direct population, with probability one, for every sufficiently large integer n, **every line alive at season $2n$ has more than $0.59n$ marks among its ancestors in seasons $n,\ldots,2n-1$**. For instance $\eta=0.49$ works. There is no assertion that 59% of a short observation window must qualify.

To prove this, let $l=m_p(x_*)$, $b_1=m_h(x_*)$ and $\theta=\log(b_1/l)>0$, with natural logs. For a disabled parent the expected raw family size times $\exp(-\theta\,\mathrm{mark})$ tends to l. For an enabled parent the limit is $b_1 e^{-\theta}=l$ since the chance of fewer than $\eta K$ successes in K fair trials tends to zero and the family size is at most two. Rerouting a child to the installer or clipping only decreases this weight. By the [certificates](checks.txt),

$$
-\log l/\theta>0.59557>0.59.
$$

Choose a fixed neighbourhood of the limiting pressure and a lower bound on K so the conditional expected weighted offspring per parent is at most $\gamma<e^{-0.59\theta}$ throughout. Count descendants only until the state leaves this region. Iterated conditional expectation bounds the probability of any ancestry with at most $0.59n$ marks and no exit by $2(K_0+n)(e^{0.59\theta}\gamma)^n$. This is summable. The actual path stays inside the region eventually almost surely. This proves the claim without conditioning on future survival or assuming independence between cousins.

In addition, the fraction of all current parents with $D\ge\eta K$ tends to $f_*$ almost surely. The conditional deviation of each enabled line from its fair mean by a fixed fraction has exponentially small probability in K. A union bound over at most $2K$ lines is summable. Hence even the median realised depth divided by K tends to $1/2$.

### Complete field

Supply a common finite apparatus envelope through season S. Under either setting $K_s=O(\sqrt{s+1})$ deterministically, even if every inspection succeeds. Every unused cell, unused round and unselected line continues ordinary production. Pad to common service times. Supply and retain commands, permutations, address draws, edits and all other auxiliary randomness in every arm. One can use full permutations on the largest address sets and restrict them to obtain uniform samples. Assembly and activation are deterministic given the accounted records. Use fresh direct pulse preparation. By the entropy chain rule the full history entropy above the common ordinary contribution is

$$
\mathcal E_S=\sum_{s<S} E\sum_{i\ \mathrm{occupied}}J_{s,i}.
$$

Here $\mathcal E_S$ is a difference of log lushnesses in bits. The cost of a conversion already appears in J, and spent starts are absent from later families. This is a statement about the stipulated opportunity set. A different use of the assembly materials or a different entropy source would require a different baseline.

For the direct population, bounded convergence after scaling each season by $s^{3/2}$ and summing yields

$$
\lim_{S\to\infty}\frac{\mathcal E_S}{S^{5/2}}
=\frac{g}{10}(1+x_*) f_* (z_*/2)^{3/2}
=0.00004245980419\ldots .
$$

The factor $2/5$ comes from summing $s^{3/2}$. Substituting the shuffled constants gives $0.00002895208338\ldots$. Their ratio is $1.46655436\ldots$. This ratio compares only the **excess bits**. Any population with fixed cap d has $J\le gK(d+1)$ per line and at most $2K$ lines, giving $\mathcal E_S=O((d+1)S^2)$ uniformly over all its timings. The total advantage therefore diverges for each fixed cap from the same initial present. S counts complete seasons under a common padded clock. These powers are not asserted per second or for a closed universe.

## 4. Keep the distribution of jobs fixed

Here each new storage position needs one unit to install a module feeding two line inputs, $C(K)=1$ and $F(K)=2K$. External production tracks are supplied on the same terms to each input. The installer still spends a second start and needs a later one for occupancy. The length T of each job is independent of K, other jobs and the past. The theorem uses **any** fixed law on integers $T\ge16$ with unbounded support and $E T^2<\infty$. The numerical example uses $P(T=16+j)=(1/16)(15/16)^j$ for $j\ge0$.

The length is available at the start. Output pulses go to a remote recorder and are unreadable by the builders until the end. Builders can choose any timetable from T, the earlier seasons and fresh commands independent of the pulses. There is no option to refuse an assignment in exchange for another job. This information condition matters in §7.

Write A for the timetable building in all rounds except the last two. Type i builds in the first $\min(i,T-2)$ rounds. It starts at zero in every founder. The two-round stopping rule is part of the inherited family. Its optimality among all permitted timings is proved below. The experiment evolves the depth limit, taking the ability to implement this timer as given.

Write $q_i,z_i,J_i$ for averages over jobs, and $q_A,z_A,J_A$ for A. Define $\omega=z_A/q_A$. A programme can have a finite limit d but otherwise choose its timing separately on every job. Its replacement threshold is calculated **before** learning the assignment, with the optimally chosen response to the assignment included.

### A strict frontier over all pulse-blind schedules

Condition on a length and a realised timetable. Put $U=\sum p_i$ and $V=\sum p_i^2$ for the individual split probabilities of the B outputs. Conditional independence gives $q_T=U/B$ and $z_T=(U^2-V)/[B(B-1)]$. A conversion with j remaining rounds after it contributes the following increments compared with waiting at that time and holding all other build times fixed,

$$
\Delta U=aj-b,\quad
\Delta V=(u^2-p^2)j-(u^2+p^2-2v^2),\quad
\Delta J=gj-c .
$$

There is room for every subset of rounds. The increments add. All three are positive exactly for $j\ge2$, and $0<\Delta V/\Delta U<1$, $0<\Delta J/\Delta U<5$. Check j equal to zero, one, two and the limit at infinity since each ratio is monotone from two onwards. These signs derive the two-round stopping point without assigning a value to depth. For A,

$$
U_A/B=H-b/(T+1)+5/(8B)>1/4,\quad U_A/B\le H.
$$

The expression increases from its value at 16. For all other schedules $U/B\ge p$ by §3. Also $z_{A,T}\le q_{A,T}^2$ by the sum of squares bound, so $\omega\le H$. With $D_U=U_A-U\ge0$ the difference $V_A-V$ lies in $[0,D_U]$. It follows that

$$
(z_{A,T}-\omega q_{A,T})-(z_T-\omega q_T)
\ge \frac{D_U}{B}\left(\frac{U_A+U-1}{B-1}-\omega\right)
\ge \frac{D_U}{36 B}.
$$

Indeed $(5B/16-1)/(B-1)-9/32>1/36$ for $B\ge272$. This argument also shows A maximises z for each T. Averaging over lengths and timetables gives

$$
\boxed{\quad \omega q-z\ \ge\ (q_A-q)/36.\quad}
$$

Under a hard cap d, $q\le q_d<q_A$ because taking the earliest positive increments is best and $P(T>d+2)>0$. Thus $w\le\omega-(q_A-q_d)/(36q_A)<\omega$. There is a strict deficit for every finite cap. The uncapped schedule attains equality. The same argument shows $J\le J_d<J_A$ under a cap. A policy with $m(x)\ge1$ and $x\to\omega$ must have $q\to q_A$. On every fixed finite range of lengths this forces the probability of a timetable differing from A to zero since the smallest nonzero loss in U is strictly positive. The remaining expected bit loss tends to zero by integrability of B. Hence $J\to J_A$, in absolute bits per line. This conclusion is for any admissible replacing policy, even a different one at every date.

## 5. Why the population reaches the frontier from zero

At each transmission an edit is attempted with probability 0.02. At limit i, an attempt increases it by one with probability $(i+1)/(2i+5)$ and otherwise decreases it by one. Reflect the downward proposal at zero by staying there. Call the transition matrix P. The attempt rate is constant. At every positive i the drift is towards shorter chains. The bias weakens at high i. This last property is used below.

The neutral editing chain has a stationary probability distribution $\pi$ with

$$
\pi([i,\infty))=\frac{3}{(i+1)(i+3)},\qquad E_\pi i=5/4.
$$

Subtract consecutive tails to obtain the masses. Substitution gives $\pi_i P_{i,i+1}=\pi_{i+1}P_{i+1,i}$. Summing the tails from one gives the mean. The chain is stochastically monotone since the probabilities of crossing an edge in opposite directions sum to less than one. In the shuffled control the expected fractions follow precisely $\delta_0 P^s$ by §1. Thus at every date the mean inherited limit of a uniformly sampled occupant is at most 1.25. In particular its probability of limit zero is at least $5/8$. The inequality also bounds realised depth from above in expectation.

In the direct population let $f_s$ now be the vector of frequencies over nonnegative limits. From §1 and §4, $\limsup x_s\le\omega$ almost surely. Indeed the positive part of $x_s-\omega$ contracts by at least the factor $1-p$ up to a vanishing error. For each fixed coordinate the frequency recursion is, almost surely,

$$
f_{s+1}=\mathcal T_{x_s}(f_s)+o(1),\qquad
\mathcal T_x(f)=\frac{f\operatorname{diag}(m_i(x))P}{\sum_i f_i m_i(x)},\qquad
m_i(x)=1-q_i+\frac{q_i+z_i}{1+x}.
$$

The error is coordinatewise. There is no claim of uniform accuracy over infinitely many small counts.

### A comparison process at the hardest limiting pressure

Define $d_i=m_i(\omega)$. Every $d_i$ is strictly between zero and one, and $d_i\to1$. Let $M=\operatorname{diag}(d_i)P$. Write $\nu_n=\delta_0M^n/(\delta_0 M^n\mathbf1)$.

For ordered probability vectors write $f\succeq b$ if $f_j b_i\ge f_i b_j$ for every $i<j$. This is the likelihood ratio order, and implies first-order stochastic dominance by summing across each cut. Three facts suffice.

1. P preserves this order. Every two-by-two minor with increasing row and column indices is nonnegative. For the tridiagonal kernel the only possible negative product in a minor comes from the two off-diagonal transitions across the same edge. The diagonal product exceeds it. Expand a cross product of two updated measures and pair indices in increasing order to obtain a sum of old cross differences times these minors.
2. Common positive weighting and normalisation preserve the order. For $x\le\omega$ the ratio $m_i(x)/m_i(\omega)$ is nondecreasing in i. Indeed it equals
   $$
   \frac{1+t_i/(1+x)}{1+t_i/(1+\omega)},\qquad
   t_i=(q_i+z_i)/(1-q_i).
   $$
   Both $q_i$ and $z_i$ are nondecreasing, by the positive increments in §4. The numerator of the increment in z has the sign of $\Delta U$ since $U_{\rm new}+U_{\rm old}>1>\Delta V/\Delta U$. Hence $f\succeq b$ implies $\mathcal T_x(f)\succeq\mathcal T_\omega(b)$.
3. Consequently $\nu_{n+1}\succeq\nu_n$ by induction from $\nu_1\succeq\delta_0$. Any exact sequence with pressures at most $\omega$ dominates $\nu_n$ after n steps from **any** starting distribution.

We show that $\nu_n([0,D])\to0$ for every fixed D. Let $A_n=\delta_0M^n\mathbf1$. If the decreasing probability in such a finite interval had a positive limit, the strict loss $1-d_i$ there would force $A_{n+1}/A_n=\sum_i\nu_n(i)d_i$ to stay uniformly below one. But

$$
\lim_{n\to\infty} A_n^{1/n}=1 .
$$

Here is a direct proof. For any $\epsilon>0$, at sufficiently high indices all $d_i\ge1-\epsilon$, and each edit transition is at least $1-\epsilon$ times its counterpart in the homogeneous walk with probabilities $(0.01,0.98,0.01)$. Choose L consecutive such indices. There is a positive fixed weight path from zero to the first. On this block discard transitions leaving it. The homogeneous restricted matrix has positive eigenvector $\sin(\pi j/(L+1))$, $j=1,\ldots,L$, with eigenvalue $0.98+0.02\cos(\pi/(L+1))$ by the sine addition formula. The vector is bounded by one. Multiplication by M on the block therefore gives a lower exponential rate at least $(1-\epsilon)^2[0.98+0.02\cos(\pi/(L+1))]$. The fixed path cost disappears on taking nth roots. Send L to infinity and $\epsilon$ to zero. The upper rate is at most one. This proves the assertion.

### Transferring the comparison to the finite, noisy process

Fix a window of n transitions ending at an arbitrarily late time. Work on the probability-one event of the preceding bounds. Along any sequence of end times choose a subsequence on which all n+1 loads and all individual coordinates converge, by successive selection and a diagonal subsequence. At each date put any missing mass at a single extra point $\infty$. Use $m_\infty(x)=m_A(x)$ and $P_{\infty,\infty}=1$. This is only a device for taking limits.

The finite coordinates of the unnormalised update involve at most three inputs each. The normaliser converges because $m_i(x)\to m_A(x)$ uniformly for $x\in[0,1]$, so the tail can be replaced by its limiting value with uniformly small error. The missing mass follows the extended update by subtraction. Thus the limiting length-n segment follows the exact maps at loads at most $\omega$. The order comparison remains valid with the absorbing point appended. It follows that

$$
\limsup_{s\to\infty}f_s([0,D])\le \nu_n([0,D]).
$$

Let n tend to infinity. All fixed initial segments of the inherited limits vanish in frequency almost surely. There was no initial seed above zero and no jump over any intermediate limit. Since the averaged q and z now converge to $q_A,z_A$, the load recursion gives $x_s\to\omega$. The account gives $K_s/s\to z_A/2$. In particular the installer continues to buy relief. The population continues to fill it.

In the shuffled control the same upper bound on $\limsup x_s$ holds. Write $D_s=\omega-x_s$. Its negative part tends to zero. For all types $\omega q_i-z_i\ge0$. Type zero contributes at least $(5/8)(\omega q_0-z_0)$ in expectation by the neutral comparison. Hence

$$
E D_{s+1}\ge(1-q_A)E D_s+(5/8)(\omega q_0-z_0)-o(1).
$$

Use boundedness of the pressure errors for passage to expectations. In the stated geometric example $\limsup E x_s\le\omega-(5/8)(\omega q_0-z_0)/q_A<0.236$, compared with $\omega=0.262520960774\ldots$ under direct inheritance.

## 6. Successive requirements on one trajectory

For each d define $\Delta_d=(q_A-q_d)/36>0$. Almost surely, eventually every d-capped programme fails the raw replacement test by a fixed positive margin. This follows from §4 at $x_s\to\omega$ and $q\le q_A$. There are countably many d, so these statements hold simultaneously. The programmes under each cap can be chosen after observing the state.

There are also arbitrarily late seasons in which **a finite type actually present produces more than one expected accepted child per parent, after paying for expansion and rejecting overflow**. For any deterministic starting date stop N at the first season with $E[N_{s+1}\mid\mathcal F_s]>N_s$, including the starting date. Here $\mathcal F_s$ is the preproduction history including the realised type counts. Up to this stopping time the count has nonpositive conditional drift. The stopped count at every finite horizon has expectation bounded by the expected starting count. On the event of never stopping, $N_s\ge K_s\to\infty$. The bounded expectations force this event to have probability zero, by taking any fixed count threshold and then sending it to infinity. Apply this argument at every integer starting date. At each such positive-drift season the expected accepted counts sum to more than N, so some represented type exceeds replacement. Its inherited limit is finite because edits move by at most one. The raw mean can only be greater or equal, so $x_s<\omega$.

On **one trajectory** choose one such sufficient finite $d_1$. Wait until every cap through $d_1$ fails permanently, even before the shared cost. At a later positive-drift season choose a sufficient $d_2$ and repeat. These are retrospective witnesses. No gate in the process reads the chosen dates. The load can fall and the required depth need not rise at every single installation. Nor does an expectation above one ensure that a particular family will establish.

### Realised use

For a sampled current parent in the direct arm the number of actual conversions converges in distribution to $T-2$, and its mean converges to $E(T-2)$. Indeed $D=\min(i,T-2)$ and i escapes every fixed bound in probability while T is independent with finite mean. In the geometric example the mean tends to 29. Every fixed depth is exceeded at a positive limiting frequency $P(T>d+2)$, possibly very small.

For every fixed d one can also mark actual seasons with $D>d$ along every surviving ancestry. At $x=\omega$, a parent with $i\le d$ has expected raw offspring at most $1-\Delta_d/(1+\omega)$. For $i>d$ its mean is at most one, and the expected number of children on marked assignments is at least $P(T>d+2)/2$ since service alone guarantees one. Multiplying family sizes on those assignments by $e^{-1}$ therefore makes all expected discounted counts at most $1-\epsilon_d$, where

$$
\epsilon_d=\min\{\Delta_d/(1+\omega),\ (1-e^{-1})P(T>d+2)/2\}>0 .
$$

The bound stays below $1-\epsilon_d/2$ near $\omega$ uniformly in i by the common Lipschitz bound for service probabilities. Repeat the stopped ancestry argument of §3 with exponent one. Almost surely, for each fixed d and every sufficiently large n, every descendant at $2n$ has more than $\epsilon_d n/4$ such marked seasons since n. The fraction need not be uniform in d.

### The leading term in whole-field breadth

In the direct arm the conditional mean per occupied line converges to $J_A$ by integrability of B. By the account and bounded convergence,

$$
\lim_{S\to\infty} \mathcal E_S/S^2=(1+\omega) z_A J_A/4.
$$

This also equals the limit of the **optimal finite-horizon excess divided by $S^2$** over the whole pulse-blind timing menu. The upper bound is uniform even if the competitor knows S. First, $E K_s\le K_0+s z_A/2$ by the account. Write $e_s=E(x_s-\omega)_+$. Section 1 and the deficit bound in §4 give

$$
e_{s+1}\le(1-p)e_s+E|\xi_s|,\qquad
E|\xi_s|\le E\sqrt{2/K_s}.
$$

For the second bound, the conditional count variance is at most the sum of the individual variances by negative covariance under protection sampling, hence at most $2K_s$. Uniformly in all policies, $\sum_{j<s}I_j\ge s v^2/2$ except with probability at most $\exp(-s v^4/2)$ by §1. The account therefore makes the error tend to zero uniformly. Hence $e_s=o(1)$ uniformly and

$$
E N_s\le(1+\omega) E K_s+(K_0+s)e_s.
$$

Use $J\le J_A$ and sum over s. A fixed cap d permits replacing $J_A$ by $J_d<J_A$ in the upper bound. This leaves a strict shortfall. The result does not compare different architectures or imply that the population attains the optimum at any particular finite horizon.

## 7. Physical and mathematical limits

**Pulse feedback.** If the current pulse history becomes available during the fixed-distribution job, the sharp result of §4 is false for the geometric example. Follow A except on a 16-round job with no split before the last round. There, convert at the end. Given that history, compare remaining split means $U_1,U_0$ and square sums $V_1,V_0$ with and without conversion. The sign of the change in $z-\omega q$ is the sign of

$$
(-b)\left[U_1+U_0-\frac{V_1-V_0}{-b}-271\omega\right]>0 .
$$

Indeed the sum of the remaining means is at most 17, the ratio is positive and $\omega>0.26$. The exceptional event has positive probability. Truncating this improved policy at a sufficiently high **finite** depth preserves its strict gain by bounded convergence. Thus some finite cap can clear $\omega$ with pulse feedback. The first experiment's cap theorem already allows this feedback. The timing result here concerns the delayed-readout apparatus specifically.

**Clock and stock.** The unlimited models use continued supplies. They can be coupled to finite experiments. For a given horizon S the first array has a deterministic maximal size, obtained by awarding an opportunity every season. For the second reserve $2(K_0+S)$ inputs each season, set aside space for all possible copied limits through S and truncate job lengths at M. If any offered job would exceed M the two records might diverge. The chance is at most $2S(K_0+S)P(T>M)$. This tends to zero for fixed S. All finite assignment, editing, command and routing trials are drawn on every arm or padded with the same unused draws. A finite common time allowance can accommodate serial routing, recording and setup. Unused stations remain ordinary. Both constructions use a common supplied budget within each comparison. Measurements of the growing limit concern a sequence of these budgets. They do not supply an autonomous clock, a thermodynamic implementation of the randomness, or unlimited growth in a closed finite resource stock.

For entropy claims in the second apparatus, compare conditional expected excesses rather than raw record surprise. Through S the total is bounded by $2S(K_0+S)gE B$. Replacing a job by the truncated job changes its expected excess before divergence by at most $2g E[B\mathbf1_{\{T>M\}}]$ per input, using a coupled length. Subsequent policies can differ after the first truncation, at a cost bounded by twice the preceding total bound times the probability of divergence. This permits a common sequence of finite cutoffs with vanishing error in $\mathcal E_S/S^2$. The geometric example admits cutoffs of order $\log S$ with sufficiently large constant. This is an approximation to the growing experiment. Keeping one finite cutoff forever imposes a permanent ceiling.

**Scope.** The leading-coefficient comparison in §6 allows a new policy at every horizon. A strictly positive coefficient gap for a fixed cap need not persist if the cap itself increases with the horizon. No trial rewards a bit of history, a label or a depth. The installation rule, available editing machinery, availability of unsolicited job lengths, physical resolution of records and continuing work supply remain premises. The copying bias in §5 tends to zero at large depths. A bias bounded away from zero would remove the particular high-index block argument.

**Alternative source.** Retain a fresh fair direction and a six-bit ticket at every operation, using one, four or thirty-two ticket values to split. The same pulse and reproduction laws result. If the full ticket remains in the history all stations yield seven bits and all excesses cancel. The pressure and ancestry theorems persist. The entropy conclusions concern the direct preparation law.

## Reproduction

Run from this directory with Python 3.10 or later.

~~~text
python -I -B verify.py
~~~

The standard-library checker uses fractions for sign tests, bisection with a certified sign change, logarithm series with bounded tails and geometric tail enclosures. It checks small installation and clipping cases exhaustively. Printed decimals are rounded for display. The convergence, ancestry and order arguments above are mathematical proofs. The code checks the constants and finite identities.
