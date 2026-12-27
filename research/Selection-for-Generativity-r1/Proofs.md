# Selection for generative generativity · Proofs

[Research note 54](Selection_for_generativity.md) · [Code](verify.py) · [Checks](checks.txt)

## 1. Complete production history

Use the finite line of [note 30](../Local-Generativity-r1/Local_line.md). Write $p,u,v$ for the split probabilities at an ordinary site, a working workshop and either site in a conversion, respectively. Let $0\le v\le p<u\le 1/2$. Commands are fresh fair binary records except where explicitly relaxed. Arm decisions are deterministic given the available record. Conditional on the current modes, pulse pairs are fresh and independent. Their probabilities in order LL, LR, RL, RR are

$$
((1-x)/2,\ x/2,\ x/2,\ (1-x)/2).
$$

One direction is fair and the indicator of disagreement has entropy $h(x)$, where $h$ is binary entropy in bits. Each mode uses the same number of pulses. Count the actual paths, including unused pulses.

Let $A$ be the expected sum over rounds of the number of workshops in excess of the founder at the start of the round. Write $K$ for the expected number of conversions. Relative to leaving one workshop working without construction, log lushness H and expected split count Q obey

$$
H-H_0=gA-cK,\qquad Q-Q_0=aA-bK,
$$

$$
g=h(u)-h(p),\quad c=h(u)+h(p)-2h(v),\quad
a=u-p,\quad b=u+p-2v.
$$

Here $H_0=T(M-1)+MT[1+h(p)]+Tg$, $Q_0=MTp+Ta$ and $M=T+1$. A conversion replaces one workshop and one ordinary output in that round. In later rounds its child contributes through A. All modes are determined by the programme and commands. The entropy identity follows by conditioning on the earlier record and the current commands, even when earlier production affects arming. If a policy biases commands, subtract their conditional entropy deficit from the first formula.

The joint law can be implemented as a finite tree of controlled preparations into blank registers, retaining orthogonal labels. At each node prepare amplitudes equal to the square roots of the listed probabilities. A prescribed blank-vector preparation extends to a unitary. Directions, counters and transfers can be copied reversibly with their inputs retained. Extra registers can stay blank in both arms. This establishes a finite recorded model under the stipulated tests. It assumes available operations, drive, time and registers. It does not bound emissions of a new laboratory implementation. A different retained source can cancel the gain as shown in §6 of the main note.

## 2. Which way does the switch turn?

The independent uniform address test gives $s=1/2+(\theta-1/2)Q/(MT)$. One can include independent losses en route. If each pulse survives with probability e and a receiver needs two units including its possible reserve, the success probabilities for zero, one and two directed arrivals are $0,\theta e,\theta(2e-e^2)+(1-\theta)e^2$. The slope in the split probability is $e^2(\theta-1/2)$. Thus independent loss weakens the bias without changing its sign when $e>0$. Count independent losses on both pulses whether used or not.

Write $\tau_H=c/g$ and $\tau_Q=b/a$. Concavity of h gives

$$
\tau_H=1+2\frac{h(p)-h(v)}{h(u)-h(p)}
\ \ge\ 1+2\frac{p-v}{u-p}=\tau_Q.
$$

For $v=p$ equality follows directly. Eliminating A yields

$$
\Delta H=\frac ga\Delta Q-g(\tau_H-\tau_Q)\Delta K .
$$

In particular greater H with at least as many conversions implies greater Q. For the inherited rules use common successive fair trials at the boundary to couple two depths. The deeper line makes every conversion of the shallower one and possibly more. Hence a strict improvement in H favours the deeper line at $\theta>1/2$. This coupling proves an inequality between laws. The two competitors in an actual contest have independent production.

For the numerical line $p=1/16,u=1/2,v=1/64$, so $a=7/16,b=17/32,\tau_Q=17/14$ and $1<\tau_H<2$.

### Against every programme obeying a depth limit

Allow an adaptive rival to change the commands' probabilities but give it no additional output sources or new contacts. It can have at most d extra workshops at any time. Even waiving every conversion cost and allowing all command bits full entropy gives upper bounds $H_0+gTd$ and $Q_0+aTd$.

The line building at every favourable command without a binding limit has $A=T(T-1)/4$ and $K=T/2$. With $T=4d+8$ its margins above those two ceilings are

