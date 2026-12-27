# Derivations for building a spare

[Research note 64](Building_a_spare.md) · [Code](verify.py) · [Output](checks.txt) · [Note 63 proofs](../Extinction-and-Production-r1/Proofs.md)

Use the occupation and retained product records of [note 60](../Carriers-and-Copies-r1/Proofs.md) and the critical succession menu of [note 63](../Extinction-and-Production-r1/Extinction_and_production.md). The new assembly device is specified below. The previous two devices were separate experiments. No assumption is made that either device already included the other.

## 1. One physical contact

The reaction has a carrier on exactly one site of an edge and one incoming unit of fuel in a definite mode A. The permitted products are A, B or C, where C is the signed product compatible with moving the carrier to the vacancy. A and B leave it where it was. As in note 60 the sign on C keeps total charge fixed. All three allowed joint states have the same free energy. Suppress the carrier index in the notation. Both possible initial carrier positions use the same law with the corresponding sign on C.

During a clock slot the Hamiltonian on this sector is

$$
H_\sigma=J[(|C\rangle+\sigma|B\rangle)\langle A|+
|A\rangle(\langle C|+\sigma\langle B|)],\qquad \sigma\in\{+1,-1\}.
$$

The sign is a control of the neutral exchange. Define $|v_\pm\rangle=(|C\rangle\pm|B\rangle)/\sqrt2$. The pulse couples A to $v_\sigma$ with strength $\sqrt2J$, leaving the other combination fixed. Set $\sqrt2J\tau/\hbar=\pi/4$. Writing the state as $a|A\rangle-i(b_+|v_+\rangle+b_-|v_-\rangle)$, the real amplitudes update by

$$
(a,b_\sigma)\mapsto ((a-b_\sigma)/\sqrt2,(a+b_\sigma)/\sqrt2).
$$

Start with $(1,0,0)$. The product probabilities at release are $a^2,(b_+-b_-)^2/2,(b_++b_-)^2/2$. After the first positive pulse $a=b_+=1/\sqrt2$. Two negative pulses rotate the remaining A amplitude entirely to $b_-$, leaving $b_+$ unchanged. The final state is $-i|C\rangle$. No probability of delivery has been specified separately from the interaction.

A unit spends one, two or three slots at the contact. It leaves no orthogonal intermediate record. The products at release remain distinguishable. Either applied sign can be chosen at each slot. Reversing all signs changes no probability. The largest delivery probabilities for the respective durations are

$$
p_1=1/4,\quad p_2=(3+2\sqrt2)/8,\quad p_3=1 .
$$

For two pulses, equal signs give $1/2$ and opposite signs give $p_2$. Longer storage of a unit is unnecessary for certain delivery. The clock, the sign control, the vacant site and the ability to retain coherence until release are supplied. No arbitrary intermediate rotation, measurement followed by reuse of a discharged unit or access to an earlier discarded output is available.

## 2. How the apparatus is paid for

One apparatus is attached to each pair in the matching, in each round. L incoming units arrive in L slots. Ordinary operation discharges each through one pulse. The carrier position can change but the conditional entropy is 1.5 bits each time. Holding one input for t slots sends the other $t-1$ fresh units through neutral bypasses giving one fair bit each. For a word of t signs with product probabilities P the loss relative to ordinary operation is

$$
c(P,t)=1.5t-(t-1)-H(P).
$$

This is zero for one pulse and at least $2-\log_2 3$ for a two- or three-slot word. All fuel is accounted for. No charge is inferred by converting joules to bits. Each finite run supplies identical clocks, fresh inlets, registers and coupling equipment to all programmes on the same hand. The recorded products, including unused charges, determine the carrier path between releases.

A mixed pair has three original handovers and can instead commit the template to making copies. In the original handovers the contact's products run to ordinary uses. To assemble, engage its collection connections **before** production. Engaging places the sole template in the assembly, which removes the old handover for that job. Only collected C units can enable successor places. Each complete block of k enables one, up to two. The parent retires. Surplus and unfinished parts remain in the record without carrying over. A single successor is assigned by a fair routing bit. At zero or two successors the occupation is fixed. The controller may use released products and all earlier records, stop collecting and run unused slots normally. Stopping before k units produces no copy. There is no free recorded control choice. A child carries the same ability to engage a future assembly. These are physical restrictions of this mechanism.

The ring's separate shared-carrier work happens before succession. We use aligned pairs with the competing uses of note 63. A lone contact adds $f_1=0.12234875\ldots$ bits over the unassisted alternatives and two in a pair add $f_2=0.46293289\ldots$. Work on the empty apparatus and the ordinary assembly discharge are common baselines. The population is finite and the fresh stock is renewed each round. The timing comparison is within each L. Changing L between examples changes the hand for every competitor together.

