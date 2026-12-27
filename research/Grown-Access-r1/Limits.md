# Which distinctions make a history hard to replace?

*Controls for [the renewing press](Grown_access.md) and [the handover before a deadline](Deadline.md).*

## 1. A different history can use the same repair

Suppose the physical casting has many possible histories but only $s$ incompatible requirements at the next engagement. For example, distinct finishing operations may leave the same coupling. Let $u_i$ be the number of histories needing head $i$, ordered $u_1\ge\cdots\ge u_s>0$. The choice of history can have any law. All histories take one working stroke and leave the same onward opportunities after the head engages. Failure reports only a mismatch.

Put $K=2^b$, the number of messages. A handover can make at most $K$ distinct heads the first attempt, at most another $K$ the second, and so on. Within each requirement the best distribution is uniform over its $u_i$ histories. Assign earlier attempts to larger classes. Indeed, exchanging two classes puts the larger count against the larger weight and increases the sum below. The same relative entropy calculation as in the [main proof](Grown_access.md) then gives the exact sustainable rate

$$
\boxed{2^R=\sum_{i=1}^s u_i\,2^{-\rho R\lfloor(i-1)/K\rfloor}.}
$$

For one construction followed by a fixed window, replace $\rho R\lfloor(i-1)/K\rfloor$ by $\rho B\min(T,\lfloor(i-1)/K\rfloor)$ and add $BT$ to the logarithm of the sum. This generalisation assumes that the $u_i$ outcomes are real distinctions in the whole record. Different names for one outcome do not count.

If all 256 histories can run on four heads and four messages survive, the full eight bits per stroke are possible without delay. In the original 256-head experiment with the same four messages and $\rho=0.1$, the maximum was about 4.035 bits per tick. The difference is the physical relationship between what was made and what can operate it.

## 2. What if the successor can start again?

Let the successor spend $c\ge0$ idle ticks to install a standard coupling and resume work. It must decide when to rebuild without knowing the right answer. After trying $j$ wrong heads, rebuilding still takes $c$ more ticks. Charging only the smaller of $j$ and $c$ for every face would give the successor advance knowledge of which attempts would fail.

For each message, commit to a list of $\ell$ tests on the path where every guess misses. On those $\ell$ patterns the idle times are $0,\ldots,\ell-1$. Every other pattern in the same message class costs $\ell+c$ ticks. No other adaptive timing rule is needed because no other feedback is available on that path. A class of size $d$ therefore contributes at most

$$
F_d(z)=\max_{0\le\ell\le d}
\left[\sum_{j=0}^{\ell-1}z^j+(d-\ell)z^{\ell+c}\right],\qquad z=2^{-\rho R}.
$$

The expression is a constant plus a multiple of $z^\ell$ and a term proportional to $-\ell z^\ell$. More directly, the change from $\ell$ to $\ell+1$ is

$$
z^\ell[1-z^c-(d-\ell-1)z^c(1-z)].
$$

The bracket increases with $\ell$, so one endpoint maximises the expression. Thus $F_d(z)=\max\{d z^c,\sum_{j=0}^{d-1}z^j\}$. Set $F_0=0$. At the joint optimum over construction and recovery, every message either calls for an immediate reset or for a complete search of its class. This endpoint rule need not hold for a fixed inherited probability law.

For $M$ patterns and $K$ messages the exact rate solves

$$
2^R=\max_{d_1+\cdots+d_K=M}\sum_{i=1}^K F_{d_i}(2^{-\rho R}).
$$

Assign each pattern to its best message given the planned responses, then optimise its probability. This proves the upper bound. Conversely, implement any partition and its search or reset plan. Use the law proportional to the corresponding exponential weights. This proves attainment. The finite-horizon summation argument of the main proof still applies with a finite maximum delay.

For computation, either all classes search and their sizes are as equal as possible, or one message is reserved for all reset patterns. In that case the remaining $K-1$ search classes are as equal as possible for any fixed total number of searched patterns. Combining reset classes loses nothing. Balancing search classes follows from their decreasing marginal weights $1,z,z^2,\ldots$. These observations reduce the maximum to a short list.

At $c=0$ the full rate $\log_2 M$ returns. With an ordinary one-tick reset the builder can always obtain at least $\log_2 M/(1+\rho)$ by ignoring the archive. A reset can dominate searching even though it abandons the particular tool that the earlier work created.

| Ticks needed to rebuild | Best whole bits per tick, eight contacts, two reporting bits, $\rho=0.1$ |
|---:|---:|
| 0 | 8.000 |
| 1 | 7.283 |
| 3 | 6.211 |
| 20 | 4.035 |
| No reset | 4.035 |

The one-tick alternative slightly outperforms always rebuilding because the archive can still identify a few cases in which to try the correct head immediately. A cheap substitute for the next job need not reproduce the previous tool.

## 3. A cap on dependence under anticipated interruption

Return to the original press with no reset. For $b$ fixed and $\rho>0$, the optimal rate as $n$ increases rises towards the finite solution

$$
2^R(1-2^{-\rho R})=2^b.
$$

This follows by extending the positive geometric sum in the main equation. At $\rho=1$ the limit is $\log_2(2^b+1)$. The optimal number of failures per interruption has a truncated geometric distribution with ratio $2^{-\rho R}$, so its mean is at most $1/(2^{\rho R}-1)$ for $R>0$. A fixed risk of losing the register changes the optimum before long searches become routine.

With a fixed finite reset cost $c$ the lower bound $n/(1+\rho c)$ instead grows without bound as $n$ grows. Each increase in $n$ describes a wider apparatus. This is a comparison of different matched experiments, never a free expansion of the hardware inside one hand.

## 4. Give the reporting channel its own independent output

In the basic press the report is a deterministic summary of the face. If the same $b$ slots can instead produce fresh outcomes, grant the builder any joint distribution of face and report. The successor reads the report. There are now $K$ distinct histories in each search row, one for each report, with $M$ rows. A separate order can be used for every report. Consequently

$$
2^R=K\sum_{j=0}^{M-1}2^{-\rho R j}.
$$

For an upper bound, given each report the proposed order tests at most one new face per attempt. For attainment choose uniform reports, then the optimal conditional law on the ordered faces. The order may even be identical across reports. Reserving a channel for a deterministic backup has an opportunity cost if it could have served independent work.

These controls put the dependence in a particular place. A growing number of consequential requirements, a restricted means of passing them on and a real cost of finding or rebuilding what is missing are all doing work. The number of distinct pasts alone does not determine the price.
