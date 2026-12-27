# Two copies can beat one. Two different responses can beat both.

*Omega Cosmology · research note 35 · 14 December 2026 · Book I §§7, 12, 14.4 and Appendix C*

**A second copy gives a policy another opportunity to act. A different policy can also change what happens when both opportunities arrive.** Quantum mechanics supplies a finite experiment in which we can put separate prices on those two effects. The same experiment lets a singleton attempt to silence both sources by destructive interference.

There is a reversal. If the centre can take over both contacts and prescribe a different command on each path, it can outperform every rule in the stated class that still listens to a local target. The productive singleton in §14.4 remains a live challenge.

Within each comparison both sides have the same number of carriers, actuator slots, late inputs and clock steps. No term in the score refers to the number, identity or intentions of the controllers. Count the joint entropy of physically retained outcomes. The comparison concerns the recorded part of [quantum Ω](../Quantum-Omega-r2/Quantum_Omega.md). Section 7 treats imperfect records separately.

## 1. A common apparatus

A single excitation can occupy a parked rail $|0\rangle$ or a pair of working rails. A controller prepares its state. Two local regulators have successive opportunities to correct two actuators. Each contact has a committed command bit $C_i$ and an independent fair local target $X_i$ set after commitment. The latter could be a stored target revised by a fresh fair signal. Keep all four inputs even when neither regulator has contact. Commands may be fair, fixed or correlated. The preparation and both commands precede the two targets.

In the working plane let $|a\rangle,|b\rangle$ be the response directions. The contact projectors $A=|a\rangle\langle a|$ and $B=|b\rangle\langle b|$ annihilate the parked mode. At contact $i$ the output is $C_i$ on the complement of its projector and $X_i$ in its range. Physically, copy $C_i$ into a blank actuator bit. For $D_i=C_i\oplus X_i$, apply

$$
(I-P_i)\otimes I + P_i\otimes \mathsf X^{D_i},
\qquad P_1=A,\quad P_2=B,
$$

where $\mathsf X$ flips the actuator. Omitting a contact sets its projector to zero. Both input bits and the resulting actuator $Y_i$ survive. The flag $F_i=Y_i\oplus C_i$ is a convenient way to read the same record. If $D_i=0$, no flag can distinguish the two routes. Preserve their coherence.

Finally resolve the excitation into the parked rail and a fixed orthonormal pair $Z$ in the working plane. Call the three-valued result $R$. The complete record is

$$
(C_1,C_2,X_1,X_2,Y_1,Y_2,R).
$$

These are orthogonal terminal occupations. A projection at the first contact when the commands agree would describe another experiment. In particular, counting paths through every internal optical element would give a wrong answer.

The contacts can be implemented by a rotation on two modes, a controlled flip and the inverse rotation. Real rotations by angle $\theta$ follow from a bounded hopping generator $\hbar g\sigma_y$ for time $\theta/g$. Equivalently two encounters with the same fixed port separated by free rotation can have different effective directions. All comparisons use a common padded schedule. The [finite clock of note 34](../Singleton-and-Renewal-r1/Singleton_and_renewal.md) gives completion in time proportional to cell count with bounded local interactions. Use fresh targets, actuators and carriers for each cell. On each finite hand these are paid for in both arms.

The controller has no port for an arbitrary extra rotation between contacts or after the response. The committed rails and output registers cannot be repurposed mid-run. Fixed launch choices contribute zero random bits. Any controller records beyond the displayed alphabet would have to be included in a larger hand.

## 2. Solve the experiment

Let $p$ be the weight in the working plane. For two bases in that plane put

$$
g(U,V)=h_2(|\langle u|v\rangle|^2),
$$

where $h_2$ is binary entropy in bits and either member can name the basis. A definite outcome in one basis gives this much entropy on resolution in the other.

The four inputs contribute at most four bits, attained by independent fair commands and targets. The parked versus working distinction adds at most $h_2(p)$. Conditional on working, the following bounds count **all** the remaining actuator and detector records.

| $D_1D_2$ | Maximum bits in the working plane | Reason |
|---|---:|---|
| 00 | $1$ | Only the terminal pair is resolved. |
| 10 | $1+g(A,Z)$ | The first actuator records a binary answer. Its conditional state fixes the distribution at the detector. |
| 01 | $1+g(B,Z)$ | The second actuator plays the same role. |
| 11 | $1+g(A,B)+g(B,Z)$ | Both answers survive, followed by the terminal reading. |

