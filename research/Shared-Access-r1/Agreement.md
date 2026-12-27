# How a network selects a Hill order for agreement

26 December 2026 · Research note for review · [Finite checks](verify.mjs) · [Earlier cut problem](../Network-Orders-r1/Cuts.md) · [Generated breadth](../Network-Orders-r1/Production.md)

**If each source supplies only a pair of observers, the network can determine which Hill number governs the probability of a common record.** On a triangle the exact-law order is 2/3. Remove one of the pair sources and the order is 1/2. Allow a fixed nonzero distributional error below one and the exponential rate uses Shannon in both cases. This concerns agreement before a deadline. It gives no ethical priority to agreement.

## The motivation and the change of problem

[Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md) and [Arithmetic tensor geometry, §1.1](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) assign geometric costs to shared indices. A bit spanning a unit equilateral triangle has price 3/2. The sites' positions can be auxiliary. This number is not a universal cost in joules, messages or trials. In the exact tensor restriction problem, changing nonzero coefficients on a diagonal by a local invertible rescaling preserves convertibility. Probabilities require additional structure.

Here the records are classical, even when the sources are quantum. The decisive prior result is the [quantum Finner inequality of Renou et al., Theorem 2, equation (5)](https://arxiv.org/pdf/1901.08287#page=3). The exponent, construction and smoothing argument below are a synthesis for this problem. Novelty has not been established. The argument uses no arithmetic approximation theorem.

## What counts as success

A fixed finite simple graph G has at least two vertices and no isolated vertices. Each edge independently supplies a pair of systems to its endpoints. In a classical implementation both endpoints may receive the same random variable. In a quantum implementation each edge may distribute an arbitrary finite-dimensional bipartite state. The overall input is a product across edges. There is no private shared seed across the network beyond these sources. Deterministic design conventions and independent local randomness are free.

Each vertex makes a local decision on all systems it has received, with no communication before commitment. Its output is a word of length n over a fixed finite alphabet, or a failure symbol. Success occurs exactly when all outputs are the same word. All failures count in the denominator. A later comparison may detect success. The observers need not know locally that they succeeded. Agreement is not recovery of an independently specified external truth.

For a target law p of one letter, require the common word conditional on success to have exactly the independent product law $p^{\otimes n}$. Maximize the unconditional probability of success, denoted in supremum form by $s_n(p)$. Both the source dimensions and the local maps may depend on n. No resource budget beyond the graph, independence and deadline is imposed. The construction needs only linearly many source bits per edge as a function of n, with arbitrary finite local processing. It does not bound runtime, precision cost or time to verify agreement.

## The exact exponent

Let A be the fractional edge cover number. Buy each edge with nonnegative weight $x_e$ and require weight at least one incident on every vertex. Equivalently, by finite linear programming duality,

$$
 A=\min_x\{\sum_e x_e:\ \sum_{e\ni v}x_e\ge1\ \forall v,\ x_e\ge0\}
  =\max_\eta\{\sum_v\eta_v:\ \eta_u+\eta_v\le1\ \forall uv\in E,\ \eta_v\ge0\}.
$$

For at least three vertices $A\ge |V|/2>1$. With $q=1/A$, $H_q(p)=\log_2 D_q(p)$ and $D_q(p)=(\sum_jp_j^q)^{1/(1-q)}$, the claim is

$$
\boxed{\displaystyle
\lim_{n\to\infty}-\frac1n\log_2 s_n(p)
=(A-1)H_{1/A}(p).
}
$$

Both classical and quantum sources give this rate. The bound allows finite-size differences. For two vertices A is one and a common source can distribute the desired word with certainty.

### Converse

For any successful-label law r, let $m_v(w)$ be the unconditional probability that vertex v outputs word w. If the total probability of agreement is s, quantum Finner with optimal dual weights gives

$$
s r(w)\le\prod_v m_v(w)^{\eta_v}.
$$

Raise both sides to q and sum. The exponents $q\eta_v$ sum to one, so Hölder gives

$$
s^q\sum_w r(w)^q\le
\prod_{v:\eta_v>0}\Big(\sum_w m_v(w)\Big)^{q\eta_v}\le 1.
$$

Consequently $s\le D_q(r)^{-(A-1)}$. For $r=p^{\otimes n}$ the upper bound is $B_n=(\sum_jp_j^q)^{-An}$. This is where the order enters. The power that normalizes the optimal dual weights is the reciprocal cost of the cover.

### A finite equality case

If a set of A edges covers all vertices, the bound is exact for every finite target law r. Each chosen edge independently draws one word from the tilted law $r(w)^{1/A}/\sum_z r(z)^{1/A}$. Each vertex reports the common value of its chosen incident edges if they all agree, and failure otherwise. Agreement on w requires exactly A draws of w. Multiplying the A probabilities gives $r(w)(\sum_z r(z)^{1/A})^{-A}$. This includes the three-site path. An integral value of A alone need not imply a cover of A actual edges.

### A classical protocol for M uniform labels

Choose a rational optimal cover. Clear a fixed denominator k so that edge e carries $\ell_e=kx_e$ integer coordinates. There are $d=kA$ coordinates in total and each vertex sees at least k. Assign the coordinates distinct positive integer evaluation points from 1 through d.

Let $L=\lceil M^{1/k}\rceil$. Inject the M labels into k-tuples of integers from 0 through $L-1$. Use a tuple as the coefficients of a polynomial of degree less than k. Its values at the d evaluation points are all in $[0,CL)$ for a fixed integer $C=\sum_{i=0}^{k-1}d^i$. Each edge independently draws each of its coordinates uniformly from those CL integers and gives the values to both endpoints. No source knows a target label.

From any k of its coordinates a vertex can interpolate one polynomial. It checks the entire local list against that polynomial and checks its coefficients against the assigned label set. Any failed check yields failure. A given label is output everywhere if and only if all d coordinates equal its prescribed evaluations. Necessity follows because every coordinate is checked at its endpoints. Sufficiency follows by interpolation. Thus every label has the same unconditional agreement probability

$$
(CL)^{-d}\ \ge\ c_G M^{-A},\qquad c_G=(2C)^{-d}>0.
$$

The constants depend only on G. Costly local tables or computation are allowed. This step is an existence argument.

### Biased labels and the matching lower bound

Partition positive-probability words into T empirical types, where $T\le(n+1)^{|\mathrm{supp}(p)|}$. Type t contains $M_t$ words of equal individual mass $u_t$. Every edge independently guesses a type uniformly at random and runs its part of that type's uniform protocol. Each vertex checks that its incident type flags agree, then decodes a word of that type. Agreement on a word requires every edge to have guessed its type, including in disconnected components, because the word itself determines the type.

Before an extra local acceptance test, word w of type t therefore has agreement probability at least $c_GT^{-|E|} M_t^{-A}$. But

$$
\sum_w p^{\otimes n}(w)^q \ge M_t u_t^q
\quad\Longrightarrow\quad B_n u_t \le M_t^{-A}.
$$

One preassigned vertex independently discards its decoded word with a word-dependent probability chosen so that the remaining probability of unanimous output w is exactly $c_GT^{-|E|} B_n u_t$. It can do so because it knows w and the design probabilities. It needs no information about the other outputs. Replacing an output with failure never manufactures a new success. Hence

$$
c_GT^{-|E|}B_n\le s_n(p)\le B_n .
$$

The gap in log probability is at most logarithmic in n. This proves the rate without assuming uniform target probabilities. In the quantum case independent classical edge variables can be realized by diagonal bipartite states, so the same construction is available.

## What changes if accuracy is finite?

Require total variation distance at most $\varepsilon$ between the conditional output law and $p^{\otimes n}$, with any fixed $0<\varepsilon<1$. The optimal exponent is now $(A-1)H_1(p)$.

Write $H=H_1(p)$. For fixed $\delta>0$, the usual typical set U consists of words with masses between $2^{-n(H+\delta)}$ and $2^{-n(H-\delta)}$. Its probability tends to one by the law of large numbers. Any admissible conditional law r has overlap $\sum_{w\in U}\min(r(w),p^{\otimes n}(w))\ge1-\varepsilon-o(1)$. Each positive term is at most $2^{-n(H-\delta)}$. Since $q<1$, the sum of their qth powers is at least $(1-\varepsilon-o(1))2^{n(1-q)(H-\delta)}$. Apply the converse and let $\delta$ go to zero.

Conversely use the uniform construction on U, which has at most $2^{n(H+\delta)}$ members. Thin at one vertex to the product law conditioned on U. Its largest word mass is at most $2^{-n(H-\delta)}/P(U)$. The resulting success probability is at least $c_G P(U)2^{-n[(A-1)H+(A+1)\delta]}$. The error tends to zero. Taking $\delta$ arbitrarily small proves the matching rate. This also allows a suitable vanishing error schedule. A prescribed exponentially small error would be a different problem.

## A concrete comparison from a common present

Give each pair of three sites two private fair bits shared between the pair. Both designs start with all six bits. In one design the sites ignore the AC link. In the other they use one bit from each pair. The unused bits remain in the world. No signals are sent during the decision interval.

- **Path.** A and C output their respective independent two-bit labels, B repeats A's. Agreement has probability 1/4. A and C are independent, and the cover has cost 2. This achieves the bound for a uniform four-label target.
- **Triangle.** Write the edge bits as x, y, z. Each vertex knows two. Infer the third by assuming even parity and output the completed three-bit string. The sites agree exactly when the three actual bits have even parity. There are four equally likely successful labels and success probability 1/2. The cover has cost 3/2, achieved by half a unit on each edge. The bound is tight here as well.

The triangle doubles the probability of common access with the same conditional label count. This example does not distinguish Hill orders because its target is uniform. A biased source does. The next table uses p = (0.8, 0.2). Entries in the last two columns are decay exponents in bits per letter.

| Available links | A | Exact order | Exact law | Fixed positive error |
|---|---:|---:|---:|---:|
| AB, BC | 2 | 1/2 | 0.847997 | 0.721928 |
| AB, BC, CA | 3/2 | 2/3 | 0.401338 | 0.360964 |

## What it buys Omega

For the same six-bit present, keep all source records. If a later device writes b fresh independent fair bits exactly on successful agreement, the increase in whole-record Shannon entropy is $b/4$ versus $b/2$. Without the device, all outputs in the example are deterministic given the original records, so both histories have six bits. For other orders the same [production calculation](../Network-Orders-r1/Production.md) gives $\log_2(1-s+s2^{(1-q)b})/(1-q)$ on these uniform source histories. The order used to score the whole record is a separate question from the order that bounds agreement.

This is a confluence problem. The previous [cut result](../Network-Orders-r1/Cuts.md) asked receivers to recover a source through a directed network. Here no common record exists at the start. The task is to produce one from initially independent links before communication. Access depends both on which links are available and how precisely the distribution must survive. All mutually consistent records can agree on a falsehood. Nothing here derives the value of truth, identifies joint agreement with agency, or improves the Access Lab interval by itself.
