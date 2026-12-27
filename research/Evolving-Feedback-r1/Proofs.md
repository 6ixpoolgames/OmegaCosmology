# Proofs · Inheriting a feedback rule

[Research note 58](Evolving_feedback.md) · [Numerical certificates](verify.py) · [Output](checks.txt) · [Note 57](../Generative-Ratchet-r1/Proofs.md)

## 1. One experiment and three information sets

Use the fixed distribution of jobs in [note 57 §§1, 4](../Generative-Ratchet-r1/Proofs.md). Start with $N=K=16$ and every inherited instruction set to wait. K protected places serve K uniformly chosen parents among $K\le N\le2K$, after production. Draw lengths independently for each job, with
$$
P(T=16+j)=(15/16)^j/16,\qquad j=0,1,\ldots .
$$
Thus $E T=31$ and $E B=1232$ where $B=T(T+1)$. Each parent learns its own T. The signals, work and trial records of other current parents are private until the season ends. Past seasons and previously agreed plans can be shared. There is no immigration, discarding of an assignment, advance knowledge of the storage lottery or advance knowledge of the two output addresses sampled after production.

Each of $T+1$ sites emits a pair of equal pulses per round. The first direction is fair. Draw the second independently conditional on the first and the mode, with split probability $p=1/16$ at an ordinary station, $u=1/2$ at a working workshop and $v=1/64$ at each of two stations converting. An occupied line starts with one workshop. A conversion turns the next station on the right into a workshop from the following round. Only the rightmost workshop can build. All parents retire. Empty lines run ordinary production.

**Routing.** On every round of each line a fresh independent fair bit O determines which of two contacts can initiate the next conversion. A command is wait, left or right. Addressing the open contact builds. Waiting or addressing the closed contact leaves the line in normal production. The contacts carry control signals. Their open side is independent of the directions of the output pulses. The switch, its full state and all failures are recorded in every arm. With O visible a programme can implement either action on demand, exactly as in the free timing menu of note 57. The other use of this switch is a new experiment in §7.

The available input record differs as follows.

| Inputs at decision time | Open contact O | Count of earlier split pairs R |
|---|---|---|
| Both | Current | Live |
| Contact only | Current | After the job |
| Past pulses only | After the command | Live |

Missing channels are replaced at the address input by a fixed symbol, using the same table size. The controller always knows T, the round and its own completed conversions. A live R includes only rounds already finished. Other pulse data are unavailable in the delayed arm. When proving upper bounds for the live menu allow every earlier local pulse, prior commands, current permitted observations and common randomisers. These cannot predict fresh draws. The population itself uses only a table.

### Replacement, installation and history accounting

Of B output pairs, select two distinct addresses uniformly in order. The first charges two ports to at most one unit each. Unserved parents lose these charges. The second fires. Each port receiving two units including stored charge starts a child. A served parent starts one or two children. An unserved parent starts one or zero. Write R for total splits at the end of the job. For programme i put
$$
q_i=E_i[R/B],\qquad z_i=E_i[R(R-1)/(B(B-1))],\qquad w_i=z_i/q_i.
$$
All these expectations include the job assignment. At excess demand $x=N/K-1$ the expected number of starts before the shared charge is
$$
m_i(x)=1+\frac{r_i(x)}{1+x},\qquad r_i(x)=z_i-xq_i.
$$
This follows by counting served starts of mean $1+z_i$ and unserved starts of mean $1-q_i$. The load at mean replacement is $w_i$. This measures the expected number of children of a parent, before editing their instructions.

The installer inspects one randomly chosen served line. A double start gives one opportunity. Until the new equipment is ready, spend that second start on one unit of construction and forgo the child. At the next opportunity keep the child to occupy a new protected place. Other starts are admitted up to $2K'$ by a pre-drawn permutation. Thus $K'\le N'\le2K'$. With an installation account $L_s$ and opportunity indicator $I_s$,
$$
F(K_s)+L_s=F(16)+\sum_{t<s} I_t,\qquad
0\le L_s<F(K_s+1)-F(K_s),\qquad E[I_s\mid\mathcal F_s]=\bar z_s.
$$
A bar is the current parental mean. The filtration $\mathcal F_s$ fixes the state and plans before the jobs. Each increase of K consumes $F(K+1)-F(K)-1$ construction units and one occupancy opportunity. At most one child is diverted per season.

Let W count workshop sites summed at the starts of rounds, and D the number of conversions. Put
$$
a=u-p=7/16,\quad b=u+p-2v=17/32,\quad H=p+a/2=9/32,
$$
$$
g=1-h_2(p),\qquad c=1+h_2(p)-2h_2(v),\qquad J_i=E_i[g W-c D].
$$
Here $h_2$ is binary entropy. Conditional on the modes the sum P of the predictable split probabilities along a path is $Bp+aW-bD$. It is a random sum when earlier pulses influence later production. The formula for J follows by the entropy chain rule in causal order. In this note the physical source directly prepares each output pair. [Note 59](../Source-and-Selection-r1/Source_and_selection.md) changes that law.

For any horizon S use a common supply envelope with unused places and rounds operating in ordinary mode. All routing bits, external timing, assignment and selection draws, copying trials, unused award permutations and independent command records are supplied and retained in every arm. Deterministic addressing, copies, decisions, logs and additional internal states computable from this record add no second entropy. All draws for a given randomiser, including unneeded candidates for different installed sizes, can be provided on a shared tape with no access before use. No policy can activate an extra stochastic switch outside the stated menu. The difference of joint history entropy from the common ordinary baseline is exactly
$$
\mathcal E_S=\sum_{s<S}E[N_s\bar J_s].
$$
This is **excess log lushness in bits**. Comparisons are from one preparation under the same work clock. An assembly opportunity consumes a possible copy and gates a supplied work unit. The term charges the effect of losing that lineage, with no assumption of a universal conversion rate between bits and physical work.

