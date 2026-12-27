# Proofs for research notes 60 and 61

[Carriers and copies](Carriers_and_copies.md) · [Future builders](Future_builders.md) · [Replacement threshold](Replacement_threshold.md) · [Integer checks](verify.py) · [Output](checks.txt)

Logarithms are base two unless specified. History bits are the joint Shannon entropy of the retained alternatives. In this record family, effective breadth is two raised to that entropy. The calculation compares policies before any of the random outcomes are known. The physical convention follows [Quantum Omega II](../Quantum-Omega-r2/Histories.md). Sections 1–5 concern the apparatus and the fixed contact. Sections 6–10 give the optimisation, horizon and price results.

## 1. Inventory, clocks and admissible changes

A board has four sites in two rows and two columns, exactly two carriers and capacity one at each site. It receives a new fuel unit on each of two disjoint edges per round. The edge schedule is

$$
T=1536,\qquad H^{1528}(VH)^4,\qquad L=1528.
$$

H pairs the rows horizontally and V pairs the columns vertically. New fuel arrives in a definite inlet state A. One unit occupies one of the physical product modes A, B, C+ and C− after contact. The incoming and outgoing A use the same local state with a fresh slot at every contact. All four modes have energy E. Each C unit is at a collection site for assembly. A and B leave in separate neutral drains. The carrier sites are energy degenerate. All outcomes remain in the account, including failures and unused assemblies.

A site in column $i$ and row $j$ carries charges $(i,j)$, with indices 0 and 1. During horizontal contact the two C products carry charges $(1,0)$ and $(-1,0)$. During vertical contact use $(0,1)$ and $(0,-1)$. A and B are neutral. Conserve carrier number, fuel number and both total charges on the reacting edge. No other charge reservoir is coupled during a contact.

Let $s$ be occupation of the right site of a horizontal pair, or the lower site of a vertical pair. If the carrier count is zero or two, $s$ cannot change. Only A and B are allowed. With one carrier $s$ can become $1-s$. The product must then have signed charge $2s-1$ in the matching direction. These are all allowed output states. This enumeration derives the difference in the sizes of the sectors. Both exits available without movement remain available when movement is possible.

**Launch.** The same definite initial stock is available before the placement of the carriers. A finite register compensates changes of charge during placement. Its value is fixed by the placement. There are six alternatives. The unassisted programme has probability at most $2/3$ of separating the carriers between rows at launch. This includes uniform release over the six degenerate configurations. A preparer with a template may choose any placement law. Conditional on an earlier record, the same launch limits apply. The ceiling also bounds the mean entropy of a fixed collection of unassisted jobs with this constraint imposed on average, by concavity. No agent receives a preselected favourable draw.

**Work and records.** A complete assembly requires $k=960$ retained collection units with total energy $kE$. Its units remain identifiable by their source slots. A template enables their organisation into a copy. The products can serve as distributed parts with deterministic wiring to successive addresses. One physical implementation assigns each delivered slot its index among the C slots in chronological and edge order. Partition these addresses into blocks of k, carrying any inherited initial segment at the front. The signed charges stay with their parts. Deterministic pointers can be computed reversibly from the stored products. A complete block enables a controller on the corresponding daughter board. Collection does not demand that the signs balance. Neutral drains, expended parent kits and stranded incomplete kits are inaccessible to new assembly within the deadline. Every board retains its history. In particular, no unit powers two parents.

This is a specified threshold device. The law requiring k components, the ability of a complete kit to direct further assembly, and the isolation of the drains are hardware assumptions. The numerical choice of k leaves a range of viable thresholds. Conservation alone does not require a controller of this size.

Four potential daughter boards per board suffice. A parent hands its remainder to the first child, when there is one. At most $2T+k-1=4031$ units can be available, so at most four children can start. The assignment of boards and the priority of the first child are fixed. Boards that receive no working controller still run their most productive unassisted process. Their products cannot supply a missing template by themselves in this model.

**Preparation price.** A further supply on every board can make b independent fair binary records. It can instead drive the engagement of the template and the assembly connections, with one specified terminal state. It is spent once per engaged board. The base case has $b=32$. A live template may retire, leaving that board and its future subtree in unassisted use. Engaging consumes the preparation opportunity even if the placement happens to mimic equilibrium. The parameter b counts lost history entropy. Arbitrary nonnegative real prices may be modelled by a final biased alternative. The heating of an expended drive, if it has its own random record, must enter the difference. There is no universal work price per bit here.

