# The cost of making two futures equivalent

*Omega Cosmology · research note 21 · 14 December 2026*

**A single bit copied to eight places and a single bit stored in the relative phase of eight particles can have opposite geometries.** In the first case any one place reveals the bit, but all eight must be reached to undo the record. In the second, all eight are needed to read it, but an operation on any one can undo it.

Both alternatives in either example are perfectly distinguishable from the standpoint of the whole. With equal weights both carry exactly one bit. The difference concerns what has to be brought into a common physical operation before the continuations can agree again.

There is an exact result for finite records. **A set of systems is sufficient for coherent alignment precisely when it intersects every group that can still reveal a difference.** From this relation one can derive a distance in access costs, a time of earliest possible alignment and a continuous account of partial overlap. The unrestricted price of getting two systems to agree by any means fails even the triangle inequality.

## 1. Scope

The proposal below takes the physical placement of records and the feasible operations on them as inputs. It first derives which groups can do what. Prices enter after that. A topology by itself supplies no exchange rate between a day, a joule and control of another site.

## 2. What can be made equivalent?

Keep one present, one horizon, one programme of physical laws, and a specified partition between an earlier source label and the systems carrying its consequences. Include relevant environmental records, correlations, controllers and resource stocks. Denote two conditional pure records of the consequences by $|x\rangle$ and $|y\rangle$. A marker can be the state of a very large collection of systems.

Three operations have different consequences.

**Global identification.** The same closed unitary cannot take distinct rays to one ray. Inner products are preserved. Extending the system to include the apparatus of a reset restores the question of where its distinguishing information went. Under this requirement the exact cost is infinite for distinct pure states.

**A common reset.** Consider three states $a,b,c$. One operation of cost 1 maps $b$ to $a$ and fixes $a,c$. Another of cost 1 maps $b$ to $c$ and fixes $a,c$. A third of cost 100 resets everything to $a$. Allow arbitrary finite compositions. Then the cheapest common operations identifying the three pairs cost

$$
C(a,b)=1,\qquad C(b,c)=1,\qquad C(a,c)=100.
$$

Every word using just the cheap operations fixes $a$ and $c$. This is a possible restricted reset interface with discarded records. Its prices fail the triangle inequality. There is no general distance theorem for the cost of reaching any common descendant.

**Coherent alignment.** Suppose two arms carry a source label and its consequences,

$$
\alpha |0\rangle|x\rangle+\beta |1\rangle|y\rangle .
$$

One physical device, coherently controlled by the arm, sends $x$ to $y$ up to phase on arm 0 and leaves arm 1 alone. The conditional states downstream of the label then agree. The earlier source distinction survives, and the phase can contribute to a subsequent interference experiment. No controller is told which branch it occupies. The premise is a physical control line, available coherently. A classical observer that has already measured the arm has added another record to the problem.

This is the form of equivalence used below. We price the removal of a difference from the designated consequences while keeping the common source. If later interactions can spread the source label again, the equality at this cut need not persist. Section 6 treats remaining response laws.

## 3. Where a difference is stored

Let $N$ be a finite set of physical carriers with declared tensor factors. For $T\subseteq N$ write $\rho_T^x$ for the reduced state of the joint set $T$. Say $T$ reveals a difference if $\rho_T^x\ne\rho_T^y$. This means that some joint measurement on $T$ has a statistical advantage when arbitrary measurements there are available. Perfect discrimination is a stronger condition.

Let $\mathcal W_{xy}$ be the family of inclusion-minimal revealing sets. Supersets can disregard extra registers. Every revealing set therefore contains a member of $\mathcal W_{xy}$. There may be no informative single register.

For an operation supported on $S$, denote its untouched complement by $\bar S$. Grant arbitrary joint unitary control of $S$ on one arm. The largest attainable overlap is