## 2. Heredity without a supplied stopping rule

Use a fixed enumeration of keys $(T,t,k,r,o)$ sorted first by T and then lexicographically. Here $0\le t<T$ rounds have elapsed, $0\le k\le t$ conversions are complete, $0\le r\le t(T+1)$ splits have occurred, and $o\in\{0,1\}$. The controller reads the trit at that address. Out-of-range addresses mean wait. The masked inputs above use zero. This architecture supplies a clock, observation, counting, memory and actuation. It contains no entry prescribing a useful movement or a final round on which to build.

A concrete storage assumption is one page of b₀ trits for each level of a binary address tree serving the protected places. Only completed levels are allocated. An occupied or vacant line has
$$
M(K)=b_0\lfloor\log_2 K\rfloor,\qquad b_0\ge1\ \text{a fixed integer}.
$$
Every new trit is initially wait. The table is a code for a policy. More positions let a line respond to longer jobs. They do not require it to build anything.

Two ledgers are possible. Comparisons always use the same one on both sides.

* With all controller memory prepaid in the common envelope, set $F(K)=2K$, as in note 57. Use the same addressing limit.
* Charge each installed trit on both possible lines per protected place, including the upgrade of existing lines at every level crossing. Set $F(K)=2K[1+M(K)]$. Reserve the new page until the crossing is paid in full. The incremental cost above two is $2[M(K+1)+K(M(K+1)-M(K))]$. This charge also applies to unused trits. Copying and access time, including sufficient time to read and write the longest available controller, are supplied on common terms. The price of a trit is an assumption in the second experiment.

At a transmission, copy the parent's programme, extend with waits as needed, then with probability $\mu=0.02$ choose **one** uniform trit of the available memory and overwrite it. The replacement is wait with probability $1/2$, left or right with probability $1/4$ each. There is no examination of outcomes, search over alternatives or rule accepting beneficial edits. A parent can keep an erroneous entry. The same mechanism can erase a useful one.

All results below use a finite population at each finite date. The asymptotic argument takes time to infinity, keeping the same local law. Two features of this choice of editing mechanism are important. Every fixed finite programme can be written in finitely many edits. At large sizes one error increasingly often lands outside the small part of the programme needed for a typical job. Section 8 shows what goes wrong without the latter property.

## 3. The pressure a policy can sustain

For either information set with the contact visible define
$$
F_T(x)=\max_\pi E_\pi\left[\frac{R(R-1)}{B(B-1)}-x\frac R B\ \middle|\ T\right],\qquad F_{\rm jobs}(x)=E_T F_T(x).
$$
The subscripted functions concern reproduction. The unadorned $F(K)$ is the installation ledger. Optimise over all admissible timing policies with unrestricted memory. For live pulses the present count, round and number of conversions are sufficient for maximising this terminal expression. The current command affects the next distribution through the binary decision to build or wait. Backward induction selects a deterministic action at each key. With pulses delayed, condition on the independent randomisers to obtain a mixture of fixed timetables. In both cases the supremum over finite prefixes of the table attains the same **value in the limit** as the unrestricted menu, by setting every entry through a given T and bounding the omitted job probability.

Let A build every round except the last two and write $Q,Z,J_0$ for its q, z and J. Let $\omega=Z/Q$. For a build with j rounds left afterwards, the increments in P and J are $aj-b$ and $gj-c$. Both are positive exactly when $j\ge2$. In particular $Q$ and $J_0$ are simultaneous maxima even with live pulses. The sum of split probabilities for A is $U=BH-bT+5/8$. The earliest and latest placements give
$$
T+D(D-1)/2\le W\le T+DT-D(D+1)/2\le B/2,\qquad Bp\le P\le U.
$$
The lower bound follows from $aW-bD\ge aT-5/8$. Thus $p\le q_i\le H$. The function $F_{\rm jobs}$ is continuous and decreases with slope in magnitude between p and H in the secant sense. Its unique zero $\Omega_f$ is the supremum of $w_i$. In the delayed case the zero is $\omega$ by [note 57 §4](../Generative-Ratchet-r1/Proofs.md). Below we use $\Omega_f$ for the relevant zero and $\Omega_L$ for the live case. These symbols denote replacement loads.

### Uniform upper bound even with live pulses

For fixed T, $Z_0=R-P$ has mean zero and $E Z_0^2\le E P$ by conditional centring of each split. If $P\le Bc_0$ pathwise, then $R^2\le Bc_0 R^2/P$. Expand $R^2/P=P+2 Z_0+Z_0^2/P$ and use $P\ge Bp$. As in [note 55 §4](../Strong-Prototeleology-r1/Proofs.md),
$$
w_T\le c_0+\frac{c_0+c_0/p-1}{B-1}.
$$
Taking $c_0=H$ gives $w_T<0.296$ for all $T\ge16$. The ratio over jobs is a q-weighted average, so $\Omega_L\le0.296$.

### A single long job defeats each fixed cap

