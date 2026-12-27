# Can the survivors build their way out of diminishing returns?

*Omega Cosmology · research note 49 · 15 December 2026 · Quantum Omega and Omega Decision Theory*

**Yes in a finite physical model.** Twice the input can buy less than twice the ordinary output while more than doubling the chance of opening a new channel. There is a calculable length of service above which the second effect pays for the first. Counting every record of the allocation changes the price considerably.

There is also a limit. In the family below, if one unit at the right place always has a fixed positive chance of opening the full channel, optimal production cannot retreat to a vanishing fraction of histories. The exception needs a physical reason why a single unit gets progressively less effective.

## 1. What distribution gets for free

Start with one present and an actual choice of policies. Take log lushness in bits, $H=\log_2 L$. Separate a recorded early history $W$ from the rest $Y$. Include the source, construction, idle matter, controls and downstream consequences. Always use the same physical resolution and horizon. For any policy,

$$
H(W,Y)=H(W)+\mathbb E_W H(Y\mid W=w).
$$

Suppose an ordinary policy gets one unit to the opportunity in every history. A concentrated policy gets $1/s$ units there on fraction $s$ and none otherwise. Suppose the remaining joint history has the same conditional production law $F(n)$ in both comparisons given delivery $n$. Put $G(n)=F(n)-F(0)$. The concentrated lead is

$$
\Delta H_{\rm early}+sG(1/s)-G(1).
$$

For matched early records, falling breadth per unit favours distribution. Even concavity is stronger than required. At a mean of one, $G(n)\le nG(1)$ at each reachable delivery suffices for any distribution over those deliveries. This says nothing by itself about whether the physical law satisfies that inequality.

**There is no common purse across histories.** If a coin merely decides whether to run a profitable machine that could run on every outcome, turning it off on tails buys no more power on heads. Keep the coin record and run it on both. For concentration to be interesting something must obstruct this substitution. The first example uses interference. The second uses the deadline for getting equipment to an unknown destination.

## 2. The cost of making a connection

Use a two-state contact initially disconnected. A mobile coupling element can move into the position in which it connects a bank of prepared carriers to a splitter. Let $n$ excitations at the socket drive the contact during installation. In the rotating frame use

$$
\mathcal H_{\rm install}(t)=\hbar g(t)\,\hat n\otimes\sigma_y,\qquad
\int |g(t)|\,dt\le\theta .
$$

For a pulse of area $u$ the amplitude of connection is $\sin(nu)$. A record fixes the result before the bank operates. The largest achievable opening probability is

$$
p_{\max}(n)=\sin^2\big(\min\{n\theta,\pi/2\}\big).
$$

This is also an upper bound for arbitrary steering with the same bound on the off-diagonal coupling between closed and open sectors and no other entrance. Indeed $|\dot p|\le 2n|g|\sqrt{p(1-p)}$. Integrate the derivative of $\arcsin\sqrt p$. The displayed pulse attains the bound. See [note 26 on physical access](../Remaining-Access-r1/Remaining_access.md).

