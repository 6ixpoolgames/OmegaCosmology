# What does excision cost if everything can come back?

*Omega Cosmology · research note 33 · 14 December 2026 · Book I §§5.5, 6.5, 9.3 and 12.3*

**Every arrangement of working and idle stations can recur almost surely under both choices. Protecting the original can still win, and the ability of its successors to make further successors can decide the result.** The same ability can make replacement cheap enough to reverse the decision.

This uses three different comparisons. Which configurations are possible? How likely are they to be available when needed? How many additional distinctions can the whole apparatus generate because of that difference, net of the competing use of the resources?

An unlimited horizon alone does not imply eventual return. If the chance of a first return on attempt $t$, conditional on still waiting, is $2^{-t-1}$ for $t\ge1$, every attempt is possible but the probability of ever returning is at most $1/2$ by summation. The second construction below grants the stronger premise of actual recurrence. Returning to a configuration cannot restore its earlier date or the trajectory of a particular bearer.

## 1. A delay stands to cost the last round of growth

Let $D$ be the number of complete rounds lost before an equivalent productive capability is available. Let $V(n)$ be the best additional joint history entropy the capability can deliver with $n$ rounds left, measured against ordinary production with the same resources. Take $V(0)=0$ and put $g_j=V(j)-V(j-1)$.

Assume a return leaves the same productive state with the shorter lease. The return must be observable in time to use it. The apparatus must permit the corresponding programme after it occurs. The timing records and the production displaced during the wait must be counted. Start with a common recorded environment whose entropy cancels, and independent fresh production conditional on the work modes. All time spent preparing the recovered state belongs in $D$ or in the resource account.

Compared with having access immediately, the shortfall is exactly

$$
V(T)-\mathbb E V((T-D)_+)
=\sum_{t=0}^{T-1}\Pr(D>t)\,g_{T-t}.
$$

This follows by expanding the missing increments on each history and interchanging two finite sums. For return laws $D_A,D_B$, the corresponding advantage of A is

$$
\sum_{t=0}^{T-1}
\big[\Pr(D_A\le t)-\Pr(D_B\le t)\big]\,g_{T-t},
$$

plus any differences in the remaining history account. A separate opportunity cost enters once. The identity uses no time discount. A one-round delay removes $V(T)-V(T-1)$, which can be much larger than $V(1)$. It postpones everything the first workshop could have built.

If $g_n$ tends to a finite $g$ and the mean wait is finite, the first gap tends to $g\,\mathbb E D$. Bound the tail by $\sup_j|g_j|\sum_{t\ge m}\Pr(D>t)$, then let $m$ grow. A fixed batch of work that can all be caught up has $g=0$. Continuing production can leave a permanent offset. On a growing family of apparatuses where $g_n$ increases without bound, even the first term can grow without bound if $\Pr(D>0)>0$.

The return distribution alone will not suffice if the original's descendants can keep working, if different forms of recovery return different capabilities, or if the controller cannot tell when it has recovered. The next two examples separate these cases.

## 2. The same starting choice in both experiments

There is one initial stock. Use it to protect a threatened founder or release it for another project. A recorded initial test leaves the founder active with probability $3/4$ when protected and $1/4$ after release. The test contributes the same binary entropy under either setting. Both success and loss occur under both choices.

Every station produces one recorded four-way result each round. Ordinary operation has probabilities $(1/2,1/4,1/8,1/8)$, worth $7/4$ bits. Productive operation has four equal chances, worth two bits. Conditional on the modes, these are fresh independent results. Thus $g=1/4$ additional bit per productive station-round. The separate project has four such slots once, ordinary under protection and productive under release. This gives release a one-bit head start $C=1$.

All physical draws just specified are native to the model. A hidden supply of fair tickets driving a deterministic decoder would require a new count. Include the selector setting, control records, failed starts, ordinary output and the output of the separate project. Each finite comparison supplies the same clock, sites, horizon, available work and record slots. The initial selector is fixed before any draw. No free lottery over launch policies is available.

### A line with paid construction

