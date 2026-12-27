# Which disagreements can a fixed stock resolve?

*General results for [the reliance game](Reliance.md)*

**The sender may prefer the same route for every job. What matters for delegation is whether it would gain by permuting a set of correct assignments while keeping the same traffic.** In a finite class of problems that test is necessary and sufficient for reliable unaudited routing at large scale. At finite scale some errors remain unavoidable even when the test passes.

## 1. The boundary of the result

There are $N$ jobs, each with a condition $i$ drawn independently from the same positive distribution $p$ on $k\ge2$ sites. Route $i$ is correct on condition $i$. The sender alone observes the condition in time. The conditions either arrive one by one with no previews, or are known to the sender in full from the outset. For each route $j$ its own output on that job is $u_{ij}$. It maximises the expected sum. All jobs receive a route. We compare mechanisms **after** participation, holding this output table fixed. The [entry calculation](Reliance.md) explains how an earlier decision can change the table.

The receiver may commit to a mechanism. There can be private messages, public lotteries independent of the conditions, and interaction over the batch. No evidence about actual conditions or achieved outputs reaches the mechanism independently of the sender before all routes are fixed. The sender can run its strategy on substituted conditions from the beginning or from the present job onwards. Previous physical outcomes impose no additional constraints on this substitution. There is no charge or benefit for the message itself. This excludes binding transfers based on later audits, independently observed performance, persistent consequences beyond the batch, and private constraints preventing the substitution. All of these can change the answer.

Call a family of mechanisms reliable here if **every** sender strategy within $o(N)$ expected output of its optimum makes $o(N)$ expected mistakes. This rules out selecting a cooperative strategy among equally attractive misuses. The tolerance concerns loss per job tending to zero for a fixed output table. We give separate bounds for exact maximisers.

## 2. The test

For every directed cycle of distinct sites $i_1,\dots,i_l$ of length at least two, close it with $i_{l+1}=i_1$. Calculate

$$
G=\sum_{r=1}^l (u_{i_r i_r}-u_{i_r i_{r+1}}).
$$

**A reliable family exists exactly when $G>0$ on every such cycle.**

On two sites this reduces to $u_{00}+u_{11}>u_{01}+u_{10}$. Adding arbitrary benefits for traffic on a given route leaves every cycle sum unchanged. In the workshop the 16 trials for going high cancel. The unit sacrificed on success puts the original allocation at $G=-2$. Assigning the powered pair to the sender moves it to $G=2$.

With three or more sites, checking each possible pair can miss the obstruction. Consider this sender output table.

| Actual condition | Route 1 | Route 2 | Route 3 |
|---|---:|---:|---:|
| 1 | 2 | 3 | 0 |
| 2 | 0 | 2 | 3 |
| 3 | 3 | 0 | 2 |

Any pair of correct routes produces four against three on exchange. Rotating all three produces nine against six. At uniform conditions a sender can make the rotation look exactly as frequent as the correct reports.

## 3. Why the test suffices

Fix counts $q_i$ summing to $N$ by rounding $Np_i$ down and assigning the balance to the largest fractional remainders. The recipient supplies exactly these route cartridges. The sender controls the order. Write $Y_i$ for the realised counts and $D=\tfrac12\sum_i |Y_i-q_i|$ for the minimum number of unavoidable mistakes if one knows the whole batch.

First construct an allocation without foreknowledge. Take the correct cartridge whenever possible and any remaining one otherwise. Draw an arrow $i\to j$ for every mistake. Site $i$ was already out of stock when $j$ still had a cartridge. Arrows therefore follow the order of exhaustion and cannot form a cycle. These arrows can be split into $D$ directed paths from sites in excess demand to sites with spare stock. To see this, take one unit of excess, follow outgoing edges until reaching a deficit, remove that path and repeat. A residual balanced acyclic graph has no edges. Every path has at most $k-1$ steps. This feasible online rule makes at most $(k-1)D$ mistakes.

The sender need not use that rule. To bound what it actually chooses, let $\gamma>0$ be the smallest $G/l$ over the cycles. There are numbers $v_i$ such that for all distinct $i,j$

$$
d_{ij}=u_{ii}-u_{ij}-v_i+v_j\ge\gamma.
$$

For a construction, give edge $j\to i$ length $u_{ii}-u_{ij}-\gamma$. Every cycle has nonnegative length. Add an origin with zero-length edges to all sites. Shortest distances from that origin exist since cycles can be removed without increasing length. They satisfy $v_i\le v_j+u_{ii}-u_{ij}-\gamma$. These numbers are for the proof. Nobody has to pay them.

Set $d_{ii}=0$ and $L=\max d_{ij}$. At the fixed counts the shortfall from correct production is

$$
\sum_i v_i(Y_i-q_i)+\sum_t d_{X_t A_t}.
$$

The first term is the same for all allocations of a given batch. A sender within $\eta_N$ of its optimal expected production cannot lose more than $\eta_N$ to the feasible online rule. Thus its number $M$ of mistakes obeys

$$
\boxed{E M\le \frac{L(k-1)E D+\eta_N}{\gamma}.}
$$

By the count variances, $E D\le\tfrac12\sum_i(\sqrt{Np_i(1-p_i)}+1)$. Exact maximisers therefore make at most order $\sqrt N$ expected mistakes and the stated tolerance still gives a vanishing error fraction. For known complete batches an exact optimiser cannot leave any cycle of mistakes, since it could correct the cycle while preserving all counts. In that case the simpler bound $(k-1)D$ suffices.

