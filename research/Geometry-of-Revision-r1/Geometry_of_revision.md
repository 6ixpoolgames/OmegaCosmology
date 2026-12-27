# Which discoveries have to reach the decision?

*Omega Cosmology · research note 43 · 14 December 2026 · Book I §§5, 7–9, 12, 14 · Book II*

**A discovery can double the future available under every decision and be worth nothing to the choice between them.** A much smaller discovery can make continued responsiveness indispensable. What matters to the choice is how the discovery changes the *relative* futures of the alternatives.

For two equally likely discoveries and a freely adjustable recorded selector there is an exact angle. It gives the price in bits of having to allocate control before learning which discovery was made. It also gives the least distinguishability a pure quantum signal needs in order to recover the whole advantage. [Note 42](../Causal-Reach-r1/Causal_reach.md) determines where a fresh input can still change a common answer. This note determines when losing that influence costs lushness.

## 1. The comparison

Fix one physical present and horizon. A fresh recorded circumstance $Z$ occurs with law $p_z$ common to both policies. A physical selector then installs one of a finite set of distinguishable settings $A$. The selector may govern which end is pursued, who may revise it, or any other physical choice. The remaining record is $Y$. Even the policy unable to use $Z$ gets full credit for the occurrence of $Z$.

First suppose that, given $z,a$, the continuation has fixed conditional breadth $h_a(z)=H(Y\mid z,a)$ in bits. Include all further reactions, side effects and records. Write

$$
L_a(z)=2^{h_a(z)},\qquad S(z)=\sum_a L_a(z),\qquad
q_z^*(a)=\frac{L_a(z)}{S(z)}.
$$

The settings are actual mutually exclusive records. Never sum the futures of alternative policies floating outside the apparatus. A parameter in a notebook supplies no random bit. Two names for one setting do not split it. For unrecorded coherent alternatives the classical grouping used here is unavailable.

For an implemented selector with conditional law $q_z$ the grouping rule gives

$$
H(Z,A,Y)-H(Z)=
\mathbb E_z\left[H(q_z)+\sum_a q_z(a)\,h_a(z)\right].
$$

The first term is $H(A\mid Z)$. This already charges for any information the setting repeats from the discovery. The second term measures what follows the setting. Expanding relative entropy in bits gives the identity

$$
\boxed{H(q)+\sum_a q(a)h_a(z)
=\log_2 S(z)-D(q\Vert q_z^*).}
$$

This is the usual variational formula for a log sum, with a physical origin for the entropy term. No preference for uncertainty in a controller has been added. If every law is attainable at the stated cost, the unique best distribution at $z$ is proportional to the effective counts of the continuations. If the best law is unattainable, the identity still prices the shortfall.

## 2. How much does it matter to learn in time?

Allow the best selector that can use $Z$ and the best one whose setting distribution must be the same across $Z$. Give both the full ability to randomise on their recorded settings. After the common $H(Z)$ is removed, the two ceilings are

$$
V_{\rm informed}=\mathbb E_z\log_2\sum_a L_a(z),\qquad
V_{\rm blind}=\log_2\sum_a 2^{\mathbb E_z h_a(z)} .
$$

The blind selector uses weights proportional to the geometric means $\prod_z L_a(z)^{p_z}$. Subtract the ceilings.

$$
\boxed{\Delta=\min_q \mathbb E_z D(q\Vert q_z^*)
=-\log_2\sum_a\prod_z q_z^*(a)^{p_z}.}
$$

**The price is zero exactly when the vectors of effective counts are proportional on all positive-probability circumstances.** Equivalently every pairwise ratio $L_a(z)/L_b(z)$ is unchanged. Multiplying all continuations in a circumstance by a common factor changes the total lushness and cancels from this decision. Even an unchanged ranking can conceal a positive price.

Give the decision a deterministic summary $U=f(Z)$ instead. Apply the argument within each class of $U$. The exact loss against full information is

$$
\mathbb E_z D(q^*_{U(z)}\Vert q_z^*),\qquad
q^*_u(a)\ \propto\ 2^{\mathbb E[h_a(Z)\mid U=u]}.
$$