Give $M$ sites a directed line of contacts. If the founder is lost, a fair opportunity at the end of each round restores it for the following round. These fair signals are produced and counted even when the founder is present. Once restored it persists. Both plans recover almost surely. Protection saves one round on average, since the conditional mean wait after loss is two rounds and the difference in loss probabilities is $1/2$.

A workshop can convert its ordinary neighbour on the right. In that round it accepts ordinary output and the new site can work from the following round. Only the frontier can advance. When the founder is ready with $n$ rounds left,

$$
V_M(n)=g\left[n+\sum_{j=1}^{M-1}(n-j-1)_+\right].
$$

The $j$th conversion cannot occur earlier than round $j$. Each conversion costs one productive round and buys the new site's subsequent rounds. Its own later construction costs are charged to the corresponding later conversion. Make every profitable conversion as early as possible. This achieves the upper bound on every schedule, including deterministic responses to earlier records. The time of return and the remaining lease are visible. No assumption about a controller guessing the future is needed.

Put $A(n)=2(1-2^{-\max(n,0)})$, the expected number of lost rounds up to $n$ conditional on initial failure. The best available continuation on each side gives

$$
H_{\rm protect}-H_{\rm release}
=\frac{g}{2}\left[A(T)+\sum_{j=1}^{M-1}A(T-j-1)\right]-1.
$$

| Eight sites | Gap in probability of founder availability after the round | Net protection advantage, bits |
|---:|---:|---:|
| 5 rounds | 0.015625 | −0.226563 |
| 6 rounds | 0.007813 | +0.011719 |
| 8 rounds | 0.001953 | +0.502930 |
| 16 rounds | 0.00000763 | +0.998058 |
| Limit | 0 | +1 |

At fixed $M$ the gross gain approaches $Mg$. One expected round saved at the founder eventually saves one productive round at every site. Both reach the same eventual production rate. To obtain an arbitrarily large offset here one must enlarge the apparatus. This extends the fixed-rate example in [note 22](../Recovery-and-Lushness-r1/Recovery_and_lushness.md) using the capacity to make makers studied in [note 30](../Local-Generativity-r1/Local_line.md).

## 3. A world where all activity patterns recur

The line grants spontaneous rebuilding at only one site. Now put $M$ sites on a ring and give every site both spontaneous rebuilding and damage. At round zero only the original site can be active, according to the initial test above. Each later round gives each site two independent recorded signals, also independent across sites and rounds.

- A fresh start occurs with probability $r$.
- Inherited activity is blocked with probability $d$.

A site is active if a fresh start occurs or if inheritance is unblocked and the site or an enabled neighbour was active in the previous round. An active site produces at the higher rate and can enable its neighbours in the following round. The signals occur whether used or unused. No further irreversible loss, energy depletion or hidden control record is assumed in this recurrent model. Each finite run needs a prepared supply and storage for that run.

For $0<r,d<1$, every activity pattern has positive probability from every prior pattern. Blocking inheritance everywhere and setting the fresh starts to the required pattern suffices. Every prescribed finite sequence of patterns from round one onward therefore occurs almost surely somewhere in an indefinite run, by testing successive disjoint blocks of signals. Every finite word of the primitive random records has positive probability under both initial decisions. The deterministic setting itself remains different.

Allow a controller to inhibit available transmissions using earlier records. With no extra charge for transmission beyond the specified operating modes, using every eligible contact dominates all such inhibitions. Use the same start and damage signals. The active set with every contact contains the rival set at every round by induction. The extra conditional entropy is positive at every additional active site. This comparison grants no control of the spontaneous signals.

### The quantity that measures the loss

Let $K_T$ be the expected number of additional active station-rounds through rounds $0,\ldots,T-1$ obtained by starting the original active instead of idle. These conditional starts calculate an effect within the two actual policies from the common present. Grouping the complete history by its initial test gives

$$
\boxed{ H_{\rm protect}(T)-H_{\rm release}(T)
=(3/4-1/4)gK_T-C=K_T/8-1. }
$$