## 2. Source closure at the chosen resolution

Within one allowed sector take A as the input state. Give it an equal exchange coupling J to each of the other allowed states. The dimensionless contact time is $\theta=J\tau/\hbar=\pi/4$. One common interaction suffices. Its neutral term exchanges A and B. Its other terms exchange A and C+ while moving a carrier from site 1 to site 0, or A and C− while moving from 0 to 1, and include the reverse transitions. An occupied destination or empty source makes that carrier operator zero. The Hamiltonian is Hermitian and preserves the stated charges and free energy.

If there are d alternatives to A, let $|u\rangle$ be their normalised equal superposition. The only nonzero coupling out of A is $\sqrt d J$ to this vector. Exponentiating this two-dimensional block gives

$$
|A\rangle\mapsto \cos(\sqrt d\,\theta)|A\rangle
-i\sin(\sqrt d\,\theta)|u\rangle .
$$

For $d=1$ the records are fair A and B. For $d=2$ their probabilities in order A, B, C are $(1-2a,a,a)$ with

$$
a=\frac{1-\cos(\pi/\sqrt2)}4,\qquad
g=H(1-2a,a,a)-1,\qquad \beta=g/a.
$$

The [enclosures](checks.txt) give $0.40142496676<a<0.40142496678$, $0.5190414118<g<0.5190414121$ and $1.29299733<\beta<1.29299734$. Positions under the fixed interaction evolve like independent edge swaps of probability a on singly occupied edges. Empty and full edges stay put. Each layer is symmetric and doubly stochastic. The uniform six-state law is stationary. In two consecutive VH pairs any state can reach any other with positive probability, as checked by enumeration. The full schedule also admits all stays. Repeating it on the carriers without relaunch therefore mixes to uniform. For instance, a positive lower bound on every entry lets one remove a common uniform part and contract total variation in each block.

**Why these are joint history bits.** A, B and the signed delivery products occupy orthogonal modes. Distinct strings still occupy distinct modes at the end. Given all products and final carrier positions, reverse the signalled hops in reverse order. This recovers every carrier placement including the launch. Thus a launch record and all product records suffice, and the final state contains their distinctions. No unseen ticket is required. No independent record of a motion is added to its product entropy. Between contacts one uses quantum amplitudes.

For the more permissive optimisation, one may prepare any conditional column of amplitudes in each allowed sector. Complete the column to a unitary in that sector. Known earlier products and the placement register may control later columns without altering those earlier labels. Serialise the two disjoint contacts in a fixed order to allow conditioning of the second on the first. Use the same slots and enough routing time in both arms. A definite launch can prepare any requested amplitudes on the six placements and compensating register by the same extension. This makes the probability trees used below attainable in the ideal finite circuit model. A finite activation price, available coupling strengths and an elapsed time are distinct constraints. Arbitrary columns require additional gate control compared with the fixed interaction.

For each finite horizon all unused boards, clocks, wiring, read-only programmes, address storage and reversible work space are supplied to both arms. The powered workspace allowed to the programme is restricted by the contacts and template. There is no fresh lottery in the decision to engage unless specified in §9. Common independent sources can be conditioned on first and added back once. There is no operation to thermalise arbitrary registers or to rewrite isolated products. Relaxing any of these restrictions requires a new count. This construction gives a charge-preserving circuit on a fixed grid with retained records. It leaves the common drive, supply of fresh inlets, cost of programming the controls and ultimate fate of the records open.

## 3. What the alternative can achieve

Use $J,C,D$ for classes of placements in a common row, a common column or a diagonal. Each contains two placements. Let $j,c,d$ count allowed product strings from one placement of the corresponding class, through a specified remaining schedule. Begin with $(1,1,1)$ at the end. On prepending a layer the counts become

$$
\begin{aligned}
H&:\ (4j,5c+4d,4c+5d),\\
V&:\ (5j+4d,4c,4j+5d).
\end{aligned}
$$

For a blocked layer there are two neutral choices on each of two edges. For two working edges there are four strings without hops, one with two hops and four with one hop. The latter change class. This proves the recurrence and the symmetry between the two placements in a class.

Write $N=2(j+c+d)$ for the number of complete histories of an unrestricted launch and job. Their maximum entropy is $\log N$. Within the two separated classes there are $N_s=2(c+d)$ histories and in the blocked class $N_j=2j$. With separation probability q, the maximum is

$$
h_2(q)+q\log N_s+(1-q)\log N_j.
$$