$$
V_S(x,y)=\max_{U_S}|\langle y|(U_S\otimes I_{\bar S})|x\rangle|
= f(\rho_{\bar S}^x,\rho_{\bar S}^y),
\qquad f(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1.
$$

This is [Uhlmann's theorem](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) applied to the complementary records. In the balanced interferometer it gives the maximal visibility of [note 20, Part V](../Quantum-Omega-r2/Merging.md). Fidelity here is the unsquared convention.

**Theorem 1.** The following three statements are equivalent.

1. A unitary on $S$ takes $x$ to $y$ up to a phase.
2. The untouched complement has identical joint states in the two futures.
3. $S$ meets every member of $\mathcal W_{xy}$.

**Proof.** A unitary on $S$ leaves the complement unchanged. If the complement agrees, choose the same eigenbasis of its common density matrix in both Schmidt decompositions. The two corresponding orthonormal lists on $S$ are related by an isometry that extends to a unitary. Finally the complement has a difference exactly when it contains an entire revealing set. $\square$

The last equivalence is combinatorial. In the language of hypergraphs the minimal correcting sets are the *blocker* of the minimal revealing sets. The reverse holds as well. If $T$ contains a revealing set it meets every correcting set. If it contains none, $\bar T$ corrects and is disjoint from $T$. Taking minimal members gives the original family back. A close precedent is the relation between complementary shares in [quantum secret sharing](https://arxiv.org/abs/quant-ph/9910067). Here the question concerns a specified pair of records. Recovering an arbitrary unknown quantum state is a stronger task.

There is also a version without a source control line. Suppose the same local reset can be applied to $S$ in both alternatives, with the discarded information sent to a paid sink permanently excluded from the specified continuation. The complement must already agree, since a trace-preserving operation on $S$ cannot change its marginal. If it does agree, replacing $S$ by a fixed blank produces equal output states. This works for mixed inputs too. It gives the same minimum sets under these assumptions. It gives no guarantee of restored interference, because the sink can retain a perfect mark. Bringing the sink into the field removes this shortcut.

**The two directions of access determine one another in this model.** This is stronger than knowing the price of the cheapest read or the cheapest correction. The whole collection of feasible groups matters. When spatial separation or a conservation law prevents some of the joint operations, the complement condition remains necessary. Sufficiency needs actual implementation.

## 4. Deriving a distance and a time

Let $c(S)$ be the cost of gaining the specified control over $S$. Assume $c(\varnothing)=0$, monotonicity under inclusion, strictly positive cost for a nonempty set, and

$$
c(S\cup T)\le c(S)+c(T).
$$

This last condition requires compatible access. Securing two grants separately must suffice to control their union. A joint gate, communication and any needed phase reference must be included in the model. These assumptions concern obtaining control. The cost of the particular rotation is studied [separately](Action.md).

**Theorem 2.** The exact separation in this currency is

$$
\boxed{d_c(x,y)=\min_{S:\ S\cap T\ne\varnothing\ \forall T\in\mathcal W_{xy}}c(S).}
$$

It is a metric on pure record rays for finite costs, and an extended metric with inaccessible sets allowed under the same union condition.

**Proof.** Exact alignment on the empty set means equality of rays. Symmetry follows by inversion. If $S$ aligns $x,y$ and $T$ aligns $y,z$, their compositions on $S\cup T$ align $x,z$. The union bound on cost proves the triangle inequality. Equivalently all three reduced states agree on the complement of the union. $\square$

For additive costs the formula is a weighted minimum hitting set. If a set costs the time at which all its members are available in parallel, $c(S)=\max_{j\in S}\tau_j$, the result is instead

$$
\boxed{d_{\rm time}(x,y)=\max_{T\in\mathcal W_{xy}}\min_{j\in T}\tau_j.}
$$

Take zero for the empty family. By time $t$ every revealing set must have been reached somewhere. Conversely that condition suffices if joint control is then available. The stronger triangle rule $d(x,z)\le\max\{d(x,y),d(y,z)\}$ follows. The equivalence classes of alignable records at each deadline therefore form a nested hierarchy.

This is a statement about time to acquire a **fixed record**. For a propagating record use a common moving description with nested correctable sets or evaluate the profile separately at each cut. A later machine may face additional escaped copies. Reaching individual sites is insufficient when the control protocol must bring signals together first.

## 5. The same bit in three geometries

With unit prices and full access to each chosen group, the following readouts can even distinguish the alternatives perfectly.

| Encoding of a fair bit | Smallest group that can read it | Smallest group that can undo the mark |
|---|---:|---:|
| $n$ copies, $\vert0^n\rangle$ versus $\vert1^n\rangle$ | 1 | $n$ |
| Relative phase, $(\vert0^n\rangle\pm\vert1^n\rangle)/\sqrt2$ | $n$ | 1 |
| Three shares below | 2 | 2 |

In the phase example every proper marginal is identical. A phase flip on any one site exchanges the full states. For the three-share example use two words of [Cleve, Gottesman and Lo's three-qutrit code](https://arxiv.org/pdf/quant-ph/9901025#page=1). For $b=0,1$ take

$$
|\psi_b\rangle=3^{-1/2}\sum_{j=0}^2|j,\ j+b,\ j+2b\rangle
$$

with arithmetic modulo three. Every single system is uniformly mixed. Any two determine $b$ by subtraction. No operation on just one can align the records. Reaching any two suffices. With site prices $1,3,7$ the minimum sum is 4. With those same numbers as simultaneous arrival times the answer is 3.

The two extreme examples are related by a change of global encoding. Declaring every such encoding physically free would erase the very locality under examination. A local change of coordinates on each site preserves the family of revealing groups.

### A speed limit on the spread of separation

Let a common circuit layer consist of disjoint gates on at most $k$ sites each. If $S$ sufficed before the layer, conjugating its aligning unitary by the layer gives an aligning unitary supported only on the gates meeting $S$ and the untouched sites of $S$. Thus, for the unit site cost,

$$
k^{-1}d_{\rm before}\le d_{\rm after}\le k\,d_{\rm before}.
$$

The reverse inequality follows by running the layer backwards. On a line with nearest-neighbour gates a single-site difference has separation at most $2h+1$ after $h$ layers by its causal cone. With unrestricted pairings, copying a classical basis bit to a new blank per occupied site each layer attains $2^h$ using $2^h$ sites. A coherent superposition gives an entangled state. There is no copying of an arbitrary unknown quantum state.

There is a precise distinction between the spreading of a consequence and the creation of fresh alternatives. **A reversible circuit can increase the cost of undoing one mark exponentially in depth while leaving its one bit of breadth unchanged.** The growth requires new carriers and the requisite connections.

## 6. Making futures agree for every input

Two relays can agree on the message in hand while responding differently to the next message. An exact comparison of continuation must therefore preserve the possibility of changing the input.

Let $V_x,V_y$ be two isometries from a common input space of dimension $d$ into the same output systems. Keep their memory and external outputs. Mark the systems open to correction by $S$ and put all protected outputs in $\bar S$. Prepare the normalised mathematical representatives

$$
|J_i\rangle=d^{-1/2}\sum_{j=1}^d V_i|j\rangle\otimes|j\rangle_R ,
\quad i=x,y .
$$

Keep the reference $R$ permanently outside $S$. The two remaining channels to $\bar S$ are equal for every input exactly when the reduced states on $\bar S R$ agree. The matrix entries in $R$ list the channel responses to all input matrix units. By Theorem 1 this is equivalent to a **single** unitary on $S$ satisfying

$$
(U_S\otimes I_{\bar S})V_x=V_y
$$

up to a common phase. Matching the columns one by one with different unitaries would not do. The statement is a finite form of [Stinespring uniqueness](https://arxiv.org/abs/quant-ph/0605009).

This lets the same support calculation cover an entire response map. As a check, take $V_x|i\rangle=|ii\rangle$ and $V_y|i\rangle=(-1)^i|ii\rangle$ for $i=0,1$. They agree on both basis inputs as output rays. The plus input separates them perfectly. A phase flip on either output repairs every input at once. Touching the reference would give a spurious repair.

For a multi-time process one must keep the exposed interventions, intermediate records, costs and permitted temporal order. A unitary found on a final mathematical dilation need not be available before a deadline or able to retrieve an earlier output already delivered to someone else. Protect all such outputs. Exact equality of full channels is stronger than equality in a restricted physical interface. Approximate agreement of normalised Choi states is also distinct from worst-case channel accuracy.

## 7. The overlap that a binary verdict misses

Define the residual angle at control set $S$ by $\theta_S(x,y)=\arccos V_S(x,y)$. Zero means complete alignment. At budget $b$ take

$$
\Theta_b(x,y)=\min_{c(S)\le b}\theta_S(x,y).
$$

The function gives the entire trade between resources and remaining discrepancy. For a required error angle $\epsilon$ keep as revealing sets only the inclusion-minimal $T$ whose reduced-state angle exceeds $\epsilon$. The same proof by complements gives the cheapest way to reach angle at most $\epsilon$. A larger revealing set cannot have a smaller angle because discarding systems cannot lower fidelity. At each threshold the families of minimal sets in the two directions still recover one another.

In particular, knowing **the cost for every choice of site prices and required accuracy** recovers every joint reduced-state angle in this ideal model. For a proposed set $S$, give its sites price 1 and all others price $n+1$. A correction at price at most $n$ exists exactly when $S$ suffices. Vary the threshold to recover its residual angle. This is an inversion of the mathematical cost function. It assumes no power to change actual physical prices.

There is a composition law without having to declare any positive tolerance to be identity:

$$
\boxed{\Theta_{b+b'}(x,z)\le\Theta_b(x,y)+\Theta_{b'}(y,z).}
$$

Apply the second aligning unitary after the first. Unitaries preserve the angle between rays. Use its triangle inequality and the union cost bound. A single fixed nonzero tolerance can fail transitivity. The profile preserves the cost of composing the approximations. One must retain the feasible groups as well whenever distributed control matters.

### Continuity

In a finite system with positive site prices the exact contact distance has a nonzero smallest possible price for unequal rays. Its topology is discrete. It would be a poor replacement for the original continuous geometry of quantum states. In contrast, the entire residual profile obeys

$$
|\Theta_b(x,y)-\Theta_b(x',y')|
\le \theta_{\varnothing}(x,x')+\theta_{\varnothing}(y,y')
$$

simultaneously for every budget. Apply the preceding triangle rule twice with the two endpoint changes at budget zero, then exchange primed and unprimed arguments. The zero-cost slice itself is the ray angle. There is no imposed minimum nonzero difference.

### One continuous measure when access expands in parallel

Suppose the sites available together at time $t$ form one nested set $S(t)$, as in the parallel case of §4. For a fixed upper horizon $H$ define

$$
\boxed{D_H(x,y)=\frac{2}{\pi}\int_0^H \theta_{S(t)}(x,y)\,dt
=\frac{2}{\pi}\int_0^{\pi/2}\min\{H,T_\epsilon(x,y)\}\,d\epsilon.}
$$

Here $T_\epsilon$ is the first time at which the remaining angle is at most $\epsilon$, or infinity if it never is. The second formula integrates the indicator of $\epsilon<\theta_{S(t)}$ in the opposite order. Monotonicity in time makes its duration the truncated first passage time.

**Theorem 3.** This gives a continuous pseudometric in units of time. It is a metric if every unequal pair leaves a positive angle on some interval of positive duration. For example, it suffices that no sites are available for a common positive initial interval and $H>0$.

**Proof.** At each date the same set is available for both legs of a comparison. Two correcting unitaries on that set compose on that set. The ordinary angle triangle inequality therefore holds pointwise. Integrate and use the same endpoint continuity bound as above. A pair is at zero distance exactly when the residual angle vanishes almost everywhere in the interval. $\square$

If a distinction remains fully readable outside the operation until time $\tau$ and disappears then, $D_H=\min(H,\tau)$. If the remainders have constant overlap $1/\sqrt2$ until the same date the answer is half as large. With eight sites reached at times $1,2,\ldots,8$ and $H\ge8$, the copied bit has distance 8 and the phase bit distance 1. A single imperfect marker at arrival time 8 with overlap $1/\sqrt2$ has distance 4.

There are additional choices here. The angle is calibrated by the coherent rotation cost of [the companion](Action.md), and successive intervals of the same clock receive equal weight per unit duration. The integral measures how long a distinction resists correction at each resolution. It does not sum the lushness profile over time or assign a new bit on each date. When different teams cannot combine their permissions at a common deadline, the pointwise triangle proof may fail. Retain the full profile in that case.

### Why a single number is hazardous

A marker with a tiny nonzero difference can cost as much to reach as a perfect copy. In a product of pure markers with local angles $\alpha_j$, the residual visibility is $\prod_{j\notin S}\cos\alpha_j$. Even a small change of one angle from zero to a positive value changes exact support. The angle profile and the cost of the actual rotation expose this difference. See [The action needed to undo a distinction](Action.md) for an exact solution at a fixed control boundary.

A rare conditional difference can also have a large repair requirement. With a protected reference and input amplitudes $\sqrt{1-p},\sqrt p$, a sign change on the second term can be small in the overall state and still require a complete phase flip to repair every input. The body of possibilities and its probability distribution answer different physical questions.

## 8. When does a merger survive a change of present?

In a [multiway graph](https://bulletins.wolframphysics.org/2021/02/multiway-turing-machines/) one can draw several paths ending at the same node. Here is a test for treating that node as a lasting class of physically alignable records. It distinguishes two meanings of moving [the present frame](../Quantum-Omega-r2/Frame.md).

If $W$ changes the description unitarily, transport the states, the permitted operations and their prices together. Replacing $x,y,U$ by $Wx,Wy,WUW^\dagger$ leaves $|\langle y|U|x\rangle|$ unchanged for every operation. The whole cost profile is invariant. An operation represented on one site in the old description may involve many sites in the new description. Repricing it as a new physical intervention changes the problem.

Now let the records actually evolve. Compare two cuts $s<t$ related by a common unitary $W$ on the consequences, with no further interaction with the source label. At cut $u$ write $S_u$ for the systems that can be controlled jointly and $B_u$ for everything else. All systems at the two cuts are accounted for. Say a pair is alignable at $u$ if its states on $B_u$ agree. We ask whether **the opportunity to align** will survive waiting, with no correction performed in the meantime.

The causal condition below is one-way no-signalling, called [semicausality in the quantum operations literature](https://arxiv.org/abs/quant-ph/0102043). Here it decides whether an opportunity to undo a distinction can expire.

**Theorem 4.** The following are equivalent for these two cuts and unrestricted pure records.

1. Every pair alignable at $s$ is still alignable at $t$.
2. No operation confined to $S_s$ can signal to the joint system $B_t$. In operator form, for each observable $O$ on $B_t$ there is an observable $M_O$ on $B_s$ such that

$$
W^\dagger(I_{S_t}\otimes O)W=I_{S_s}\otimes M_O .
$$

3. A single quantum channel carries the earlier outside state to the later outside state for every input, including inputs correlated across the boundary.

**Proof.** For any unitary $U$ on $S_s$, the pair $x,(U\otimes I)x$ is alignable at $s$. By 1 the pulled-back observable in 2 has equal expectation in those two states for every $x$. Hence it commutes with every $U\otimes I$. Writing it in blocks on $S_s$, diagonal phases kill the off-diagonal blocks and permutations make the remaining blocks identical. This proves 2. Under 2 the later outside state is unchanged if we replace the input by $\tau_{S_s}\otimes\rho_{B_s}$ with any fixed $\tau$. Preparing that state, evolving by $W$ and tracing out $S_t$ gives the channel in 3. Statement 3 implies 1 immediately. $\square$

Fidelity cannot decrease under a common channel, so the residual angle also cannot increase under this condition. When it holds between every pair of cuts, the classes are nested and the duration calculation in §7 applies to these moving records. On a finite sequence of cuts the first time of alignment obeys the strong triangle inequality. For a given pair the condition can be weakened. Its necessity here uses the demand that the rule work for every pair.

**Example.** Start with $|00\rangle$ and $|10\rangle$ and control just the first site. They can be aligned immediately. Wait while a controlled flip copies the first bit to the second. The states are now $|00\rangle$ and $|11\rangle$. Control of the first site alone no longer suffices. The earlier correcting flip transported through the copying gate acts on both sites. The opportunity returns if control catches up with the copy. Actually correcting the pair before the copying event would have prevented this divergence.

The consequence for the present frame is precise. A growing region of control can lose the ability to align a pair if a record escapes faster than control spreads. A hierarchy of lasting mergers requires the relevant causal condition. Even then, identifying states for the purpose of future correction does not deduplicate the past or supply interference amplitudes at a graph node.

## 9. What survives outside the ideal model?

For a specified organisation of control, take the infimum of the actual resource cost of a reversible operation carrying one conditional process to the other. Retain time, work, permissions and interactions separately if no exchange rate is justified. Composition gives a triangle law whenever the costs compose, and equal prices for inverses give symmetry. A free nontrivial conversion gives zero separation on its equivalence class. One-way transitions give a directed cost. Conflicting permissions or a consumable controller can defeat composition unless that controller and its residual state are carried forward in the comparison.

The support distance and the rotation cost are different projections of this physical question. [Quantum Wasserstein distance](https://arxiv.org/abs/2009.04469) also recovers Hamming distance on basis states. Its extension to general states differs from counting the minimum support of an exact correction. [Geometric approaches to circuit cost](https://arxiv.org/abs/quant-ph/0502070) likewise build a geometry from available generators. The contribution pursued here is the connection to the location of surviving records, their joint accessibility and the cost of restoring a common continuation.

This supplies a finite physical interpretation of consequential separation under stated conditions. It leaves open which operations are actually possible in the unrestricted universe. The separation cannot be added to the history count by default. Making an existing mark harder to reverse may protect a capability, consume scarce resources or prevent a correction. To learn which, put those possibilities back into the continuation law.

[Exact action calculation](Action.md) · [Finite implementation](separation.py) · [Verification](verify.py) · [Results](checks.txt)