## 3. The sharp boundary in clock slots

With m deliveries already made and l slots left, at least one copy can be guaranteed exactly when $l\ge 3(k-m)_+$. Sufficiency follows by the three-pulse word. Conversely, follow a branch where every uncertain operation misses. At most $\lfloor l/3\rfloor$ further certain deliveries can occur. At equality with $m<k$ every safe policy must use a certain delivery next. Thus zero-loss growth from the initial state is impossible at $L\le3k$.

At $L=3k+1$ use a one-pulse attempt whenever there is positive slack $l-3(k-m)_+$ and fewer than k units have arrived. A miss spends one unit of slack. A success saves two slots relative to slow replacement. At zero slack secure the remaining first copy. Once it is secure, try for the second. The all-success prefix of length $2k$ has positive probability. This establishes safe growth without supplying an independent birth flag. It also describes why an irreversible commitment to using only fast pulses would fail the test.

### A bound on any two-copy attempt

Write M for the total collected products. For any allowed duration t, $1+5p_t\le(9/4)^t$. This follows by checking t from one to three. Conditional on an earlier record, the expected multiplier of $6^M$ at this operation is at most that number. Backward induction over time left, including stopping, gives

$$
\Pr(M\ge2k)\le6^{-2k}(9/4)^L.
$$

Put $\alpha=81/256$. This bound is $\alpha^k$ at $3k$ and $U_k=(9/4)\alpha^k$ at $3k+1$.

### Why a gamble at $3k$ cannot have a positive mean gain

Let d be the probability of zero copies and u the probability of two. We show $d\ge u$ even for adaptive decisions. For any increasing terminal payoff in M, maximisation at each duration can use the greatest available chance of delivery. The best future value is nondecreasing in the product count. The physical details of a miss leave the same remaining menu. Control depending on other observed records cannot exceed this backward bound. In particular use terminal payoff $-1,0,1$ for zero, one and two copies. Its expectation is $u-d$.

Pad a shorter budget to $3k$. For a policy starting with only certain three-slot deliveries, condition on the first departure from that schedule before the first copy is secure. A choice to stop early loses. A decision never to depart gives one copy. For the bound we can restrict to maximal probabilities at each duration, so the first departure is a one- or two-slot trial. Conditional on the prefix through its selection, the chance of a miss is at least 0.27. The upper bound $\alpha^k$ on u holds for every such prefix, since each forced success also obeys the multiplier bound.

Track signed slack $z=l+3m-3k$ until completion or failure. After this first miss $z\le-1$. For the rest of the job compare to an auxiliary law with two-slot probability $3/5$ and unchanged one- and three-slot probabilities. Under this law $(6/5)^z$ is a nonnegative supermartingale since
$$
1+p_t[(6/5)^3-1]\le(6/5)^t
$$
for these three auxiliary choices. Stop at the first nonnegative slack or the deadline. The probability of ever reaching nonnegative slack is at most $5/6$. Remaining negative forces failure. If necessary keep the conditional law of the observable details given success or failure the same in the auxiliary comparison.

Under the original probabilities the likelihood ratio of each two-slot outcome to its auxiliary probability is at least $0.27/0.4=27/40$. There are at most $3k/2$ such trials. Thus, conditional on the decision to depart,
$$
d\ge(0.27/6)(27/40)^{3k/2}>\alpha^k\qquad(k\ge6).
$$
The strict inequality holds at six and its ratio increases. For $k=1,\ldots,5$ the [rational recursion](verify.py) gives maximum $u-d=0$ even granting a two-slot delivery probability of 0.73. This proves the claim for all k.

## 4. Indefinite optimum and the price of damage

For a fixed job length and finite control menu, a feedback tree through the job is one gate option. In the absence of a fault a completed job can lose a line with probability d and add a line with probability u. These settings fit [note 63 §§1–3](../Extinction-and-Production-r1/Proofs.md). Changes in the per-use gate entropy are bounded at fixed L. They contribute a finite correction because the expected number of risky uses is finite when $r=\min_{u>0}d/u>0$. A zero-change job has at most the entropy of ordinary routing and produces the same fair single-site law. It can be replaced by ordinary routing and optimised continuation. Given all earlier outcomes there is no better continuation from that state than the best available feedback tree. This also follows using the conditional work shortfall in §3 of that note.

