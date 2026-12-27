# A returning pulse that outgrows every process that stops branching

*Omega Cosmology · research note 17 · 14 December 2026*

**Three particles suffice in a discrete quantum lattice gas.** A pulse travels between a relay and a receding reflector. Each return supplies the charge and the information needed to restore the ability to launch again. The physical separation grows. The number of particles, their internal state spaces, the propagation speed and the conserved energy stay fixed.

By tick $n$ the process has generated $\log_2 n+O(1)$ bits of joint history. Every fixed competitor with the same finite particle budget whose histories almost surely cease branching has generated $o(\log n)$ bits. The difference tends to positive infinity even if the competitor has infinite mean lifetime. Both ordinary rates in bits per tick tend to zero.

There are two substantive qualifications. The model grants unbounded initially empty space to everyone. It takes a local unitary update as the law of time evolution. A closed laboratory realisation with a time-independent local Hamiltonian, a paid clock and tolerance of thermal faults remains open. Also, loss of a particular relay need not end the branching of the field. A working example below gives an exact tie in that case.

## 1. What counts as the same budget?

Use an infinite one-dimensional lattice, a fixed finite number of internal modes per particle, a bounded starting region and a fixed maximum displacement per tick. The empty vacuum has one state. It supplies no register that can be left in a different state without leaving a particle there. There are three particles in total, and the update conserves their numbers. No bath, supply of clean cells, external decisions or accumulating record particles enter the comparison. The initial setting can be chosen deterministically from the same present. For an actual choice, the physical costs and any alternatives in its preparation must be included.

