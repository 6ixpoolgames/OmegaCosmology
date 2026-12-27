# Can the gain belong to the event itself?

*Study 22 · [Block weights](Block.md) · [Finite capacity](Capacity.md) · [The earlier fair-bit test](../Common-Surface-r1/One_bit.md)*

**Commutation of spacelike operations protects the completed answer. A separate locality requirement on the credit assigned to each event selects Shannon on retained record laws.** The locality requirement concerns gains measured in log effective counts. It does not follow from relativistic no-signalling.

## 1. Two stations with one common record

A source coherently writes the same fair flag $F$ into mutually orthogonal pointer records at two stations and a retained reference. Station A writes a fresh fair record only on $F=0$. Station B does so only on $F=1$. Each active station can implement its fair record by a local Hadamard on a blank qubit followed by copying its standard-basis label to a fresh pointer. Inactive stations keep a definite blank. The interactions are spacelike separated. All told, the physical labels include the flag and distinguish four equiprobable combinations. Retain the pointer marks for the specified tests. Conditional on the flag, the station outputs are independent.

Cuts through the same region may pass A then B or B then A. Each ordering gives the following sequence of complete recorded probabilities, up to relabelling,

$$
(1/2,1/2)\ \to\ (1/4,1/4,1/2)\ \to\ (1/4,1/4,1/4,1/4).
$$

All Hill orders assign exactly one additional bit overall. The first operation gets

$$
g_q=\frac{1}{1-q}\log_2\frac{1+2^{1-q}}{2}
$$

and the second gets $1-g_q$ when each gain is defined by subtraction at the adjacent cuts. At order two this is $0.4150375$ followed by $0.5849625$ bits. Reversing the bookkeeping order reverses which station gets each number. The stations cannot detect that choice of description.

For an event's own increment to survive swapping the cuts requires $g_q=1/2$. The arithmetic mean of $1$ and $2^{1-q}$ strictly exceeds their geometric mean unless $q=1$. Thus the limit at one is the sole solution. This is a finite test with local commuting unitary implementations and no chosen terminal probability prior over policies.

The infinitesimal version of the same fact is

$$
\frac{\partial^2\ln D_q}{\partial\ln V_i\,\partial\ln V_j}
=(q-1)w_iw_j,\qquad i\ne j .
$$

Equality of mixed derivatives supports path-independent totals. Vanishing mixed derivatives means a local proportional expansion changes no other region's marginal gain. These conditions are different. The latter forces order one in the Hill family.

## 2. A conditional result beyond the Hill family

Let $B$ be a continuous scalar in bits on all finite record laws, invariant under names and null outcomes, calibrated by $B(U_n)=\log_2 n$ for a uniform law. Assume the following operations can be realised for arbitrary finite distributions, allowing idealised limits.

- A gated operation appends a record with specified conditional law $r$ to one retained flag, keeping all earlier labels.
- A second station can independently refine selected flags. Its records are conditionally independent of the first station's output given the original flag.
- The increment of $B$ assigned by subtraction to the first station is the same with the second station on either side of the cut. Alternative circuits with the same full record probabilities, up to relabelling, have the same $B$.

The third assumption is a locality condition on the score and an assumption about its domain. A functional that keeps additional geometry can fail it. The cost of the apparatus is fixed within each comparison. Applying the argument to arbitrary physical implementations requires that no omitted apparatus record changes the law.

**Theorem.** Under these conditions $B$ is Shannon entropy on finite record laws.

**Proof.** Let $g(u,r)$ be the gain of adding $r$ on one atom of mass $u$ of a binary flag. A spectator can first refine the complementary flag into arbitrary pieces. Interchanging the cuts shows that the gain on that atom is the same in any surrounding distribution.

Now have the spectator split the active flag instead, producing masses $u_1,u_2$ summing to $u$, independently of $r$ inside that flag. If the spectator acts second, the first operation has gain $g(u,r)$. If the spectator acts first, the same final law results by refining one child with $r$ and then the other with $r$. Subtraction along this latter sequence gives $g(u_1,r)+g(u_2,r)$. Locality equates the two. Continuity and $g(1,r)=B(r)$ yield $g(u,r)=uB(r)$.

For $p_i=a_i/N$ refine every positive atom into $a_i$ equal pieces. The result is uniform on $N$ outcomes, so $\log_2 N=B(p)+\sum_i p_i\log_2 a_i$. Solve for $B(p)$ and use continuity. Conversely the Shannon chain rule gives invariant gains for these conditionally independent tests. $\square$

This derives the weighting given locality of these particular gain comparisons. The derivation is related to [characterisations by grouping](https://arxiv.org/abs/1106.1791). [The earlier study](../Common-Surface-r1/One_bit.md) used an ordinal requirement on common additions. The present argument asks for invariance of a numerical increment on a physically specified pair of commuting operations.

## 3. What actual local work selects

In a sector with an orthogonal retained flag of weight $p_i$, let a fixed local operation result in a measured work variable $X_i$ when active and zero otherwise. With a branch-diagonal readout, Born expectation contributes $p_i\mathbb E[X_i|i]$. This is linear in the branch weight when the conditional apparatus is fixed. For a common budget of conditional response per log doubling, the normalised work contributions are then $p_i$.

A concrete calibration uses the same ideal isothermal one-particle gas in each alternative. Within alternative $i$ allow its container to expand reversibly from $V_i$ to $c_iV_i$ against a suitable piston. The conditional work is $k_BT\ln c_i$ from the isothermal ideal-gas law. The heat bath supplies the energy and a complete cycle would have to reset the apparatus. Mean work divided by $k_BT$ is $\sum_i p_i\ln c_i$, the change of the Shannon log volume at fixed $p$. Translating physical volume factors into numbers of distinguishable records would be a further assumption.

Thus a real, calibrated, local linear response is available. General entropy and even the measured work per branch need not obey that calibration. A fixed observable on one copy has expectations linear in the density operator. Nonlinear power sums can have other operational uses, including [measurements on several copies](https://arxiv.org/abs/quant-ph/0401067).

## 4. Where locality stops

Consider a Bell pair whose two spaced stations record the same basis. No fair classical flag is retained in the specified earlier record. Either first measurement adds one local bit. Given its record, the second adds zero. The output law is conditionally correlated given the retained past. Shannon obeys

$$
H(A|F)-H(A|F,B)=I(A:B|F).
$$

When $A$ and $B$ share unresolved information, the early and late cuts can assign different marginal gains even at one. An account that wants local terms in this case must also account for the shared relation. Demanding invariant individual gains without this restriction would reject Shannon as well. No statement about causal signalling follows from these joint accounting differences.
