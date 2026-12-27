# What breaks the advantage of concentration?

*Omega Cosmology · research note 48 · 15 December 2026 · Quantum Omega, infinite play and the physical cost of concentration*

**Spreading the work wins when doubling the input buys less than twice the additional breadth.** An arbitrarily small constant shortfall per round eventually covers any fixed head start. Neither interaction nor the existence of a common present forces this. A finite set of physical ways to make distinguishable records can force it, even for particles that never interact with one another.

## 1. Which things share what?

Start before a recorded fair draw. Both policies have identical equipment and the same initial store, enough for two units of work on either outcome.

| Policy | Heads | Tails |
|---|---:|---:|
| Spread | 1 unit | 1 unit |
| Concentrate | 2 units | 0 units |

Both spend one unit in expectation. No energy passes between histories. Include what happens to unused stores, their opportunities and the apparatus on both outcomes. The initial draw counts once on each side. Without such a common record the additional entropy of deciding when to concentrate must also be included.

Let $F(x)$ be the joint conditional breadth in bits of the subsequent record for input $x$, with everything else matched. In Book I's notation these bits measure $H=\log_2 L$. Doubling the bits squares the effective count $L$. Subtract the breadth generated anyway by putting $G(x)=F(x)-F(0)$. Then

$$
H_{\rm spread}-H_{\rm concentrated}
=G(1)-\tfrac12G(2).
$$

More generally the comparison against activity on a fraction $s$ of histories at input $x/s$ is $G(x)-sG(x/s)$. This assumes the same production law in the selected histories. If the selection is informative about where work can be done most effectively, use the actual conditional laws. The comparison here isolates concentration. Additional feasible allocations can beat both entries.

If the spread policy buys 100 fresh bits per second and the active branch of the concentrated policy buys 199, the two averages are 100 and 99.5. The difference is half a bit per second. A fixed ten-bit deficit is recovered after twenty seconds and beaten thereafter. A one-off shortfall or a sequence with finite sum need not cover the initial deficit.

In the [present-frame terminology](../Quantum-Omega-r2/Frame.md), the policies start at one physical cut. After the draw, two producers *within the heads history* may compete for the same places to make records. The tails history supplies neither power nor extra places to heads. No global simultaneity convention or cross-history interaction is required.

## 2. Even information transfer can leave the total unchanged

Let $X$ be a fair bit and $Y$ an independent bit with chance $u$ of one. The operation $(X,Y)\mapsto(X,X\oplus Y)$ makes the second output depend on the first. Holding $Y$ fixed and changing $X$ always changes the second output. The operation is invertible, so joint breadth stays $1+h_2(u)$ bits.

At $u=1/2$ the outputs are independent. At $u=1/4$ they share 0.188722 bits of information on every use. The second output has gained exactly as much marginal entropy as the two outputs now share. Even statistically detectable information transfer every round has produced **zero deficit**.

For two new records $A,B$ conditional on a common past $W$, their joint contribution is $H(A\mid W)+H(B\mid W)-I(A;B\mid W)$. A positive overlap is a loss against two independent alternatives only to the extent that marginal gains and other records fail to compensate for it. Make the same calculation for every subsequent effect. [Note 46](../When-Play-Ends-r1/When_play_ends.md) held the two marginal capacities fixed and excluded other new records in its double gate. That is why an arbitrarily small positive dependence decided that example.

## 3. A deficit derived directly from quantum distinguishability

Give a source a single spatial and temporal wave packet and its two polarisation modes. One photon permits two orthogonal occupation records, horizontal or vertical. With two identical photons the complete occupation basis is

$$
|2,0\rangle,\quad |1,1\rangle,\quad |0,2\rangle .
$$

