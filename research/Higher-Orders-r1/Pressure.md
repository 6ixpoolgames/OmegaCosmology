# What physical problem selects an order above one?

*Study 19 · [Which order should measure lushness?](Orders.md) · Chapter 10 · [Fixed leases](../Finite-Pressure-r1/Finite_pressure.md)*

**One additional physical clock makes every order above one obtainable in the same pressure experiment.** The order is set by the ratio between the rate at which the burden grows and the rate at which the opportunity to operate expires.

## 1. A second way for service to end

As in Book I, route $i$ will be used with probability $p_i>0$. An adversary distributes one unit of load in shares $q_i\ge0$ summing to one before learning the route. The load doubles each time unit and can never be moved. The additional time before the chosen route fails is $t_i=-\log_2 q_i$, infinite at zero share. Without another end to the service, the least mean time is $H_1(p)$, attained at $q=p$.

Keep the criterion of **ordinary mean service time**. Let an independent clock close the entire operation at an unknown time $D$ with

$$
\Pr(D>t)=2^{-\gamma t},\qquad \gamma>0.
$$

The allocator must act before learning the deadline as well as the route. Conditional on route $i$ the mean extra time is

$$
\mathbb E\min(D,t_i)=\int_0^{t_i}2^{-\gamma t}\,dt
=\frac{1-q_i^\gamma}{\gamma\ln 2}.
$$

The most damaging allocation now maximises $\sum_i p_i q_i^\gamma$.

## 2. The order is determined

For $0<\gamma<1$ the objective is strictly concave. Its derivative at zero share is infinite. Equate the marginal effects of a unit of load to obtain

$$
\alpha=\frac{1}{1-\gamma},\qquad
q_i^*=\frac{p_i^\alpha}{\sum_j p_j^\alpha}.
$$

Substituting gives the least mean time

$$
\boxed{F_\gamma(p)=
\frac{1-2^{-\gamma H_\alpha(p)}}{\gamma\ln 2}.}
$$

Thus the guaranteed mean time is strictly increasing in $H_\alpha$ at fixed $\gamma$. An order-two bit of breadth need not buy a full doubling period. Its time contribution depends on how much time was already secured. In units of mean service time the gain saturates at the independent clock's own mean.

For $\gamma\ge1$, $q_i^\gamma\le q_i$ gives a maximum of $\max p_i$ by concentrating everything on a most likely route. The ordering becomes that of $H_\infty=-\log_2\max_i p_i$. As $\gamma$ decreases to zero the formula recovers Shannon. If the physical load is $e^{gt}$ and the deadline survival is $e^{-\lambda t}$, use $\gamma=\lambda/g$ and multiply the time in the box by $\ln 2/g$.

| Deadline survival per doubling | Selected order | Most damaging load |
|---|---:|---|
| Certain continuation of this clock | 1 | Proportional to route probability |
| $2^{-1/3}$ | $3/2$ | Proportional to $p_i^{3/2}$ |
| $1/\sqrt2$ | 2 | Proportional to $p_i^2$ |
| $2^{-2/3}$ | 3 | Proportional to $p_i^3$ |
| $1/2$ or less | $\infty$ | All on a most likely route |

For order two the opportunity has a half-life of **two load doublings**. The same power law appears in the mathematically related problem of coding under a random deadline. See [Baer, Rényi to Rényi — Source Coding under Siege](https://arxiv.org/abs/cs/0602067). Here load shares are continuous, no prefix code is required, and the allocator seeks to shorten the service.

## 3. A converse

Suppose a continuous deadline survival function $S(t)$ with $S(0)=1$ gives the load assignment $q_i^*\propto p_i^\alpha$ for every positive finite route law, for one finite order $\alpha\ge1$. The derivative of $\int_0^{-\log_2 x}S(t)\,dt$ at $x>0$ is $-S(-\log_2 x)/(x\ln 2)$. Hence at an interior optimum

$$
p_i S(-\log_2 q_i)/q_i
$$

is the same for all $i$. Any interior allocation can be prescribed by taking $p_i\propto q_i^{1/\alpha}$. Thus $S(-\log_2 x)x^{1/\alpha-1}$ is constant on every pair of coordinates that can occur together. Any two coordinates in $(0,1)$ can each occur with a common third sufficiently small coordinate in separate three-route experiments. The constant is therefore universal, and continuity at one fixes it at one. It follows that

$$
S(t)=2^{-(1-1/\alpha)t}.
$$

This converse assumes the **allocation law**, a stronger observation than the ordinal comparison alone. It does not license replacing an arbitrary deadline by one fitted order. A deterministic lease has a different optimum.

## 4. An existing manuscript comparison changes

Use Appendix E.2. Route laws B and C have respective weights $(9,8,1)$ and $(10,4,4)$ out of eighteen. C has higher Shannon entropy, about $1.436$ versus $1.252$ bits. C also wins at order two since $132<146$ for the sums of squared weights. B wins at order infinity by having the smaller largest probability. They cross at the positive order above one solving

$$
9^\alpha+8^\alpha+1=10^\alpha+2\cdot4^\alpha.
$$

The numerical crossing is at $\alpha\simeq4.12729149$, a deadline half-life of about $1.32$ load doublings. No extra ethical weight on one route was supplied. A change to an independent expiry mechanism alters how much actual service each distribution can sustain.

## 5. Where the interpretation stops

Two recorded histories reaching the same vulnerable service need not be independent targets for an allocator. Sum their probabilities if the same load acts on both. A fresh sealed bit that creates no route does not improve this protection measure. A useful **route distribution** and a **complete history distribution** can give very different answers. The calculation supports a family of operational applications. It gives a reason to expect different physical tasks to select different orders. It has not supplied a rate ratio for the whole universe.