For a cap d take $T_d=64(d+1)$. A capped line has $P/B\le p+a/64$, giving $w_{T_d}<0.070$ even with adaptation. Here A has $q_{A,T_d}>0.27$ and $z_{A,T_d}\ge q_{A,T_d}^2-1/(B-1)$ by nonnegative variance. At $x=0.296$ the advantage in $z-xq$ of A over every such capped line exceeds
$$
0.27(0.27-0.296)-1/4159-p(0.070-0.296)>0.006 .
$$
It only increases at smaller loads since A has larger q. Replace the timetable on this job alone, keeping every other response. Thus at $\Omega_f$ every d-capped competitor has
$$
r_i(\Omega_f)\le-\delta_d,\qquad \delta_d=0.006\,P(T=T_d)>0.
$$
This argument includes controllers permitted to see how all their earlier pulses turned out. It also holds with the live pulse wire removed. Replacing one job and approximating the full menu by longer finite tables proves that no cap attains the best threshold. A mean over T is essential. The job law must give positive mass to a sufficiently long length. Here it gives mass to every integer from sixteen onwards.

## 4. Selection reaches the new threshold

**Theorem.** For either storage ledger and either observation regime with the contact visible, the edited population starting from all waits satisfies, almost surely,
$$
x_s\longrightarrow\Omega_f,\qquad
\overline{\Omega_f q-z}_s\longrightarrow0.
$$
In particular a vanishing fraction of current parents use any class of policies whose replacement thresholds stay a fixed distance below the best one. No ordering of the instructions or single-peaked fitness is needed.

### Concentration and the effect of an edit

Each pair has conditional split probability at least v. Thus $E[I_s\mid\mathcal F_s]=\bar z_s\ge v^2$, even when scheduling is adaptive, by conditioning in time order on any two fixed addresses. Bounded centred increments imply $\sum_{t<s}(I_t-\bar z_t)=o(s)$ almost surely, using the conditional exponential estimate of [note 57 §1](../Generative-Ratchet-r1/Proofs.md). The ledger gives $c_1 s/\log s\le K_s\le16+s$ eventually almost surely for a deterministic $c_1>0$ with either ledger. In particular M is of order $\log s$. Logs without subscript in growth estimates are natural.

For an offspring sum of nonnegative weights bounded by one per child, the two-sided conditional tail at deviation $\epsilon K$ is bounded by $2\exp(-\epsilon^2K/4)$. Given service, parents have independent trials. A served parent has at least one child and an unserved parent has at most one. The first child can have the same independent editing law in either case. For the positive exponential moment, expand the product of conditional moments as a polynomial with nonnegative coefficients in the service indicators. Sampling without replacement bounds each product expectation by the product of the means. For the negative moment use unserved indicators. For an independent variable in $[0,2]$ the tilted variance is at most one. Integrating twice gives the centred exponential bound, then minimise over the exponent. Weights can be q, z or indicators of any fixed initial segment of the table. For edits after a possible size change, prepare trials for both memory lengths in advance, prove the bounds separately and use them simultaneously. This avoids conditioning the raw counts on a successful installation.

The raw count has conditional mean at most $(2-v(1-u))K$, since a split on firing without a charging split has probability at least $v(1-u)$ for either temporal order. Clipping therefore occurs only finitely often almost surely. The installer diverts at most one child. Put $\epsilon=s^{-1/4}$ and sum the tail bounds on the deterministic eventual size lower bound. It follows that all the normalised errors just described are $O(s^{-1/4})$ almost surely, simultaneously for countably many fixed tests. The use of countably many tests gives no rate uniform in the test.

Write $D_s=\bar z_s-x_s\bar q_s$ for the mean raw surplus in units of K, distinct from a within-job conversion count. Then
$$
x_{s+1}=x_s+D_s+O(s^{-1/4}),\qquad
(x_s-\Omega_f)_+=O(s^{-1/4}).
$$
For the latter inequality the excess contracts by at least a factor $1-p$ up to the stated error.

A child copying faithfully into extended blank memory has the same behaviour as its parent. Couple before and after a single random edit on a common future job. Until the altered address is read, both trajectories coincide. At most T entries are read on the unedited job. Thus a proposed copy changes q or z in absolute mean by at most $\mu E T/M$. This bounds drift even though the space of tables is growing.

### Why pressure cannot fall arbitrarily fast

Temporarily weight the current parents by the raw expected number of starts, normalising the resulting weights to a probability. If the old score $r_i=r_i(x_s)$ is evaluated after this reweighting its new mean is exactly
$$
\frac{\overline{(1+x_s+r_i)r_i}}{1+x_s+D_s}
=D_s+\frac{\operatorname{Var}_s(r_i)}{1+x_s+D_s}.
$$
The variance is over parents. This is an identity before edits. The previous bounds control the change from these weights to actual copied children. Changing the argument from $x_s$ to $x_{s+1}$ now gives
$$
\boxed{D_{s+1}=(1-\bar q_{s+1})D_s+
\frac{\operatorname{Var}_s(r_i)}{1+x_s+D_s}+O(1/\log s).}
$$
The denominator is positive. The negative part of D consequently contracts by at least the factor $1-p$ up to $O(1/\log s)$. Iteration gives $(D_s)_-=O(1/\log s)$. Pressure can decrease by at most $O(1/\log s)$ per late step. This one-sided estimate is what upgrades an average result to a limit.

### How any finite response can appear

Fix any string of m target instructions. Let $f_{s,j}$ be the fraction matching its first j entries. Once memory is long enough, a child of a parent matching the first $j-1$ can acquire the jth while keeping the earlier entries by overwriting just entry j, probability at least $\mu/(4M(K_{s+1}))$. Every parent has raw expected count at least $1-H$. As $N_{s+1}\le2(K_s+1)$, concentration for both candidate lengths gives, with some constant $c_2>0$,
$$
f_{s+1,j}\ge c_2 f_{s,j-1}/\log s-O(s^{-1/4}).
$$
Starting with $f_{s,0}=1$, induction on each **fixed** j gives $f_{s,m}\ge c_m(\log s)^{-m}$ eventually almost surely. No one-step jump to a prepared high-performing type is used. The constants and waiting times can be extremely unfavourable.