Exchanging which identical photon was horizontal supplies no fourth state. This is the familiar [two-photon polarisation qutrit](https://arxiv.org/pdf/0905.3214#page=1). A three-dimensional space admits at most three perfectly distinguishable records. An arbitrary joint encoding, including coherent superpositions, cannot raise that number.

With one photon on every history the maximum is one bit. With two in the same packet on half the histories and vacuum otherwise, the conditional average is at most $\tfrac12\log_2 3=0.792481$ bits. The shortfall is **0.207519 bits per use**. The three outcomes need not involve any interaction between the photons.

This counts new occupation records prepared directly on the field. If two independent messages already exist in different sources, sending them into a common output cannot erase their earlier distinction from the complete history. A retained source label, a reflected mode, an auxiliary memory or another accessible system can carry the missing information. It must be included. If two distinguishable packet slots can each carry one photon, the four polarisation words are available and this particular loss disappears.

### General mode count

For $n$ identical photons in $M$ degenerate modes the nonnegative occupation numbers sum to $n$. The exact bits available from a fully usable orthogonal alphabet are

$$
C_M(n)=\log_2 {n+M-1\choose n},\qquad
C_M(n)-C_M(n-1)=\log_2(1+(M-1)/n).
$$

The second expression decreases strictly for $M>1$. It follows that, for every integer $n\ge1$,

$$
C_M(n)\le n\log_2 M-(n-1)d_M,\quad
d_M=2C_M(1)-C_M(2)=\log_2\frac{2M}{M+1}>0 .
$$

If the number of emitters $Z$ is determined by the earlier record, $\mathbb E Z=1$ and $\Pr(Z>0)=s$, expected capacity is at most $\log_2 M-d_M(1-s)$. This follows from $\mathbb E(Z-1)_+=1-s$. For concentration into $k$ emitters on $1/k$ of histories, $C_M(k)/k$ tends to zero at fixed $M$.

## 4. Install the physical channel in the game

Keep the entire [finite ring](../When-Play-Ends-r1/When_play_ends.md) with independent double gates. After each generation of work provide one excitation per active line at the start of that generation. They write to a common bank of $M\ge2$ equal-frequency modes for that round. The bank is then sealed and a new bank provided next round. Assume the single-line programme can use all $M$ alternatives uniformly. The resulting record can control later deterministic operations. All previous records, including which lines were active, remain counted. Supplies for the largest branch are present on every history. Unused excitations stay in a determined state with no other use in this apparatus.

This is an explicit interface. One can place the finite ring and bank in a laboratory, allow enough time for the most distant station, and use a number-preserving rotation within each total-excitation sector followed by an occupation readout. The donor states given the active set are fixed. No unknown independent messages are reset. All programmes get the same time, excitation stores and readout equipment. The choice of a common bank is a physical restriction. The diminishing return within it has been derived.

Let $s_t$ be the probability of at least one active line at the start of round $t$. Single-line routing achieves $1+\log_2 M$ bits per round. For the whole competing programme, even allowing earlier answers to influence later gates,

$$
H_\pi(N)\le N(1+\log_2 M)+B_N-d_M\sum_{t=1}^N(1-s_t),
$$

where $B_N$ is the extra branching entropy in note 46. Its hard capacity implies $B_N=O_K(\log N)$ even with continuously adjustable gate probabilities. The new term is a bound on actual *additional* record capacity given the previous record. It uses no fitted correlation.

Consequently, writing $s=\lim s_t$,

$$
\boxed{\liminf_{N\to\infty}
\frac{H_{\rm single}(N)-H_\pi(N)}{N}
\ge d_M(1-s).}
$$

Every programme admitting permanent closure with positive probability loses at a positive rate. A competitor within $\epsilon$ bits per round of optimum must satisfy $s\ge1-\epsilon/d_M$. With two modes, $d_M=0.4150375\ldots$ bits. In the two-position device the policy using independent occupation draws whenever possible first falls behind at round 12. For this finite-alphabet experiment uniform words attain the entropy ceilings for every number of emitters.

The effect survives even granting the rival a redesign inside the specified modes. It can fail if the rival opens new modes or uses the dormant supplies for other work. Sections 5–7 examine those qualifications.

For reproducibility, set $K=M=2$ and $d=d_2$. The probability of starting round $t$ with one line is $2^{1-t}$. Otherwise zero and two lines are equally likely. The independent programme therefore leads by

$$
(2+d)(1-2^{-N})-Nd/2.
$$

At round 11 the lead is 0.1312 bits. At round 12 it is $-0.0758$. At a finite horizon the early lead matters.

## 5. Let the surviving lines store their energy

Change the apparatus. Keep $M$ new equal-frequency modes per round, but allow joint use of the banks across dates. A line can save excitations, vary the number emitted and choose a collective code. Require that the additional record given the gate results be distinguishable in the banks themselves. Extra memory carrying an independent record would extend the apparatus.

For $D$ modes with mean total excitation at most $a$, the maximum record entropy in bits is bounded by

$$
Dg(a/D),\qquad g(x)=(1+x)\log_2(1+x)-x\log_2 x,\quad g(0)=0 .
$$

Compare the joint state with the product of geometric thermal states of mean $a/D$. Nonnegative relative entropy gives the bound, including for entangled states. An orthogonal ensemble has entropy at least the Shannon entropy of its labels. This is the [Gibbs maximum for oscillators](https://arxiv.org/pdf/1507.07775#page=7). The bound concerns distinguishable records. A measurement device supplying extra random outcomes has to be counted separately.

Count the gate results first by the chain rule. Even if earlier bank outcomes control later settings, averaging over those outcomes given the earlier gates leaves the same gate family with parameter $\bar q=\mathbb E(q\mid\text{earlier gates})$. The expected sum of these parameters is at most $K-1$ by the squared population identity in note 46. Thus the marginal gate entropy is at most $N+O_K(\log N)$.

Fix an earlier round $m$. The gate record determines whether a line remains at its start.

* On histories already closed, at most $Km$ excitations could have accrued. Even spread across all $MN$ modes, these yield at most $MN g(Km/(MN))=O_{K,m,M}(\log N)$ bits.
* On the remaining fraction $s_m$, conditional mean supply through round $N$ is at most $N/s_m$, since the overall mean supply is $N$. By concavity their probability-weighted contribution is at most $s_m MN g(1/(Ms_m))$. This bound favours the concentrated policy by relaxing the individual supply constraints.

First let $N$ grow for fixed $m$, then let $m$ grow. For permanent survival probability $s$ this gives

$$
\boxed{\limsup_{N\to\infty}\frac{H_\pi(N)}N
\le 1+sM g(1/(Ms)).}
$$

The bank term increases strictly with $s$. Its derivative is $M\log_2(1+1/(Ms))$. It tends to zero as $s$ tends to zero. Arbitrarily rare survival requires a family with growing $K$ since $s\ge1/K$ in any one ring.

A continuing line can approach the $s=1$ bound. Collect $b$ excitations and choose uniformly among the occupation words on the $Mb$ available modes. By Stirling's formula,

$$
\frac1b\log_2 {Mb+b-1\choose b}\longrightarrow M g(1/M).
$$

For any given $s<1$ a sufficiently large **fixed** block suffices. With growing storage, one schedule of successive lengths $1,2,3,\ldots$ reaches the limit, because the unfinished block is a vanishing fraction of elapsed rounds. This is an ideal rate per round. A physical timing claim requires an encoder, storage and readout that meet the same deadlines and costs. For an actual installation compare an achieved continuing rate with the rival's ceiling.

## 6. Remove the frequency restriction

For an ideal lossless line of duration $T$ take $r$ independent travelling families with frequencies $\omega_j=2\pi j/T$ for $j\ge1$. Use energy above vacuum. For inverse energy $\beta>0$ the partition function obeys

$$
\ln Z=r\sum_{\ell\ge1}\frac{1}{\ell(e^{2\pi\hbar\beta\ell/T}-1)}
\le \frac{r\pi T}{12\hbar\beta}.
$$

Minimising $(\beta E+\ln Z)/\ln 2$ gives the bound in bits

$$
C(E,T,r)=\frac{1}{\ln 2}\sqrt{\frac{r\pi E T}{3\hbar}}.
$$

This recovers the [ideal broadband bosonic capacity](https://arxiv.org/pdf/quant-ph/0307098#page=3). It is tight to leading order even for a hard energy limit at fixed $r$ and large $ET/\hbar$. In one family the occupation words at integer level $n=\lfloor ET/(2\pi\hbar)\rfloor$ number exactly the partitions of $n$. Their natural logarithm is asymptotic to $\pi\sqrt{2n/3}$ by the [Hardy–Ramanujan formula](https://www.math.uwaterloo.ca/~dmjackso/CO630/ptnform1.pdf#page=1). Divide the energy equally across families to obtain the stated leading coefficient.

A fraction $s$ of histories with conditional mean energy at most $E/s$ can contribute at most

$$
s C(E/s,T,r)=\sqrt{s}\,C(E,T,r).
$$

One per cent of histories can supply at most ten per cent of the ideal line's full leading capacity at the same mean power. At fixed positive mean power the earlier closure argument still works. A bounded store left by round $m$ gives only $O_m(\sqrt T)$ bits over duration $T$.

The exponent depends on geometry. In the [three-dimensional field model of note 16](../Physical-Return-r1/Physical_return.md), a bound $\ln Z\le A V/\beta^3$ gives a weighted ceiling proportional to $(sV)^{1/4}E^{3/4}$. It gives a fraction $s^{1/4}$ of leading capacity where the thermodynamic estimate is tight. The volume and line examples have different spectra.

### What would restore the missing breadth?

Let the continuing line have $r_0$ families and the live histories have at most $r_{\max}$. Their ratio to the continuing capacity is bounded by $\sqrt{s r_{\max}/r_0}$. Matching a continuing policy achieving a fraction $\eta$ of its capacity requires

$$
s\ge\eta^2 r_0/r_{\max}.
$$

At full efficiency and one per cent survival, the survivors would need a hundred times as many independent families at a hundred times the power. This condition also applies to the conditional average family count by Cauchy–Schwarz when the layout is already known. Count any fresh layout choices separately.

There is a simple equality case. Provide $k$ distinguishable slots on every history. Use one in every history or all $k$ on fraction $1/k$, one photon per used slot. The polarisation contribution is one bit either way. All hardware comes from the same initial hand. Whether the unused slots could have been used by a better policy is a separate optimisation question.

## 7. Can we dispense with the transmitter altogether?

There is a version for a bounded spacetime region. It controls what a very rare collection of histories can contribute even when we have specified no preferred channel. The price is a hypothesis about the local quantum field theory called **nuclearity**. It bounds how many different states can be made locally at limited energy. The following estimate is a deduction from that hypothesis.

Let $O$ be the region, $\Omega$ the vacuum, $\mathcal H\ge0$ the energy operator, and $\mathcal A(O)$ the algebra of observables there. Take a finite family of local history operators $A_i$ with

$$
\sum_i A_i^\dagger A_i\le I,\qquad
A_i\Omega=\sqrt{p_i}\,v_i,\qquad
\langle v_i,v_j\rangle=\delta_{ij}.
$$

Discard zero weights. For an exhaustive sequence of local projective measurements, summing backwards gives equality in the first condition. The final orthogonality is an additional requirement on the records. For any subset $S$ of positive weight write $s=\sum_{i\in S}p_i$, $E_i=\langle v_i,\mathcal H v_i\rangle$ and $E_S=\sum_{i\in S}p_i E_i$.

Assume for every $\beta>0$ the map $\Xi(A)=e^{-\beta\mathcal H}A\Omega$ has a decomposition $\sum_j f_j(A)y_j$ with bounded linear functionals $f_j$ and vectors $y_j$, with $\sum_j\|f_j\|\|y_j\|$ finite. Write $\nu(O,\beta)$ for the infimum of this sum. See [Fewster, equations 10–11](https://arxiv.org/pdf/1601.06936#page=5).

**Claim.** The weighted entropy of the labels inside $S$ satisfies

$$
\boxed{sH(i\mid i\in S)\le
\frac{2\beta E_S+2s\ln\nu(O,\beta)+s\ln(1/s)}{\ln 2}.}
$$

For the proof, $\|\sum_i c_i A_i\|\le\|c\|_2$ follows by applying the operators to a unit vector and using Cauchy–Schwarz. Thus $\sum_i |f_j(A_i)|^2\le\|f_j\|^2$. Spectral Jensen, followed by the decomposition, Cauchy–Schwarz and orthogonality, gives

$$
\sum_{i\in S}\sqrt{p_i}e^{-\beta E_i}
\le\sum_{i\in S}\langle v_i,\Xi(A_i)\rangle
\le\sum_j\|f_j\|\|y_j\|.
$$

Take the infimum on the right. On the left apply Jensen to the exponential with weights $p_i/s$ and exponents $-\beta E_i-\tfrac12\ln p_i$. Taking natural logs and rearranging gives the claim.

**Consequence.** In a fixed region with bounded mean energy the contribution from an arbitrarily rare set tends uniformly to zero. First take $s\to0$ at fixed $\beta$, then $\beta\downarrow0$. The selection flag contributes at most $h_2(s)$ further bits. No independence, separate particle labels or fixed number of transmitters entered this argument. A fixed, normalised local preparation $B\Omega$ with bounded $B$ works as well, by replacing $\nu$ with $\|B\|\nu$ for a region containing the preparation.

There is a scaling version. Suppose a feasible benchmark produces $B_T\to\infty$ bits in regions $O_T$, the rival's mean energy is $O(B_T)$ in fixed units and $\ln\nu(O_T,\beta)=O_\beta(B_T)$ for each fixed positive $\beta$. Divide the bound by $B_T$ and take the same limits along $s_T\to0$. The rival can obtain only $o(B_T)$ bits from its rare set. For a finite collection of massive free scalar fields, [Fewster's equation 22](https://arxiv.org/pdf/1601.06936#page=8) supplies the required index scaling for a benchmark proportional to the base volume of a growing causal diamond. The existence and costs of such a benchmark are separate physical questions.

### What this establishes for Omega

The first example gives an exact loss at **any** positive risk of closure in a defined device. The local field argument rules out compensating for vanishing probability by generating an arbitrarily rich record in a fixed region at bounded mean energy. It does not establish strict loss at every nonzero risk. In a growing region it needs the scaling conditions just given. None of these calculations bounds the entire history of our universe.

The operational test is to include every place where additional distinctions can arise. The closed histories may remain productive through the substrate, the survivors may develop new channels, and all those changes can affect later production. A local deficit decides the whole comparison only if it outweighs those other differences over the available horizon. A bound on distinguishable records alone also leaves open how much power those records have to change later options. No separate preference for survival has been used.

[Verification code](verify.py) and [results](checks.txt) cover the reversible gate, the round of reversal, finite mode counts, pooled blocks, broadband partition counts and finite diagonal examples of the last inequality. They check the calculations in those examples. The field-theory argument relies on the stated analytic assumptions.