Thus the coarsest lossless deterministic summary for this selector identifies exactly the distinct normalised continuation profiles. A remote agent can also sample an instruction and transmit it. The summary result is about retaining the ability to select the optimal distribution given a description. It imposes no universal message length on all distributed implementations.

### Two equiprobable circumstances

Place each profile at the unit vector $v_z=(\sqrt{q_z^*(a)})_a$ in the positive part of a sphere. The inner product is the [Bhattacharyya coefficient](https://csd.cs.cmu.edu/sites/default/files/phd-thesis/CMU-CS-25-148.pdf#page=25). If $\theta$ is the angle between the two vectors, then

$$
\boxed{\Delta=-\log_2\langle v_0,v_1\rangle=-\log_2\cos\theta .}
$$

This is an angle between possible allocations of a recorded decision. It is independent of the spatial distance separating the discoverer and the decision maker. Spacetime determines whether the information can arrive. This angle determines the cost of having to do without it in the specified hand. The definition uses only continuation counts. Section 5 relates it to the states of a physical signal.

| Conditional bits under the two settings | Other circumstance | Price of acting blind in bits |
|---|---|---:|
| $(5,2)$ | $(6,3)$ | 0 |
| $(5,2)$ | $(6,2)$ | 0.006501 |
| $(2,0)$ | $(0,2)$ | 0.321928 |

In the last row the alternatives have effective counts four and one, switching places. The informed selector uses 80% and 20% in favour of the better continuation each time. The blind selector divides equally. The informed effective count after the discovery is five. The blind count is four. The effect is the factor $5/4$ in the full history.

Refining a setting into physically available subsettings with the same relative shares in both circumstances preserves the angle when their counts sum to the previous count. Each old contribution $\sqrt{q_0(a)q_1(a)}$ is then multiplied by shares summing to one. A physical refinement whose shares change with the discovery can itself open a new decision.

## 3. Which parts survive a restricted policy set?

For **deterministic** installed choices with all definite settings available, the informed and blind optima instead differ by

$$
\mathbb E\max_a h_a(Z)-\max_a\mathbb E h_a(Z).
$$

This vanishes exactly when at least one setting is optimal in every positive-probability circumstance. A change of proportions alone need not suffice. This is the relevant calculation when the apparatus has no recorded lottery.

For an **arbitrary** set of executable programmes $\Pi$, keep the same prior record $Z$. Allow the allocation itself to change the continuation. Take any common finite upper envelope $u_a(z)$ for the conditional bits $h_{\pi,a}(z)$ attainable on populated branches. It can be the branchwise supremum, even when no programme attains all those values together. Compute $S_u,q^*_{u,z}$ from $u$ as in §1. Then

$$
\begin{aligned}
H^*(\Pi)&=H(Z)+\mathbb E\log_2 S_u(Z)-\inf_{\pi\in\Pi}R_\pi,\\
R_\pi&=\mathbb E_z D(q_{\pi,z}\Vert q^*_{u,z})
+\mathbb E_{\pi}\big[u_A(Z)-h_{\pi,A}(Z)\big].
\end{aligned}
$$

*Proof.* Insert and subtract the expected conditional envelope in the grouping formula for each programme. Apply §1 and take the supremum. Both shortfalls are nonnegative. The first measures the restrictions on allocating the settings. The second measures the continuation the implementation itself gives up. Inaccessible settings receive zero actual probability. Include all policy-dependent auxiliary records in the joint history.

This gives a certificate even when the best blind programme is unknown. Compute $\Delta_u$ from the envelope by §2. Every programme with a setting law independent of $Z$ loses at least $\Delta_u$ against the envelope. **One executable responsive programme with $R_\pi<\Delta_u$ beats every such rival.** This explicitly allows earlier choices to lock in the available policy set. If the discovery itself has a different law under competing programmes, include the earlier decision and its consequences and re-evaluate the comparison.

## 4. Give exclusive control its best case

Use [note 38's two-input instrument](../Control-and-Adapters-r1/Control_and_adapters.md). The controller and local ports propose priorities $C,L$. A table $A$ determines which priority $G$ is installed. Later routes can change while the apparatus continues to correct towards that priority. All sixteen functions of the two bits are available. A fresh fair recorded bit $Z$ specifies which conditions the project encounters.

| $Z$ | Chance the environment marks $C$ | Marks $L$ | Marks disagreement $C\oplus L$ |
|---|---:|---:|---:|
| 0 | 0.1 | 0.6 | 0.3 |
| 1 | 0.6 | 0.1 | 0.3 |

The environmental selector $F$ is drawn after the table is installed, independently conditional on $Z$. The mark $W$, priority $G$ and final complementary readings are retained. Hold the proposal rails in fixed equal real superpositions before the table operation. This fixes the experimental inputs across policies. Their separate interventions remain available for testing who has influence. Subtract the common $H(Z)+H(F\mid Z)$.

The environmental mark has one bit. Conditional on that mark, the priority contributes zero for a constant table and half a bit for a table with one exceptional input pair. In the latter case one mark class splits evenly and the other stays fixed. For a balanced table the priority contributes zero on a matching mark type and one bit otherwise. The quarter phase of note 38 makes the final two readings uniform in every case. Each conditional input state is a single basis pair or two pairs with relative phase $\pm i$. Thus we have the exact continuation values.

| Rule | Number of tables | Bits at $Z=0$ | Bits at $Z=1$ |
|---|---:|---:|---:|
| Centre alone, either orientation | 2 | 3.9 | 3.4 |
| Local alone, either orientation | 2 | 3.4 | 3.9 |
| Both through disagreement, either orientation | 2 | 3.7 | 3.7 |
| One exceptional pair, either orientation | 8 | 3.5 | 3.5 |
| Constant | 2 | 3 | 3 |

### Definite choice

A fixed table does best by using both parties through disagreement, earning 3.7 bits. A physical switch driven by $Z$ can install exclusive central control in the first circumstance and exclusive local control in the second. It earns 3.9. The switch setting itself is determined by the already counted $Z$ and adds no extra bit. **Every optimal deterministic selector assigns exclusive control to a different party when the circumstance changes.** Either orientation is permissible. The gain is 0.2 bits.

### Recorded random choice

Give both sides a four-bit blank and the physical ability to prepare the register in amplitudes $\sqrt{q(a)}$, then register the table in its operative basis. Allow the preparation to depend on $Z$ on the informed side. The blind apparatus can prepare its own optimal law. Use a fixed controlled table circuit and equal padded schedules. A controlled tree of rotations prepares the amplitudes without recording an extra random tape. Controls and unused work registers are fixed or cleaned reversibly. All possible extra marks or lost work in a different device belong in §3.

Now the recorded table contributes conditional entropy. The exact counts after common terms are

$$
\begin{aligned}
2^{V_{\rm informed}}&=16+8\,2^{3.5}+2(2^{3.9}+2^{3.4}+2^{3.7}),\\
2^{V_{\rm blind}}&=16+8\,2^{3.5}+2(2\,2^{3.65}+2^{3.7}).
\end{aligned}
$$

They give 7.519408 and 7.513452 bits. The angle is about $5.2024^\circ$. The gain is **0.00595539 bits per project**. The optimal probability of assigning exclusive central control changes from 16.27% to 11.51%. Local control moves the other way. Choosing probabilities in multiples of $1/256$ still beats the unrestricted blind optimum by 0.00565685 bits in the ideal circuit. These are probabilities of direct register preparation, with no separate eight-bit seed record.

The two hands have different hardware. Compare the two sides within each. A controller able to randomise already generates considerable breadth without the discovery. In this example it becomes correspondingly harder to justify the extra machinery for responsiveness.

## 5. The same angle measures a quantum requirement

Now let the setting device receive evidence of the discovery through a quantum signal. Keep $Z$ as a physical record upstream. Include all evidence actually present at the device, including shared ancillas, in its two possible input states $\rho_0,\rho_1$. The subsequent readout is fixed. There is no other early route for $Z$ to reach the setting. The continuation may depend on $Z$ directly after the setting closes.

Define the signal angle $\alpha$ by the root fidelity

$$
\cos\alpha=\|\sqrt{\rho_0}\sqrt{\rho_1}\|_1.
$$

For equal priors and the fixed continuation of §1, **the full informed optimum requires $\alpha\ge\theta$. For pure signals and unrestricted readout that condition is sufficient.** Here $\theta$ is the angle computed entirely from the future counts in §2.

*Necessity.* A measurement with actual setting laws $r_0,r_1$ obeys

$$
\sum_a\sqrt{r_0(a)r_1(a)}\ \ge\ \cos\alpha .
$$

For pure signals insert the sum of the measurement effects into their inner product and apply Cauchy–Schwarz to each term. For mixed signals apply the same proof to purifications with maximal overlap, or use [monotonicity of fidelity under measurement](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf). Only $r_z=q_z^*$ attains the two informed maxima.

*Sufficiency for pure signals.* Choose phases so that the signal overlap is $\cos\alpha$. Map the two signals isometrically to

$$
\left(\sum_a\sqrt{q_z^*(a)}\,|a\rangle\right)|e_z\rangle,\qquad
\langle e_0|e_1\rangle=\cos\alpha/\cos\theta .
$$

The ratio is at most one and the input and output pairs have equal Gram matrices. Measure the first register. The residual pure state depends only on the already recorded circumstance. At equality no residual distinction is needed. Finite conditional bits on the common menu give $\cos\theta>0$. This proves implementability of the setting law. If residual states, extra apparatus or time spent change the continuation, use §3.

**Noisy evidence.** An angle large enough can still fail for mixed signals. Let $\rho_0=I/2$ and $\rho_1=|0\rangle\langle0|$. Their angle is $45^\circ$. The target pair $(0.1,0.9),(0.3,0.7)$ has a smaller angle. Yet every effect satisfies $r_1(a)\le 2r_0(a)$ since $\rho_1\le2\rho_0$. The first target probability violates this. The exact general loss with arbitrary readout is the minimum of $\tfrac12\sum_z D(r_z\Vert q_z^*)$ over positive effects summing to the identity, with $r_z(a)=\operatorname{tr}(\rho_z E_a)$. This is a convex optimisation.

If the signal angle is too small, a useful lower bound on this loss is

$$
-2\log_2\cos\left(\frac{(\theta-\alpha)_+}{2}\right).
$$

The angular distances of the two actual laws from their respective targets sum to at least $(\theta-\alpha)_+$ by the triangle inequality. Jensen's inequality gives $D(r\Vert q)\ge-2\log_2\sum_a\sqrt{r(a)q(a)}$. Average and apply convexity of $-\log\cos$. For identical signal states use the sharper exact blind price from §2.

### How much physical interaction must differ?

Launch the same pure carrier under two possible time-dependent Hamiltonians. Include all coherent controls in the model. Let $\mathcal A$ be the time integral of the spectral diameter of their difference. The [quantum resolution bound](../Quantum-Omega-r2/Quantum_Omega.md) gives a final angle at most $\mathcal A/(2\hbar)$. In the interaction picture the generator is a unitary conjugate of the difference. The speed in ray angle is its standard deviation divided by $\hbar$, at most half its spectral diameter divided by $\hbar$.

Consequently the minimum in an ideal freely steerable carrier is

$$
\boxed{\mathcal A_{\min}=2\hbar\theta
=2\hbar\arccos(2^{-\Delta}).}
$$

For attainment start at the normalised sum of the two target amplitude vectors, rotate by $\pm\theta/2$ in their plane in duration $\tau$, and read the setting basis. The two generators on that plane are $\pm\hbar\theta\,\sigma_y/(2\tau)$ in a suitable basis. Their difference has diameter $2\hbar\theta/\tau$. Identical targets require zero difference. If the diameter is capped at $W$, the interaction needs at least $2\hbar\theta/W$ after the distinguishing influence becomes available. This measures the difference in generator action. It prices neither the common equipment nor the work dissipated in operating it.

In the sixteen-rule experiment the minimum is $0.18159924\,\hbar$. Perfectly identifying the circumstance in this same unitary discrimination model would require at least $\pi\hbar$. Those two tasks have different physical thresholds.

### A complete example with a partially readable signal

Take the four-to-one example in §2. A retained fair $Z$ is available to the later apparatus. The selector has to set $A$ first. On a match the apparatus writes two fresh fair bits to prepared registers. On a mismatch the same registers remain fixed. This can be realised with controlled Hadamard gates and recorded readouts. Both policies have the same late access to $Z$. The signal is their only early evidence. The entire variable record is $(Z,A,Y)$ with the two conditional bits in $Y$.

For two pure signals the exact optimal match probability and the loss against full informed lushness are

$$
p=\min\{0.8,(1+\sin\alpha)/2\},\qquad
\text{loss}=D((p,1-p)\Vert(0.8,0.2)).
$$

To see this, write the two conditional match probabilities as $p_0,p_1$. The conditional score averages $h_2(p_z)+2p_z$. Concavity bounds it by the same function at their mean, which is at most $(1+\sin\alpha)/2$ by the trace distance between the pure signals. The function peaks at $0.8$. Symmetric laws at the displayed $p$ are attainable by the pure-state construction above.

| Available signal angle | Best match probability for lushness | Loss in bits |
|---|---:|---:|
| $0^\circ$ | 0.5000 | 0.321928 |
| $18.435^\circ$ | 0.6581 | 0.079088 |
| $36.870^\circ$ | 0.8000 | 0 |
| $90^\circ$ | 0.8000 | 0 |

At overlap $0.8$ no receiver can identify the circumstance with more than 80% success. That is enough to attain the entire informed optimum. With perfect information, matching every time gives only two conditional bits. The optimum gives $\log_2 5$. If the application demands a correct answer on every run, lushness alone has not supplied that demand.

## 6. Put the instrument at the frontier

Install $n$ copies with independent fresh circumstances, local equipment and independent continuations conditional on the settings and circumstances. Count all the table registers. Even granting arbitrary correlations in their selection,

$$
H(A_1,\ldots,A_n\mid Z_1,\ldots,Z_n)
\le\sum_i H(A_i\mid Z_i).
$$

The continuation terms add. Independent optimal local preparations achieve the sum of the individual ceilings. If at $m$ sites the setting law is insensitive to that site's fresh circumstance, the loss against the informed optimum is **at least $m\Delta$**. This permits different preassigned tables, entanglement in the selectors and all correlations compatible with the stated interface. It does not charge a separate penalty for losing local authority.

A deadline can force this insensitivity. By [note 42 §2](../Causal-Reach-r1/Causal_reach.md), if a table must be agreed at multiple locations and a new independent input cannot reach even one of them, the common table law cannot depend on that input. The same applies when the actual choice has to be made at a single remote location the new input cannot reach. The bound applies when the input is genuinely fresh, the comparison keeps the same downstream equipment, and local installation remains physically available.

For example, launch from one origin and require a locally readable directory of all installed tables at every station by the deadline. Take stations in the ball of radius $0.8R$ of note 42, with antipodal receivers for the sources in question at the outer edge. Even at light speed, each discovery obtained on first contact beyond $0.1R$ comes too late to change its own directory entry everywhere. Count those stations to obtain $m$. With $m=1000$ and the recorded selector of §4 the deficit is at least 5.955 bits before any other differences. Deterministic directory copies add zero conditional entropy. This comparison requires the same physical opportunities elsewhere. A directory built asynchronously, or one specifying conditional programmes instead of actual installed tables, escapes the requirement.

An earlier centre can itself install the optimal *conditional rule* at every site. Then there is no such loss. No continuing appeal to that centre is necessary.

This gives two distinct conclusions. Which party should control a particular decision can reverse within one physical present as a previously unresolved circumstance is revealed. Whether the capacity to reassign control must itself be independently authored remains open. A permanent charter can capture the entire advantage here. To establish a further advantage from retaining an independent author, identify a revision the charter cannot reproduce at equal cost and apply the comparison to that new hand.

All values refer to the chosen horizon. Apply the comparison again to longer histories with their actual conditional continuations. An advantage at one date never supplies free access to the optimum at another.

[Verification script](verify.py) · [Numerical results](checks.txt). The script evaluates the quantum amplitudes for all sixteen tables and three mark settings, checks the entropy identities, tests rounded selectors and enumerates the joint blind envelopes for two and three sites. It also constructs the two optimal signal pairs, checks the noisy counterexample and tests the binary analytic loss against a grid of candidate laws at four angles.