### Why a good response cannot remain rare under a sustained deficit

For any sufficiently small $\epsilon>0$ fix a finite prefix whose every extension has $w_i\ge\Omega_f-\epsilon$. Such a prefix follows by choosing optimal actions at $\Omega_f$ for all lengths up to a cutoff and using $q_i\ge p$ on averaging the omitted tail. Let $A_s$ be the count carrying this prefix. Its descendants retain it with probability at least $1-\mu m/M$. Each parent in it has mean
$$
m_i(x_s)\ge1+(p/2)(\Omega_f-x_s)_+-H\epsilon-O(s^{-1/4}).
$$
Normalised fluctuations in the count divided by $A_s/K_s$ are $O_m(s^{-1/4}(\log s)^m)=o(1/\log s)$ by the preceding lower bound. Thus for some positive $c_3,c_4$ independent of the prefix, eventually
$$
\log(A_{s+1}/A_s)\ge c_3(\Omega_f-x_s)_+-c_4\epsilon-O_m(1/\log s).
$$
For example apply $\log(1+y)\ge y/2$ to a positive increment up to one and the Lipschitz bound two on $[1/2,2]$ for the small subtractions. Ignore new arrivals from outside the prefix, which can only help.

Sum over the last $\lfloor\sqrt{\log s}\rfloor$ transitions. The total log growth is at most $O_m(\log\log s)$ by the count lower bound, $K_s\ge c_1s/\log s$ and $N_s\le2(16+s)$. The average positive deficit has upper limit at most $c_4\epsilon/c_3$. Over this window x could fall by at most $O(1/\sqrt{\log s})$, so the final positive deficit is at most the same bound in the limit. Take a countable sequence $\epsilon\downarrow0$. This proves $x_s\to\Omega_f$. Substitution in the first recursion gives $\bar z_s-\Omega_f\bar q_s\to0$. All programme deficits at $\Omega_f$ are nonnegative.

Three requirements of this proof can be reused independently of the page layout. Fixed finite descriptions must approximate the optimum, tolerable descriptions must be reintroduced often enough, and the accumulated loss of faithful transmission on the growth window must be small. The exact estimates here also work with the pulse input absent. They make no assertion that an arbitrary mutation law has these properties.

### Which requirements actually recur?

Each cap eventually falls below replacement by §3. At arbitrarily late dates the expected **accepted** count conditional on the present exceeds the current count. To see this, start at any fixed date and stop N at the next date with positive conditional drift, including the starting date. Its expectation at every stopped horizon is bounded by the initial expectation. On never stopping it tends to infinity since $N\ge K\to\infty$. This forces the probability of never stopping to zero. Take all integer starting dates. At each such date some finite programme present exceeds replacement after paying the installer. Each can act on only finitely many job lengths. Eventually even its largest depth is insufficient. This repeats on one trajectory.

To test actual behaviour, fix d and mark a parental job if it performs more than d conversions. Truncate a programme after d builds and couple it up to the mark. Unmarked children contribute at most the truncated programme's expected count. At sufficiently late loads that expectation is at most $1-\delta_d/4$ by §3. Multiplying the marked family size by $e^{-\lambda}$ for sufficiently large fixed $\lambda$ adds at most $2e^{-\lambda}<\delta_d/8$. Thus expected discounted offspring are uniformly bounded by $\gamma_d=1-\delta_d/8<1$ near the limiting load.

For use here and in §7, suppose a mark has this conditional bound with parameters $\gamma,\lambda$ throughout a region eventually occupied almost surely. Stop counting a family at the first exit from that region. The probability that any living line at $2n$ has at most $\alpha n$ marks since n and no exit is at most
$$
2(16+n)(e^{\lambda\alpha}\gamma)^n .
$$
This follows by multiplying the discounts along ancestry and iterating conditional expectation. For $e^{\lambda\alpha}\gamma<1$ the sum over n converges. The actual path eventually has no exits. Therefore every survivor exceeds that mark fraction for every sufficiently large n almost surely. Applying the argument to all finite d proves recurrent actual use beyond each depth. The fractions can tend to zero with d. The mean job length stays 31.

## 5. Measuring the advantage of live pulse counts

For each T write $Q_T,Z_T,J_{0,T}$ for the results under A. The maximum **improvement** above A for a given x is
$$
\Gamma_T(x)= F_T(x)-(Z_T-xQ_T)\ge0,\qquad \Gamma(x)=E_T\Gamma_T(x).
$$
Here $F_T$ uses both inputs. Because A maximises q, $\Gamma_T$ is nondecreasing. A also maximises z under full feedback by [note 56 §7](../Endogenous-Pressure-r1/Proofs.md). The calculation follows.

### One change of decision

Suppose t rounds have elapsed, k conversions have occurred, and the count of earlier splits is s. Let $j=T-t-1$ and compare building now with waiting now, using A after either choice. Denote the two remaining sums of split probabilities by $U_1,U_0$ and the two remaining sums of their squares by $V_1,V_0$. Their differences are
$$
d=aj-b,\qquad e=(u^2-p^2)j-(u^2+p^2-2v^2).
$$
For all integer $j\ge0$, $0<e/d<1$. Expand the conditional second factorial moment of the final split count. The advantage of building in units of $B(B-1)$ times the expected score is
$$
d\,[2s+U_1+U_0-e/d-(B-1)x].
$$
At $x=0$ the bracket is positive because even the current round contributes more than one half in either case. Backward induction proves the z maximum. At $T=16$, on reaching the final round with zero earlier splits, $U_1+U_0\le17$ and $271\omega>70$. Converting on that event strictly improves $z-\omega q$ at a loss of joint entropy. The event has positive probability. Consequently $\Omega_L>\omega$. At sufficiently many earlier splits the same final move would be harmful.