$$
T(7g/4-c/2)>0,\qquad T(7a/4-b/2)=T/2 .
$$

The first uses the specified numerical parameters. The probability margin for $\theta>1/2$ is at least $(\theta-1/2)/(2M)$. For $d=2,\theta=1$ this is $1/68$. These are head-to-head comparisons from the same resources. The capped rival need not use a simple inherited rule.

## 3. Time, saturation and the price of overshooting

With fair commands let $J_k$ be the round of the kth success in an unlimited sequence. The k-th additional generation is built at $J_k$ if this is within the season. Its increments over depth $k-1$ are

$$
\begin{aligned}
H_k-H_{k-1}&=\sum_{t=k}^T {t-1\choose k-1}2^{-t}[g(T-t)-c],\\
Q_k-Q_{k-1}&=\sum_{t=k}^T {t-1\choose k-1}2^{-t}[a(T-t)-b].
\end{aligned}
$$

Untruncated, $\mathbb E J_k=2k$ by summing k geometric waiting times. Truncation omits only negative terms. Hence the first increment is at least $g(T-2k)-c$, and the second is at least $a(T-2k)-b$. With the numerical parameters $T\ge 2D+2$ ensures strict increase through every $k\le D$.

For fixed T, $L_k=\mathbb E[T-J_k\mid J_k\le T]$ decreases with k. Indeed, on the common time range the next arrival-time mass is the previous mass times $(t-k)/k$. Normalising therefore reweights by an increasing function, shifting the mean later. The two increments have the signs of $L_k-\tau_H$ and $L_k-\tau_Q$. Each sequence first rises and then falls, with a possible tie at the top or a maximum at an endpoint. The switch with a reliable reserve can favour going further than the entropy optimum.

**A uniform regret bound.** A scheduler facing fair commands has at most one conversion opportunity per round, succeeding with probability at most one half. A conversion with j later rounds has net value $gj-c$. Arm on the positive rounds only. There is always room to advance when armed. Thus even the best adaptive schedule earns precisely

$$
H^*_{\rm fair}=H_0+\tfrac12\sum_{j=0}^{T-1}\max(0,gj-c).
$$

Always building at depth T instead earns $H_T=H_0+\tfrac12\sum_{j=0}^{T-1}(gj-c)$. Any depth maximising Q has H at least $H_T$. Once Q would fall or tie on the next increment, all later H increments are nonpositive. Therefore for a best depth $d_s$ for activation with $\theta>1/2$,

$$
0\le H^*_{\rm fair}-H_{d_s}\le
\tfrac12\sum_{j\ge0}\max(0,c-gj)=c-g/2<0.774\text{ bits}
$$

where the last equality uses the numerical parameters. This comparison uses the full menu of inherited depths one through T. In this family the optimum above the idle founder grows quadratically with T. Both space and total pulse budget grow between instances. Free control of the command probabilities would change the benchmark.

## 4. How selection affects the whole history

At the start of a season let $\mathbf d=(d_1,\ldots,d_N)$ be the inherited depths. Put $R(\mathbf d)=\sum_i H_{d_i}$. Each season takes one undirected neighbouring edge uniformly on a ring. For two lines there is a single edge. The direct assignment gives a parent i in the selected pair exactly $1+Y_i-Y_j$ copies of its depth before error, where Y records activation. Other parents have one. The expected change in R before errors is

$$
C(\mathbf d)=\mathbb E_{\text{edge}}[(H_{d_i}-H_{d_j})(s_{d_i}-s_{d_j})].
$$

For two lines this is twice the population covariance of the parental H values with their expected offspring counts. For general N it is the average over neighbouring contests. The blind assignment randomises which line receives each signal, making the conditional expected change zero. A mixture returning each pair of signals directly with chance r and swapping them otherwise multiplies the term by $2r-1$.

The physical record includes every command and pulse, the selected edge, the independent addresses, reserve and routing records, copying trials, successful transfers and failures. Even the blind routing bit is generated and retained under direct assignment. All fresh auxiliary sources have the same law and entropy cost in both settings. Copying and sensing use deterministic operations on these records. No unobserved source contributes additional random decisions. New slots inherit existing programmes or change by a specified error mechanism. All clocks, registers, resources for the new season and unused supplies have the same conditional contribution by construction.

