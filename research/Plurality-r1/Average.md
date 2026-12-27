# How large can the last menu be on average?

*Companion to [the argument for plurality](Plurality.md) and [pooled overrides](Pooled.md).*

With eight operators the institution can guarantee itself nine assignments in every run. **The largest average is 64.75.** At that maximum the institution retains all overrides with probability $1/4$ and none with probability $3/4$.

## The bound

All $n\ge1$ operators enter. After their endorsements $L$, the physical menu $S$ is a nonempty subset of the binary assignments. Only then does the independent uniform productivity vector $C$ arrive. The institution picks the assignment $G\in S$ matching the most components of $C$. Write

$$
R(S)=\mathbb E_C\max_{g\in S}\#\{i:g_i=C_i\}-n/2.
$$

Each operator needs at least a $7/8$ chance of getting their endorsed project to justify entry. Since $L_i$ and $C_i$ agree half the time, the chance of matching $C_i$ is at most $3/2-7/8=5/8$. Summing gives $\mathbb E R(S)\le n/8$.

For every realised menu,

$$
\boxed{R(S)\ \ge\ \frac n2\,\frac{|S|-1}{2^n-1}.}
$$

The inequality is strict for $1<|S|<2^n$. Consequently

$$
\boxed{\mathbb E|S|\ \le\ 1+\frac{2^n-1}{4}.}
$$

## Proof

Identify a vector with its set of ones. By [coordinate compression](Pooled.md), moving a set down by deleting a coordinate whenever its lower neighbour is absent, in parallel along one coordinate at a time, preserves size and can only reduce $R$. Repeat to obtain a family $F$ containing every subset of each of its members.

Let $X$ be the set of ones in $C$. The empty assignment already matches $n-|X|$ sites. An optimal member of $F$ can discard all its ones outside $X$, so the additional matches equal the size of the largest member contained in $X$.

Take a uniform random ordering of the $n$ sites. Independently draw $K$ from the binomial law with parameters $n,1/2$. The first $K$ sites in the ordering form a uniform random subset $X$. Write $g_k$ for the fraction of $k$-element subsets in $F$. Along the ordering, once a prefix leaves $F$, all longer prefixes are outside. Thus $g_k$ decreases weakly with $k$. Whenever $K\ge k$ and the first $k$ sites belong to $F$ as a set, at least $k$ additional matches are possible. Summing these tail bounds gives

$$
R(S)\ge R(F)\ge\sum_{k=1}^n\Pr(K\ge k)\,g_k.
$$

The weights on the right favour small sets compared with counting every nonempty subset equally. Indeed

$$
a_k=\frac{\Pr(K\ge k)}{\binom nk}
=2^{-n}\sum_{j=0}^{n-k}\frac{\binom{n-k}{j}}{\binom{k+j}{j}}
$$

decreases strictly with $k$. Under weights proportional to $\binom nk$ on $k=1,\dots,n$, the mean of $a_k g_k$ is at least the product of the means. To see this, draw two independent indices $i,j$ with those weights and average $(a_i-a_j)(g_i-g_j)\ge0$. Hence

$$
\sum_{k=1}^n\Pr(K\ge k)g_k
\ \ge\ \frac{\mathbb E K}{2^n-1}\sum_{k=1}^n\binom nk g_k
=\frac n2\,\frac{|S|-1}{2^n-1}.
$$

At intermediate sizes $g_1>0$ and $g_n=0$, making the comparison strict.

## What equality requires

Only singleton and full menus can occur at the maximum. The full menu must occur with probability $1/4$. The singleton must be $\{L\}$ almost surely. Any other fixed assignment would sometimes break an agreement between $L_i$ and $C_i$, wasting part of the participation bound.

An independent lottery after calibration implements this. With probability $3/4$ lock in the operators' nominations. Otherwise leave every assignment open. Truthful nomination is optimal. Each operator gets their project with probability $3/4+(1/4)(1/2)=7/8$, and entry at indifference attains 13.25 whole bits per site. Use the same lottery records in every comparison. The size of the unused menu earns no bits.

More generally, if the required success probability is $1-e$ with $0\le e\le1/2$, the budget becomes $\mathbb E R(S)\le ne$. Opening every option with probability $2e$ and locking the nominations otherwise attains the sharp mean $1+2e(2^n-1)$.

This maximises the arithmetic mean of the number of assignments. On a typical run of the optimal lottery the institution has a single option. The [guaranteed menu](Pooled.md) answers a different question.
