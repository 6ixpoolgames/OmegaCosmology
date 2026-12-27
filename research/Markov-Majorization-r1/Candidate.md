# Exact asymptotic majorization of finite hidden Markov outputs

*Working proof for publication review · [Checks](checks.txt) · [Reproduce](verify.js) · [Earlier comparison of rates](../Accumulation-r1/Rates.md)*

**Candidate contribution.** A comparison of entropy rates can imply an exact ordering of the entire ranked output distributions at every sufficiently long horizon. The argument below extends the independent-copy result of [Jensen, Proposition 3.7 and Theorem 3.11](https://arxiv.org/pdf/1808.05157#page=10) by constructing two independent block models that bound the actual process in majorization. The proof and priority claim both need independent review. No novelty is assumed for the entropy rate formulas themselves.

## 1. Statement

At each tick a finite-state time-homogeneous hidden Markov source emits one symbol in a finite alphabet and moves to its next hidden state according to a fixed joint kernel given its current state. Allow zero probabilities, arbitrary initial distributions and periodicity. Assume the hidden transition graph is irreducible. The input to the comparison is the law of the **observed word**. Sum probabilities of all hidden paths producing that word. The observer has no access to the path itself.

For a finite probability vector $P$ write $F_P(k)$ for the sum of its $k$ largest entries, extending by zeros. Write $P\prec Q$ when $F_P(k)\le F_Q(k)$ for every $k$. Operationally, with $k$ guesses available for a complete word, the best coverage of $P$ is at most the best coverage of $Q$. This convention puts the more spread law on the left.

Let $A_n,B_n$ be the two output laws through $n$ ticks. Write $H_q(P)=(1-q)^{-1}\log_2\sum_{p_i>0}p_i^q$, with Shannon entropy at one, log support at zero and minus log maximum probability at infinity. Let $h_A(q)=\lim_n H_q(A_n)/n$, and similarly for B. These limits will follow below.

**Proposed theorem.** When $h_B(\infty)>0$,

$$
\boxed{\sup\{r\ge0:A_n\prec B_{\lfloor rn\rfloor}
\text{ for all sufficiently large }n\}
=\min_{0\le q\le\infty}\frac{h_A(q)}{h_B(q)}.}
$$

Every strictly smaller nonnegative rate works. Every strictly larger rate fails for all sufficiently large $n$. No assertion at equality is required. The result is uniform over initial distributions. A common finite output alphabet between the two machines is unnecessary.

In particular if $h_A(q)>h_B(q)$ everywhere on the closed order range, then for every sufficiently long $n$ and **every** guess budget $k$, $F_{A_n}(k)\le F_{B_n}(k)$. No error tolerance or deletion of rare words is allowed. This is a distributional statement. It supplies neither an efficient online conversion nor an ethical preference for a hard-to-guess record.

## 2. Bounding a dependent source by products

Use one source with $d$ hidden states and alphabet size $m$. Let $P_i$ be the length-$L$ visible word law starting from state $i$. All vectors are sorted and padded. Let $D_L$ have cumulative sums $\min_i F_{P_i}(k)$, and $J_L$ the least concave majorant of $\max_i F_{P_i}(k)$ on the integer ranks. The minimum of concave curves is concave. Both curves are increasing from zero to one and so define probability vectors by successive differences. These are the meet and join in the majorization lattice. Define $S_L=U_d\otimes D_L$ with $U_d$ uniform on $d$ labels.

For **every** posterior $\pi$ on the hidden state at the start of the block, the actual visible law $Q=\sum_i\pi_iP_i$ (mixed on the original word labels) satisfies

$$
S_L\prec Q\prec J_L .
$$

For the right inequality, the mass of any $k$ words is at most the largest state-dependent top-$k$ mass. For the left, record the hidden start artificially for this calculation. Then
$U_d\otimes D_L\prec\pi\otimes D_L\prec\bigoplus_i\pi_iP_i\prec Q$.
The first two comparisons use preservation of majorization by tensor products and matched weighted direct sums. The last merges entries with the same visible word. These elementary rules follow by taking the optimal allocation of $k$ guesses across the disjoint groups. Nothing in the experiment has to reveal the starting state.

Condition on each possible visible prefix. The remaining source again starts from some posterior. Induct on blocks, first replacing each conditional suffix by the same bounding tensor power inside the weighted direct sum and then applying the one-block comparison to the prefix. For every $k$ and initial law,

$$
S_L^{\otimes k}\prec P^{(kL)}\prec J_L^{\otimes k}.
$$

This step uses the chain of actual conditional laws. It does not replace an interacting process by independent samples without a bound.

## 3. Both bounds have the same entropy rates

Fix one positive-probability path with specified emissions between each ordered pair of states, including an empty path from a state to itself. Their lengths are at most $D$ and probabilities at least $a>0$. Put $C=m^D$. For $L\ge D$ and all ranks,

$$
F_{P_i}(k)\ge a F_{P_j}(k),\qquad
1-F_{P_i}(k)\ge a[1-F_{P_j}(Ck)].
$$

Indeed following the path from $i$ to $j$ of length $t$ gives a sublaw consisting of a fixed prefix and a length-$(L-t)$ output from $j$. Its best $k$ suffixes cover at least the best $k$ longer words. Conversely any $k$ guesses can cover at most $k$ such suffixes, which admit at most $k m^t$ longer extensions. These bounds still hold when a visible word can arise by other hidden paths.

Put $Z_q(P)=\sum_{p_i>0}p_i^q$. The next bounds give $H_q(S_L)-H_q(J_L)=O_q(1)$ for each fixed $q\ne1$, including the endpoints. In the inequalities below $P_j$ may be chosen to maximise $Z_q(P_j)$.

- For $1<q<\infty$, the partial sums of $D_L$ dominate those of $aP_j$, so $Z_q(D_L)\ge a^q Z_q(P_j)$. The join curve is bounded above by the sum of the state curves, which is concave and majorises their maximum. Thus $Z_q(J_L)\le d^{q-1}\sum_i Z_q(P_i)$ by weak majorization and convexity. The weak majorization step follows by comparing $\sum_i(p_i-t)_+=\max_k(F_P(k)-kt)$ and integrating against $q(q-1)t^{q-2}$. At infinity use the same partial sums at rank one.
- For $0<q<1$, each increment of the meet curve is at most the increment of a state curve attaining the minimum at the **previous** rank. Hence $Z_q(D_L)\le\sum_i Z_q(P_i)$. The join curve is bounded above by $1-a+aF_{P_j}(Ck)$ for $k\ge1$, with value zero at rank zero. This is a concave majorant by the second path inequality. Its vector groups the sorted $P_j$ into successive groups of $C$, multiplies by $a$ and adds $1-a$ to the first entry. Concavity gives $Z_q(J_L)\ge a^q C^{q-1}Z_q(P_j)$. At zero the join has support at least $|\operatorname{supp}P_j|/C$ and the meet has at most the largest state support.

Passing from $D_L$ to $S_L$ adds $\log_2 d$ bits. All constants may depend on the source and order. A separate argument at one avoids a spurious singularity.

Start the hidden chain in its stationary distribution $\pi^*$, positive on every state. The visible process is stationary ergodic as a factor of the stationary chain of transitions marked with emissions. Irreducibility suffices even for a periodic chain. By [Shannon–McMillan–Breiman](https://www.stat.berkeley.edu/users/aldous/205B/chewi_notes.pdf#page=82), its top-$k$ mass tends to zero at $k=\lfloor2^{L(h-\epsilon)}\rfloor$ and to one at $k=\lceil2^{L(h+\epsilon)}\rceil$, where $h$ is the Shannon entropy rate. To see this, take the typical interval with tolerance $\epsilon/2$. Any first set covers vanishing typical mass. The second budget can fit the whole typical set.

Every $P_i$ is bounded as a measure by the stationary word law divided by $\pi_i^*$. Thus the same claims hold for each $P_i$, using the complement of the stationary typical set for the second bound. The join's small-budget mass vanishes since $F_{J_L}\le\sum_iF_{P_i}$. The meet has mass tending to one at the larger budget. For the join, after rank $k$ the atom size is at most $1/(k+1)$, giving Shannon rate at least $h-\epsilon$ when this is positive. For the meet, separating the first $k$ entries from its tail of mass $u$ gives entropy at most $1+\log_2 k+u L\log_2 m$ at the larger budget. This proves the two Shannon rates agree as $\epsilon\downarrow0$.

For any fixed $L$ and any initial law, truncating to whole blocks and extending to the next whole block gives, for each $q$,

$$
\frac{H_q(J_L)}{L}
\le\liminf_n\frac{H_q(P^{(n)})}{n}
\le\limsup_n\frac{H_q(P^{(n)})}{n}
\le\frac{H_q(S_L)}{L}.
$$

Prefix truncation merges outcomes. The gap between the outside terms tends to zero for each $q$. Hence the limit $h(q)$ exists independently of the initial law. It is the supremum of the continuous lower bounds and the infimum of the continuous upper bounds, so it is continuous including the endpoints. Both sequences of outside bounds are nonincreasing in **order** and converge pointwise to this continuous function. A finite grid in $q/(1+q)$ and monotonicity therefore give uniform convergence. This argument does not require monotonicity in block length.

## 4. From independent blocks to arbitrary horizons

Choose $0\le r<\min_q h_A(q)/h_B(q)$. Take positive integers $u,v$ such that $r<v/u$ is still below the minimum. By uniform convergence take a fixed $L$ large enough that
$u H_q(J_{A,L})>v H_q(S_{B,L})$ for all orders, including both endpoints. The target block has positive min-entropy. Apply [Jensen, Proposition 3.7](https://arxiv.org/pdf/1808.05157#page=10) to the **fixed pair** $J_{A,L}^{\otimes u}$ and $S_{B,L}^{\otimes v}$. For all large $k$ the first $k$-fold product is majorized by the second.

For $k=\lfloor n/(uL)\rfloor$ one has $vkL\ge\lfloor rn\rfloor$ eventually. Therefore

$$
A_n\prec A_{ukL}\prec J_{A,L}^{\otimes uk}
\prec S_{B,L}^{\otimes vk}\prec B_{vkL}\prec B_{\lfloor rn\rfloor}.
$$

In the reverse direction majorization orders each Rényi entropy, so any strict violation of a limiting rate inequality precludes the comparison for all large $n$. This proves the stated supremum.

The target qualification is explicit. If some state admits two possible visible words of equal length, all states do at one common length by irreducibility and extension. At that length the maximum atom is bounded by a constant below one for every posterior. Iteration gives positive min-entropy rate. Otherwise the only randomness in the full output can come from which of at most $d$ deterministic streams was chosen initially. The ratio formula excludes such targets.

## 5. Failure without return paths

Draw and retain a common fair four-way ticket. Give the [permanent regimes of Study 26](../Accumulation-r1/Rates.md) one additional fair trial per tick on both sides. The numbers of independent fair trials produced per tick are now $a=(2,2,2,17)$ and $b=(1,7,7,7)$. Hidden states never communicate after the draw.

The ratio of fixed-order rates is $17/7$ below one, $23/22$ at one and $2$ above one. Its minimum is $23/22$. Yet the exact supremal majorization rate is **$2/7$**.

For $m=\lfloor rn\rfloor$ with $r\le2/7$, each A sector has at least as many equiprobable strings as the corresponding B sector. For $r>2/7$, set $K=3\cdot 2^{2n}$. This many guesses cover at least $3/4$ of A, but at most $1/4+K/(4\cdot 2^{7m})$ of B. The latter tends to $1/4$. Thus the ordering fails even at equal horizons. In the ratio comparison the ticket may be a common recorded initial label, or encoded alongside the first emission with a finite alphabet.

More generally, for the same positive ticket weights and two lists of permanent uniform production rates $a_i,b_i>0$ sorted in corresponding increasing order, this threshold is $\min_i a_i/b_i$ when $a_i,b_i$ are integer trial counts. Matching sectors gives sufficiency. For any violating index $i$, the sum of the sizes of A's first $i$ sectors is at most $i\,2^{na_i}$. That many guesses cover their entire weight but only vanishing additional mass in B beyond the first $i-1$ sectors. The positive weight of ticket $i$ separates them.

## 6. Publication boundary

The independent-copy comparison is Jensen's theorem. Related work includes [fixed-order Markov rates](https://ieeexplore.ieee.org/document/923736/), [hidden Markov rates under positivity assumptions](https://hub.hku.hk/handle/10722/247843), [integer-order formulas](https://arxiv.org/abs/1709.09699) and [large-sample Blackwell comparison](https://arxiv.org/abs/1906.02838).

[Feng and Lau, Theorem 3.3](https://arxiv.org/pdf/math/0205028#page=13) is particularly close on rates. Write $M_y$ for the nonnegative transition matrix marked by emission $y$. With stationary initial vector $\pi^*$, the probability $\pi^*M_{y_1}\cdots M_{y_L}\mathbf 1$ lies between the minimum and maximum stationary weights times the sum of entries of that product. On the full alphabet shift, irreducibility gives the required positivity of a finite sum of powers of $\sum_y M_y$. Their matrix pressure therefore bears directly on the finite-positive-order growth rates of the stationary word sums. The claim to investigate is the transfer to an **exact eventual comparison of all ranks** of dependent output laws, including hidden observations and arbitrary initial distributions.

A targeted search cannot settle priority. The [tests](checks.txt) examine finite products, ties, forbidden transitions and the permanent-sector example. They do not certify the proof. The result says nothing by itself about the moral value of uncertainty, arbitrary quantum interference or the costs of constructing a physical controller.