Uniformity within each group attains it by selecting each next branch in proportion to its number of completions. Since $N_s>2N_j$, the maximum on $[0,2/3]$ is at $2/3$. Thus the unassisted ceiling F and the available gross gain G satisfy

$$
2^{3F}=54j(c+d)^2,\qquad G=\log N-F.
$$

The integer checks give $4272.992<F<4272.994$ and $595.199<G<595.202$. Requiring a strictly uniform launch while still optimising all later contacts gives $(1/3)\log(216jcd)\le F$. Uniform initial carriers with the fixed interaction are a further restriction.

One can avoid large integers for the sign alone. Throughout the horizontal prefix, occupation of each row is conserved. Allow the rival entropy $\log 6$ at launch and two working contacts at every tail round. The chain rule then yields

$$
F\le 2T+\log6+\big(4T/3+2(T-L)/3\big)\log(3/2).
$$

Each bound includes every allowed neutral outcome. There are no shared inputs whose omission could create a difference between the arms.

## 4. Replacement, partial assemblies and selection

Write $S$ for the count of singly occupied contacts on a job. At the fixed interaction, conditional entropy and expected delivery add along the same filtration. Conditional on a job being engaged, and given its preceding history,

$$
H_{\rm job}=H_{\rm launch}+2T+g\,\mathbb E S
=H_{\rm launch}+2T+\beta\,\mathbb E M .
$$

Here $M$ is its delivered total. The stock spent on engagement adds no further entropy. These are expected conditional quantities. They give no payment for a lucky draw ex post.

A parent starts with $0\le r<k$ spare units. Put $m=r+M$, $d_m=\lfloor m/k\rfloor$, and $r_m=m-kd_m$. Complete $d_m$ children. When $d_m>0$ assign $r_m$ to the first one. Define weight as number of living templates plus their carried parts divided by k. A single parent has weight $v=1+r/k$. The weight Y of all its children is exactly

$$
Y=(m/k)\mathbf1_{\{m\ge k\}},\qquad
\frac{\mathbb E M}{k}-1-\Pr(M<k)\ \le\
\mathbb E Y-v\ \le\ \frac{\mathbb E M}{k}-1 .
$$

This accounts for a failed line even if it had inherited spares.

* For a uniform launch and fixed interaction, $\mathbb E M=4Ta/3<0.857 k$. Since $v<2$, the next generation’s expected weight is at most $1-0.143/2$ times the current weight. The chance of any survivor is at most the expected weight. It tends to zero.
* For an initially separated pair, all $2L$ early contacts work. Their delivery indicators have the same conditional probability a for every preceding record and hence are independent. Their sum dominates a binomial variable with $2L$ trials and probability $2/5$. The exact failure probability of this lower comparison is below $3.34\cdot10^{-23}$. Using a for the actual mean, $\mathbb E Y-v>0.277$. The expected population weight grows by a factor at least $1+0.277/2$ per generation.

For survival, suppose $\mathbb E Y-v\ge\eta>0$ uniformly, the jobs are conditionally independent given the present, and $Y\le B=4.2$. Taking $s=2\eta/B^2$ gives

$$
\mathbb E e^{-sY}\le1-s\mathbb E Y+s^2B^2/2
\le1-sv\le e^{-sv}.
$$

Multiply over living parents and iterate. The probability of extinction by any horizon is at most $e^{-sV_0}$ from initial weight $V_0$. Hence indefinite descent has positive probability with continued supply. This elementary lower bound is deliberately conservative.

A hereditary distinction can therefore be selected without a register that evaluates history entropy. For example, let one inherited setting release uniformly and another separate the carriers. Give the two lines independent subtrees with identical resources at each job. The uniform line dies almost surely. With positive probability the separating line remains after that. This is a differential survival result. Evolution of the contact itself, competition for a common finite stock and the origin of the two settings are separate questions.

## 5. The whole installation

Fix n seasons. Use the same complete four-child tree with $(4^n-1)/3$ boards in every comparison. Each unoccupied board runs the best unassisted alternative with value $F+b$. No installation is created for free on the active side. In this section each eligible parent runs its fixed-contact job. Let $C_n$ count such jobs and $V_t$ be the total template weight just before season $t+1$. Summing $Y\le m/k$ over all parents gives the pathwise inequality

$$
\sum_{\rm jobs}M\ge k[C_n+V_n-V_0].
$$