Hence for S seasons the **complete difference** between direct and blind transmission is exactly

$$
\Delta H_{\rm field}(S)=\sum_{t=0}^{S-1}
\big[\mathbb E_{\rm direct}R(\mathbf d_t)-\mathbb E_{\rm blind}R(\mathbf d_t)\big].
$$

The complete past determines the population at each start. Conditional on this past the production laws factor across lines. Apply the entropy chain rule. Counting the population frequencies again would duplicate information. Observing only the marginal mixture of pulse pairs would lose it.

### One initial copy, no errors

For two types A and B, an encounter on a mixed edge increases the number of A by one with probability $u'=s_A(1-s_B)$ and decreases it with probability $v'=s_B(1-s_A)$. Independent receivers were stipulated. Conditional on a change, the ratio of the two probabilities is independent of the arrangement. Every mixed state has a mixed edge and both changes have positive probability. A finite population eventually becomes homogeneous almost surely.

Starting with i copies, the chance of fixation of A solves the two-neighbour recurrence with endpoints zero and one. The ratio between consecutive first differences is $r=v'/u'$. Summing the geometric series gives $(1-r^i)/(1-r^N)$ for $r\ne1$ and $i/N$ at equality. A positive activation lead raises the chance above the neutral value. Loss remains possible.

### A small change in either direction

Allow depths one through D with $D\ge2$. Each new copy independently attempts a step up or down with probability η each, $0<\eta<1/2$. Otherwise it stays. An outward step at an endpoint leaves the depth unchanged. Retain the attempt in every case. The finite population process is irreducible and aperiodic. Each contest has positive probability of leaving the parents equally represented. Single edits can reach every state and a self-loop is possible.

In stationarity write $z_j$ for expected numbers at depth j just after competition and $y_j$ just after the edits. At a cut between k and k+1 the expected increase in the upper group from competition is

$$
\sum_{j>k}(z_j-y_j)=\eta(z_{k+1}-z_k).
$$

The right side is the net loss from that group under the subsequent edits. If s strictly increases, every edge that straddles the cut favours the upper group. Such edges occur with positive probability. Hence z strictly increases. The edit transforms z to y by averaging neighbours with weights $\eta,1-2\eta,\eta$ and reflecting endpoints. Adjacent differences are positive weighted sums of the adjacent differences of z with exterior differences set to zero. Thus y also strictly increases.

The lower endpoint can equally be zero. The first increment from zero to one is covered by the $k=1$ bound in §3. The same cut and reflecting boundary argument then includes the cut between zero and one. The dormant apparatus retains its command records even when the depth limit is zero.

Blind assignment yields a flat mean histogram. Decreasing success gives a decreasing histogram. When H strictly increases through D this proves the stated sign for the stationary difference in mean R, hence for the long-run entropy difference per season. Irreducibility gives the same limiting rate from every starting population.

## 5. Allowing all depths

Replace the single-step edits by independent redraws. With probability μ each daughter gets a uniformly chosen depth from one through T, otherwise the inherited depth, where $0<\mu<1$. Include the redraw flag and fresh draw where it occurs. A physical implementation may sample the depth even on unused trials on both sides. The finite chain has positive probability of reaching every population in a single step.

Let $L_t$ be the expected difference in R at the start of season t. Since redraws have the same mean in both settings,

$$
L_{t+1}=(1-\mu)(L_t+\mathbb E_{\rm direct} C(\mathbf d_t)).
$$

Starting from identical populations, $L_0=0$. Starting from one common type, $C(\mathbf d_0)=0$ as well.

### A finite certificate at T = 16

Use $\theta=1$. For a pair of types put $C(i,j)=(H_i-H_j)(s_i-s_j)$. Write $m_0$ for its minimum, $m_1$ for its least row average, and $m_2$ for its average over all pairs. The verification code bounds the logarithms by rational intervals and evaluates all pairs. Rounding outwards gives

$$
m_0>-0.0000133,\qquad m_1>0.0589,\qquad m_2>0.1175.
$$

Condition on the pair of depths just before the preceding redraws. The next edge is chosen independently. Either neither, one or both endpoints are redrawn. Hence at every $t\ge1$,

