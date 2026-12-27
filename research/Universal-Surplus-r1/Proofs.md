# Proofs for the surplus test

[Note 68](Universal_surplus.md) · [Note 69](Replacement_balance.md) · [Exact checks](checks.txt) · [Source](verify.py)

Logarithms are base two. All entropy comparisons are of the entire specified retained record, before the outcome. The optimum at a finite deadline and the indefinite order on fixed programmes are distinct.

## 1. Same physical supply

Use the installation in [notes 66–67, §1](../Access-and-Descent-r1/Proofs.md). Delete the engagement supply on both sides. Its opportunity price is zero. Keep the same prescribed launch control, disjoint child boards, conditional independence of the fresh inlets, disabled restart, priority of the sorter decision before launch and fair accounting for every potential board, whether occupied or idle. The fixed contact replaces the previous equal-exit law. The contacts are local to two carrier sites and a fuel unit. There is at most one carrier at either site.

Write A for the neutral inlet mode, B for the other neutral mode, C for the product that moves the carrier while compensating its charge. C includes the appropriate sign and opposite carrier position. In a blocked sector C is inaccessible. In a working sector all three joint states have the same total charge and free energy. Denote by $R_{UV}(\phi)$ the real rotation taking U to $\cos\phi\,U+\sin\phi\,V$ and V to $-\sin\phi\,U+\cos\phi\,V$. Apply
$$
U_{\rm blocked}=R_{AB}(\pi/4),\quad
U_{\rm working}=R_{AB}(\arcsin\sqrt\beta)\ R_{AC}(\arcsin\sqrt{1/3}) .
$$
The rightmost operation acts first. These are sectors of one fixed interaction, the same on every site whether or not a template is engaged. For example the generator of a rotation over a time $\tau$ is $i\hbar(\phi/\tau)(|V\rangle\langle U|-|U\rangle\langle V|)$. It is Hermitian and acts within a conserved sector. All products are retained after the contact. There is no intermediate path label. The two possible initial carrier positions have the corresponding signed C product and different conserved charges. This operation can be completed by the identity on unused states.

The output law on a working contact is $(2(1-\beta)/3,2\beta/3,1/3)$. Neither the probabilities of moves nor the signs required for them depend on $\beta$. For $\beta=1/16$ the two neutral probabilities are $5/8$ and $1/24$. For $\beta=1/2$ the whole triple is uniform. In particular the number of possible exits stays fixed in both tests. The conditional entropy gained at a working contact is
$$
g=h_2(1/3)+(2/3)h_2(\beta)-1 .
$$
All of g comes from the contact that enables a delivery. There is no extra output process. The size of g can be less than any prescribed positive number even while still positive, since $h_2(1/3)<1$ and the uniform triple exceeds one bit.

The complete launch is recovered from the final carrier positions and the directed moves in reverse order. In particular the launch cost cannot be counted again at the end. The six placements are uniform in ordinary operation. Conditional on selecting q the launch entropy is $1+q+h_2(q)$. The ten contacts add $10+10gq$. Subtract ordinary operation at $q_0=2/3$. For $L=1+10g$ the resulting gain is
$$
d(q)=h_2(q)-h_2(q_0)+L(q-q_0)
=10g(q-q_0)-D_{\rm KL}(\operatorname{Bern}(q)\Vert\operatorname{Bern}(q_0)).
$$
The divergence is the entropy lost relative to the uniform law on placements. This is a charge for reducing a physical distribution. It has no dependence on the cost of a separately chosen alternative. Since $d'(q_0)=10g$, a small tilt earns a positive gain for both contacts.

### A finite clock and the scope of the implementation