The chain rule can be applied on the entire tree in a fixed order. Whether each board receives a parent is determined by earlier records. Averaging the identity in §4 and dropping the nonnegative active launch entropies gives

$$
\boxed{\Delta H_n\ge
(2T+\beta k-F-b)\mathbb E C_n+
\beta k(\mathbb E V_n-V_0).}
$$

At $b=32$ the coefficient is greater than 8.28 bits per engaged job. The elementary ceiling in §3 already gives more than 5.56. A fixed initial stock of spares is charged through $V_0$. The formula also holds if a line voluntarily retires and its weight is lost before engagement, with the retired board put to the common alternative use.

**Check the sign on other equipment.** Suppose each blocked contact supplies at least $h_0$ conditional bits. At every working contact suppose the conditional entropy is at least $h_0+\beta' p$ where p is its conditional delivery probability. For $\beta'\ge0$ the same proof works with $2T h_0+\beta'k-F-b$. For instance, $h_0=0.9999$, working entropy at least $1.5185$, and $0.400\le p\le0.402$ allow $\beta'=0.5185/0.402$ and leave over four bits at the stated price. Initial separation still gives the lower binomial comparison by coupling. This uses strict inequalities around the specified dynamics. A deterministic delivery contact has no such lower slope. If the rival can make other uses of the products or preparation hardware, its larger attainable value must replace $F+b$.

## 6. The uniform distribution on complete histories

The rest of the proof gives an optimiser full control over the allowed exit probabilities, both on the unassisted and on the templated boards. Let $w_m$ be the number of one-board histories delivering m components. We can count these with a polynomial version of §3, replacing 5 by $4+x^2$ and 4 on the off-diagonal by $4x$. A blocked contact pair retains its factor 4. Sum over the six initial placements. The coefficient of $x^m$ is $w_m$.

There is a useful independent calculation. In the long horizontal prefix a blocked launch has $4^L$ words with no deliveries. For a separated launch each edge has the three symbols A, B and move. For any given word of these symbols, performing its moves permutes the four separated placements. The total number of possible suffixes summed over the four initial placements is therefore independent of the word. Thus under the uniform law on all complete histories, conditional on starting separated, the prefix is uniform on its $3^{2L}$ words. This proves the convolution used in [the checker](verify.py).

The probability of a blocked launch under this law is $2j/N<2^{-1770}$. A separated prefix supplies a binomial number of units with $2L$ trials of probability $1/3$. Counting the terminal deliveries too gives

$$
\varepsilon=\frac{\sum_{m<k}w_m}{N}<0.008,\qquad
\frac{\sum m w_m}{kN}-1-\varepsilon>0.057 .
$$

The weight test in §4 therefore applies when the one-job entropy maximum is repeated, including the loss of partial assemblies at extinction. The integer sum for complete children without carry is $(\sum_m\lfloor m/k\rfloor w_m)/N\in(0.99228,0.99229)$. Omitting the unfinished work would give the wrong conclusion about possible self-maintenance.

Write $A=G-b$. Whenever $A>0$, repeating the one-job maximum earns A bits per engaged job against the best unassisted use. Its expected number of engaged jobs grows at least geometrically by the preceding weight test. A controller limited to at most d generations of copying can engage at most $(4^{d+1}-1)/3$ boards. Its total advantage stays bounded for fixed d. This already proves that every fixed depth eventually loses. At no point does the rule sample a more favourable physical present.

## 7. Global optimisation on the finite tree

Let $V_n(r)$ now denote the **optimal excess in bits** from one ready board with n seasons remaining and r parts in hand. This value function is distinct from population weight in §5. Write $v_n=V_n(0)$ and $V_0(r)=0$. For total parts x define the value of the next boards by

$$
W_n(x)=
\begin{cases}
0 & x<k,\\
(\lfloor x/k\rfloor-1)v_n+V_n(x\bmod k)&x\ge k .
\end{cases}
$$

The parent retires. Exactly one child inherits the remainder. The improvement of the other children is measured from zero carry. Different boards have separate contacts and stock. Even if policies use the histories of other boards, conditioning board by board and applying the same continuation bound leaves the sum of these optima as an upper bound. The product policy attains it.

For a complete current history h denote its deliveries by $m_h$. A policy gives this history probability $p_h$. If the engagement decision carries no fresh random record, the active value before subtracting the reference is

$$
H(p)+\sum_h p_h W_n(r+m_h).
$$

