# When the flow reshapes its own channels

*Study 21 · [The cross-section](Flow.md) · [Branching depth](Depth.md) · [Checks](checks.txt)*

**Two equally wide pipes favour an even split of traffic. Let the pipes exchange capacity in response to shear while the requested flows stay fixed. Under the adjustment law below, every unequal positive split eventually costs less pumping power than the even split. The crossover occurs exactly once.**

This comparison concerns viscous pumping power. The usefulness of each destination, the work of maintaining the controller and the cost of moving the walls are separate terms.

## 1. What can be varied?

Take $n$ long circular pipes of equal fixed length $\ell$ with a combined internal fluid volume $V=\pi\ell\sum_i r_i^2$. Incompressible Newtonian fluid of viscosity $\mu$ is delivered at fixed rates $Q_i=Qp_i$, $p_i>0$. Use the [fully developed laminar law](https://openstax.org/books/college-physics-2e/pages/12-4-viscosity-and-laminar-flow-poiseuilles-law) throughout. Assume the chosen flows remain laminar and geometric changes are slow compared with relaxation of the fluid. The analysis is quasistatic. Separate pressure drops are allowed. Equal lengths and constant volume give the capacity shares $x_i=\pi\ell r_i^2/V$ with $\sum_i x_i=1$.

$$
W=\sum_i\frac{8\mu\ell Q_i^2}{\pi r_i^4}
=W_0 E(x,p),\qquad
W_0=\frac{8\pi\mu\ell^3Q^2}{V^2},\qquad
E(x,p)=\sum_i\frac{p_i^2}{x_i^2}.
$$

$W_0$ is a unit of power, the dissipation of one pipe of the same length using all the available volume. No policy in the comparison receives a free pipe. Constant internal volume is an explicit design constraint. It need not be the same as constant wall mass.

At the common initial state $x_i=1/n$,

$$
E_{\rm initial}=n^2\sum_i p_i^2=\frac{n^2}{D_2(p)} .
$$

The even split $p_i=1/n$ requires $E=n$. For every other positive split $D_2<n$, so the initial cost is higher.

## 2. A physical feedback law

The magnitude of the wall shear stress is $\tau_i=4\mu Q_i/(\pi r_i^3)$ from the parabolic velocity profile. Thus $s_i=p_i^2/x_i^3$ is proportional to $\tau_i^2$ with a common constant. Give each channel a relative expansion rate proportional to excess squared shear. Use dimensionless adaptation time and subtract the volume-weighted mean to return the released capacity to the pool,

$$
\dot x_i=x_i(s_i-E),\qquad E=\sum_j x_j s_j.
$$

This is a proposed rule for this apparatus, inspired by [models of vessel adaptation](https://pmc.ncbi.nlm.nih.gov/articles/PMC4280154/). The weighted mean is a common signal. No claim is made that real vascular networks obey this exact rule. It conserves $\sum x_i$ and uses no entropy calculation.

**Dissipation decreases.** Direct differentiation at fixed $p$ gives

$$
\dot E=-2\sum_i x_i(s_i-E)^2\le0.
$$

Every channel retains $x_i\ge p_i/\sqrt{E(0)}>0$. Put $y_i=x_i^3/p_i^2$. Then $\dot y_i=3-3Ey_i$. Differences between any pair of $y_i$ shrink as $\exp[-3\int_0^t E\,dt]$. Since $E\ge \sum_i p_i^2>0$, these differences vanish. Normalisation therefore forces

$$
x_i^*=\frac{p_i^{2/3}}{\sum_j p_j^{2/3}},\qquad
\boxed{E_*=\left(\sum_j p_j^{2/3}\right)^3=D_{2/3}(p)}.
$$

The same allocation follows by minimising the strictly convex $E$ under $\sum_i x_i=1$. It gives $r_i^3\propto Q_i$, the classical [Murray scaling](https://pmc.ncbi.nlm.nih.gov/articles/PMC4971259/). Here the response law reaches that optimum without a designer computing it.

**Reversal.** Uniform flow stays at cost $n$. Every fixed positive nonuniform flow begins above $n$, decreases strictly and ends below $n$ since $D_{2/3}<n$. Hence exactly one crossing. Also $\int_0^t(E-n)\,dt$ initially increases, then decreases without bound. The cumulative pumping cost crosses once later. Adding a fixed finite nonnegative cost to the adapting policy delays that cumulative win. A continuing excess overhead at least as large as the asymptotic saving could prevent it. None of this presumes that unequal delivery has equal value to the receivers.

| Two pipes, fixed total volume and throughput | Initial $W/W_0$ | Final capacity shares | Final $W/W_0$ |
|---|---:|---|---:|
| 50% / 50% | 2.000 | 50% / 50% | 2.000 |
| 80% / 20% | 2.720 | 71.590% / 28.410% | 1.744 |

One can verify the trajectory independently. Put $F(u)=\sum_i(x_i(0)^3+u p_i^2)^{1/3}$. Then $x_i(t)=(x_i(0)^3+u p_i^2)^{1/3}/F(u)$ with $u(0)=0$ and $\dot u=3F(u)^3$ solves the equation. Substitution gives $E=d(F^3)/du$. These identities provide a scalar check on the full update.

The initial and final responses involve two different orders with opposite dependence on breadth. There is no reason to assume one order moving continuously from two to two-thirds will represent every intermediate comparison.

## 3. The resource exponent

More generally suppose the pressure law is $\Delta P_i=k Q_i^m/r_i^b$ and the resource is $R=\sum_i r_i^d$ with identical coefficients and $m,b,d>0$. Define $\gamma=b/d$ and $x_i=r_i^d/R$. In units $k Q^{m+1}R^{-\gamma}$ the power is $\sum_i p_i^{m+1}/x_i^\gamma$. It is strictly convex on the positive simplex. Equating derivatives at fixed sum gives

$$
q_*=\frac{m+1}{1+\gamma},\quad
x_i^*\propto p_i^{q_*},\quad
E_*=\left(\sum_i p_i^{q_*}\right)^{1+\gamma}
=D_{q_*}^{\,\gamma-m}.
$$

The order for fixed equal pipes is $m+1$. After optimisation the exponent is divided by $1+\gamma$. Breadth saves pumping power when $m>\gamma$ and costs power when $m<\gamma$. At $m=\gamma$ the optimum is one for all laws. Although $q_*=1$ there, the cost does not rank distributions by Shannon. Rather, $\partial_\gamma \log_2 E_*|_{\gamma=m}=\log_2 D_1(p)$ at fixed $m$. The derivative measures sensitivity to a change in the resource constraint.

### Common pressure heads

Passive parallel tubes between the same two pressure heads obey $p_i^m/x_i^\gamma=\text{constant}$. If their radii must deliver specified $p_i$, the only allocation is $x_i\propto p_i^{m/\gamma}$. The corresponding power is $D_{m/\gamma}^{\gamma-m}$. For laminar flow and a volume constraint the order is $1/2$. This differs from $2/3$ because the independently adjustable drops are now unavailable.

If the heads are common and the split can change, laminar flow gives $p_i=x_i^2/\sum_j x_j^2$. At fixed total throughput, substituting this relation into the squared-shear rule yields $\dot x_i=x_i(x_i-\sum_j x_j^2)/(\sum_j x_j^2)^2$. Uniform pipes remain uniform. Any larger pipe gains relative to a smaller one since the derivative of their log ratio has the sign of their difference. The preceding prescribed-flow crossing theorem does not apply.

### A single future at a time

Suppose the pipes are sized once, before a random vector of flow fractions $P$ is revealed. In the laminar example the minimum expected dissipation in the same units is $(\sum_i (\mathbb E P_i^2)^{1/3})^3$. This follows by replacing $p_i^2$ in the objective with its mean. If all flow uses one random route with chances $p_i$, the result is $(\sum_i p_i^{1/3})^3=D_{1/3}(p)^2$. If instead all flows coexist in deterministic proportions $p_i$, the result is $D_{2/3}(p)$. The distinction is physical. Exclusive alternatives can affect a common design before the draw without ever sharing a pipe simultaneously.
