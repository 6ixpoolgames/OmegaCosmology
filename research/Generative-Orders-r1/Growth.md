# A generative process with an order set by growth, expiry and capacity

*Study 20 · [The general theorem](Orders.md) · [The finite machine](Machines.md) · [Checks](verify.js)*

**An exponentially growing number of starters, an independent stopping clock and $K$ sockets per site give an effective order $q=\min(\lambda/g,K+1)$ in the limit of rare connection with a sufficiently large fuel supply. At equal growth and expiry rates the leading gain follows Shannon. With a fixed fuel cap the ultimate low-connection order is instead $K+1$, provided overload is possible.**

This result concerns extra working machines produced by distributing attempts over the available sites. The change in output between two policies is the quantity being ranked. The lower-order terms in the output can be much larger and common to both policies.

## 1. From two clocks to a supply of attempts

Start with one builder. Each builder makes one additional builder at rate $g>0$, independently. A common independent clock of rate $\lambda>0$ closes the construction phase. Each surviving builder can now make one attempt. A reserve of $L$ places can stop further births at $L$. The construction time can also be capped explicitly.

First remove both caps. At $n$ builders, the chance of another birth before closing is $n/(n+\rho)$, where $\rho=\lambda/g$. The probability that exactly $n$ builders attempt the work is therefore

$$
a_n=\frac{\rho}{n+\rho}\prod_{j=1}^{n-1}\frac{j}{j+\rho}
=\frac{\rho\,\Gamma(1+\rho)\Gamma(n)}{\Gamma(n+1+\rho)}
\sim c n^{-1-\rho},\quad c=\rho\,\Gamma(1+\rho).
$$