Let $p_h^*\propto2^{W_n(r+m_h)}$. Direct expansion makes the preceding expression the log of the normalising sum minus the relative entropy of p from $p^*$. Nonnegativity follows from $\ln x\le x-1$ applied to $p_h^*/p_h$ on the support of p. Every history with a positive count gets a positive optimal probability. Its conditional probabilities can be implemented by the controls of §2. This choice uses no extra random input to select among deterministic programmes.

The exact recurrence is consequently

$$
X_{n+1}(r)=\log\sum_{m=0}^{2T}w_m\,2^{W_n(r+m)}-F-b,\qquad
V_{n+1}(r)=\max(0,X_{n+1}(r)).
$$

If $A\le0$ then $V_1=0$, so induction gives zero at every horizon. At equality a tie is possible. If $A>0$, $X_{n+1}\ge A$ and the result of §6 applies. This proves the exact boundary for every real price with the stated deterministic engagement choice.

## 8. Which histories eventually dominate?

In this section take $0\le b\le595$. This covers the lower side of the boundary for integer prices. Then $A>0.199$. The proof also works when the board has the additional decision lottery in §9. Set $c=-\log(1-\varepsilon)<0.012$.

### A bound for spare parts

We claim that $V_n(r)$ is nondecreasing in r and that $V_n(k-1)\le2v_n$. This guarantees that $W_n$ is nondecreasing, including the jumps through multiples of k. Both assertions hold initially. Given them for n, the recursion is nondecreasing in r. On $m\ge k$,

$$
W_n(m+r)\le W_n(m+k)=W_n(m)+v_n .
$$

On $m<k$ we have $W_n(m+r)\le2v_n$. At zero carry at least a fraction $1-\varepsilon$ of the histories contribute weight at least $2^{v_n}$. It follows that

$$
v_{n+1}\ge A+v_n-c,\qquad
V_{n+1}(r)-v_{n+1}\le v_n+c.
$$

For the second inequality, let S be the unnormalised sum for zero carry. The sum for r is at most $2^{v_n} S+\varepsilon N 2^{2v_n}$. Divide by $S\ge(1-\varepsilon)N2^{v_n}$. Adding the same nonnegative constant to both sums can only reduce the ratio. This last observation covers an extra decision lottery. Since $A>2c$, the induction closes.

### Growth and forced production

Write $u=k/5=192$ and $2T=16u$. For every r,

$$
W_n(r+2T)+1-F-b\le V_{n+1}(r)
\le W_n(r+2T)+A+1 .
$$

Exactly two histories yield $2T$ deliveries. Both carriers must move across every edge they occupy. This requires separation across the rows and then across the columns. The two initial diagonals suffice, since simultaneous moves keep a diagonal. This proves the lower bound. Monotonicity bounds every term by the largest. The extra one in the upper bound allows a separate engagement lottery.

In particular $v_{n+1}\ge3v_n+1-F-b$. By §6 the sequence grows without bound. The surplus at a whole-kit boundary therefore diverges,

$$
2v_n-V_n(k-1)\ \ge\ v_n-v_{n-1}-c\ \longrightarrow\infty .
$$

Let $D_n(i)=V_n(iu)-V_n(iu-1)$ for $1\le i\le4$. Subtract the previous upper estimate at $iu-1$ from the lower estimate at $iu$. For $i<4$ this gives $D_{n+1}(i)\ge D_n(i+1)-\log N$. For $i=4$ it gives $D_{n+1}(4)\ge 2v_n-V_n(k-1)-\log N$. Hence all four gaps tend to infinity.

At any carry $r\in\{0,u,2u,3u,4u\}$ the loss in continuation value from missing even one delivery thus tends to infinity. Call the smallest of these five gaps $d_n$. Conditional on engaging, the probability of any shortfall is bounded by $(N-2)2^{-d_n}/2$. The probability of retirement under the optional lottery also tends to zero. On the two fully productive histories the optimal weights agree. For any fixed number of early generations there are only finitely many boards, and full production sends each child to one of these five carry states. A union bound proves convergence simultaneously on this prefix. At the root the alphabet is finite, so its entropy tends to one bit. No such concentration was assumed in the optimisation.

### The exponential order

For $y_n=(V_n(0),V_n(u),\ldots,V_n(4u))$ the preceding bounds give $y_{n+1}=B y_n+e_n$ with each error bounded uniformly in n. The matrix B acts by

$$
(Bz)_i=2z_0+z_{i+1}\quad(0\le i<4),\qquad
(Bz)_4=4z_0 .
$$

