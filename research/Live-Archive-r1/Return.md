# When the restart creates the next chance to act

*Companion to [the live archive](Live_archive.md) · [One missed correction](../Recursive-Access-r1/Recursive_access.md)*

**A small chance of missing an update can change the design permanently.** If a missed restart destroys the only way to keep working, the best long-run policy here makes the entire job recoverable. It sacrifices half the variable work to do so. Finite repair times give a different, calculable threshold.

## 1. Give the restart a consequence

Take one site in the [distance experiment](Distance.md). Each working round uses one tick of the production clock, long enough for the installation and restart stages. On each round there is an independent probability $q$ of losing the local controller before the observation reaches safety. Outside that event the right setting is available. On the event, all timely replacement information is independent of this round's fresh fair observation. Earlier records and strategies are unrestricted. After replacement the site can operate as before.

An installation matching the observation releases $B>0$ fresh fair trials. A correct restart releases $C>0$ trials and prepares the next working round. An incorrect restart releases none of those $C$ trials and costs $\ell$ further idle ticks before a spare restores operation. The lost job expires. Give both policies the same external readings and interruption draws on every clock tick, including idle time. The missed trials are the only variable contribution to whole-history entropy. All stock and preparation for any finite run are included at the outset. The rate describes a sequence of longer provisions.

Conditional on any past, there are two useful endpoint policies.

| Policy | Expected whole bits above the common draws | Expected ticks through the next opportunity |
|---|---:|---:|
| Standardise in advance | $B/2+C$ | $1$ |
| Fit the current material | $B+(1-q/2)C$ | $1+q\ell/2$ |

The first always restarts. The second loses a restart on half the early interruptions. Both have access to all the same copying technology.

## 2. The best sustained rate

For finite integer $\ell\ge0$, the optimum over all strategies, including those that change after previous failures, is

$$
\boxed{R=\max\left\{\frac B2+C,\ \frac{B+(1-q/2)C}{1+q\ell/2}\right\}.}
$$

To prove it, price time at $z\ge0$ bits per tick. Each restart error costs $C+z\ell$ in work and delay. Apply the [single-stage inequality](Live_archive.md) conditional on the entire past. The greatest expected output minus $z$ times expected duration from a fresh opportunity is

$$
B+C-z-\tfrac12\min\{B,q(C+z\ell)\}.
$$

This is the larger of the two rows' output minus time charges. At $z=R$ it is zero. Sum the conditional bound over rounds started before a horizon $h$. Whether each starts is known before its fresh observation. The total durations, counting the last repair, lie between $h$ and $h+\ell$. No strategy can exceed $R(h+\ell)$ expected bits. Repeating the winning row gives equality in the conditional bound and at least $Rh$ bits. Divide by $h$ and take the limit.

Full adaptation has strictly higher rate exactly when

$$
\boxed{B>q\big[C+\ell(B/2+C)\big].}
$$

Without delay this is the one-job threshold. With delay the future output of the repair time enters of its own accord. No discount factor is used.

For $B=2$, $C=4$ and $q=1/4$, an uninterrupted line produces six bits per tick. Immediate repair gives an optimum of $5.5$. One idle tick after a miss drops the adaptive rate to $44/9$, below the five available from standardisation. **The optimal line now never misses a restart. It still loses one bit per tick relative to secure continuity.**

## 3. Without a spare

Suppose a miss ends the line. Let $V_h$ be the maximum expected further output above the common draws from a working line with $h$ ticks left. Then $V_0=0$ and

$$
V_h=B+C+V_{h-1}-\tfrac12\min\{B,q(C+V_{h-1})\}.
$$

Use the same conditional inequality, this time including all future work among the consequences of a miss. The replacement cannot tell which fitting was installed before the command, and subsequent readings are independent. Either surviving controller can operate the next round optimally.

Standardisation guarantees $V_h\ge h(B/2+C)$. For every fixed $q>0$, the second term inside the minimum eventually exceeds $B$. For all longer horizons the initial decision therefore standardises and each extra tick adds exactly $B/2+C$. At $q=0$ each tick adds $B+C$.

The discontinuity requires both an infinite horizon limit and an unrecoverable loss. At any fixed horizon the recursion is continuous in $q$. With finite repair time the rate approaches $B+C$ continuously as $q$ decreases to zero.

## 4. What was lost?

The replacement may need only one fresh bit at any given moment. No backlog grows. The difference accumulates because the same vulnerability keeps returning, and the decisions that protect the next opportunity determine which work gets attempted now. A protected local register, an alternate route to the setting or enough time to inspect it removes the advantage of retaining the controller in this model. If a permanent remedy costs $r$ bits per clock tick from independent alternative work, its strict threshold is $r<B+C-R$.

This is a loss of expected log lushness per tick. The machine need have no theory of itself and no conscious experience. The calculation isolates a mechanism that can also apply to a system maintaining the means of its own future agency.