The two disagreements are fair and independent of preparation, conditional on the commands. For real directions in a common coordinate system every row is attained by the *same* initial state. Use

$$
|\psi_p\rangle=\sqrt{1-p}\,|0\rangle+
\sqrt{p/2}\big(|1\rangle+i|2\rangle\big).
$$

The working component gives equal probabilities in every real basis. On each actual disagreement the orthogonal actuator states retain the answer, so ordinary conditional probabilities are appropriate thereafter. No measurement is required at an earlier unrecorded crossing.

Average the rows. With both contacts installed,

$$
K=1+\tfrac14 g(A,Z)+\tfrac12g(B,Z)+\tfrac14 g(A,B).
$$

A single installed contact $A$ gives $K=1+g(A,Z)/2$. Neither gives $K=1$. Maximise $h_2(p)+pK$ at $p=2^K/(1+2^K)$. The sharp joint record bound for the real fixed settings is

$$
\boxed{H_{\max}=4+J(K),\qquad J(K)=\log_2(1+2^K).}
$$

Conditioning on commands and averaging cannot beat the maximum. For multiple cells the joint entropy cannot exceed the sum of the separate bounds. Each local law is obtained from its reduced state even when the incoming carriers are entangled, provided the late targets are independent and the local contacts are fixed. Independent copies of the displayed preparation attain the sum. The bound also applies conditionally to subsequent fresh cells selected using retained earlier records within these same settings.

## 3. The additional deformer and the additional response

For two identical settings $A=B$ write $g=g(A,Z)$. Moving from one to two copies changes the live contribution from $1+g/2$ to $1+3g/4$. The first contact may find its command already agreed. Its copy has another chance to act. When both act, the second interrogates a state already definite in its own basis.

Now put $Z$ at $0^\circ$ and use angles $30^\circ$ and $60^\circ$. Both settings have the same individual relation to the detector. Every relevant transition has entropy $g=h_2(1/4)=0.811278\ldots$ except a repeat of the same setting, which has zero. Changing only the second copy to the other direction adds **exactly $g/4$ working bits**. The change occurs entirely in the row where both disagree. This isolates the effect of a different response at fixed individual performance.

| Installed contacts on the same board | $K$ | Optimal bits above the four input bits |
|---|---:|---:|
| Neither | 1 | 1.584963 |
| One at $30^\circ$ | $1+g/2$ | 1.867640 |
| Best possible single fixed contact | 1.5 | 1.936752 |
| Two at $30^\circ$ | $1+3g/4$ | 2.017658 |
| Best identical fixed pair, any direction | 1.75 | 2.125514 |
| One at $30^\circ$, one at $60^\circ$ | $1+g$ | 2.172977 |

The best equal setting is $45^\circ$ to the detector. Even against that pair, the exhibited different settings gain $0.04746318\ldots$ bits per cell. Two copies at $30^\circ$ already beat **every** one-contact choice at a preassigned position. This comparison spends the unused slot on the same carrier and input records with the actuator obeying the centre. A different use of that slot must be costed separately.

### Identical menus need not mean identical moves

Allow the two copies to choose independently in any common interval of real directions of total width $10^\circ$. Grant either contact permission to sit out. A single contact can add at most one working bit above the terminal reading on a disagreement. With both acting, the second transition adds at most $h_2(\sin^2 10^\circ)$. This holds even if the second choice within the interval depends deterministically on the first recorded answer. Thus

$$
K_{\rm common}\le1.75+\tfrac14 h_2(\sin^2 10^\circ),
\qquad J(K_{\rm common})\le 2.16326819.
$$

One menu containing $30^\circ$ and another containing $60^\circ$ permit the exhibited pair. The margin over the entire common-interval class exceeds **0.009709 bits per cell**. The interval is a constraint on reachable operations, independent of the objective. No claim attaches to ten degrees as a natural constant.

Give both copies a menu containing both angles and let them use their positions to choose roles. They can now reproduce the same experiment. More generally, if a pair can implement the complete physical response of its rival at the same cost, the rival cannot beat the best such pair strictly by virtue of its origin. Conversely, different responses can perform badly. At $0^\circ$ and $15^\circ$ the live contribution is only $1+3h_2(\sin^2 15^\circ)/4$.