### Certified calculation on finite jobs

Calculate the optimal remaining improvement relative to following A from the current state. At termination it is zero. For each action take the expected next improvement, adding zero for the prescribed action and
$$
|d|[(B-1)x-2s-U_1-U_0+e/d]
$$
for the other action, still in the scaled units. Maximise over the available actions. Conditional distributions for the new splits are coefficients of
$$
(1-u+uy)^{k+1-l}(1-v+vy)^{2l}(1-p+py)^{T-k-l},\qquad l=0,1.
$$
For waiting followed by A, $U_0=(j+1)[(T+1)p+(k+1)a]+(j-2)_+[a(j+1)/2-b]$. A full policy cannot gain at $2s\ge(B-1)x$ because all later counts are at least s. Truncating the improvement array there is exact. For a capped policy that may be forced to depart from A, retain the full count range.

[The checker](verify.py) stores values on a grid of step $1/(4096\,\mathrm{denominator}(x)\,2^{90})$ before dividing by $B(B-1)$. The action increments are exact. Each expectation rounds down by less than one grid unit. Maximisation and expectation preserve a uniform error, so T grid units suffice. A separate integer routine starts with the terminal payoff itself, without truncation, rounding or the advantage identity. It independently checks the 16-round optimal value and six caps. All 65,536 pulse-independent timetables at that length are also enumerated.

### The infinite tail

Set $y=0.2635$. Use U for A's total predictable split count, P for an arbitrary controller's predictable count, $G=U-P\ge0$, $Z_0=R-P$. The expected sum $E Z_0^2$ of the conditional Bernoulli variances is at most the corresponding sum under A. Replacing each probability in the increment calculation by its Bernoulli variance again gives a positive increment exactly for $j\ge2$. Expansion as in [note 56 §8](../Endogenous-Pressure-r1/Proofs.md) gives
$$
B(B-1)[(Z_T-yQ_T)-(z_T-yq_T)]
\ge E[G(2R-P+U-1-(B-1)y)].
$$
Here $Z_T$ is the double-split probability under A, distinct from the centred count $Z_0$. For $T\ge56$, $U-1-(B-1)y\ge0.008B$. A negative contribution requires $R<P/2-0.004B$. For each indicator X with predictable probability r,
$$
E[\exp(-0.8X+(1-e^{-0.8})r)\mid\text{past}]\le1.
$$
Multiply in causal order. Since $1-e^{-0.8}-0.4>0.15$ and $P\ge B/16$, the event has probability at most $\exp(-B/80)$. Its negative magnitude before division is at most $U^2$. Hence
$$
0\le\Gamma_T(y)\le0.08e^{-B/80}.
$$
Bound both this function and B times this function at $T=56$ on the whole remaining tail. The total omitted contribution to $\Gamma(y)$ is below $2.842\times10^{-20}$.

### Numerical enclosure and consequences

For the geometric distribution the [certificate](checks.txt) gives
$$
Q=0.2626696000606\ldots,\quad Z=0.0689562757740\ldots,\quad
\omega=0.2625209607740\ldots,\quad J_0=375.519871466\ldots .
$$
Integrating the job bounds gives
$$
\Gamma(y)<2.474\times10^{-15},\qquad E[B\Gamma_T(y)]<6.784\times10^{-13}.
$$
The live zero solves $Q(\Omega_L-\omega)=\Gamma(\Omega_L)$. First $F_{\rm jobs}(y)<0$, so $\Omega_L<y$. The displayed upper bound puts the zero below $0.262520960775$. Evaluating the improvement from 16 to 24 rounds at the bracketing arguments $0.26252096$ and $0.262520960775$, retaining the upper bound at y beyond that range, yields
$$
\boxed{8.1669\times10^{-15}<\Omega_L-\omega<8.1671\times10^{-15}.}
$$
The calculation concerns the replacement threshold, not the probability that a particular dynasty survives or the time needed to see this change.

For any live population approaching the pressure optimum, let
$$
d_T=F_T(\Omega_L)-(\bar z_T-\Omega_L\bar q_T)\ge0.
$$
The bars here retain the current parental mixture conditional on a fresh length T. Section 4 gives $E d_T\to0$. Comparing the same policy at y gives
$$
(y-\Omega_L)(Q_T-\bar q_T)\le \Gamma_T(y)+d_T,\quad
Z_T-\bar z_T\le\Omega_L(Q_T-\bar q_T)+d_T .
$$
On individual build sequences $J_{0,T}-\bar J_T\le5 B(Q_T-\bar q_T)$ after averaging, from $|gj-c|/|aj-b|<5$. Because $d_T$ is bounded and $E B<\infty$, $E[B d_T]\to0$ by truncation. Thus the upper limits of the losses in q, z and J per occupied parent are respectively below $2.527\times10^{-12}$, $6.633\times10^{-13}$ and $3.47\times10^{-9}$ bits for the last quantity. The first two are probabilities.

With delayed pulses and visible contact the stronger inequality from note 57 §4,
$$
\omega q-z\ge (Q-q)/36,
$$
holds by conditioning on the timetable, independent of the pulses. Thus all three losses tend to zero in that arm. At every fixed T the fraction of jobs on which timing departs from A tends to zero, since every departure has strictly positive loss in the predictable split count and that fixed job has positive probability. This is how the terminal pause is recovered from blank instructions.

## 6. An upper bound on the complete field

