# A hydraulic bound on branching through time

*Study 21 · [The cross-section](Flow.md) · [Changing the channels](Adaptation.md) · [Reproduce the checks](verify.js)*

**In a finite tree of laminar pipes, a bound on branch degree and a minimum length per radius turn pumping power and internal volume into a bound on the entropy of the outlet reached by a random unit of flow.** The full geometry matters. A route that remains shared for ten stages cannot be charged as ten separate copies of every eventual branch.

## 1. A profile across cuts of the tree

Let $p_i$ be the fraction of total flow $Q$ reaching leaf $i$, and $p_e$ the sum of these probabilities downstream of edge $e$. The network has no leaks, storage, recirculation or merging. Each edge has radius $r_e$ and length $\ell_e$. The working model adds the [Poiseuille losses](https://openstax.org/books/college-physics-2e/pages/12-4-viscosity-and-laminar-flow-poiseuilles-law) for the straight runs. Junction losses are excluded. Volume is the sum of the internal edge volumes.

$$
W=\frac{8\mu Q^2}{\pi}\sum_e\frac{\ell_e p_e^2}{r_e^4},
\qquad V=\pi\sum_e\ell_e r_e^2 .
$$

If all paths have the same number of levels, at each level $t$ the edge fractions form a complete probability distribution $p(t)$. With lengths $\ell_t$ and radii $r_t$ equal within each level, the power is proportional to $\sum_t \ell_t/[r_t^4 D_2(p(t))]$.

For fixed positive lengths with adjustable radii and prescribed flows, minimisation at fixed volume gives $r_e^3\propto p_e$. This follows from [the allocation proof](Adaptation.md) with the edge lengths multiplying both the budget and the cost. Thus

$$
W_{\min}=\frac{8\pi\mu Q^2}{V^2}
\left(\sum_e \ell_e p_e^{2/3}\right)^3 .
$$

For equal lengths within each complete level the sum in parentheses is $\sum_t \ell_t D_{2/3}(p(t))^{1/3}$. These two profile formulas already distinguish early branching from late branching at identical terminal probabilities. They apply to different constraints on the same network. The optimised result allows the terminal pressures to differ.

## 2. A bound independent of the allocation

Now require every edge to satisfy $\ell_e/r_e\ge a>0$ and every junction to have at most $b\ge2$ outgoing edges. Use $b$ as a logarithm base here. If leaf $i$ is at depth $d_i$, the mean number of edges traversed is $\bar d=\sum_i p_i d_i=\sum_e p_e$. Cauchy–Schwarz gives

$$
\frac{WV}{8\mu Q^2}
=\left(\sum_e \frac{\ell_e p_e^2}{r_e^4}\right)
 \left(\sum_e\ell_e r_e^2\right)
\ge\left(\sum_e p_e\frac{\ell_e}{r_e}\right)^2
\ge a^2\bar d^2 .
$$

Each leaf probability is the product of conditional branch probabilities along the path. Take minus the base-$b$ logarithm and average over leaves. The result is the sum over internal nodes of the probability of visiting that node times the entropy of its immediate split. No split has more than one base-$b$ unit of entropy. Therefore $H_b(p)=-\sum_i p_i\log_b p_i\le\bar d$. The subscript on $H_b$ denotes the log base in this note. The order is Shannon.

$$
\boxed{Q\log_b D_1(p)\le \frac{1}{a}\sqrt{\frac{WV}{8\mu}}.}
$$

Both sides have units of volume per time. This is a bound on throughput times the information in an outlet label per draw. A rate of independent bits per second would need a physical unit of sampling and a temporal dependence model. No extra information can be claimed by subdividing a drop into arbitrarily many labels.

## 3. When is it tight?

Within this ideal edge model, suppose lengths and radii can be designed together, junctions have no minimum spacing beyond the aspect constraint, and terminal pressures can differ. For any nontrivial fixed tree carrying positive shares, take

$$
r_e^3=\frac{V p_e}{\pi a\bar d},\qquad \ell_e=a r_e.
$$

The volume is $V$ and both geometric inequalities become equalities. All edge pressure drops are identical. If all internal nodes split uniformly among exactly $b$ children, $p_i=b^{-d_i}$ and the Shannon bound is exact. For a balanced tree this design also has identical terminal pressures.

With the topology free, the precise minimum of $WV/(8\mu Q^2a^2)$ is the square of the least possible mean depth of a $b$-ary prefix tree for $p$. It lies between $H_b(p)^2$ and $(H_b(p)+1)^2$, with the upper bound strict. For the upper bound take lengths $\lceil-\log_b p_i\rceil$. Their inverse powers of $b$ sum to at most one, so assigning the shallowest leaves first leaves space for each subsequent leaf. This is the standard [prefix coding argument](https://web.stanford.edu/class/ee376a/files/2017-18/lecture_6.pdf). Its hydraulic content is the identification of the length objective with a constrained minimum of power times volume.

## 4. Passive outlets

If all outlets share a common pressure, every path has the same total drop $\Delta$ and $W=Q\Delta$. Let $t_e=\Delta P_e/\Delta$. Every path sums to one in $t_e$. Substituting Poiseuille's law now gives

$$
\frac{WV}{8\mu Q^2}=\sum_e p_e\frac{(\ell_e/r_e)^2}{t_e}
\ge a^2\sum_i p_i d_i^2,
$$

where each path obeys $\sum_{e\in i}1/t_e\ge d_i^2$. Unequal depths can make this bound stronger than the squared mean depth.

In fact the exact fixed-tree minimum in units $8\mu Q^2 a^2$ for $WV$ is $L_{\rm root}^2$. Set $L_i=0$ on leaves and recursively define

$$
L_v^2=\sum_{c\ \mathrm{child\ of}\ v}\frac{p_c}{p_v}(1+L_c)^2.
$$

Here $p_v$ is the share visiting node $v$. To see the recursion, give a child edge fraction $t$ of its remaining path drop and the subtree $1-t$. Its minimum conditional cost is the minimum of $1/t+L_c^2/(1-t)$, equal to $(1+L_c)^2$. A leaf takes $t=1$. The optimal edge drops can be realised with $\ell_e=a r_e$ and $r_e^3\propto p_e/t_e$, choosing the common factor to set total volume. This does not assume that the independently sized solution of §3 can sustain equal terminal pressures.

## 5. Physical qualifications

These equalities are exact for the stated resistor model of pipes. They require a regime supporting the laminar approximation in every tube. Junctions, entrance regions, packing, imposed endpoint distances, construction, minimum radii and control can alter the achievable minimum. Treating positive extra losses as additive preserves the lower bound if the assumed straight-run dissipation is still incurred. A minimum aspect ratio is a physical input to this theorem, not a law of Omega.

A routing tree records which successive forks were taken. If two such histories later use the same hardware, calculate their joint load on it. If their records are erased or merged before the selected horizon, the set on which the entropy is evaluated has to be reconsidered. The argument establishes a cost for one way to realise distinctions, without declaring that all possible distinctions require these pipes.