This follows directly from the partition of the parts. A full job normally produces two children without spares plus one child advancing the remainder by u. On the fifth step it produces four without spares. Choose a positive eigenvector $z$ by setting $z_0=1$, $z_4=4/\lambda$ and working backwards. The equation at index zero is

$$
1=2/\lambda+2/\lambda^2+2/\lambda^3+2/\lambda^4+4/\lambda^5.
$$

The right side decreases strictly from above one to zero for $\lambda\ge1$. Testing the two rational endpoints gives $3.00818554<\lambda<3.00818555$.

Choose C with $-Cz\le e_n\le Cz$ componentwise. The largest coordinate ratio $y_{n,i}/z_i$ grows by at most multiplication by $\lambda$ plus C. The smallest grows by at least multiplication by $\lambda$ minus C. The smallest eventually exceeds $C/(\lambda-1)$ since each entry is at least $v_n\to\infty$. Iterating the inequalities proves $v_n=\Theta(\lambda^n)$. This is a bound on additional bits relative to the same supplied tree at each horizon. It does not claim a limiting population or a growth law of a closed finite system.

## 9. An extra decision lottery

If a live template can generate an additional physical record of the choice between engaging and retiring, allow arbitrary probabilities for that switch. Set $Z_n(r)=2^{V_n(r)}$. Maximising the binary entropy plus continuation values changes the recurrence to

$$
Z_{n+1}(r)=1+2^A\mathbb E_U 2^{W_n(r+M)} ,
$$

where U is uniform over all N histories. The 1 is the retirement branch. A randomiser used and counted on both sides is a different resource. If its entire record runs in either case the relative advantage is an average conditional on it, and the deterministic maximum in §7 applies.

For $b\le595$ the additional switch does not invalidate §8. For $b\ge596$ we have $2^A<3/5$. We prove by induction that $Z_n(r)\le4^{1+r/k}$. Under that bound the product of descendant factors is at most $4^{(r+M)/k}$, including the case of zero children. From §6,

$$
\mathbb E_U 4^{M/k}
\le 4^{16/k}\left(\frac{2+4^{1/k}}3\right)^{2L}<4.5.
$$

The bound uses 16 possible terminal deliveries and the binomial prefix, with zero prefix deliveries for a jammed launch. Thus $Z_{n+1}(r)\le1+2.7\cdot 4^{r/k}<4^{1+r/k}$. At the root the advantage stays strictly below two bits. The two integer prices are separated even with this change of physical preparation. The exact real transition for the extra switch is left open.

## 10. Checks and interpretation

Run from this directory with Python 3.10 or later.

~~~text
python -I -B verify.py
python -I -B horizon.py
~~~

[verify.py](verify.py) uses the standard library. It checks allowed sectors, reversibility of the product record, all 63 schedules of length at most five against a separate direct enumeration, mixing, the physical constants, tail probabilities, the history-count recurrence, the two prices, the growth root and the bounds at three seasons. For the fixed interaction it encloses $\pi$ using the alternating series in $16\arctan(1/5)-4\arctan(1/239)$, then bounds cosine by successive alternating partial sums. Binary logarithms of the small rationals use a bounded series for $\ln x$ after normalisation. Large integer logarithms use the highest 60 bits, consecutive bounds and the bit length of a thousandth power.

For the three-season calculation the cube of $2^{F+b}$ is an integer. Enclose its root by consecutive integers. Starting at one season, bound each $2^{V_n(r)}$ outwards by integer division on the weighted counts. In the final root sum more than $1-2^{-125}$ of the mass gives two children, and more than $1-2^{-35}$ falls on $1920\le M<1944$. The entropy upper bound groups the two-child event and gives every other history its maximum possible conditional entropy. The lower bound uses the largest probability of a single history in the central range to bound surprise on its entire mass. The [result](checks.txt) is a simultaneous strict loss in the first job and a gain over the full tree.

[horizon.py](horizon.py) uses NumPy to evaluate the recurrence in floating point. Its [table](horizons.txt) shows tiny probabilities rounded or underflowed to zero. The last column preserves the base-two logarithm of the total probability away from the most likely child count. The integer certificate supplies the three-season sign independently. The asymptotic results use the inequalities above.

A choice that benefits later production can be expensive at an earlier horizon. These calculations assume a specified terminal deadline. They supply neither an ordering of arbitrary crossing profiles nor evidence that actual material, thermal alternatives and instruments in our universe realise the stipulated constraints.
