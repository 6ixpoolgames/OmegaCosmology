# How much access can still be manufactured?

*Omega Cosmology · research note 26 · 14 December 2026*

**A present can rule out recovery of a given deficit before we know the best policy.** We can bound how much probability an intervention can redirect, how many distinguishable histories it can reach and how long a change in access can keep affecting the rate at which histories diverge. Different physical restrictions give the tightest bound in different cases.

The results below concern a specified present, physical law, class of available controls and record family. They supply no numerical estimate for the universe as a whole. [The furnace calculation](Furnace.md) solves a finite example for every eligible feedback policy. [Numerical checks](checks.txt) · [Code](verify.py).

## 1. Two questions about the same hand

Fix a present $x$. Include the position and state of the equipment, its usable energy, the arrival of signals, what the controller can know, the physical records already present, and which actions leave which later actions available. Let $\Pi(x,T)$ be the policies this apparatus can implement by a common deadline $T$. A policy can be an entire feedback programme. Observing, waiting, installing equipment and selecting a response must use the actual resources. A programme that forecloses a later operation removes it on that branch.

For any physically specified event $E$, the upper extent of access is $\sup_{\pi\in\Pi}P_\pi(E)$. The collection over events and budgets describes the access that can be manufactured. The separate suprema need not belong to one policy.

For the volume comparison, fix an available alternative $0$ and write $H_\pi(T)$ for the Shannon entropy in bits of the full distinguishable joint history through $T$. Define

$$
C_x(T;0)=\sup_{\pi\in\Pi(x,T)}\big[H_\pi(T)-H_0(T)\big].
$$

This is the largest log-lushness improvement available against this alternative. A wider menu may leave this number unchanged. A controller's unexercised options carry no automatic entropy. If $0$ belongs to the menu, $C_x\ge0$. When the comparison is between two classes of equipment, optimise within each feasible class separately.

An **additional** common construction deficit $D$ can be beaten exactly when $C_x>D$, if that charge has been left outside the two histories and its physical effects are already represented. Otherwise include the construction in the histories. Never charge the same cost twice. An explicit feasible policy gives a lower bound. An upper bound below or equal to the deficit rules out paying it back strictly. A gap between those tests is an undecided case.

## 2. How far can an interaction move probability?

Take a common initial pure state, or the same purification of a mixed state, and two unitary evolutions. Include the physical sources of noise, records and control. Write $H_\pi^{\rm dyn}(t)=H_0^{\rm dyn}(t)+V_\pi(t)$ for their Hamiltonians. Suppose the present imposes a uniform bound

$$
\frac{1}{\hbar}\int_0^T\inf_{\lambda\in\mathbb R}
\|V_\pi(t)-\lambda I\|_{\rm op}\,dt\le\Theta
$$

on every allowed programme. The scalar subtraction removes a common phase. This is a bound on the interaction that differs between the evolutions. A large rest energy shared by both does not assist the intervention.

If the same physical record test for $E$ has probability $p_0$ under the reference, then

$$
\boxed{\quad
P_\pi(E)\le\sin^2\!\left(\min\!\left\{\frac{\pi}{2},
\arcsin\sqrt{p_0}+\Theta\right\}\right).
\quad}
$$

The corresponding lower bound subtracts $\Theta$ and clips at zero. A desired probability $q>p_0$ therefore requires at least $\arcsin\sqrt q-\arcsin\sqrt{p_0}$ radians of relative evolution. If the available strength is at most $J$, this costs at least $\hbar(\arcsin\sqrt q-\arcsin\sqrt{p_0})/J$ in interaction time. Time during which no control signal can have arrived is unavailable.