For an individual site and round the contribution to $K_T$ is the probability that the activity would be absent without the founder, using the same subsequent start and damage signals. It counts a contribution once even when there are multiple routes from the original. It gives the original no credit for a descendant that a spontaneous start would already have supplied.

### An exact bound from the possible routes of inheritance

Enable both directions on every edge. Trace one target site backwards through the realised inheritance permissions, temporarily ignoring the fresh starts. Let $Z_j$ be the number of distinct possible ancestors $j$ steps back, starting from $Z_0=1$, and $V_t=\sum_{j=0}^{t-1}Z_j$. Write $q=1-r$. Then

$$
K_T=\sum_{t=0}^{T-1}\mathbb E[Z_t q^{V_t}].
$$

For a target at time $t$ to depend on the initial founder, the founder must be among its ancestors at time zero and no later fresh start can lie in the other $V_t$ positions. Conditional on the damage pattern this last probability is $q^{V_t}$. Summing the founder indicator over target sites and using rotation symmetry gives the formula. Only the all-links case uses this symmetry.

This also proves that $K_T$ decreases strictly with $r$ for $T\ge2$ and $d<1$. Without damage $Z_t=\min(2t+1,M)$ and before the signal wraps around the ring the term is $(2t+1)q^{t^2}$. A wider reach gives the original more potential descendants. It also gives other origins more ways to reach the same sites.

A bound uniform in ring size and horizon follows from $\mathbb E[Z_{j+1}\mid\text{layers so far}]\le3(1-d)Z_j$. For an integer $z\ge0$, $zq^z\le(q/r)(1-q^z)$. Therefore

$$
\mathbb E[Z_{j+1} q^{V_{j+1}}]
\le \frac{3(1-d)q}{r}\mathbb E[q^{V_j}-q^{V_{j+1}}].
$$

Sum the inequalities and add the first term to obtain

$$
\boxed{K_T\le1+\frac{3(1-d)(1-r)}r.}
$$

This is a ceiling on the marginal influence of one launch in this model. It is not a ceiling on the breadth the entire system can generate. A positive lower bound on spontaneous renewal, the local inheritance rule and the absence of persistent changes to the law are essential.

## 4. When does protecting the original win?

For five sites the activity process has 32 states. The table gives the net advantage of protection in bits at a common horizon. Each row compares the same pair of launch choices on one fixed network.

| Fresh start $r$ | Block $d$ | Who can transmit to neighbours? | 4 rounds | 16 rounds | Limiting offset |
|---:|---:|---|---:|---:|---:|
| 1/16 | 3/8 | Nobody | −0.734 | −0.698 | −0.698 |
| 1/16 | 3/8 | Only the original site | −0.398 | −0.212 | −0.211 |
| 1/16 | 3/8 | Every active site | −0.226 | +0.305 | +0.318 |
| 1/8 | 3/8 | Every active site | −0.380 | −0.249 | −0.249 |
| 5/32 | 1/8 | Only the original site | −0.259 | +0.104 | +0.113 |
| 5/32 | 1/8 | Every active site | −0.213 | −0.120 | −0.120 |

With $r=1/16$ and $d=3/8$, the ability to pass on productive capacity changes the decision. Protection first wins at six rounds with all links. At $d=3/8$ the unique limiting crossover in the all-links model lies between $r=0.087396$ and $0.087397$. At sixteen rounds it lies between $0.087232$ and $0.087233$.

The last two rows show the opposite effect. Allowing every active site to propagate increases or preserves total production under **each** policy. It reduces the marginal case for keeping this founder because replacements gain more from the extra contacts.

**How the limits were checked.** For transition matrix $P$ and activity count $u$, compute $K_T$ by summing the difference of $P^t u$ at the singleton and empty configurations. The two coupled processes agree permanently after a simultaneous block at every site, which has positive probability each round. This gives convergence and a geometric tail at fixed $M,d>0$. The limit differences against the empty start solve $f_i=u_i-u_0+\sum_j(P_{ij}-P_{0j})f_j$, with $f_0=0$. The same coupling gives uniqueness. The solver uses exact fractions on all 32 states. The bounds on the crossover combine exact signs, strict monotonicity, and continuity by the common geometric tail at fixed damage probability.