For either ledger let $l(s)=1$ in the prepaid model and $l(s)=b_0\log_2 s$ for paid storage at $s\ge2$. Compare
$$
C_S=\frac{l(S)}{S^2}\mathcal E_S,\qquad C_A=\frac{(1+\omega)Z J_0}{4}=8.17307204619\ldots .
$$
These are coefficients of excess bits. A common supply of ordinary production and all auxiliary random sources remains in the full history.

### How many additional children can repay a timing mistake?

For any programme put $\Delta q=Q-q,\ \Delta z=Z-z,\ \Delta J=J_0-J$ with J in this equation denoting its extra bits. Each loss is nonnegative. We need more than the individual maxima. Reducing q can increase the chance that an unserved parent leaves a child. Put $c_0=J_0/Q<1430$. For the geometric job law and $0\le x\le0.30$, we claim
$$
\boxed{\Delta J-\frac{c_0}{1+x}(x\Delta q-\Delta z)\ \ge\ 0.04\,\Delta J.}\tag{1}
$$

Use the one-step advantage relative to A at every visited decision, taking A as the continuation after that step in the advantage calculation. These conditional advantages sum in expectation to the exact total difference by telescoping the A continuation values. This holds for J, q and z. At any decision departing from A their individual losses are respectively
$$
|gj-c|,\qquad |d|/B,\qquad (|d|/B)\,R_j,\qquad
R_j=\frac{2s+U_1+U_0-e/d}{B-1}.
$$
Here s is the earlier split count, d and e are from §5. For all j, $0.63<|gj-c|/|d|<5$ by checking 0, 1, 2 and the limiting ratio. For $T\ge23$, $0.96(0.63)B>1430(0.30)/1.30$ suffices since $R_j>0$.

For T from 16 through 22 set s to zero and $e/d$ to one to lower-bound $R_j$ by $r_{\min}=(2U_0+d-1)/(B-1)$. The checker evaluates for every j and k
$$
0.96|gj-c|-\frac{1430\,|d|}{1.30B}(0.30-r_{\min})_+ .
$$
Reserve 0.014 from this margin for each earlier departure with $j\ge3$. At $j=2$ there have been exactly $T-3-k$ earlier missed builds. Add back 0.014 for each of them **only if** there is a departure at $j=2$. No reserve can be used twice. All adjusted margins exceed 0.012 bits, as certified using rational logarithm intervals. The unadjusted sum is therefore nonnegative on every path. This proves (1). At the population level the coefficient $c_0$ pays for the effect a surplus child can have on future production.

### Sum through the actual installation history