**Proof.** In the reference interaction picture the relative state travels through projective Hilbert space at speed $\Delta V_\pi/\hbar$, at most the scalar-adjusted norm divided by $\hbar$. The endpoint angle $\arccos|\langle\psi_0|\psi_\pi\rangle|$ is at most the path length. Split the overlap over $E$ and its complement. Cauchy–Schwarz gives an upper bound $\sqrt{p_0q}+\sqrt{(1-p_0)(1-q)}$ on its magnitude. This is the cosine of the difference of the two arcsine angles. General measurements can be included by a common dilation. See the [quantum speed limit review](https://arxiv.org/abs/1705.08023) and [comparisons with a reference evolution](https://arxiv.org/abs/2112.12631).

For a fixed sector projector $P$ there is also a direct version. For $q(t)=\langle P\rangle$,

$$
|\dot q|\le 2\|P H^{\rm dyn}(t)(I-P)\|_{\rm op}\sqrt{q(1-q)}/\hbar .
$$

This follows by bounding the cross term in the commutator with $P$. Integration bounds the change from the **initial** sector population. The terms of the Hamiltonian acting entirely inside either sector are irrelevant to this crossing. A resonant two-state rotation saturates the inequality. See [subspace speed limits](https://arxiv.org/abs/2011.02778).

The bounds require an actual constraint on the interactions, including anything a policy can build to amplify them. If two different orthogonal command states are put into the initial conditions, the relative-state bound with that initial angle is vacuous. Use a common prepared input and explicitly cost the intervention, or use the sector bound on the full apparatus. No postselection is assumed.

## 3. How much history lies behind the gate?

Suppose the closed outcome has at most $K_0$ possible joint records, and success at most $K_1$. For a recorded gate of probability $q$,

$$
H_\pi\le h_2(q)+(1-q)\log_2 K_0+q\log_2 K_1.
$$

This is the grouping rule and the entropy ceiling in each cell. Conditional entropy bounds can replace the logarithms. The optimum over any allowed interval of $q$ is at $K_1/(K_0+K_1)$ clipped to the interval. The expression is an upper bound if those conditional distributions cannot be attained together. Subtract the actual reference entropy. Do not assign equal probabilities to the histories merely because we have counted them.

For a common finite record alphabet the complete distribution must also satisfy $\sum_i\sqrt{p_{0i}p_{\pi i}}\ge\cos(\min\{\Theta,\pi/2\})$ by the same overlap proof. Maximising $H(p_\pi)$ under this single joint constraint gives an upper bound even where maximising the probabilities of individual events would ask for incompatible programmes.

### A bound before solving for a policy

Suppose the union of possible joint records lies in one common physical alphabet of size $D\ge2$ and the relative evolution bound in §2 holds for every allowed intervention. Set

$$
\delta=\min\{1-1/D,\ \sin(\min\{\Theta,\pi/2\})\}.
$$

Then a completely explicit upper bound is

$$
\boxed{
C_x(T;0)\le
\min\{\log_2 D-H_0(T),\ h_2(\delta)+\delta\log_2(D-1)\}.
}
$$

The first term subtracts the records the reference already generates. For the second, the total variation distance $v$ is at most $\sin(\min\{\Theta,\pi/2\})$ by Cauchy–Schwarz applied to the product of the sum and difference of the two square-root probability vectors. Couple the two record laws so they agree with probability $1-v$, by matching their shared mass on each label. Given the reference word one needs to resolve whether they differ, and only on disagreement which of $D-1$ other words occurred. The entropy increase is therefore at most $h_2(v)+v\log_2(D-1)$. This increases up to $1-1/D$, which explains the clip. This is the classical case of the [sharp entropy continuity bound](https://arxiv.org/abs/quant-ph/0610146). If $D=1$ there is zero gain.

For a proposed deficit $D_{\rm cost}$ this supplies two independent necessary tests. The available field must have more than $2^{H_0+D_{\rm cost}}$ record labels. The physical control must also be strong enough for the second term to exceed $D_{\rm cost}$. These tests can reject a proposal. Passing both leaves a construction to be found. A dimension bound on each arm separately suffices for the first term. The second needs a common alphabet, including any labels introduced by changing the apparatus.

### A sharp example with a construction time

One blank gate qubit, eight blank output qubits, twelve successive slots. The reference leaves them blank. The apparatus allows a predetermined integer number $s$ of slots on a gate initially closed. Its off-diagonal coupling has $J\Delta t/\hbar=\pi/24$ per slot at maximum strength. Then the gate is latched. Only the open sector can activate the output device, which makes at most one fresh binary record per subsequent slot. Used and unused qubits, the gate and the timing are all counted. The schedule is set deterministically. There is no independent lottery over schedules or spare connection to the output qubits.

Put $b_s=\min(8,12-s)$. The sharp bound for that schedule is

$$
q_s=\min\{\sin^2(s\pi/24),2^{b_s}/(1+2^{b_s})\},\qquad
C(s)=h_2(q_s)+q_s b_s.
$$

A gate rotation through $\arcsin\sqrt{q_s}$ followed by $b_s$ conditional fair rotations on different blank qubits attains it. The closed word carries a zero gate bit. The open words each carry a one and one of the $2^{b_s}$ output strings, so all records are orthogonal. This is a finite driven circuit. Each output slot is assumed long enough for its controlled rotation. A deterministic schedule and common timing apparatus contribute no independent branching. A controller with other physical outputs would require its own comparison.

| Slots spent on access | Remaining usable output slots | Open probability | Gain over the idle apparatus, bits |
|---:|---:|---:|---:|
| 4 | 8 | 0.2500 | 2.8113 |
| 5 | 7 | 0.3706 | 3.5453 |
| 6 | 6 | 0.5000 | 4.0000 |
| **7** | **5** | **0.6294** | **4.0982** |
| 8 | 4 | 0.7500 | 3.8113 |
| 9 | 3 | 0.8536 | 3.1615 |

Checking all thirteen schedules proves the maximum. The best use of this hand leaves three output registers blank. A three-bit alternative can be beaten. A five-bit alternative cannot. The intervention itself uses some of the time during which access could generate further histories.

## 4. What fixes the number of records?

Use the strongest applicable restriction. Each needs its own physical premise.

**Locality and common background.** Suppose $B$ is a physically recorded part of the field with the same marginal law in both arms, and $A$ comprises everything else. Then

$$
H_\pi(A,B)-H_0(A,B)=H_\pi(A\mid B)-H_0(A\mid B).
$$

If at most $K_b$ possible remaining records can coexist with $B=b$ under each eligible policy, then $C_x\le\mathbb E_B\log_2 K_B-H_0(A\mid B)$. No independence assumption appears. This allows a remote correlated past or unaffected exterior to be included exactly. A finite-speed circuit can identify cells which cannot yet have been influenced. Include records already exported from the machine, incoming correlations, and all downstream amplification. A boundary drawn around its current casing generally misses them. Exact support arguments require exact causal exclusion. Small continuous-time propagation tails require an error bound.

**Quantum carriers.** If records must be jointly and perfectly readable on a $D$-dimensional carrier, at most $D$ alternatives can be so recorded. For medium-decoherent histories in a closed system of dimension $D$ and input rank $r$, orthogonality of the branch operators $C_i\sqrt\rho$ gives the more general ceiling $Dr$ on their number. See [Diósi](https://arxiv.org/abs/gr-qc/9409028). Use a dimension for a space containing the actual branch vectors. An open subsystem's current dimension can be much too small. A fixed register holding $M$ binary records caps their joint entropy at $M$ bits, including what the reference already uses.

**Energy and geometry.** If the orthogonal records occupy a carrier with Hamiltonian $K$, average record-state energy at most $E$ and finite partition function, then

$$
H_\pi\le\inf_{\beta>0}\frac{\beta E+\ln\operatorname{Tr}e^{-\beta K}}{\ln 2}.
$$

The mixture over orthogonal records has entropy at least their label entropy. Compare that mixture to the Gibbs state by nonnegative relative entropy. The energy bound must hold on the actual record mixture. A hard energy cutoff can instead be counted directly. For a finite set of sites with $P$ distinguishable particles, $M$ possible positions and $f$ internal labels each, $(Mf)^P$ is a simple upper count. Neither a fixed energy nor a fixed particle count by itself bounds the number of positions on an expanding domain. See [energy-constrained quantum entropies](https://arxiv.org/abs/1507.07775) and [note 16 on growing mode spaces](../Physical-Return-r1/Physical_return.md).

**Overlapping quantum records.** For an existing classical label with conditional quantum records $\rho_i$ the carried information of [Quantum Omega](../Quantum-Omega-r2/Quantum_Omega.md) is $\chi=S(\bar\rho)-\sum_i p_i S(\rho_i)$. Thus $\chi\le S(\bar\rho)$ and the same carrier dimension and Gibbs bounds apply, with the reference's $\chi_0$ subtracted for a comparison of this quantity. The Shannon grouping and action formulas above require a joint classical record. Superposed alternatives that later interfere require the quantum comparison appropriate to the actual process.

### Test against the returning pulse

For the [original pulse](../Returning-Pulse-r1/Returning_pulse.md), keep the base at the origin and the reflector at tick $n$ fixed by the law. At tick $n$ one pulse has $O(n+1)$ possible positions and a fixed number of internal modes. With no extra record tape, every policy whose orthogonal histories stay encoded in those configurations has at most $\log_2(1+n)+O(1)$ bits. The successful pulse attains that order with the leading coefficient one.

For the [autonomous sweep](../Autonomous-Pulse-r1/Autonomous_pulse.md), compare programmes with the same cursor law at a single physical date. Conditional on progress $m$, the possible data configurations are at most $K\sqrt{1+m}$ for a fixed hardware constant $K$, since $n+1$ is of order $\sqrt{1+m}$. The clock entropy cancels exactly. With $\mathbb E m\le 2Jt/\hbar$ from a localised start, Jensen gives

$$
C_x(t;0)\le\log_2 K+\tfrac12\log_2(1+2Jt/\hbar)-H_0(\text{data}\mid m).
$$

Even dropping the final subtraction, beating $D$ bits requires $2Jt/\hbar>4^D/K^2-1$. This particular implementation makes each additional bit exponentially expensive in time. The [lasting-record calculation](../Quantum-Omega-r2/Autonomous.md) also attains a leading coefficient of one half in its separate reliability criterion. A reading at one date does not automatically define intermediate quantum histories.

## 5. The other limit comes from the dynamics

A large record space only shows room for an improvement. [The furnace calculation](Furnace.md) bounds what remains once the background can already generate records and the effect of each intervention decays. It proves, for example, that in the stated 16-round apparatus a three-bit investment can pay with one deterministic repair when the gate starts shut. When the gate starts open even a controller with a fresh recorded lottery and a repair available in every round cannot cover three bits. These are two separate hands. Each policy comparison starts from the same hand as its rival.

For an unknown physical end include the end and its causes in the joint histories. If there is a common stopping record with the same distribution, conditional upper bounds may be averaged. A controller ignorant of the deadline may fail to attain the resulting bound. If the policy itself can prolong access, the new time distribution belongs inside the comparison. A universal equilibrium date is unnecessary whenever the remaining **difference** in production already has a finite ceiling.

The same interaction, field and credit may not be spent twice. Apply the smallest valid upper bound to a given comparison and use the largest verified gain of a feasible policy as a lower bound. The gap is a physical question about the means available from this present.
