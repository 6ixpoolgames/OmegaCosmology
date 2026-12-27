# When the best design is unlikely to survive a handover

*Companion to [the renewing press](Grown_access.md) and [the price of a spare](Return.md).*

**If a builder has time to develop many distinct working arrangements but its successor will have little time to use them, the best whole-history policy can leave almost no chance of useful replacement after an interruption. With enough work still ahead, the best policy nearly eliminates that risk.** Both conclusions allow the designer to anticipate the interruption and optimise the handover.

## 1. Grow one contact at a time

Begin with a blank assembly. Each of $n$ construction steps adds a left- or right-facing contact. Its position is recorded in the builder and installed on the machine. The builder can set any conditional probability given the earlier outcomes. This permits any joint distribution on completed faces. A standard face is always possible. Nothing about the initial apparatus favours any particular orientation.

There is one possible break between construction and use, with probability $\rho$ independent of the construction. The incumbent knows the entire arrangement. At most $b$ bits about **the complete construction** can reach a replacement before use. Count all surviving evidence, including any interim reports, in this allowance. If a message can be sent and retained for free at each step, the allowance will grow accordingly.

There are $T$ remaining ticks. A correctly engaged machine earns $B$ independent fair trials per tick, starting with the first successful engagement. Until then, there is one attempt per tick and a failure excludes just the tested face. There is no cheaper way to inspect, rebuild or substitute for this work inside the window. The consequences beyond the window are the same in the comparison. Thus a deadline here means a physical end to the opportunity.

This is a single construction and use experiment. A working machine continues to run with the same face. The [repeated casting problem](Grown_access.md) has a different renewal equation.

## 2. Solve the whole policy

Write $K=2^b$, $D=2^{n-b}$ and arrange the faces in $D$ rows of $K$ as in the [search proof](Grown_access.md). Row $j$ begins after $j$ unsuccessful attempts if the handover occurs. Its expected loss in trials is $\rho B\min(j,T)$. Define

$$
a=2^{-\rho B},\qquad Z=\sum_{j=0}^{D-1}a^{\min(j,T)}.
$$

Then the best whole increment above the common records is

$$
\boxed{V^*=BT+b+\log_2 Z.}
$$

Each individual face in row $j$ receives probability $a^{\min(j,T)}/(KZ)$. To see optimality, let $p$ be any law, sorted in the best search order. Its entropy plus its expected trial count equals the displayed optimum minus its relative entropy in bits from this proposed law. Any inferior search order only decreases the score. Arbitrary dependent construction choices and losses limited by the remaining time are included.

If $T\ge D$, every face can be tried in time. For $1\le T<D$ and $\rho B>0$, the optimum's probability of completing **no work during the use window, conditional on interruption**, is

$$
\boxed{P_0=\frac{(D-T)a^T}{(1-a^T)/(1-a)+(D-T)a^T}.}
$$

This is a consequence of the optimal construction law. The probability of the interruption itself is a separate parameter. The unconditional chance of losing the entire use window is $\rho P_0$.

## 3. The change of regime

Hold $\rho B>0$ fixed as $n-b$ grows. For $T$ proportional to $n-b$, the numerator is asymptotic to $2^{n-b-\rho BT}$ and the other term tends to $1/(1-a)$. Hence

* If $n-b-\rho BT\to+\infty$, the conditional chance of no productive recovery tends to one.
* If $n-b-\rho BT\to-\infty$, it tends to zero.
* If $n-b-\rho BT\to x$ finite, it tends to $2^x/[2^x+1/(1-a)]$.

The same difference compares two feasible policies. Keeping all faces equally likely earns $n$ construction bits but can lose nearly $\rho BT$ expected use bits. Restricting construction to a fully reported set earns $b$ bits and safeguards all the use. The exact optimum interpolates between them and beats either restriction when the parameters are nondegenerate.

For example, build 20 contacts, preserve four bits, take $\rho=1/4$ and $B=4$. The archive can pick among 16 first attempts.

| Remaining ticks | No production given interruption | Unconditional chance of no production |
|---:|---:|---:|
| 8 | 99.23% | 24.81% |
| 15 | 50.00% | 12.50% |
| 16 | 33.33% | 8.33% |
| 24 | 0.19% | 0.05% |

With a fixed 16-bit shortfall, the leading balance is at 16 ticks. The finite halfway point is very close to 15 because the well-served early rows together carry nearly twice the weight of the first row alone.

## 4. What this result does and does not price

The same equations say that lossy replacement can be cheap **before** a particular history is realised and very expensive **after** it has been realised. Once the machine exists, retaining its correct setting preserves the whole use window. Earlier, foregoing the variety that produced this machine had a cost of its own. These are decisions from two different presents.

There is an exact price for continuity after construction. Given the successor's evidence, let $p_1\ge p_2\ge\cdots$ be its posterior probabilities for the heads. Keeping the resident setting instead of searching saves

$$
B\sum_i p_i\min(i-1,T)
$$

expected use bits. Try the most probable head first, then the next most probable. This is an upper limit on the extra whole cost worth paying for that particular form of continuity, assuming all other actions and effects agree. A cheaper transfer of the correct setting achieves the same productive result. Any newly available means of inspection, reset or alternative work must enter the comparison.

The example treats every distinct manufactured face as a consequential physical history. Each requires a different next action. If numerous histories can use the same head, the cost of preserving service falls. A reset, a direct readout or other production during search can also change the result. See [the controls](Limits.md). The numbers are properties of the apparatus. No identification of a person's life with a manufacturing run is required or warranted.

[Calculation checks](checks.txt) · [Source](verify.py)