A number-dependent phase between two paths, with the paths recombined, implements the same probability. The linear dispersive interaction with a cavity mode is a familiar [effective Hamiltonian, equation 1](https://arxiv.org/pdf/1503.01496#page=1). Real cavities have corrections. The finite model can also use successive controlled rotations of one contact, one rotation per delivered unit, **with no intervening measurement of the contact**. Each additional rotation costs time or coupling strength. There is no assumption that a single cavity stays linear at unlimited power.

The open bank routes each of $b$ prepared carriers to two equiprobable outputs independently, recorded in orthogonal modes. In the simplest closed state each carrier takes a determined route. Future circuits can use the output records. The contact is counted once. Opening it supplies $b$ fresh bits only because the further choices are independent conditional on that record. Copying the contact $b$ times would add zero. If the closed bank already earns $b_0$ bits in the same interval, use the net conditional gain in place of $b$ and include the common background.

The best additional contribution of the contact and bank is therefore

$$
f_b(n)=\max_{0\le p\le p_{\max}(n)}\{h_2(p)+bp\}
=h_2(p_n)+bp_n,\qquad
p_n=\min\{p_{\max}(n),(1+2^{-b})^{-1}\}.
$$

This follows by differentiation. Here $h_2$ is binary entropy. The examples attain the stated $p_n$ with a common pulse wherever $n\theta\le\pi/4$, or where the unconstrained maximum is higher than every required probability.

**Physical account.** This is construction of a usable connection from parts already in the hand. All candidate programmes have the contact, time window, drive, work stores, prepared carriers, blank records and an opportunity to use the same equipment. A charge-preserving implementation can rotate between two degenerate paths, retain the occupation record and control the later splitter from that record. A driven finite circuit can implement the rotations. Installation acts without consuming the control quanta, which then do ordinary work. Each bank use consumes another prepared carrier and a fresh record location. With a serial bank taking time $\tau$ per carrier, at most $\lfloor (T-t_{\rm install})/\tau\rfloor$ uses fit after installation within a service interval $T$. Travel and preparation must also fit. Parallel service needs parallel equipment.

The physical menu is explicit. There is no other way to route those carriers by the deadline. Unused supplies remain in specified states. The finite circuit has no additional fresh clock, control, path or environment records. Any implementation leaving such records needs their joint contribution included. This proves a price for access to a provisioned bank. It leaves the engineering cost of creating an entire factory from raw matter open.

## 3. Two photons, both outputs kept

Admit one identical photon into each input of a passive two-port mixer. Up to phase conventions its creation operators transform as

$$
a^\dagger\mapsto\sqrt t\,c^\dagger+\sqrt{1-t}\,d^\dagger,\qquad
b^\dagger\mapsto-\sqrt{1-t}\,c^\dagger+\sqrt t\,d^\dagger.
$$

Multiply and use the normalisation of the two-photon states. The number $N$ in the workshop port $c$ has probabilities

$$
P(0)=P(2)=q/2,\quad P(1)=1-q,\qquad q=4t(1-t).
$$

The other port contains $2-N$. Every setting delivers one photon on average to each port. The extremes are certain delivery of one to each and [Hong–Ou–Mandel bunching](https://arxiv.org/abs/2006.09335). Record the occupations after interference. A prior record of which route each photon took would change this law.

The workshop uses its delivered number to drive the contact at $\theta=\pi/6$. Thus $p_0=0,\ p_1=1/4,\ p_2=3/4$ for the service lengths below. Afterwards **both** ports put all their photons through their own balanced splitter with vacuum on its other input. For $n$ photons in one input the binomial expansion gives occupation entropy

$$
C(n)=H(\operatorname{Binomial}(n,1/2)).
$$

Here $C(0)=0,\ C(1)=1,\ C(2)=1.5$. The binomial probabilities distinguish this device from the fully programmable three-state alphabet of [note 48](../Concentration-and-Radiation-r1/Concentration_and_radiation.md). Together the two ordinary splitters lose half a bit when the photons bunch.

Subtract the certain one-each policy. The difference **after** the delivery record for complete bunching is

$$
D=-\tfrac12-\tfrac12h_2(1/4)+b/8 .
$$

The probability of opening averages $3/8$ instead of $1/4$. The opening record itself becomes less informative. Both effects are in $D$. Seven service bits leave a loss of 0.030639 bits. Eight turn it into a gain of 0.094361 bits.

The first mixer also generates a record, with entropy $h_2(q)+q$. The **whole** lead at any setting is

$$
h_2(q)+q(1+D),\qquad q^*=\frac{1}{1+2^{-(1+D)}}.
$$

At eight uses complete bunching gains 1.094361 bits over certain delivery. The actual optimum is intermediate, $q^*=0.681040$ approximately. The eight-use threshold concerns the downstream deficit alone. This distinction matters when an optimiser can vary the first lottery.

## 4. Can the winning histories be arbitrarily rare?

Provide $K\ge2$ sites and $K$ identical modules. A module supplies one controlling excitation and one use of that same excitation for ordinary work. Before a deadline the programme places $n_i$ modules at site $i$, with $\sum_i n_i=K$. The placements are physically settled. A fresh independent uniform choice $J$ sends the mobile contact and service opportunity to just one site. The window closes before any other site can send additional equipment. The choice can arrive with the first light signal announcing it. Positions and delays can be chosen to enforce this for each finite experiment. Any information that predicts $J$ before placement would change the problem.

The recorded count at the opportunity is $n_J$. In every placement,

$$
\mathbb E[n_J\mid n_1,\ldots,n_K]=1,\qquad
s=\Pr(n_J>0)=\frac{\#\{i:n_i>0\}}K .
$$

The mean is a consequence of local supply and ignorance of the destination. Modules elsewhere still exist. In particular, failure to deliver anything does not release the unused modules to the winning history.

Use the same contact as in §2. First consider a difficult installation with $\theta=\pi/(4K)$ per module. Then $p_n=p(n/K)$ where

$$
p(x)=\sin^2(\pi x/4),\qquad 0\le x\le1.
$$

The probability is strictly convex on this interval, reaching one half when every module arrives. A family of progressively weaker individual couplings is a material assumption. For instance a gate of fixed total angle can be divided into $K$ weak steps, with each module able to supply one step. Section 6 removes this scaling.

Compare two different hands. In either hand every policy has exactly the same physical menu as its rivals.

* **Only the destination can do ordinary work** ($d=1$). The ordinary splitter travels with the opportunity. Other modules wait in determined states.
* **Every site can do ordinary work** ($d=K$). Every site has its own ordinary splitter. Modules at all sites are used, including when the opportunity is missed.

For a fixed placement $x=(n_1,\ldots,n_K)$ the complete entropy apart from the common $\log_2 K$ bits of the destination, and any common conditional background, is

$$
A_b(x)=\frac1K\sum_{i=1}^K w_b(n_i),\qquad
w_b(n)=dC(n)+h_2(p_n)+bp_n .
$$

In the second hand $d/K=1$ accounts for all sites. Each ordinary splitter has a single input packet with $n$ excitations and never more than $n+1$ output occupations. Given the recorded count, a local source can load a common mode by transferring known excitations from the modules one at a time. For example, at the $j$th transfer swap the state of an excited donor and $j-1$ quanta with that of a spent donor and $j$ quanta. This is a number-preserving permutation in the specified sector. Budget up to $K$ transfers before splitting. No unknown prior messages are combined or erased. Independent packet slots would change the ordinary production law. All standby carriers and unselected destinations are present in the physical description. The flag indicating delivery is already determined by $x,J$.

### Exact finite decision

One module at each site earns $w_b(1)$. All modules at one site earn $w_b(K)/K$. Write $\Delta_K=1/2-Kp_1>0$. The latter wins strictly over the former when

$$
b>\frac{d[K-C(K)]+K h_2(p_1)-1}{\Delta_K}.
$$

There can be better intermediate placements. To beat every fixed one it suffices that $w_b(K)/K>w_b(n)/n$ for $1\le n<K$. Indeed $A_b$ is a weighted average of these efficiencies, with weights $n_i/K$. For an exact decision at arbitrary parameters use $V(0)=0$ and $V(m)=\max_{1\le n\le m}[V(m-n)+w_b(n)]$. There are enough sites for every integer partition. The best fixed score is $V(K)/K$.

At $K=100$ the threshold against spreading is also the threshold against all fixed placements. The efficiency inequalities and the recursion agree.

| Ordinary production | Last whole $b$ favouring one per site | First whole $b$ favouring all at one site | Probability of having equipment at the destination after the change |
|---|---:|---:|---:|
| Only at the destination | 191 | 192 | 1% |
| At every site | 19,363 | 19,364 | 1% |

For example, with $d=1,b=200$, the two scores are 1.013288 and 1.053690 bits. Every history of the first policy receives a module. The second has no module at the opportunity in 99% of histories. Yet its chance of connecting the new bank is $0.005$ against $\sin^2(\pi/400)\simeq0.00006168$. **Chance of reaching the opportunity and chance of completing the installation are different quantities.**

### The asymptotic price for fixed placements

As $K$ grows the threshold for full concentration against every fixed placement is asymptotic to $2dK$. The lower bound follows from the displayed comparison since $C(K)\le\log_2(K+1)$, $Kp_1\to0$ and $h_2(p_1)\to0$.

For the upper bound take $b=(2+\epsilon)dK$. Divide the efficiency $w_b(n)/n$ by $d$ and put $x=n/K$. The service term becomes $(2+\epsilon)p(x)/x$. This is strictly increasing since $p$ is strictly convex and $p(0)=0$. At $x=1$ it exceeds one. For $x\to0$ the ordinary term is at most one, the contact term vanishes and so does the service term. For $x$ bounded away from zero and one, both non-service terms vanish uniformly and the service gap is positive. Finally for $x\to1$ the derivative of $p(x)/x$ tends to $\pi/4-1/2>0$. The improvement per unit increase of $n$ near $K$ is bounded below by a positive constant times $1/K$. The other terms can fall by at most $O(\log K/K^2)$ per step, since $C(n)$ and $h_2(p_n)$ are nondecreasing there and $C(n)\le\log_2(n+1)$. Adding an independent fair bit to the binomial count cannot reduce its entropy. This proves the upper bound.

### Same site, continuing service

A one-time lucky installation can change the rate. Select $J$ once and keep the contact fixed. Give each module a fresh ordinary excitation per cycle and the bank $b$ fresh uses per cycle. Only the initial coupling can install the contact. No later repair or relocation can change the eligible sites. For $N$ cycles the conditional contribution at a site is now $h_2(p_n)+N[dC(n)+bp_n]$ in the sum above. Only the installation and placement records disappear upon division by $N$.

For $K=100,d=1,b=200$ the concentrated lead is **0.031353 bits per cycle** against spreading. The efficiency test again rules out every other fixed allocation. Any random allocation has at most the best conditional rate since its one placement record has bounded entropy. In this service model the winning rate leaves 99% of histories without ordinary or bank production after the initial record. At $d=K,b=20{,}000$ the lead is 3.135336 bits per cycle even with ordinary production everywhere.

This rate uses an irreversible installation window and continuing prepared supplies. Every finite prefix is a finite circuit. A laboratory with a limited budget has only the prefixes it can pay for. Neither unlimited service nor permanent inability to rebuild elsewhere has been established for the universe.

## 5. The placement is part of the world

Return to a single finite service interval. Let $X$ be the recorded vector of placements with law $P$. In this implementation the vector is the complete placement record. A reversible procedure can retain it and make every subsequent routing step determined by it. Allow arbitrary laws on the vectors as an upper bound. With a prepared register and sufficient time one can realise a finite law by recording a state with amplitudes $\sqrt{P(x)}$ and routing accordingly. Exact optimisation over this enlarged menu assumes the preparations are affordable. The two bounds below need considerably less control.

The score after common terms is

$$
H(P)+\mathbb E_P A_b(X).
$$

It has the unique maximiser $P^*(x)=2^{A_b(x)}/\sum_y2^{A_b(y)}$ on the full menu. Subtract the relative entropy in bits of $P$ against $P^*$ from $\log_2\sum_y 2^{A_b(y)}$ to obtain the score. Thus **no single fixed placement is literally optimal on this menu**. Even placements of little use can contribute by being distinct.

The probability of at least one module at the opportunity, averaged over this optimum, is

| $K=100$ | Service bits $b$ | Optimal delivery probability |
|---|---:|---:|
| Ordinary production only at destination | 192 | 50.312% |
| Ordinary production only at destination | 100,000 | 1.450% |
| Ordinary production everywhere | 20,000 | 55.981% |
| Ordinary production everywhere | 100,000 | 1.889% |

These are calculated by summing the weights over the number of sites and remaining stock. Direct enumeration checks the recursion through $K=9$.

### A sharp scale for concentration

For the weak contact of §4, take either ordinary production rule and allow recorded placements. Assume a fixed concentration and independent routing of one unit to each of the $K-1$ other sites with any common probability are feasible, with no extra draws. Every admissible programme has only the specified records. For any sequence of programmes within $o(K)$ bits of optimum,

$$
\boxed{\quad s_K=\Pr(n_J>0)\longrightarrow0
\quad\Longleftrightarrow\quad b_K/K^2\longrightarrow\infty .\quad}
$$

**Sufficiency.** For $r$ occupied sites, convexity maximises the sum of opening probabilities at counts $K-r+1,1,\ldots,1$. Its value $p_{K-r+1}+(r-1)p_1$ is convex in $r$ and thus lies below its endpoint chord. Consequently

$$
\sum_i p_{n_i}\le \tfrac12-\Delta_K\frac{r-1}{K-1}.
$$

There are $D_K=\binom{2K-1}{K}$ possible count vectors. Placement can supply at most $\log_2 D_K<2K$ bits. The remaining contribution outside service is at most $d+1$ since $C(n)\le n$. Compare with the feasible fixed concentration. If the programme is within $\eta$ bits of optimal, it follows that

$$
\frac{Ks_K-1}{K-1}
\le\frac{K}{b_K\Delta_K}\left[
\log_2 D_K+d+1-\frac{dC(K)+1}{K}+\eta\right].
$$

The right side tends to zero in the stated regime. This estimate does not require the optimal random preparation to be accessible.

**Necessity.** There are $\binom{K}{r}\binom{K-1}{r-1}$ vectors with $r$ occupied sites. First record $r$, then the vector. Concavity of binary entropy gives

$$
H(P)\le \log_2 K+2K h_2(s_K).
$$

Also $\sum_i C(n_i)\le r\log_2(1+K/r)$ by concavity of the logarithm on occupied sites. The function $r\log_2(1+K/r)$ is concave. Thus when $s_K\to0$, placement and ordinary work together contribute at most $\log_2 K+2K h_2(s_K)+d s_K\log_2(1+1/s_K)=o(K)$. Contact flags add at most one bit. The service contribution is at most $b_K/(2K)$.

Now keep one unit at a centre. For each of the remaining $K-1$ units independently send it to its own distinct satellite site with probability $u$, otherwise retain it at the centre. The final vector records every draw exactly. This earns $(K-1)h_2(u)$ placement bits. Since $p'(x)\le\pi/4$, each unit moved costs at most $\pi b_K/(4K^2)$ bits of expected service at the centre. Ignore all other gains. Optimising $u$ gives a feasible lower bound

$$
\frac{b_K}{2K}+(K-1)\log_2\!\left(1+2^{-\pi b_K/(4K^2)}\right).
$$

On any subsequence with $b_K/K^2$ bounded, the second term is bounded below by a positive constant times $K$. This contradicts near-optimality at $s_K\to0$ and proves necessity.

For the activation of a single destination, $b_K$ is the number of net fresh bits conditional on opening. At fixed throughput a superquadratic requirement is a superquadratic service time. A short deadline instead demands commensurate parallel resources. A more detailed deployment producing additional labels changes the upper bound on placement entropy. For example, labelled paths can distinguish assignments with identical final counts. The scale just derived belongs to the recorded count experiment.

## 6. Hold the elementary contact fixed instead

Suppose now that one module at the right site can always give the full bank a chance $\rho>0$ of opening, independent of $K$. Give every rival freedom to redesign the installation up to the same bank ceiling. Any programme with delivery probability $s$ has score, apart from common terms, at most

$$
\log_2 K + 2K h_2(s) + d s\log_2(1+1/s)+(1+b)s.
$$

The first three terms follow exactly as above. A missed opportunity cannot install a contact, and a hit contributes at most a flag and $b$ service bits. If $s\to0$ this expression is $o(K+b)$. The simple independent placement draws with $u=1/2$ earn $K-1$ bits. Putting one module everywhere can earn at least $\rho b$. The better of these policies has a positive fraction of $K+b$ for all large $K$. Thus even with arbitrary recorded allocations **no near-optimum within $o(K+b)$ bits can have a subsequence with delivery probability approaching zero**.

There is a stronger finite statement for fixed placements with a fixed tunable pulse allowance $\theta>0$. Suppose the local device can choose its duration according to the delivered count. Once $n\ge m=\lceil\pi/(2\theta)\rceil$, the optimum in §2 is already attainable. If a site holds more than $m$ units, some site is empty. Move one unit there. The old service optimum remains attainable. Ordinary work strictly increases since $C(n)-C(n-1)<1$ for $n\ge2$. The latter difference is the information the binomial total carries about the last fair bit, which an intermediate total does not determine. So **every best fixed placement covers at least $\lceil K/m\rceil$ sites**, irrespective of the service lifetime.

The two results coexist. Large economies at a difficult installation can justify concentration. The same installation, once routine for small groups, can cease to justify it.

## 7. Where the whole-field claim stops

Across all the records of these devices the sign can go either way. No preference for the number of surviving sites enters the score. The bank creates actual alternatives that can control later events. Service gets no credit until those events occur. The only physical quantum histories used in the Shannon calculations have retained orthogonal records, as in [Quantum Omega](../Quantum-Omega-r2/Histories.md).

For a wider field split the joint record into the experiment $Y$ and the rest $Z$. At the same horizon,

$$
\Delta H_{\rm whole}=\Delta H(Y)+\Delta H(Z\mid Y).
$$

Copies of the experiment's outputs do not multiply its gain. Costs in joules enter through feasible operations and the alternatives forgone. A separate loss in the rest of the field can outweigh a local gain. Conversely, the material left idle can generate replacements even when the original enterprise fails. If one can bound the adverse change in conditional entropy by $R$ bits, a measured lead greater than $R$ survives this extension. A common independent exterior cancels exactly.

For two imperfect finite implementations on the same alphabet of $D$ records, suppose each law is within total variation $\epsilon\le 1-1/D$ of its ideal. By the [continuity argument in note 26](../Remaining-Access-r1/Remaining_access.md) the comparison can change by at most $2[h_2(\epsilon)+\epsilon\log_2(D-1)]$ bits. A strict finite lead therefore has a tolerance to small errors. This does not grant an error bound uniform in the size of the experiment, or cover additional uncounted records.

The 99% figure in §4 concerns missing a particular opportunity. It describes loss of all further production only in the version with no other activity or recovery. It does not establish extinction, the superiority of a singleton, or a recommendation to accept an existential gamble. The geometry of the hand determines whether one unit already reaches a substantial fraction of the best remaining opportunity, and whether a rare success can put enough otherwise unavailable equipment to work before the horizon. No calculation here supplies those numbers for our universe.

[Verification code](verify.py) · [Results](checks.txt). The standard-library script checks the mixer amplitudes, the two-input optimum, the contact bound on a grid, the fixed-allocation thresholds against a separate optimisation, the occupancy bounds on 33,097 complete placements, the random allocation recursion and the fixed-contact result. These are mathematical and numerical checks of the specified models. Laboratory performance and the asymptotic family are separate claims.