The original fair gamble remains available. Hence $r\le1$. For $0<r\le1$, the score for a final population x is proportional to
$$
\frac{x}{1+r+\cdots+r^{x-1}}
\left[1+f_1+\frac{(f_2-2f_1)(x-1)}{2(K-1)}\right] .
$$
The first factor is nondecreasing and the second strictly increasing. The unique best target is K. Every full optimum leaves probability $1/(1+r+\cdots+r^{K-1})$ of uninterrupted continuation. By §3 this is $1/K$ for $L\le3k$.

For $L\ge3k+1$ a safe job has a positive probability of expansion. Use it on a mixed pair whenever possible and keep the other lines safe. Each nonuniform count gives a mixed encounter within two rounds. The expected time to fill is finite. The apparatus then earns $K+(K/2) f_2$ per round above the common baseline. This is an upper bound in every round. Each succession pair contributes at most two bits beyond ordinary discharge and each work pair at most $f_2$. An empty ring loses this positive excess forever. Hence every rate or volume optimum avoids losing the last line. For existence of a volume optimum use the finite feedback-tree argument of note 63 §3. Here shortfalls from the full-ring bound are nonnegative in each round and their sum has finite mean under the safe expansion rule. Risky decisions in the presence of several surviving lines have not been excluded.

**One failure that can affect all products.** On every job a separate recorded disturbance occurs with probability e, including on unused devices. It is unknown until commitment is over. It spoils all components of an exposed assembly. Its own binary entropy is common. On the active route the actual odds become
$$
r_e=\min\left(1,\ \min_{\pi:u_\pi>0}
\frac{e+(1-e)d_\pi}{(1-e)u_\pi}\right)
$$
for $0<e<1$. The probabilities inside the fraction refer to the undamaged job. Optimisation reduces to maximizing $r u-d$ at a trial ratio r, then updating r to the smaller attained ratio. Each improvement is strict and there are finitely many trees. The first change from the original odds occurs at
$$
e=\frac{J}{1+J},\qquad J=\max(0,\max_\pi(u_\pi-d_\pi)).
$$
Strict improvement requires e below this value. At one extra slot $J\le U_k$, exponentially small. At $e=0.001$ the bound suffices from $k=7$ onward. The exact recursion handles six. Once $L\ge6k$, two copies can be delivered with certainty before damage, giving $r_e=\min(1,e/(1-e))$. A failure that can also destroy an unexposed sole line changes the experiment.

## 5. The exponential time scale

Let $\pi_k$ be the best chance of two copies in one job subject to zero risk of losing the first at $L=3k+1$. Then
$$
\frac{\alpha^k}{3k(3k+1)}\le\pi_k\le U_k .
$$
To see the lower bound, generate a fictitious word of $3k$ quick trials. With exactly $2k$ successes the increments $+2,-1$ sum to $3k$. At least one cyclic shift, starting after a minimum of the prefix sums, has all prefix sums nonnegative. The conditional word is uniform. Thus a fraction at least $1/(3k)$ keep positive slack from the initial unit until the first copy is paid. On these words the safe fast policy can go on to make the second copy. The probability of exactly $2k$ successes at probability $1/4$ is $\alpha^k$ times the corresponding probability at $2/3$. There $2k$ is a mode and its mass is at least $1/(3k+1)$. This argument couples potential trials. It adds no fictitious records to the score.

In a two-site ring any policy ensuring continuation must avoid a positive probability of loss at each lone-line history it reaches. Its conditional chance of adding the spare is at most $\pi_k$. Iterating gives a mean wait at least $1/\pi_k$. Repeating an optimal safe job attains this.

## 6. The finite deadline

Take two places, $L=3k+1$, no disturbance. Write $A=1+f_1$, $B=2+f_2$, $g=B/2-A$. Here $0<g<1$, $B<2.463$, and $B>A+1$. Values are excess bits over all the common idle uses. With t rounds remaining the empty and full states have values 0 and tB. Let $V_t$ denote the best value starting with one. Put $D_t=V_t-tB/2$.

With only the ordinary gates their three alternatives give
$$
D_t=-g+\max\{D_{t-1},0,1+D_{t-1}/2\},\quad D_0=0.
$$
The entries in order are safe, all-or-none and independent. By induction the last wins strictly and $D_t=(2-2g)(1-2^{-t})$. Each step halves the chance of still being at one, with the remaining mass divided equally between full and empty. Survival at n is $(1+2^{-n})/2$.

### Price every assembly