$$
\mathbb E C(\mathbf d_t)\ \ge\ (1-\mu)^2m_0+2\mu(1-\mu)m_1+\mu^2m_2=\kappa .
$$

At $\mu=0.01$, even the outward rounded constants give $(1-\mu)\kappa/\mu>0.115$. For the common initial type and $t\ge2$ the recurrence gives

$$
L_t \ge \frac{1-\mu}{\mu}\kappa\, [1-(1-\mu)^{t-1}] .
$$

This bound applies to the whole population, with one contest per season regardless of N. It has no N-fold multiplier. It also implies strictly positive cumulative gain from three seasons onwards. An altered common initial population can change the transient. The long-run bound still holds.

For other reserves each pair term is multiplied by $2\theta-1$. The bound is uniform over the preceding population, so it applies even though the population law changes with θ. At $\theta<1/2$ it becomes an upper bound of negative sign. At equality the expected difference is exactly zero.

### Why a wide supply of depths gives this result generally

Fix $0\le v\le p<u\le1/2$, $0<\mu<1$ and $\theta\ne1/2$. Increase T with $M=T+1$. Every depth one through T can arise. This argument compares a family of finite contests with the same parameters.

With $x=d/T$ and $B_j$ the number of successes in j fair commands,

$$
A_d=\sum_{j=0}^{T-1}\mathbb E\min(d,B_j),\qquad 0\le K_d\le T.
$$

The mean absolute difference of $B_j$ from $j/2$ is at most $\sqrt{j}/2$ by its variance. Taking the minimum cannot magnify the error. The corresponding Riemann sums converge uniformly in x since the slopes are bounded. Therefore uniformly over all inherited depths,

$$
\frac{A_d}{T^2}=f(x)+O(T^{-1/2}),\qquad
f(x)=\int_0^1\min(x,t/2)\,dt=
\begin{cases}
x-x^2 & x\le 1/2,\\
1/4 & x>1/2.
\end{cases}
$$

The cost of conversions is only of order T. Inserting these expressions into the two line scores gives uniformly for every pair

$$
\frac{C(i,j)}{T^2}
=g a(\theta-1/2)[f(i/T)-f(j/T)]^2+O(T^{-1/2}).
$$

The leading sign is now independent of the unknown population frequencies. With probability $\mu^2$ both sites of the next pair have just been redrawn independently. Conditional on that event the expected squared difference tends to $2\operatorname{Var}(f(U))=13/1440$ for U uniform on the unit interval. Indeed $1/4-f(U)$ is the square of the positive part of $1/2-U$, with first and second moments $1/24$ and $1/160$. On the remaining events the square is nonnegative.

Let $R_T$ be the limiting entropy advantage per season of the whole direct population over the blind population, first taking the number of seasons to infinity at fixed T. The recurrence gives

$$
\liminf_{T\to\infty}
\frac{\operatorname{sign}(\theta-1/2) R_T}{T^2}
\ \ge\ (1-\mu)\mu\,g a|\theta-1/2|\,\frac{13}{1440}>0 .
$$

A distribution of redraws whose rescaled depths retain a positive lower bound on the variance of f also suffices, with the corresponding variance in the bound. Uniform draws are one convenient choice. Variation restricted to already saturated depths need not work.

This is a rate per **season** for a supplied apparatus. The apparatus itself uses order $T^2$ space-time slots per line per season. The result supplies neither unbounded return per unit resource nor a comparison with a passive bath.

## 6. Reproduction and limits of the checks

Run the following command in this directory using Python 3.10 or later.

```text
python -I -B verify.py
```

The script uses only the standard library. It separately enumerates boundary paths at sixteen rounds, complete short histories, switch outcomes and three-site transitions. It encloses the binary entropy constants using upper and lower rational sums of the logarithm series. These certify the finite signs and minimum row bounds. The two-site stationary figures are numerical estimates from the full joint transition update. The stopping criterion for the iteration is a change below $10^{-13}$ in the sum of absolute probability differences. The proofs above establish the directions independently of these estimates.

This note uses the standard selection and transmission distinction described by [Frank](https://arxiv.org/abs/1204.1515). Its local comparison is a new calculation within this research series. No claim of priority in evolutionary theory is intended.