If the rest of the field gains or loses at most a fixed number of bits per changed route and the total cost of setting up the controls is $o(N)$, the whole output per job approaches the informed benchmark. All common sources and records must be counted the same way. The bound on assignment accuracy does not by itself establish these physical conditions or either party's willingness to enter.

## 4. Why the test is necessary

Suppose a cycle has $G\le0$. Take $a>0$ no larger than the smallest $p_i$ on it. On condition $i$ in the cycle simulate the next label with probability $a/p_i$ and keep the current one otherwise. Off the cycle keep the current label. This moves equal probability $a$ along each edge, so the simulated sequence has the original independent law. It requires no knowledge of later conditions.

Run an optimal sender strategy on that sequence. If the original strategy has $m$ expected mistakes, so does the simulation relative to the simulated labels. Relative to the actual labels its expected mistakes are at least $alN-m$. Let $B=\max_i(\max_j u_{ij}-\min_j u_{ij})$. Original output differs from perfectly correct output by at most $Bm$ in expectation. Simulated output differs by at most $Bm$ from routing every job according to the simulated label. The latter has expected gain $-aGN$ over the correct benchmark.

If $G<0$, optimality therefore requires

$$
E M\ge\frac{-aG}{2B}N.
$$

If $G=0$ and $m=o(N)$, the simulated strategy is within $2Bm=o(N)$ of optimal but makes order $N$ mistakes. This contradicts reliability under the stated tolerance. Equality alone does not exclude a cooperative exact best response.

The simulated substitution is an averaging argument over fixed schedules of label maps. For a strict improvement, some fixed schedule improves. For the tie case, discard schedules with loss above $\sqrt{N(2Bm+1)}$. Their probability tends to zero by nonnegative regret, and discarding them removes only $o(N)$ expected mistakes. Some remaining deterministic schedule still makes order $N$ mistakes. The comparison charges no extra lottery to the field. It assumes these elementary substitutions are available to the sender.

## 5. How good can any binary mechanism be?

Return to fair binary conditions, even $N$, and sender output $bA+s\,1[A=X]$ up to an additive constant, where $b>s>0$. Define $Y=\sum_t X_t$, $D_N=E|Y-N/2|$, and let $M$ count wrong routes. For any exact best response to any mechanism in §1,

$$
\boxed{\frac{b-s}{b+s}D_N\le E M.}
$$

The balanced stock attains $E M=D_N$. Thus no unaudited mechanism in this class can reduce the **order** of the error below $\sqrt N$, even with arbitrary interaction. For $b=16,s=1,N=16$ the simple lower bound is 1.386216. Accounting for the direction of mistakes below raises it to 1.478631. The attainable value is 1.571045. An independent check is outside the lower bound.

### Proof without assuming foresight

For a complete condition string define $F(X)=E[b\sum_t A_t-s M\mid X]$. This subtracts the constant $sN$ from sender output. At any input prefix preceding job $t$ let $\Delta_t F$ be the conditional mean of $F$ if the next bit is 1 minus its mean if the next bit is 0. Average over all later conditions and other randomness.

On seeing a zero the sender could simulate seeing a one on just that job and follow its original strategy thereafter with the simulated history. The mechanism would see exactly the same distribution as on the high continuation. The true output differs from the simulated one only through the matching trial on that job, by at most $s$. If $\Delta_t F>s$, this substitution at the given prefix would strictly improve expected output. Hence $\Delta_t F\le s$ at every prefix. The proof also works when the whole batch is visible to the sender before any decisions, since then it can substitute at that input from the outset.

Let $Z=\operatorname{sign}(Y-N/2)$ with zero on a tie. It has mean zero, $\Delta_t Z\ge0$ and $\Delta_t Y=1$. For any two functions of the independent fair bits, reveal successive bits and subtract successive conditional means. Each increment is the conditional difference times $X_t-1/2$. Cross-products of different increments have expectation zero by conditioning on the earlier history. Consequently

$$
E[FZ]=\tfrac14\sum_t E[\Delta_t F\,\Delta_t Z]
\le s\,E[YZ]=sD_N.
$$

On the other hand each wrong route changes $b\sum_t A_t-sM$ from $bY$ by at most $b+s$ in magnitude. Therefore

$$
(b-s)D_N\le E[(bY-F)Z]\le (b+s)E M.
$$

This proves the bound. It reflects a real conflict over how often the favoured route gets used. A sender able to increase traffic whenever it reports more high conditions has a reason to do so. Constraining that influence makes reliable assignment possible while leaving some batches short of the route they need.

### Use the direction of mistakes

Let $q$ be a $(b-s)/(2b)$ quantile of $Y$. Choose $Z=-1/(b-s)$ below $q$ and $Z=1/(b+s)$ above it. At equality choose an intermediate value making $EZ=0$. The quantile condition guarantees that this is possible. The same argument for nondecreasing $Z$ gives $E[FZ]\le sE[YZ]$.

In $bY-F$ a missed high contributes $b+s$ and a false high contributes $-(b-s)$, in conditional expectation. Either contribution multiplied by $Z$ is at most one. Subtract $qEZ=0$ to obtain

$$
\boxed{E M\ge (b-s)E[(Y-q)Z]
= E[(q-Y)_+]+\frac{b-s}{b+s}E[(Y-q)_+].}
$$

At 16 jobs with $b=16,s=1$, $q=8$ works, giving $16D_{16}/17$. The same improvement holds at 32 jobs with $q=16$. This narrows the interval without claiming that the best possible institution attains the lower endpoint.