The distinction in [note 32](../Last-Route-r1/Last_route.md) matters here. A duplicate record of yesterday's command adds zero conditional entropy. A second physical bearer can encounter a different situation tomorrow. It has a different causal position even with exactly the same programme. This experiment also shows why neither lineage count nor diversity count can substitute for the calculation.

## 4. Can a coherent singleton silence both?

Fix both interactions. Call control excised when neither independently revisable target can change its own actuator following commitment. The test is deliberately minimal. An integrated organisation can retain such channels. Whether the local regulators qualify as separate valuers requires a richer account of agency.

A single contact admits a working superposition orthogonal to its response. Destructive interference makes that input completely ineffective. For two nonparallel response directions in a two-dimensional working plane, no working state lies in both kernels. Only the parked rail survives. This remains true for mixed states. The probability of a recorded override is positive on every state with positive working weight, as the next calculation shows.

Let $c=|\langle a|b\rangle|$, and restrict $Q_A=I-A,Q_B=I-B$ to the working plane. Averaging the four disagreement cases, the effect for no override is

$$
G=\tfrac14(I+Q_A+Q_B+Q_AQ_BQ_A)
=\tfrac14(I+(1+c^2)Q_A+Q_B).
$$

The last term in the first expression preserves the physical order of contact. The two eigenvalues of $G$ are $(4+c^2\pm\sqrt{4c^2+5c^4})/8$, from trace and determinant. Hence for any input with working weight $p$,

$$
\Pr(F_1=1\ \text{or}\ F_2=1)\ge
p\,\delta(c),\qquad
\delta(c)=\frac{4-c^2-\sqrt{4c^2+5c^4}}8.
$$

This is positive for every $c<1$. At $c=1$ a common dark direction remains. As $c\to1$ a very small error allowance can change the answer substantially. Additional working dimensions can also leave a common kernel. What matters for exact silence is the span of the directions that can react.

For $c<1$ an exact suppressor must park every carrier. It can still use four fair input bits. This is sharp. Entangling cells cannot avoid the result because each marginal must have zero working weight. For the $30^\circ,60^\circ$ apparatus the exact gap is therefore $2.172977\ldots$ bits per cell. Even crediting the alternative only for its inputs and final three-rail reading, $p=2/3$ makes that reading uniform conditional on the inputs. The advantage is at least $\log_2 3$ bits per cell with no credit for the actuator records.

### Allow occasional successful corrections

For an especially simple case set $Z=B$ and $c^2=1/2$. Then $K=1.5$ and $\delta=(7-\sqrt{13})/16$. If the expected fraction of cells with an override is at most $e$, the average working weight is at most $e/\delta$. By concavity and the joint entropy bound the loss per cell is at least

$$
J(1.5)-h_2(u)-1.5u,\qquad
u=\min\left\{e/\delta,\ \frac{2^{1.5}}{1+2^{1.5}}\right\}.
$$

At $e=0.01$ this is **1.591945 bits per cell**. It applies even to a controller allowed to risk occasional disagreement. The finite rate is the per-cell difference divided by common scheduled time per cell. An early advantage or extra records elsewhere enter the comparison once at their actual size.

## 5. The same actuators under central control

### A permanent off switch

First allow either contact to be disconnected at launch. Keep the final detector and every other resource. With both switched off the carrier can occupy all three final rails. The singleton gets $4+\log_2 3$ bits. That is optimal for exact suppression on this board. An actuator can differ from the command only by taking its value from the late target. Requiring complete silence leaves both actuator values determined by the commands. The terminal carrier then has at most three distinguishable results.

The $30^\circ,60^\circ$ pair still gains $J(1+g)-\log_2 3=0.5880148\ldots$ bits per cell over the best suppressor. Even if a fraction $e\le3/4$ of cells on average may record a departure from command, the two flags contribute at most $h_2(e)+e\log_2 3$ bits per cell. Specify whether either flag was raised and, if so, which of the three nonzero pairs occurred. At one percent the guarantee remains $0.491372\ldots$ bits per cell.

### Take over the contacts instead

Now give **every** programme the same extra selector. Fix the physical contacts at $30^\circ,60^\circ$ and the detector at zero. The complementary path still writes $C_i$. On the selected path a Boolean function $f_i(X_i)$ writes the alternative. The function can be chosen from all four binary functions after the commands are known but before the targets arrive. Its choice is deterministic given the programme and committed context. Physically the four choices require only a fixed bit, a copy or an inversion. Pad the schedules equally. Both local targets are still prepared independently and fully recorded in all runs.

