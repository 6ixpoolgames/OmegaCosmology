# A rate law that includes orders moving with the horizon

*Study 26 · [Accumulation](Accumulation.md) · [Geometry of the comparison](Geometry.md) · [Checks](checks.txt)*

**Even a strictly positive limiting lead at every fixed order, with a common positive lower bound on those limits, can leave a losing order at every date.** In finite systems with fully recorded transitions, one additional comparison accounts for the problem. It concerns the different long-run rates that the system can enter permanently.

## 1. A finite machine with persistent memory

Each policy is a fixed finite time-homogeneous machine starting at a specified state. States may encode an agent's memory or condition of its equipment. At state $i$ an edge $e:i\to j$ occurs with probability $p_e>0$, with total outgoing probability one. Its identity is retained in the record. It produces $w_e$ extra fresh fair bits independent of future edge choices given the state. If an output matters to the next state, include it in the edge specification. Ignore unreachable states. All histories are compared from a common physical present with the same accounting boundaries. The two policies can have different internal machines.

Put $y_e=w_e-\log_2 p_e$. The surprise of a complete history is the sum of its successive $y_e$. For $s=1-q$ form the matrix

$$
M_s(i,j)=\sum_{e:i\to j}p_e\,2^{s y_e}.
$$

Starting at $i$, the exact $n$-step log breadth at $s\ne0$ is $\log_2[(M_s^n\mathbf1)_i]/s$. At zero use the expected total surprise. At $q=0$ use log support, at $q=\infty$ minus log maximum atom. These endpoints are used as limits.

For fixed finite $q\ne1$, the rate is

$$
h(q)=\lim_n H_q(n)/n=\frac{\log_2\rho(M_{1-q})}{1-q},
$$