Let $m=t-1$. Relative to ordinary safe routing an assembly has premium
$$
u(mB-V_m-1)-d(V_m+1)-C,
$$
where C is the expected sum of the losses $c(P,t)$ from §2 over the job. A single successor gets a fair routing bit and the other two outcomes forgo it. To maximise the premium, initialise the terminal values at $-(V_m+1),0,mB-V_m-1$ for zero, one and two copies respectively. For each number of slots left and collected units maximise between stopping at this value and the expected next value less the selected word's loss. When two copies are complete, stop. The recursion checks every sign sequence. Detailed product outcomes with the same delivery count admit the same future optimum.

Uniformly over jobs,
$$
C+u+d>0.051 .
$$
Couple to $3k+1$ hypothetical one-pulse trials. On a word with fewer than k hits the actual job either uses a longer word or ends without a copy. A longer word costs at least $2-\log_2 3$. For $k\ge2$ the probability of too few hits is at least $1-(3k+1)/(4k)\ge1/8$ by the bound on the mean. For one it is $(3/4)^4$. This proves the estimate.

Consequently when $n B U_k<0.051$, assembly is worse than safe routing at every remaining horizon, even allowing any continuation with $V_m\ge0$. The independent gate wins in the unconstrained programme. With survival required on every history, ordinary safe routing wins throughout and earns nA. The exact cost of this requirement in bits is
$$
ng+(2-2g)(1-2^{-n}).
$$
As k and n grow together this can be arbitrarily large with survival probability still above one half. Selecting only the surviving outcomes of the independent gate would require an unavailable control.

### The first change

As long as earlier horizons used the old solution, the assembly advantage over independent routing is
$$
(u-d)mB/2-(u+d)(1+D_m)-C-1+D_m/2 .
$$
For $u\le d$ it is negative. Otherwise $u+d<2U_k\le 2U_2<1/2$ for $k\ge2$, so it increases strictly with m. Finding opposite strict signs for the best assembly on adjacent horizons using the old solution certifies the first switch by induction.

[The checker](verify.py) searches numerically, then evaluates both signs with outward bounds. It scales by $2^{96}$, encloses each square root by consecutive grid points, and normalises log arguments to $[1,2]$. With $z=(x-1)/(x+1)$, the odd series for $\ln x$ through power 67 has tail bounded by $2z^{69}/[69(1-z^2)]$. The code uses the same enclosure for $\ln 2$. Each nonzero probability in the entropy calls is within two grid units of the one used, and the derivative of $-p\log_2 p$ has magnitude below 6 throughout these intervals. The allowance of 1000 units per entropy more than covers this error. The delivery kernels also enclose p directly. At the adjacent tests the two-copy terminal payoff is positive, so monotonicity in parts justifies using the matching end of each probability interval. All six switches in [the table](checks.txt) have strict signs.

### Long deadlines

Repeating the best safe attempt until two earns at least
$$
nB-(B+1.5L)/\pi_k.
$$
Each round before filling costs at most $B+1.5L$ relative to the full pair. Every round starting at one earns at most $A+1<B$, since succession has at most two bits beyond the ordinary discharges. If the ring ends empty it has never been full, so
$$
n(B-A-1)\Pr(\text{empty at } n)\le nB-V_n\le (B+1.5L)/\pi_k .
$$
The lower inequality uses expected counts of nonfull rounds. It does not condition the entropy of a gate on a later extinction.

For $n=n(k)\to\infty$, a strict $\limsup n^{1/k}<256/81$ puts the comparison eventually in the independent regime by §3. The survival probability tends to one half. A strict $\liminf n^{1/k}>256/81$ implies survival tending to one by §5 and the last inequality. This argument leaves room for polynomial factors on the boundary.

For fixed k even the **absolute bit cost** of guaranteed continuity goes to zero as n increases. Indeed $nB-V_n$ is nondecreasing and bounded by the last display. With m large any first decision having $d>0$ loses to safe routing, since its premium contains $-dmB$ plus a bounded term. There are only finitely many first-round trees. A first action with $d=u=0$ would increase the deficit by at least $B-A$, impossible eventually. Thus every sufficiently early decision at one is safe and has $u\ge u_{\min}>0$ for this fixed k. Write $V_n^{\rm safe}$ for the optimum requiring survival. Copying the unconstrained first action and then using a safe continuation gives
$$
0\le V_{m+1}-V_{m+1}^{\rm safe}\le(1-u_{\min})(V_m-V_m^{\rm safe}).
$$
This last conclusion is not uniform in the size of the copy.

[Note 65](Price_of_continuity.md) gives a second way to calculate the cost when the apparatus allows full conditional control of the active record tree.