The centre can set $f_i(X_i)=1-C_i$ on both contacts. There are now two genuinely different instructions, both issued by the centre. Every encounter leaves a record of which path controlled the actuator. Neither late revision can alter the response. The rule generates no new random ticket. The two quantum interactions already present are used on every run.

Condition on the commands. Let $\ell$ be the number of the two rules which actually depend on the late target. Each such rule produces an alternative different from $C_i$ half of the time. A constant rule can do so all the time. For these angles every recorded binary test adds $g=h_2(1/4)$ to the working entropy beyond the first working bit, as can be read off from the four rows in §2. Hence

$$
K\le1+(2-\ell/2)g .
$$

The same circular preparation with the corresponding optimal $p$ attains each bound. The central programme can attain its optimum for all four command pairs at once.

| Rules responsive to local revision in each context | Best bits above the four inputs |
|---|---:|
| Both | 2.172977 |
| One | 2.497993 |
| Neither | 2.839638 |

**The direction reverses.** The precommitted programme beats every programme retaining at least one such response per cell by $0.3416449\ldots$ bits per cell. If only a fraction $r$ of command contexts, weighted by their occurrence, must retain one, the guaranteed advantage scales by $r$. Condition on those contexts, use the corresponding upper bounds and allow the full four input bits. A single surviving channel somewhere among $N$ cells may impose only an offset.

This is a comparison of deterministic local response tables on the stated hardware. Arbitrary coherent changes of that hardware, additional registers carrying fresh controller choices and communication of the other cell's late target are outside it. A controller that installs the same two tables in two places can be just as productive. Its organisational label has no mathematical role.

### Why the reversal is possible

There is a general test. Let $W$ be the available earlier record, $X$ an independently recorded late input and $Y$ everything following. Suppose the conditional continuation law depends on $X$ only through an operation $a(W,X)$. Suppose further that the centre can implement any of those operations in advance for each $W$, leaving the joint law of $(W,X)$ and every other cost unchanged. Write $H_w(a)$ for the entropy of the resulting continuation conditional on that context and operation. Then

$$
H(W,X,Y)=H(W,X)+\mathbb E_{w,x} H_w(a(w,x))
\le H(W,X)+\mathbb E_w\max_{a} H_w(a).
$$

The right side is attainable if a single admissible programme implements the maximising choices. Independent selection between operations cannot add the entropy of the selector twice. The comparison fails if the late input also tells the local regulator something about which operation will work, if the centre cannot reach the same operation, or if the replacement changes other relations. Those are concrete places to look for an advantage of situated sources.

## 6. Make the late input matter elsewhere

Here is a second apparatus in which the preceding maximisation fails. A late physical setting determines how a qubit will be read at the end. A nearby regulator can respond to it in time to change an earlier contact. The setting remains a cause of what follows even if the regulator is disconnected.

Prepare an independent fair three-way selector $S$ for the terminal Pauli axis $x,y,z$. Retain it in three orthogonal modes. A qubit passes through two successive binary contacts, each a rank-one projective interaction with a fresh retained output bit. The first has an adjustable axis $a$ on the Bloch sphere. The second reads along $S$. Count the selector and both answers. The remaining qubit is fixed by the last answer and axis. A carrier can be prepared arbitrarily, including entanglement across cells. Once the first contact has recorded its result, there is no further coupling to a spare system before the second reading.

Give the precommitted controller every complex qubit basis for the first test, chosen without $S$. For a fixed earlier record and a fixed first answer the remaining qubit has a pure Bloch vector $v$ independent of $S$. This follows from the rank-one interaction even for an entangled input. One may even choose any new pure direction by a rotation conditional on the recorded answer. The second answer has average conditional entropy

$$
\frac13\sum_{j=x,y,z} h_2\!\left(\frac{1+v_j}2\right)
\le h_2\!\left(\frac{1+1/\sqrt3}2\right).
$$

Indeed $f(u)=h_2((1+\sqrt u)/2)$ is concave on $[0,1]$. For $0<u<1$ its derivative is $-\operatorname{atanh}(\sqrt u)/(2\sqrt u\ln 2)$, decreasing by the positive power series of $\operatorname{atanh}(x)/x$. Use $\sum v_j^2=1$. The first answer contributes at most one bit. A first axis along $(1,1,1)/\sqrt3$ and an input perpendicular to it attain the two bounds together.