This is the [Yule–Simon distribution](https://docs.scipy.org/doc/scipy-1.5.3/reference/tutorial/stats/discrete_yulesimon.html). The clock ratio determines the prevalence of very large batches. A routing decision does not affect those clocks in this experiment. The founder count has finite mean only for $\rho>1$. The capped model in §4 avoids unbounded expenditure. No indefinitely growing phase is assumed physically realisable.

## 2. Which part of that growth matters to the output?

Use the [socket experiment](Machines.md). Attempts are independent given the batch size $N$. A particular site receives each attempt with probability $x=sp_i$. Its mean output is

$$
f(x)=\sum_{n\ge1} a_n\,\mathbb E\min(K,\operatorname{Bin}(n,x)).
$$

Only a finite number of sockets can be filled. This is bounded and continuous even if the uncapped mean number of attempts is infinite. For a fixed batch of size $n$, the derivative is $n$ times the probability that fewer than $K$ of the other $n-1$ attempts would land at the site. The derivative follows by varying each Bernoulli probability separately. Differentiating the binomial tail gives, for $0<x<1$,

$$
C(x)=-f''(x)
=K x^{K-1}\sum_{n\ge K+1}a_n n {n-1\choose K}(1-x)^{n-K-1}\ge0.
$$

Differentiation is justified on compact subintervals by exponential decay. The sign is a consequence of the physical capacity. For any batch distribution with $a_n\sim c n^{-1-\rho}$ one obtains

$$
C(x)\sim
\begin{cases}
\frac{c\,\Gamma(K+1-\rho)}{(K-1)!}x^{\rho-2},&0<\rho<K+1,\\[3pt]
\frac{c}{(K-1)!}x^{K-1}\ln(1/x),&\rho=K+1,\\[3pt]
\frac{\mathbb E[N(N-1)\cdots(N-K)]}{(K-1)!}x^{K-1},&\rho>K+1.
\end{cases}
$$

Indeed, after taking out $x^{K-1}(1-x)^{-K-1}$ the series coefficients are asymptotic to $c n^{K-\rho}/(K-1)!$. Write $y=-\ln(1-x)\sim x$. Below the boundary, multiplying the series by $y^{K+1-\rho}$ gives the integral of $t^{K-\rho}e^{-t}$ by Riemann sums. The integrable power at zero and the exponential tail bound the discarded ends. At equality use $\sum_{n\ge1}(1-x)^n/n=\ln(1/x)$. Above it, sum the integrable coefficients at zero. The third case applies to any finite positive factorial moment of that order, even without a power tail.

## 3. From the response to the order

For $0\le p\le1$, twice integrating the curvature with the chord fixed at both ends gives

$$
f(sp)-p f(s)=s^2\int_0^1 [\min(p,u)-pu]\, C(su)\,du.
$$

One may integrate first on a closed interval away from zero and take the limit using continuity and the bounds above. The kernel vanishes linearly at zero. It is enough that $q>0$ for the integral with $u^{q-2}$ to converge.

Write $q=\min(\rho,K+1)$, let $c_*$ be the corresponding positive coefficient in §2, and let $\ell(s)$ be $\ln(1/s)$ at $\rho=K+1$ and one elsewhere. Divide by $c_*s^q\ell(s)$ and take the limit. An integrable bound is a constant times $u^{q-1}(1+|\ln u|)$. The integral of the limiting kernel gives

$$
\frac{G_s(p)-f(s)}{c_*s^q\ell(s)}\longrightarrow
\begin{cases}
\frac{\sum_i p_i^q-1}{q(1-q)},&q\ne1,\\[4pt]
-\sum_i p_i\ln p_i,&q=1 .
\end{cases}
$$

The right side is strictly increasing in $D_q(p)$. Dividing by the value on the fair split gives exactly [the normalised gain](Orders.md). Both the power and its sign have now been derived from the construction and the sockets. With one socket the order cannot exceed two in this limit. With two sockets it can reach three.

A finite-budget interpretation of $q=1$ is essential. At $g=\lambda$ the unlimited Yule example has infinite expected input. It still has bounded output per site. Retaining a fresh random ticket for every attempt can give infinite entropy in that idealisation. Use the capped version for full records. Shannon here describes the shape of the *extra generation* bought by a spread of destinations.

## 4. Finite fuel and finite time

Let $N_L=\min(N,L)$. Truncation changes the expected output of a given site by at most $K\Pr(N>L)=O(L^{-\rho})$. A common time limit $T$ changes it by at most a further $K e^{-\lambda T}$. For a fixed number of sites these bounds also control the total up to that number. The two policies face the same limits at each comparison.

- **Fixed $L$ and $s\downarrow0$.** If $\Pr(N_L>K)>0$, the first nonlinear term is $-\mathbb E\binom{N_L}{K+1}s^{K+1}P_{K+1}$. The order is $K+1$. If no batch can exceed capacity, all routings have equal output.
- **Growing $L$ with $sL\to0$.** In the curvature sum $(1-x)^{n-K-1}=1+o(1)$ uniformly for $x\le s$ and $n\le L$. The coefficient can change with $L$, but the normalised shape still tends to order $K+1$ when overload is possible.
- **Growing $L$ with $sL\to\infty$.** The fuel error is $o(s^q\ell(s))$, so the uncapped order holds. One can also impose $T=g^{-1}\ln L$, for which the time error is of the same order as the fuel bound. For instance $L=\lceil s^{-2}\rceil$ works. These are finite experiments, each with its own common budget. This construction does not compare unlike presents.
- **Intermediate scales.** For $sL$ of order one the full truncated response may be needed. Inferring one exact order from the instantaneous ratio of clocks is unwarranted.

The finite cap and low-traffic limits need not commute. This provides a concrete meaning for a scale-dependent order. It does not imply that every physical problem at every scale has one.

## 5. Shannon with finite mean expenditure

Infinite mean stock is avoidable even in a model without a hard cap. Consider environments in which each run first draws an expiry rate $\rho=\lambda/g$ in $(1,2)$ with density $2(\rho-1)$. Use a common routing law independent of this draw. This is a different physical assumption from a single constant expiry rate. For each fixed $\rho$ the expected population at expiry is $\rho/(\rho-1)$, by averaging $e^{gt}$ over the exponential closing time. In the mixture

$$
\mathbb E N=\int_1^2 2(\rho-1)\frac{\rho}{\rho-1}\,d\rho=3.
$$

The expected number of attempts is finite. Each run still needs a random stock with no hard upper bound. The distribution has

$$
a_n\sim\frac{2}{n^2(\ln n)^2}.
$$

To see this, use the gamma ratio in §1, whose leading approximation is uniform on $[1,2]$ by Stirling's formula. Put $v=(\rho-1)\ln n$ in the mixture integral. After extracting $2n^{-2}/(\ln n)^2$, the remaining integral tends to $\int_0^\infty v e^{-v}\,dv=1$ since $\rho\Gamma(1+\rho)$ is bounded and tends to one at the lower endpoint.

The curvature calculation of §2 now gives $C(x)\sim 2/[x\ln^2(1/x)]$ for every fixed $K\ge1$. In the Riemann sum with $y=-\ln(1-x)$, the factor $(\ln(1/y)/\ln n)^2$ tends to one at fixed $ny>0$. It is bounded by four for $n\ge y^{-1/2}$. The terms below that cutoff contribute at most a constant times $y^{K/2}\ln^2(1/y)$ after rescaling, which tends to zero. In the chord integral of §3 the corresponding log ratio is bounded by one. Hence

$$
G_s(p)-f(s)=\frac{2s}{\ln^2(1/s)}
\left[-\sum_i p_i\ln p_i+o(1)\right].
$$

The normalised gain tends to Shannon. No single rate in this mixture has equal growth and expiry. Runs arbitrarily close to equality determine the limiting response. The gain becomes small in absolute units. A fixed maximum stock would restore the capacity result of §4. This example establishes finite mean use, without claiming that an uncapped machine could be built in a finite closed world.

## 6. Scope

The calculation concerns a classical stochastic apparatus. Every new starter is an actual system, with its own budget. A finite stock of sites and independent draws are explicit assumptions. No two exclusive futures physically collide. Increasing $N$ by copying a previous route choice changes the independence assumption and can eliminate the effect.

The connection law, capacity and clock distribution have to be justified for the system being studied. With symmetric routes and fixed stock, the expected number of working generators can be measured before anyone selects an entropy. Whether a particular record of all consequences should be judged by one order is a different claim.