## 5. A policy that keeps restricting access

Change what the launch decision controls. Start both rings idle. At every update each site draws and records a binary permission to receive activity from either neighbour. The probability of permission is $a$. Local persistence still needs no permission. Fresh starts and damage work as before. The permission is drawn even where it can have no effect.

The launch switch selects one of two permanent settings, $a_-=1/4$ or $a_+=3/4$. Give the restrictive setting the same one-bit advantage from the spare project. The settings have equal permission entropy since $h_2(1/4)=h_2(3/4)$. Neither setting blocks any finite pattern of permission, damage, fresh starts or output. Every finite activity sequence recurs almost surely under either policy. Compare the policies from the same recorded initial condition.

**A permanent difference in access can cost a positive rate forever.** For $M\ge3$ sites, $0<r,d<1$ and $T\ge2$ rounds, the difference in history entropy satisfies

$$
H_+(T)-H_-(T)\ \ge\ -C+(T-2)Mg\,r(1-r)^2d(1-d)(a_+-a_-).
$$

To see this, couple the permission draws so that a permission under the restrictive rule always occurs under the permissive rule. Permission under the latter alone has probability $a_+-a_-$. Give both the same start and damage signals. The permissive active set contains the restrictive set at every round. This argument about their distributions supplies no extra physical random tape.

Fix a site at $t\ge2$. In the previous round let damage block inheritance there, let it receive no fresh start, and let its left neighbour get a fresh start. In the current round give the site no fresh start, no block, and permission under the permissive rule alone. This event has probability $d(1-r)r\,(1-r)(1-d)(a_+-a_-)$. The site must now be active under just one rule regardless of earlier circumstances. Multiply by $g$ and add over sites and times. The events may overlap, since we are summing contributions of distinct output positions. The upper bound $Mg$ per round is immediate.

For the five-site ring with $r=1/16$ and $d=3/8$, the proof guarantees at least 0.0080466 additional bits per round beyond the first two. Solving the 32-state system gives a limiting advantage of **0.315080 bits per round**. Starting idle, the permissive policy first overcomes the one-bit head start at **nine rounds**. By sixteen it leads by 2.244700 bits.

For this calculation a site already active has next-round probability $r+(1-r)(1-d)$. An idle site with an active neighbour has probability $r+(1-r)(1-d)a$. Otherwise it has probability $r$. With $f$ as in §4, $u+Pf=f+\nu$ where $\nu=u_0+(Pf)_0$ is a constant. Summing gives expected activity $T\nu+f_i-\mathbb E_i f(X_T)$, and the final two terms are bounded. The rate difference in bits is therefore $g(\nu_+-\nu_-)$. All the extra activity uses the same station registers. A new independent source of randomness under the more permissive policy would require a different comparison.

One loss under a common recovering law has a finite cost in §3. A policy can repeatedly recreate the loss by changing the probabilities under which successors operate. Its cost can then exceed every finite offset even though the finite patterns reachable under the two policies coincide.

## 6. Reach of the result

Possible return, return by a particular date, and what the first lineage could have generated before a substitute arrived are different questions. The last two enter the same history calculation. No bonus for identity, speed, complexity or survival has been added.

The examples use conditional laws on a prepared apparatus. An active site has an explicit advantage over a productive baseline. If the two output laws earn equal conditional entropy, the production term vanishes. If work displaces a richer process, the term reverses. This establishes no universal advantage of civilisation over a thermal background. A particular identity can also end while an operational replacement remains possible, as in [note 32](../Last-Route-r1/Last_route.md).

[Verification script](verify.py) · [Results](checks.txt). The script checks the line against optimal schedules, the ring by forward and backward calculations, the no-damage formula and the limiting offsets. The limiting comparisons concern differences of finite-horizon counts and require no subtraction of infinite entropies.