Let $N'$ be accepted children. For $x\le0.30$, equation (1) gives
$$
N\bar J+c_0 E[N'-N\mid\mathcal F_s]
\le K(1+\omega)J_0-0.04N(J_0-\bar J).
\tag{2}
$$
Indeed raw expected growth is $K(\bar z-x\bar q)$ and the installer and overflow can only reduce this. The terms containing x cancel for A. This prices all additional children over all later seasons by the telescoping term. Storage growth is accounted for separately, since A maximises z.

Uniformly over competing policies, $E[(x_s-0.296)_+]\to0$ by contraction and the count variance bound in [note 57 §6](../Generative-Ratchet-r1/Proofs.md). A constant times $E[K_s\mathbf1_{\{x_s>0.30\}}]$ covers failure of (2) outside the interval. The ledger gives a uniform deterministic bound $K_s=O(s/l(s))$ at late dates. Thus the error is $o(s/l(s))$ uniformly.

To detail the capacity calculation, $F(K_{s+1})-F(K_s)$ can involve an upgrade but the unused partial account satisfies $L_s=O(K_s+\log K_s)$ in the paid model and $L_s\le1$ in the prepaid model. Consequently $L_s=o(s)$. In the paid model $K_s\le O(s/\log s)$ follows by separating $K_s\le\sqrt s$ from $K_s>\sqrt s$ in $F(K_s)\le F(16)+s$. Together with the lower bound from §4, $\log K_s/\log s\to1$ almost surely. Thus
$$
\frac{K_s l(s)}s -\frac1{2s}\sum_{t<s}\bar z_t\longrightarrow0
$$
almost surely. The upper bound $E K_s\le (Z/2+o(1))s/l(s)$ holds uniformly, even for policies chosen afresh for each horizon. One proof uses the uniform exponential lower tail for the number of opportunities in §4 and the uniform variance bound for its centred average. The deterministic capacity bound controls the exceptional set. Finally $\sum_{2\le s<S}s/l(s)\sim S^2/(2l(S))$, by restricting to $s\ge\epsilon S$ where the log ratios converge uniformly, then bounding the earlier part by splitting at $\sqrt S$ and taking $\epsilon\downarrow0$.

Summing (2), the boundary term is at most $c_0 N_0$ in the upper bound. The best possible leading coefficient is at most $C_A$. The evolving population with early contact information and delayed pulses attains it by §§4–5, since $x\to\omega,\ \bar z\to Z,\ \bar J\to J_0$. The same terminal rule can be implemented when both inputs are available by ignoring one. This establishes the leading optimum without granting the actual founders a preprogrammed strategy.

### How far from that optimum is live evolution?

Write $\delta=\Omega_L-\omega$. Along the population with both inputs,
$$
\liminf(Q-\bar q)\ge Q\delta/\Omega_L,\qquad
J_0-\bar J\ge0.63(272)(Q-\bar q).
$$
The first inequality follows from $\bar z\le Z$ and $\bar z-\Omega_L\bar q\to0$. The second holds job by job by the timing increments. In (2) use $N\ge K$. If $L_J$ is the lower bound on the limiting J shortfall from these two inequalities, the direct estimate gives a relative gap at least $0.04L_J/[(1+\omega)J_0]$. One can sharpen this by $N/K\to1+\Omega_L\ge1+\omega$, giving at least $0.04L_J/J_0$. This holds even if K falls below the maximum possible growth, by bounding the coefficient of K after subtracting the loss.

In the other direction let $u_q=\Gamma(y)/(y-\Omega_L)$ and $u_J=5E[B\Gamma_T(y)]/(y-\Omega_L)$. Then $\liminf\bar z\ge Z-\Omega_L u_q$ and $\liminf\bar J\ge J_0-u_J$ by §5. The capacity identity, $x\to\Omega_L$ and bounded convergence yield the upper bound $\Omega_L u_q/Z+u_J/J_0$ on relative shortfall. Using the certified enclosures,
$$
\boxed{
1.49\times10^{-16}
<\liminf_S(1-C_S^{\rm live}/C_A)
\le\limsup_S(1-C_S^{\rm live}/C_A)
<1.89\times10^{-11}.
}
$$
A unique limiting controller is unnecessary. The bounds are on the leading gain over ordinary production. They do not bound the ratio of the effective counts themselves. Even a small positive difference in coefficients gives an unbounded difference of bits over a sufficiently long supplied run.

## 7. Which information does selection preserve?

### A learned decision at a common job length

Take $T=16$. The [independent checks](checks.txt) give the constrained maximum improvement relative to A at $y=0.2635$ when the first decision is wait, below $-0.00484$. It remains at most this high at the smaller $\Omega_L$, since A maximises q. The same upper bound applies when past splits are delayed at the smaller $\omega$. The open contact is fresh and independent. An instruction that gets either orientation wrong fails to build on the first decision with probability at least one half. On that branch the remaining rule, even with live pulses, suffers the constrained loss. Policies for the other orientation or a different job cannot exceed their own unconstrained maximum. Such a programme therefore has a uniform shortfall in expected pressure score of at least $0.00484/(2\cdot16)$ in either population with contact information.

By §4 the fraction of parents that would issue the correct first command **on both possible inputs** tends to one almost surely. This tests the rule with both possible readings, including the reading absent on its realised job. It does not select parents after seeing whether they got lucky.

Mark actual assignments of length 16 to parents having this two-input response. For any such parent the expected raw number of children on a marked assignment, averaging over assignments, is at least $1/[16(1+0.30)]>0.048$ once $x<0.30$. The unmarked types have a uniform deficit at the limiting load. For every parent the raw mean is at most one there. Thus for sufficiently small fixed $\lambda>0$ and sufficiently close loads, expected offspring discounted by $e^{-\lambda}$ on marks are uniformly below $e^{-0.04\lambda}$. For the good type use $1-0.048(1-e^{-\lambda})<e^{-0.04\lambda}$ for small $\lambda$. For the bad type use its strict deficit and continuity. Apply the ancestry bound of §4. Eventually every line at $2n$ has more than $0.04n$ actual marked seasons since n almost surely.

The terminal rule gives a different test. For a 16-round job with live counts, whatever k has been reached, zero prior splits makes a last-round build strictly better for replacement at $\Omega_L$. If there have been 40 or more splits, waiting is strictly better by the bracket in §5. Both events have uniformly positive probability since all conditional split probabilities are in $[v,u]$. A persistent probability of the wrong terminal action on either event would keep a positive score loss on this job by backward induction. Thus both conditional error probabilities tend to zero. The population has acquired responses to two different kinds of observation. The terminal response is responsible for part of its displacement from the breadth optimum.

### Randomly reassign family sizes

Shuffle accepted family sizes before copying, including all zeros. Draw the same permutation unused in the direct arm. At a given handover retain the total number of children and all editing opportunities. The frequencies of correct entries for each first-round orientation satisfy
$$
a_{s+1}=(1-\eta_s)a_s+\eta_s/4+O(s^{-1/4}),\qquad
\eta_s=\mu/M(K_{s+1}).
$$
The same holds for $b_s$ for the other entry. For the fraction $c_s$ having both entries correct,
$$
c_{s+1}=(1-2\eta_s)c_s+\tfrac14\eta_s(a_s+b_s)+O(s^{-1/4}).
$$
To obtain concentration, condition on accepted family sizes. Expose their random permutation one entry at a time. Swapping two assignments changes any of these counts in conditional expectation by at most four. The bounded-increment estimate and then independent child edits give summable tails as in note 57 §1. Since $\sum\eta_s=\infty$ and $s^{-1/4}=o(\eta_s)$, the recursions give $a_s,b_s\to1/4$ and $c_s\to1/16$. For example bound the target plus errors between its limiting value plus or minus any fixed tolerance and iterate the contracting affine maps. Thus direct and shuffled inheritance have different limiting responses with the same editing mechanism.

### An upper bound when the open side arrives too late

Allow the rival any timing, adaptive use of past pulses, and knowledge of the results of past attempts. On each attempted build a fresh hidden fair bit determines success. Couple the line to independent fair success indicators $C_t$ drawn each round even if the rival waits. Conditional on earlier information the success coin is independent of the pulse draws. At every job length and for any strategy the normalised predictable count $P/B$ is at most the value V obtained by trying in every round except the last two, on these same coins. This follows from additivity of $aj-b$ since a successful build never runs out of space before the last round.

Put $h=p+a/4=11/64$. For $j$ remaining rounds after the present one, the opportunity weight of a successful attempt is $(aj-b)/B$. Hence
$$
E V=(Q_T+p+a/(T+1))/2\le h,\qquad
\operatorname{Var}(V)\le\frac{a^2\sum_{j<T} j^2}{4B^2}<\frac{a^2}{12T}<0.001 .
$$
The same attempt policy maximises z. Conditional on the full vector of independent success coins, granting advance knowledge of them can only help. At available dates, compare actions followed by the best suffix choosing all available dates with $j\ge2$. The bracket at $x=0$ in §5 stays positive since the current remaining means each exceed one half. The difference in P and in the sum of squares is unchanged by other builds kept fixed. Backward induction gives exactly the attempt policy, which needs no advance knowledge of the coins. Its pulse indicators are independent conditional on the success coins. Thus
$$
z\le \tfrac{272}{271}(h^2+0.001)<0.030654,\qquad J\le(J_0+31g)/2<198.04.
$$
The J bound uses the sign of $gj-c$ and the same fair opportunities.

To bound w with adaptive timing, let $L=P/B$ and $D=(R-P)/B$. Then $E D=0,\ E D^2\le h/B$ and $p\le L\le V\le H$. At $x=0.24$, $E V<x-p$. Using $E[(V-(x-p))_+]\le\sqrt{\operatorname{Var}(V)}/2<0.016$ and $2E[L D]\le(H-p)\sqrt{h/B}$ by centring at $(H+p)/2$,
$$
\begin{aligned}
z-xq&\le E[(L+D)^2-x(L+D)]\\
&\le p(p-x)+(H-p)0.016+(H-p)0.0252+h/272\\
&<-0.00144 .
\end{aligned}
$$
Here $L(L-x)-p(p-x)=(L-p)(L+p-x)$. The estimate holds conditional on every T. Hence every such policy has $w<0.24$. At the live population's eventual load even a well-timed rival without this input falls below replacement. The uniform capacity and pressure estimates now bound its leading coefficient by $1.24\cdot(272/271)(h^2+0.001)(J_0+31g)/8$. Using §6 and the numerical enclosures,
$$
\liminf C_S^{\rm live}>4.34\,\limsup_S\sup_{\pi\ \mathrm{without\ current\ contact}} C_S^\pi .
$$
The selected population beats even a controller choosing a different admissible policy at each deadline. The factor concerns extra bits above the common baseline.

## 8. What can and cannot be removed

**A fixed error floor breaks exact convergence.** Suppose a copy instead has probability at least $\rho>0$ of resampling the first left-orientation entry with the same law, irrespective of memory length. At least $3\rho/4-o(1)$ of copies get it wrong almost surely. At the proposed optimum the population then has a strictly negative mean surplus by §7. This contradicts convergence to that load in the count recursion. No claim that every error process discovers the optimum is available. The proof above uses a constant per-copy edit attempt and decreasing risk to each particular instruction. It also needs the capacity for arbitrarily long descriptions.

There is even a scale at which one noisy decision can erase the entire gain over the ideal delayed-pulse threshold $\omega$. Take an independent **last** resampling of that entry with probability $\rho$ per child. At $\omega$ the average live surplus in units of K is eventually bounded above by
$$
\Gamma(y)-\frac{3\rho}{4}\frac{0.00484}{32}+o(1).
$$
The first forced wait costs at least 0.00484 at that length and orientation relative to the live optimum, since it already loses that much against A at y. The denominator 32 comes from a one-in-sixteen job and a fair orientation. The bound is strictly negative for $\rho\ge2.2\times10^{-11}$. The pressure recursion then gives $\limsup x_s<\omega$, since the next mean load is increasing in the current load with slope at most $1-p$ at any given mixture. This is a sufficient error level against the **ideal** benchmark. Comparing two populations under the same noise would require another calculation.

**One trajectory, large times.** Depth was measured within a production job. Survival was measured between seasons. Protected parents ensure a population floor. There is no claim that a population which collectively changes its rules must go extinct. Selection concerns replacement against the attained competition. A population cut off from further supplies can hit its ceiling before discovering even a modest response. The logarithmically growing table makes this a particularly poor estimate of an empirical timescale. The literal indexing reserves $2\sum_{t<T}(t+1)[1+t(T+1)]$ trits per length. Covering every key for length 16 takes 46,512 entries and covering every key through length 31 takes 4,170,400. A small page size could make the wait for the address space alone enormous. These are costs of this particular representation. A compact rule could use far fewer entries. No observation of a finite population in nature is inferred.

**Common finite comparisons.** For horizon S use the deterministic maximum size given the installation ledger and one opportunity per season. Truncate the offered T at R. Even padding to $2(16+S)$ lines per season, the probability that any offered length would exceed R is bounded by $2S(16+S)(15/16)^{R-15}$. Conditional excess per line is bounded in magnitude by a constant times $E B$. The local truncation error is bounded by a constant times $E[B\mathbf1_{\{T>R\}}]$. Future strategy divergence after a first long assignment costs at most a constant times $S(16+S)$ in expected excess times the probability of that first divergence. A sufficiently large logarithmic R therefore gives vanishing error even after the paid-memory rescaling. All omitted work in the common padded apparatus continues in the ordinary mode. The changing cutoff describes finite approximations, not unbounded growth on one finite supply.

**What is learned.** The architecture supplies an input alphabet, counters, addressability, a reporting channel and access to actuators. The open-contact law makes a timely observation physically useful. The code that uses it is absent initially. Selection is between inherited programmes across generations. A successful programme has no estimate of the field or representation of what it values. Nor is any capacity to reconsider its ultimate ends inferred.

## Reproduction

Run from this directory with Python 3.10 or later.

~~~text
python -I -B verify.py
~~~

The checker uses the standard library. It verifies finite optimisation, sign, price, and tail bounds using integer and rational arithmetic. Decimals in [checks.txt](checks.txt) display the enclosures to a finite number of digits. The long-time results for the growing population follow from the derivations above. They were not inferred by extrapolating a simulation.