For a working local response, prepare the input along $z$. Set the first axis to $y$ when the terminal axis is $x$, and to $x$ otherwise. The first axis is always perpendicular to the input and to the terminal axis. Both answers are fair conditional on everything already recorded. The selector contributes $\log_2 3$ in both arms. Thus the exact advantage is

$$
\boxed{1-h_2\!\left(\frac{1+1/\sqrt3}2\right)
=0.2559924488\ldots\ \text{bits per cell}.}
$$

This prices the loss of timely physical response under these interactions. Independent cells give a linear gap by subadditivity and product attainment. With two candidate terminal axes a fixed perpendicular can defeat the argument. With a spare environment able to mix the conditional qubit, the pure-state bound would need replacing.

**A centrally programmed sensor wins back the whole difference.** It needs only the two-case rule above and local access to the setting. The distant centre may never learn which setting occurred. This is exactly the distinction a claim about the excisive singleton must address. If the relevant independence is the ability to make that timely correction, the channel has been retained. If it means authorship of the ends served by the correction, the same physics permits central authorship. A further argument would have to show what capacities are lost when the ends themselves can no longer be revised locally.

### Where the proof stops

In §4 a carrier encounters fixed local inputs before the next opportunity to modify the device. Parked carriers cannot generate another rail record before the deadline. An organisation allowed to rebuild both couplers, reroute the local targets or use the parked mode for a new experiment has a different feasible set. A permanent selector can disconnect both contacts and leave every raw record in the apparatus of [note 34](../Singleton-and-Renewal-r1/Singleton_and_renewal.md). There the full rate ties.

These examples establish existence and locate the burden for a general claim. One must price the best accessible physical way of making all remaining independent corrections ineffective, including ways of changing the medium itself. The geometry here does not establish that every future singleton will face the same repeated cost. The analogous question for life is how much of the machinery for producing fresh, independently consequential differences survives a particular loss.

## 7. What reaches an imperfect receiver?

Take the four-round construction of note 34. The source has orthogonal records. Send a receiver a pure mark for each bit of the post-contact veto and four pulses,

$$
|\psi_j\rangle=\sqrt s\,|\bot\rangle+\sqrt{1-s}\,|j\rangle,\qquad j=0,1.
$$

These five labels are fair and independent in each cell under the reference. For a suppressor only 24 of the 32 strings are allowed. Marks are products conditional on the source word. Let $\rho$ be their average for any suppressor over $N$ cells, and $\tau$ the average for the fair reference. As in [note 28](../Quantum-Generativity-r1/Quantum_generativity.md), the carried Holevo information is the entropy of the average because the conditional states are pure.

For $s<1$, the reference is a product of identical fair mixtures. The expectation of the logarithm of one mixture is the same in either conditional mark, by the symmetry exchanging labels. Thus $\chi_{\rm fair}-\chi_{\rm suppress}=S(\tau)-S(\rho)=D(\rho\Vert\tau)$. Measure each mark in the displayed basis. A bit is read with probability $1-s$ or reported blank otherwise. The pattern of blanks is independent of the source. [Monotonicity of quantum relative entropy](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=31) and the classical grouping bound give

$$
\frac{\chi_{\rm fair}-\chi_{\rm suppress}}N
\ge\max\left\{(1-s)^5\log_2(4/3),\ (1-s)^3\log_2(8/7)\right\}.
$$

Indeed a complete five-bit reading excludes one quarter of the fair words. Reading just the veto and the first two pulses excludes at least the open veto with two high pulses, one eighth of the fair triples. Expected numbers of complete readings give the two bounds even for correlated rivals, since the fair law on each revealed subset is a product. The same calculation bounds the difference in carried information for that fixed readout.

There is a positive rate for every fixed $s<1$. At $s=1$ the receiver gets nothing. The original source records still exist. Never add the receiver's information to the entropy of those same source distinctions. This calculation and the coherent experiments of §§1–6 answer different questions. Neither assigns classical probabilities to unrecorded interfering paths or selects a unique history family for all of Ω.

[Checks](checks.txt) · [Source](verify.py) · Run `python -I -B verify.py` with NumPy. The checks enumerate instruments, terminal laws and all binary response tables, test eigenvalues and entropy bounds, examine joint zero spaces through four cells, and evaluate the late-axis and imperfect-record examples. The arguments above cover the continuous ranges.