For each finite circuit, a clock need not add a fresh lottery per pulse. One exact ideal construction combines a [circuit propagation clock](https://arxiv.org/pdf/1311.6101#page=1) with an [engineered transfer chain](https://arxiv.org/abs/quant-ph/0309131). For m fixed elementary unitary steps, write $W_j=U_j\cdots U_1$, $W_0=I$. Use an excitation on clock sites $0,\ldots,m$ and the time-independent Hamiltonian
$$
K=\frac{\hbar\omega}{2}\sum_{j=0}^{m-1}\sqrt{(j+1)(m-j)}
\left[|j+1\rangle\langle j|\otimes U_{j+1}
+|j\rangle\langle j+1|\otimes U_{j+1}^\dagger\right].
$$
Conjugate by $\sum_j |j\rangle\langle j|\otimes W_j$ with its adjoint on the left. This removes the unitaries from the chain. The remaining tridiagonal matrix is the restriction of $(\hbar\omega/2)\sum_{\ell=1}^m X_\ell$ to the symmetric states of m two-level systems labelled by number of ones. Counting the single flips between adjacent populations gives the square roots above. At $\pi/\omega$ all zeros become all ones up to phase. Undoing the change of basis gives clock m with certainty and the completed circuit output. Choosing $\omega$ proportional to $1/(m+1)$ bounds the individual couplings. The clock is read at the output time. No clock path is measured. Programmes can be padded to the same length, conditioned on retained labels, with charged data never mixed outside their conserved sectors.

This shows finite propagation in the circuit sense with an explicit coherent clock. It assumes gates on specified registers, a definite initial clock state, workspace, couplings and enough time for routing. The clock links are nearest-neighbour in the clock index. A spatial embedding of every control wire at fixed density, indefinite autonomous supply, immunity to decoherence and a thermally closed implementation are additional questions. The inequalities below depend only on the stated available records and conditional controls. The proof does not identify their Shannon entropy with thermodynamic entropy or the von Neumann entropy of a closed pure state.

## 2. All adaptive policies at constant reliability

The number J of complete kits given a separated launch has polynomial
$$
f(x)=\frac{6144+26880x+21504x^2+4320x^3+200x^4+x^5}{59049}.
$$
To see this, count k deliveries with mass $\binom{10}k 2^{10-k}/3^{10}$ and set $J=\lfloor k/2\rfloor$. The mean is $\nu=83653/59049$. Each of the five potential addresses has an independent viability flag of probability $s=18/25$ that runs in every arm. Its result is learned only after the job. Write $m=s\nu=167306/164025$ and $r=1/m$. The mean number of viable children is $mq$. They start the same kind of job on separate boards. With q fixed their chance of reaching the next n generations from one obeys $p_{n+1}=q[1-f(1-sp_n)]$, $p_0=1$.

Full separation maximises absolute survival at every horizon by coupling any lesser separation to a subset of its successful launches and sharing all consequent delivery and damage draws. The map for $q=1$ is strictly concave with slope $m>1$ at zero and value less than one at one. Iteration from one decreases to its unique positive fixed point. Direct rational substitution at 0.06429650 and 0.06429651 brackets the root.

Let $X_n$ be the number of ready templates at the deadline and $N_n$ the number of engagements through the n completed generations. Every engaged job consumes one template. Any voluntary retirement adds to the consumption. The chain rule and the population balance, including any policy using records of previous sites, give
$$
\Delta H_n=\mathbb E\sum d(q),\qquad
\mathbb E\sum(mq-1)=\mathbb E X_n-1+\mathbb E(\text{retirements without engagement}).
$$

For $\beta=1/16$ take $\eta=-d(r)>0$ and $w=-d'(r)/m>0$. The tangent inequality is
$$
d(q)\le-\eta+w(1-mq).
$$
Consequently $\Delta H_n\le w-\eta\mathbb E N_n-w\mathbb E X_n$. The [outward enclosures](verify.py) give $\eta>0.016211$, $w<3.14909$, $w/\eta<194.26$. If $p$ is the chance of permanent descent, $\mathbb E N_n\ge np$. More generally, survival at n requires at least n engagements. The inequalities count all paths and permit the policies to depend on n.

For $\beta=1/2$ the chord between $q_0$ and 1 lies below d. The lower bound from [note 66, §3](../Access-and-Descent-r1/Proofs.md) is $d(1)(r-q_0)/(1-q_0)>1.28461$ bits per expected job in the limiting lower ratio. The largest attainable gain with mean at least one is $d(q_*)$, $q_*=2^L/(1+2^L)>r$. Positive survival under the finite-deadline optima tends to the full-sorting limit by that note's §4. In the uneven case $q_*<r$, and $d(r)$ is the largest gain compatible with replacement. These are conclusions within each fixed hardware specification.

## 3. Which programme actually wins on the uneven contact?

Measure excess bits from one ready site. The maximum with n generations remaining satisfies $v_0=0$ and
$$
v_{n+1}=T(v_n),\qquad T(v)=\max\{0,\max_{q_0\le q\le1}[d(q)+mqv]\}.
$$
Independent fresh inlets and the unchanged child menus give this recursion even with feedback across subtrees. Condition on each earlier job, apply the upper bound on every ready subtree and sum. The product of the optimal conditional programmes attains equality. For $v\ge0$ engagement wins strictly and its unique maximiser is
$$
Q(v)=2^{L+mv}/(1+2^{L+mv}).
$$
Here and below $\beta=1/16$. Taking the tangent of $d(q)+2(mq-1)$ at $q=0.957$ gives a line of negative slope and value below $-0.002$ even at its highest point on $[q_0,1]$. Thus $T(2)<2$ and $Q(2)<0.957$. Monotonicity bounds every $v_n$ by 2. Every finite optimum therefore has mean children per job bounded by $0.957m<1$. Its chance of a descendant at n is at most $(0.957m)^n$, strictly below $4\times10^{-11}$ at n=1,000.

For the fixed programme order, $v_n$ increases to $v=T(v)$ by continuity. The one rule $q=Q(v)$ in every generation attains limiting excess v, since $mQ(v)<1$ and $d(Q(v))=(1-mQ(v))v$. Every competitor has excess at n at most $v_n$. A deviation from the unique optimal setting on any reachable occasion with positive probability leaves a strict expected shortfall. Indeed sum the nonnegative differences $v-d(q)-mqv$ over engaged jobs and v over retired sites. Their expected sum is $v-\Delta H_n-v\mathbb E X_n$. Once positive it stays bounded away from zero. Any competitor with infinitely many expected jobs in total has $\Delta H_n\to-\infty$ by §2. Otherwise the series of expected gains converges absolutely since d is bounded. This proves existence and uniqueness up to null histories and equivalent physical controls for the indefinite comparison. The [floating-point trace](checks.txt) illustrates the fixed point. Its digits are not needed for the strict conclusions.

## 4. The actual repair and copying experiment

Keep the independently recorded faults, precommitted addresses and blind switch of [note 67, proof §10](../Access-and-Descent-r1/Proofs.md). No preparation supply remains. A separated job has an unmatched component and a kit with probability $24404/59049$. Let one such component repair a designated broken kit if its contact is among w connected addresses out of $t+13$. One may use the parity of B exits to select the first or last kit before learning the independent damage. That parity changes which physical successor is helped on histories with several kits and differing damage. Conditional on kit count the addresses are exchangeable before damage. The number and types of offspring and the repair mark count have exactly the same laws as with a fixed priority. The retained A and B products can therefore affect future physical activity without providing any extra independent coin.

Bare viability is $1/\nu$ in this experiment. Thus
$$
\kappa=\frac{24404}{59049}(1-1/\nu),\qquad \lambda_t=1+w\kappa/(t+13)
$$
are unchanged. For copying disturbance probability $1/[2(t+13)]$, a disabled initial parent can leave an indefinite line exactly when $w\kappa>3/2$. Direct comparison gives $12\kappa<3/2<13\kappa$. The disabled-route lifetime, actual ancestral repair test, control comparison and selection proof depend on the child and fault laws. Both contact laws give the same probabilities for these tests at a given launch setting. For adaptive programmes q can depend on the actual neutral records, so a given programme reading those records need not induce the same law. The bounds over all programmes remain valid.

For completeness, let $D_n=\mathbb E\sum(1-q)$ over engaged jobs. Population balance gives
$$
D_n\le 1+\sum_{t<n}(\lambda_t-1)\,\mathbb E Y_t ,
$$
where $Y_t$ counts jobs engaged at t. This remains an upper bound when some repairs are declined. Since $\lambda_t\to1$, split at any sufficiently late date to obtain $D_n/\mathbb E N_n\to0$ whenever $\mathbb E N_n\to\infty$. Now $d(q)=d(1)+h_2(q)-L(1-q)$. The sum of the entropies divided by $\mathbb E N_n$ is at most $h_2(D_n/\mathbb E N_n)$ by concavity. This proves the limiting ratio $d(1)=10g/3-\log(3/2)$. The critical g is $3\log(3/2)/10=0.17548875\ldots$. At exact equality the leading ratio vanishes and subleading terms require separate treatment.

This result fixes a numerical limit of the original inference. Repeated real repairs, production of successor machinery and higher conditional entropy on every working contact can coexist with an unbounded cumulative deficit. Every finite deadline uses a finite common stock. An infinite family of such comparisons does not give an eternal finite-energy apparatus.

## 5. Numerical checks

Run [verify.py](verify.py) with Python 3.10 or later. Its integer counts and rational arithmetic check both contact laws, the delivery distribution, survival root, signs and tangent bounds, repair threshold and two-type example in [note 69](Replacement_balance.md). It bounds logarithms on $[1,2]$ by expanding $\ln x$ in $z=(x-1)/(x+1)$ through odd power 55, with remaining term between zero and $2z^{57}/[57(1-z^2)]$. The rotation check and the final trajectory through selected deadlines use floating point. The latter uses the exponential minus one to avoid cancellation near extinction.
