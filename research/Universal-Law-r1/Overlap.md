# When local verdicts determine the whole

*Conditional result developed with Sol · 21 December 2026*

[Balance law](Balance.md) · [Three-outcome theorem](../Futures-Within-Futures-r1/Three_outcomes.md) · [Numerical checks](checks.txt)

Choose a finite cut with at least two arms, all of positive probability. Write $p_i$ for reach and $H_i$ for the branch's complete conditional entropy through the common end. For the proof put

$$
z_i=-p_i\log_2 p_i+p_i H_i.
$$

The total log lushness is $\sum_i z_i$. Place an edge between two arms if they can be assessed together as a conditional future, holding all other arms fixed. Require that a strictly lusher such future strictly improves the whole. Indeed, at fixed $m=p_i+p_j$ the conditional entropy of this pair including descendants is $(z_i+z_j)/m+\log_2 m$. Its strict change has the sign of $\Delta z_i+\Delta z_j$.

**Result.** Suppose the graph is connected, the strict judgment is transitive and the controls permit the small moves below. Then any positive total change along a segment with feasible clearance is a strict improvement. Here clearance means that the segment in $(p,z)$ space has an open neighbourhood of implementable settings relative to $\sum_i p_i=1$, with the indicated edge moves possible and no omitted change elsewhere. If reach probabilities are fixed, use relative openness in $z$ alone.

**Proof.** Let $S=\sum_i\Delta z_i>0$. Choose a spanning tree and assign $\delta=S/(2(n-1))$ to both ends of each edge. The residual vector in $z$ now sums to zero. Every zero-sum vector is a sum of transfers along the tree. Remove a leaf by supplying its required amount from its neighbour, adjust the neighbour's remaining balance, and repeat. Apply this to the residual and separately to $\Delta p$, which sums to zero.

Each edge now carries one combined move. Its probability shift sums to zero and its $z$ shift sums to $2\delta>0$. Divide the moves by the same integer $k$ and repeat the list $k$ times. Completed lists lie on the desired segment. Within each list the distance from its starting point is bounded by a fixed constant divided by $k$. For sufficiently large finite $k$ all moves are feasible. Each strictly improves a local comparison, so transitivity proves the result. No ethical tie premise enters.

**Sharp limit.** With disconnected components, weight the subtotal of each component by a different positive constant. Every tested strict sign survives. On an independently adjustable open domain, one can make a small gain in a low-weight component and a slightly smaller loss in a high-weight one. The weighted verdict then opposes total lushness. If probabilities can change, arbitrary functions of component masses can also be added without affecting any permitted edge test.

Proper descendant branches of a fixed tree never cross its first fork. Recursion alone therefore need not determine the exchange rate across that fork. A physically legitimate overlapping comparison can connect otherwise separate branches. Being able to write a union of events on paper does not make it an available subdecision. The result concerns coverage by local ethical comparisons, which is distinct from the numerical overlap of two policy laws in the balance equation.