where $\rho$ denotes spectral radius on the reachable graph. Indeed the path sum is bounded above by the matrix norm with exponential growth at the spectral radius. A fixed positive path reaches a strongly connected component attaining that radius. Its positive Perron vector bounds the remaining path sum from below by a constant times the same exponential. Paths can end anywhere, so periodicity does not disrupt the rate. This is the recorded-edge form of the standard [Rényi entropy rate for Markov sources](https://ieeexplore.ieee.org/document/923736/). Transient components must also be considered at orders away from one.

At $q=0$ the same argument counts paths. At infinity $h(\infty)$ is the minimum mean $y_e$ on any reachable cycle. To see this, remove complete cycles from a path, leaving boundedly many edges, or reach and repeat the best cycle. Continuity at infinity follows from $H_\infty\le H_q\le qH_\infty/(q-1)$ for $q>1$.

## 2. A single communicating class

Suppose each machine is irreducible. Write $R=\max_e y_e-\min_e y_e$ and let $T$ be the maximum expected time to hit one state starting from any other, under the ordinary transition law, with zero time for the starting state itself. Both are finite. Then for every horizon, starting state and order, including the endpoint limits,

$$
\boxed{|H_q(n,i)-n h(q)|\le R T.}
$$

**Proof.** For finite $s\ne0$, take a positive Perron vector $v$ and set $u_i=\log_2 v_i/s$. Then

$$
h(q)+u_i=\frac1s\log_2\mathbb E_i\,2^{s(y_e+u_j)} .
$$

Every per-step rate lies between $\min y$ and $\max y$ by the path formula. For $s>0$, Jensen gives $u_i\ge\mathbb E_i u_j-R$. Iterate up to the hitting time of a target state, truncating the time first and then taking the limit. The potential is bounded for this fixed $s$. Thus the target potential exceeds the initial one by at most $RT$. For $s<0$ reverse the inequality. Since either state can be the target, $\max u-\min u\le RT$ in both cases.

The map on the right is increasing in the input vector and commutes with adding a common constant. Applying it $n$ times to $u$ gives $nh+u$, while applying it to zero gives $H_q(n,\cdot)$. Bound the zero vector between $u-\max u$ and $u-\min u$. This proves the estimate. The finite-horizon functions divided by $n$ therefore converge uniformly off the missing endpoints. Continuity of the finite-horizon functions on the compactified interval extends the estimate and the continuous rate to those endpoints and one. At one the rate is the stationary mean of $y_e$.

**Consequence.** Define $\delta=\min_{0\le q\le\infty}(h_A(q)-h_B(q))$ and $C=R_AT_A+R_BT_B$. If B also gets $b$ independent one-off bits at the start, the least difference satisfies

$$
n\delta-C-b\ \le\ M_n\ \le\ n\delta+C-b.
$$

Here $M_n$ includes the one-off charge. Thus $\delta>0$ is **necessary and sufficient to repay every bounded initial offset uniformly across orders** for these machines. A common victory is certain once $n>(C+b)/\delta$. With $\delta=0$, bounded gains can still matter, but the common margin cannot grow without bound. A fixed finite initial transient with its own random effects requires its own accounting.

### A finite certificate from repeatable blocks

There is an equivalent positive test that uses no limiting rates as inputs. Search for a block length $L$ and an order grid $0=q_0<\ldots<q_m=\infty$ such that in each interval

$$
\min_i H^A_{q_{j+1}}(L,i)>\max_k H^B_{q_j}(L,k).
$$

The endpoints bound every intervening order by monotonicity of Rényi entropy. Use the smallest certified difference $g>0$. Conditional breadths over the next block lie between their smallest and largest values at the block's starting states, by the same increasing recursion. After $k$ blocks the lead is at least $kg$ before charges. An unfinished block of fewer than $L$ ticks can cost at most $(L-1)\max y^B$. This sufficiency proof also works for history-dependent machines if the inequalities cover all reachable prefixes at every block boundary. In the irreducible finite case, $\delta>0$ implies that a large enough $L$ works at identical orders by the bound above, and uniform continuity supplies a finite grid. This is a test for a strictly positive margin per tick. A failed search at one length proves little.

For example, both machines in the [checks](verify.js) use transition rows $(3/4,1/4)$ and $(1/2,1/2)$. Their banks of fresh trials on those four edges are

$$
w_A=\begin{pmatrix}3&1\\3&1\end{pmatrix},
\qquad
w_B=\begin{pmatrix}1&0\\0&2\end{pmatrix}.
$$

These can be two fixed routings of a common three-position bank with no other output. B gains one on every repetition of the second state's self-loop. Nevertheless a two-step block already gives a simple certificate. Below one, the least two-step Shannon value of A is about 6.156 bits and B has at most $\log_2 23$ bits of support. Above one, A has at least four bits of min-entropy and B has at most 3.781 Shannon bits. In both intervals the smaller A bound exceeds the larger B bound. A finer grid over sixteen steps gives a common block lead above 9.25 bits. These bounds compare arbitrary starting states, so the comparison is valid even when the two machines enter a block in different conditions.

## 3. A machine can enter different permanent regimes

Allow several closed communicating classes. Write $\pi_j$ for the probability of eventually entering class $j$, and $r_j$ for its stationary mean surprise per tick. Keep only classes reached with positive probability. Define

$$
F(\lambda)=-\frac1\lambda\log_2\sum_j\pi_j2^{-\lambda r_j},
\qquad F(0)=\sum_j\pi_j r_j .
$$

Use $F(+\infty)=\min_j r_j$ and $F(-\infty)=\max_j r_j$. This extends the [permanent-sector calculation of Study 22](../Block-Orders-r1/Block.md) to a process that may spend a random time in transient states before entering a permanent regime.

**Theorem.** For two such recorded finite machines, the least normalised lead has a limit given by

$$
\boxed{
\lim_{n\to\infty}\frac{M_n}{n}
=\min\left\{
  \inf_{0\le q\le\infty,\ q\ne1}\big[h_A(q)-h_B(q)\big],
  \inf_{-\infty\le\lambda\le\infty}\big[F_A(\lambda)-F_B(\lambda)\big]
\right\}.
}
$$

All comparisons use the same $q$ or the same $\lambda$ on both sides. The first term uses the fixed-order rates, including limits at zero and infinity. The second looks at the vicinity of Shannon at the scale $q=1+\lambda/n$, including Shannon at $\lambda=0$. A positive result is equivalent to a positive uniform linear rate advantage. A negative result leaves a losing order at every sufficiently late date. Zero calls for a finer calculation. A sublinear lead or a tie cannot be decided from a rate alone.

### Proof that these tests exhaust the possible orders

For any one machine let $Y_n$ be its realised surprise per tick, including all retained edge labels. It lies in a fixed bounded interval. With probability one the chain eventually remains in a closed class, and $Y_n$ converges almost surely to that class's rate. This follows by applying the [finite-state ergodic theorem](https://www.math.northwestern.edu/documents/book-markov-chains.pdf#page=107) to the edge chain inside the class. The transient prefix has vanishing relative length.

- **Orders tending anywhere except one.** The fixed-order rates are continuous there by the matrix formula and the endpoint bounds. Monotonicity in $q$ squeezes $H_{q_n}(n)/n$ between nearby fixed-order values, including one-sided bounds at zero and infinity.
- **Orders tending to one with bounded $\lambda_n=n(q_n-1)$.** Pass to a convergent subsequence with limit $\lambda$. The exact answer is $-\log_2\mathbb E 2^{-\lambda_nY_n}/\lambda_n$. Bounded convergence gives $F(\lambda)$. At zero the expansion about the mean has error $O(|\lambda_n|)$ uniformly because $Y_n$ is bounded.
- **Orders tending to one with $\lambda_n\to+\infty$ or $-\infty$.** Near one all transient component radii stay strictly below one, while the closed component radii tend to one. By §2 each closed class rate tends continuously to its stationary mean. The largest radius therefore yields the smallest of those means from above one and the largest from below. For $\lambda_n\to+\infty$, squeeze the moving order between $1+K/n$ and $1+\epsilon$ for fixed positive $K,\epsilon$, then send $K$ to infinity and $\epsilon$ to zero. Both rate bounds approach $\min r_j$. The negative side gives $\max r_j$.

Every sequence of nearly worst orders has a subsequence of one of these kinds, simultaneously for A and B. This proves the lower bound on the limiting least rate. Conversely fixed orders and the sequences $1+\lambda/n$ realise the indicated finite tests in the limit. Their endpoint limits can be approached arbitrarily closely. This proves the matching upper bound.

## 4. A counterexample with just four equally likely tickets

One fair two-bit ticket is drawn and retained. It permanently sets the number of fresh fair trials available on each tick. A common supply permits up to sixteen, with unused positions idle.

| Ticket | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| A | 1 | 1 | 1 | 16 |
| B | 0 | 6 | 6 | 6 |

At every fixed order below one, A leads in rate by $16-6=10$ bits per tick. At Shannon it leads by $(19-18)/4=1/4$. At every fixed order above one it leads by $1-0=1$. Even the endpoint rates agree on the winner.

But at $q_n=1+1/n$, the exact difference per tick is

$$
\frac{H_{q_n}(A_n)-H_{q_n}(B_n)}n
=\log_2\frac{1+3/64}{3/2+2^{-16}}
\approx -0.518888.
$$

The ticket's two bits cancel. **B wins at some order at every date.** No policy changes with $n$. The order is allowed to vary solely to test simultaneous agreement. The middle of the rate distribution matters here. Three of A's tickets sustain only one trial. B sustains six on three tickets. Taking separate fixed-order limits retains only the minimum, the mean or the maximum of these permanent rates.

## 5. The scope of a uniform verdict

The assumptions are finite states, fixed dynamics, recorded transitions and a specified tick. They allow dependence, scarcity, absorbing failure, recovery and long-lived sectors. They exclude unrecorded path merging, hidden-state output laws whose probabilities sum over paths, changing initial conditions chosen for each horizon and arbitrary coherent interference. The [two-curve test](Geometry.md) still applies to any supplied finite endpoint laws. Establishing those laws remains a physical task. Agreement across scalar orders at each horizon does not imply agreement for every algorithm assigning different orders at different internal nodes.