This is the quantum lattice gas framework of local scattering and propagation. See [Meyer](https://arxiv.org/abs/quant-ph/9604003) and [Farrelly's review](https://quantum-journal.org/papers/q-2020-11-30-368/). The particular construction and comparison follow below.

Use the complete family of occupied positions and internal mode histories at integer ticks. Count their Born probabilities only when the corresponding branch vectors are orthogonal at every finite horizon. Section 4 verifies this directly for the example. The competitors can even choose other exactly decoherent history families. A physical observer need never actually read or retain a diary. This is a sufficient quantum condition on which histories can be counted jointly. It is a stronger assumption than simply labelling the terms of a coherent sum.

Let $H(n)$ be the joint history entropy in bits and $L(n)=2^{H(n)}$ its effective count. Compare $H_A(n)-H_B(n)$ through common horizons. The theorem holds for each fixed rival B. It gives no one deadline that beats every rival at once.

## 2. The physical loop

Place the three particles at the origin. A fixed relay remains there. A reflector moves one site to the right per tick. A pulse travels three sites per tick to the right or left, or rests at the relay. A local collision precedes each movement. The same update applies everywhere and on every tick. At the common starting site the relay has priority.

The pulse carries one transferable excitation. The relay is initially empty. A returning pulse has one of two labels $b=0,1$. The first pulse is prepared in an equal superposition of incoming labels. Subsequent labels are generated at the reflector. The following events occur after the pulse reaches the relay at time $t$.

1. **Receive.** The excitation enters one of two intermediate states $F_b$ of the relay. The pulse is parked. Each intermediate state requires a different transfer to put the excitation on the launch contact.
2. **Restore.** The relay can connect one of two routes. If the selected route matches $b$, the launch contact becomes ready. If it misses, the charge returns to the pulse and the pulse continues left past the relay. It cannot meet the reflector again.
3. **Launch.** A ready relay empties into the outgoing pulse. Route 0 leaves at $t+2$. Route 1 has two extra local waiting steps and leaves at $t+4$.
4. **Reflect.** A collision with the moving reflector reverses travel and mixes the pulse's labels by a two-dimensional Hadamard unitary. The particle returns with the excitation needed for the next restoration. The two possible incoming labels are equally probable on every accessible history.

The successful relay uses the arriving label to choose its transfer. Each launch spends the relay's readiness. A pulse that fails to return leaves the relay empty. The activity thus renews a condition required for its own next occurrence. No controller scores histories or consults a counter.

The maintained object is the repeated physical capacity to receive and relaunch. The model assumes the underlying coupling laws and the integrity of the particles. It does not reconstruct a destroyed particle or repair arbitrary damage to the laws. This is a minimal case of self-maintenance in the sense of the unpublished Book II outline, §4.4, with no inference about experience or a consciously pursued end.

### Can a fixed sequence do the same thing?

Freeze the transfer selected on each encounter before the incoming label is available. Even a rule that knows the time and all previous labels gets the newest label right with conditional probability $1/2$. At the reflector each input produces a fair pair, and the arrival time depends on earlier labels. The current label travels at the same speed in either case. The probability of passing $j$ encounters is $2^{-j}$. A matching connection passes every encounter.

This is the physical replay test in [note 15, §3](../Consequential-Persistence-r1/Consequential_persistence.md). It clamps the two available transfer settings. A redesign that can use both routes at once would be another system. The exercise does not show that nature requires a relay of this particular form.

## 3. An explicit reversible update

Write $D$ for the discharged relay and $A$ for the armed relay. The incoming and outgoing pulse modes are $I_b,O_b$. Parked modes are $P_b,Z_b$ and the two waiting modes are $W_2,W_1$. A fixed two-entry table $f$ selects the response. All modes other than $I_b,O_b$ have zero velocity. At a relay with one pulse use the following columns of a permutation.

| Present local state | State just before movement |
|---|---|
| $D,I_b$ | $F_b,P_b$ |
| $F_b,P_b$ when $f(b)=b$ | $A,Z_b$ |
| $F_b,P_b$ when $f(b)\ne b$ | $D,I_b$ |
| $A,Z_0$ | $D,O_0$ |
| $A,Z_1$ | $D,W_2$ |
| $D,W_2$ | $D,W_1$ |
| $D,W_1$ | $D,O_1$ |

For a fixed table, all images are distinct. Complete each open path of this finite partial permutation into a cycle by sending its endpoint to its start. Fix any unused states. These additional columns are never sampled by the intended launch. A missed transfer produces a left-moving particle and a discharged relay. The apparent permanent loss of the loop is consistent with microscopic reversibility because the escaped particle keeps moving away.

At the reflector use

$$
|O_b\rangle\ \longmapsto\
\frac{|I_0\rangle+(-1)^b|I_1\rangle}{\sqrt2}
$$

and its inverse from incoming to outgoing modes. Leave the other modes unchanged. The collision is unitary. A relay's programme can be a conserved internal label controlling the permutation. All choices occupy the same local space. Unused local particle sectors may act by the identity.

Propagation shifts each velocity lane by its velocity, a permutation of the lattice modes. Pair each moving lane with a lane of opposite velocity, including an unused opposite lane for the reflector. On-site swaps of the two lanes followed by a swap of the minus lane at $x$ with the plus lane at $x+v$ implement the pair of shifts. The operations have bounded range and fixed depth. The unused lane remains empty at completed ticks. No signalling faster than three lattice sites per tick is required.

### Energy and control

Give each particle a positive fixed rest energy. In addition let a unit of energy $\varepsilon>0$ be present in a relay in $F_0,F_1,A$ and in a pulse in $I_b,O_b,W_1,W_2$. A discharged relay and the parked $P_b,Z_b$ modes carry no such extra energy. The excitation number of a local pair is

$$
q(h,z)=\mathbf1_{h\ne D}+\mathbf1_{z\notin\{P_0,P_1,Z_0,Z_1\}}.
$$

Every column above preserves $q$, including the completion into cycles. The two propagation directions and both labels are energy degenerate. Reflection and streaming preserve the total. The three particles carry one excitation between them for the entire experiment. A failed transfer exports it with the escaping pulse. Permutations and the scatterer never reset an unknown bit to a fixed state by discarding its history.

The model has a conserved positive local energy observable. That observable alone does not generate the update. As a periodic circuit each local unitary admits a bounded Hermitian logarithm within each energy sector. This permits a local driven implementation with the control terms off at the endpoints and unchanged bare energy there. It does not pay for an eternal drive. Here the discrete update is fundamental. Passing to an autonomous continuous-time theory is a genuine further problem, as discussed in [Farrelly, §6.1](https://arxiv.org/pdf/1904.13318#page=34). A moving reflector in this lattice gas has no classical recoil law. Substituting an ordinary optical mirror would require redoing the dynamics.

## 4. The positions keep the distinctions

Let $t$ be the start of a relay encounter. A successful pulse departs at $d=t+2+2b$. At a later tick $u$ its outgoing position is $3(u-d)$ and the reflector's position is $u$. They meet at $u=3d/2$. The return trip lasts $d/2$, giving the next encounter

$$
t'=2d=2t+4+4b.
$$

All encounter times are multiples of four and all collisions take place on integer sites at integer ticks. Write $s=1+t/4$. Then

$$
\boxed{s'=2s+b,\qquad s_0=1.}
$$

In binary the next encounter number is the previous one with the new digit appended. The empty prefix is $1$. The two first returns have numbers $10_2$ and $11_2$, at ticks 4 and 8. The returns after two labels occur at ticks 12, 16, 20 and 24. Every finite word gives a distinct encounter number. No particle stores or reads $s$ as a separate variable.

**Why phases cannot cancel one another on the occupied paths.** Every successful departure has a unique even time $d=2(s'-1)$. At a fixed tick $u$ an outgoing pulse at $x$ determines $d=u-x/3$. A returning pulse at $x$ determines $d=(u+x/3)/2$. The mode distinguishes direction. After reflection the two new alternatives at the same position have different internal labels. The parked and waiting modes identify both the delay stage and the label, so they determine the previous encounter time as well. Thus different occupied history prefixes at a common tick have different complete basis states. Every reachable scattering input belongs to a unique previous history.

The corresponding branch vectors remain orthogonal, even though all earlier label registers are reused. Interference could be restored by a different experiment. The fixed evolution here does not recombine them. The audit script keeps the binary prefix only to check the physical states. The transition rule has no access to the audit data.

### Exact count

Number time by completed updates $n\ge1$. The first label is resolved on update 1. The label for encounter $s\ge2$ is generated at the mirror collision at time $3(s-1)$, hence on completed update $3s-2$. After $n$ updates, exactly the nodes $1,\ldots,m$ have split, with

$$
m=\left\lfloor\frac{n+2}{3}\right\rfloor,\qquad
k=\lfloor\log_2 m\rfloor .
$$

The frontier consists of nodes $m+1,\ldots,2m+1$. There are $m+1$ histories. All levels before $k$ have split. Exactly $m-2^k+1$ of the $2^k$ equiprobable nodes at depth $k$ have split as well. The exact entropy is

$$
\boxed{H_A(n)=k+\frac{m-2^k+1}{2^k}=\log_2 n+O(1).}
$$

The effective count $L_A(n)$ grows in proportion to elapsed time up to constant factors. The energy never grows. The distance required to double the available count increases, as does the time between encounters. Each individual path has endlessly many encounters, all at finite dates.

## 5. Every fixed extinction process under this budget

Allow a competitor any fixed local rule with the same physical resource bounds. It can use all three particles differently, delay its end for any physically available length of time, and satisfy any pattern of temporal correlations. All physical records of its stopping mechanism count. A history that ends is padded consistently with deterministic continuations. Call the process extinct for this theorem when the **entire history contains only finitely many genuine forks almost surely**. More generally it suffices for its law on complete histories to be concentrated on a countable set.

**Capacity.** After $n$ ticks a fixed number $a$ of particles occupies sites within an interval of length $O(1+n)$. With finite internal labels the dimension is at most $C(1+n)^a$. For a pure initial state exact decoherence permits at most that many nonzero histories. A fixed finite initial rank multiplies this bound by that rank, by [Diósi's dimension argument](https://arxiv.org/pdf/gr-qc/9409028#page=3). Thus the prefix count $K_B(n)$ satisfies

$$
\log_2 K_B(n)\le a\log_2(1+n)+O(1).
$$

With a fixed relay and the reflector on its original trajectory, only the pulse position varies, so $a=1$ suffices. Even allowing all three carriers to wander, $a=3$ suffices. This step uses the history convention stated in §1. A classical stochastic rule with unrecorded random draws does not automatically satisfy this bound.

**Concentration after extinction.** Fix $\eta>0$. Choose $J$ complete histories of B with combined probability at least $1-\eta$. At any date their prefixes occupy at most $J$ cells. Record which such cell occurred, grouping every other prefix into one last cell. The entropy of this first question is at most $\log_2(J+1)$. The last cell occurs with chance at most $\eta$. Resolving it costs at most $\log_2 K_B(n)$ further bits when it occurs. Consequently,

$$
H_B(n)\le\log_2(J+1)+\eta\log_2 K_B(n).
$$

Divide by $\log_2 n$, take the upper limit, then take $\eta$ to zero. The result is $H_B(n)=o(\log n)$. Almost sure cessation of branching suffices because every last fork is contained in one of countably many finite prefixes, and each such terminal prefix determines at most one complete history.

**Conclusion.** For every fixed extinction process in this class,

$$
\boxed{\lim_{n\to\infty}\frac{H_A(n)-H_B(n)}{\log_2 n}=1,\qquad
\frac{L_A(n)}{L_B(n)}\longrightarrow\infty .}
$$

No assumption about the mean, median or tail of the lifetime is needed. This is an instance of a more general rule. If $\log K(n)=O(g(n))$ for a common diverging scale $g$, concentrated countable laws have $H(n)=o(g(n))$. A persistent process that attains a positive fraction of that scale eventually beats all of them.

**Partial extinction.** Suppose a countable set of complete histories carries total mass $\delta>0$. The same argument with $\eta=1-\delta+\epsilon$ gives $\limsup H_B(n)/\log_2 n\le a(1-\delta)$. Under the original routing geometry with $a=1$, any positive chance of permanent cessation of all new distinctions suffices for a strict asymptotic loss. When all three particles may be redeployed, this particular estimate needs $\delta>2/3$ for that conclusion. The almost sure result covers both.

## 6. Controls and weaknesses

**A competitor with infinite mean failure time.** Clamp the response to zero. After $j$ successes the encounter number is $2^j$. First failure there has probability $2^{-j-1}$ and the pulse escapes on completed tick $4(2^j-1)+2$. Each term in the mean escape time contributes at least one tick. The mean diverges. Yet the entire distribution of complete histories has entropy $\sum_{j\ge0}(j+1)2^{-j-1}=2$ bits. Always selecting one gives the same entropy and another infinite mean. Selecting the wrong response deliberately on every label gives one bit. Each alternative uses the same three particles and the same incoming superposition.

**Disable repair while retaining branching.** Add two pairs of parked modes $U_b,V_b$ to the common hardware, carrying the excitation on the pulse. In a bypass setting the relay stays discharged. Route $(D,I_b)$ to $(D,U_b)$, then to $(D,V_b)$, then to the original departure or waiting mode. The external trajectories, timing and history probabilities are identical to those of the repaired relay. The charge never enters the restoration circuit. This option ties at every horizon. It continues a different consequential relation. The theorem cannot require the continued existence of the original bearer when another arrangement does the same work for the field.

**Sensitivity.** Replace the balanced reflector by any fixed two-mode unitary with squared moduli $p,1-p$ in each column, $0<p<1$. Word times and orthogonality are unchanged. Every full level after the first contributes $h_2(p)$ and the unfinished level contributes at most one bit. Hence $H_A(n)=h_2(p)\log_2 n+O(1)$, enough to beat every almost surely extinct competitor. A permanent loss probability bounded below by $\epsilon>0$ at every live encounter has a very different effect. The probability of surviving $j$ encounters is then at most $(1-\epsilon)^j$. Our loop has no defence against that kind of damage.

**If accessible space is finite.** In a closed finite-dimensional system with exact decoherent histories the number of positive prefixes has a fixed ceiling. Each genuine split increases that integer. Only finitely many splits are possible. This excludes the example in a sealed finite box. Expanding room is the resource that replaces the ever-growing counter of [note 16](../Physical-Return-r1/Physical_return.md). The distinction between bounded matter and bounded accessible space is indispensable.

The physical conclusion is an existence proof within a local, reversible, discrete quantum law. It leaves open the existence of a comparable autonomous physical system under ordinary continuous-time dynamics and thermal noise. The ethical conclusion is narrower still. Preventing the final loss of all further branching can be favoured by the field under a common resource bound. Determining which relations actually accomplish that in a world where their material has other uses remains a separate comparison.

[Verification script](verify.py) · [Numerical checks](checks.txt)
