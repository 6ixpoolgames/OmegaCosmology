# Which Hill order does a fluid select?

*Study 21 · [Programme](../Withdrawal-r1/Programme.md) · [Pressure work](Pressure-work.md) · [Changing the channels](Adaptation.md) · [The whole tree](Depth.md) · [Numerical checks](checks.txt)*

**Under a power law, a Hill number counts the equally loaded, identical channels needed to reproduce a given physical effect at the same total flow. The effect must be specified first. The very same cross-section has an order-two area for momentum and an order-three area for kinetic energy.**

The result below has three levels. A cross-section tells us how the flow is distributed. A measured response determines how that distribution enters one consequence. The resource constraint determines how the geometry itself can respond.

## 1. Derive the area before counting the channels

Take a cross-section of a steady incompressible flow of constant density $\rho$. Assume parallel velocities with nonnegative normal speed $u(x)$ and positive total volume rate $Q$. The same calculations apply instantaneously under these kinematic assumptions.

$$
Q=\int u\,dA,\qquad dP=\frac{u}{Q}\,dA.
$$

Sample uniformly from the volume crossing the section during a short interval. Its location on the section has probability measure $P$. This is an operational meaning for the probabilities. A fast region receives a larger share of the traffic even if its area is small.

Let $h(u)$ be the local quantity transported per unit of fluid volume or a load paid per unit volume. For this experiment it depends only on speed. The total rate is

$$
J=\int u\,h(u)\,dA=Q\,\mathbb E_P h(u).
$$

Define the effective area $A_*$ by requiring a uniform stream of the same total flow to reproduce $J$. Its speed must be $Q/A_*$. For continuous strictly monotone $h$,

$$
\boxed{A_*=\frac{Q}{h^{-1}(\mathbb E_P h(u))}.}
$$

This equation requires no entropy assumption. It also works if no single entropy order is adequate. Uniform flow is an equivalent reference profile. It need not be the velocity profile of a real pipe with no slip at the wall.

If $h(u)=c+d(u/u_0)^m$ for a reference speed $u_0$, $m\ne0$ and $d\ne0$, then the constant cancels and

$$
A_*=\frac{Q}{(\mathbb E_P u^m)^{1/m}}
=\left[\int (u/Q)^q\,dA\right]^{1/(1-q)}
\equiv A_q,\qquad \boxed{q=1+m}.
$$

The extra one comes from sampling *the fluid crossing the section*. It already contributes one factor of speed. Restrict to $q>0$ and finite moments. At $q=1$, take $h(u)=c+d\ln(u/u_0)$ on positive speeds. Then $A_1=(Q/u_0)\exp[-\mathbb E_P\ln(u/u_0)]$. A constant quantity per volume, including volume itself, leaves every area tied. It does not select Shannon.

On uniform patches of areas $a_i$ with flow shares $p_i=Q_i/Q$,

$$
A_q=\left[\sum_i a_i^{1-q} p_i^q\right]^{1/(1-q)}.
$$

For equal areas $a_i=a$ this gives $A_q/a=D_q(p)$, the [Hill number](https://web.stanford.edu/group/rosenberglab/papers/GressRosenberg2024-BioSystems.pdf). When $q=1$ use the limit $A_1=a\exp(-\sum_i p_i\ln p_i)$ for equal patches. Throughout the notes $D_q$ denotes effective count, also written $L_q$ in the earlier studies.

For unequal areas the ratio $A_q/A$ depends on the mismatch between flow shares $p_i$ and area shares $a_i/A$. If a uniform patch is subdivided into labels in proportion to area, its contribution to the integral stays fixed. The raw label count can grow indefinitely. This is where an actual reference measure matters in moving from fluid area to distinct futures.

## 2. One fluid gives two exact orders

The standard [momentum and energy flux equations](https://personalpages.manchester.ac.uk/staff/david.d.apsley/lectures/hydraulics2/t1.pdf) give the following identities for the advected quantities. They exclude pressure forces and other terms in the full balances.

| What crosses the section | Quantity per volume | Total rate | Effective area |
|---|---|---|---|
| Axial momentum | $\rho u$ | $\rho\int u^2 dA$ | $A_2=\rho Q^2/J_{\rm mom}$ |
| Kinetic energy | $\rho u^2/2$ | $(\rho/2)\int u^3 dA$ | $A_3=\sqrt{\rho Q^3/(2J_{\rm kin})}$ |

For a fully developed laminar flow in a circular pipe of radius $R$, $u(r)=2\bar u(1-r^2/R^2)$ with $\bar u=Q/A$. Changing variable to $r^2/R^2$ gives

$$
\frac1A\int (u/\bar u)^q\,dA=\frac{2^q}{q+1},
\qquad
\frac{A_q}{A}=\left(\frac{q+1}{2^q}\right)^{1/(q-1)}.
$$

Thus $A_2/A=3/4$ and $A_3/A=1/\sqrt2$. The Shannon limit is $\sqrt e/2$. Momentum and energy each identify an area without asking anyone how much to privilege a probable outcome. A change of diameter at the same profile shape scales both areas, leaving their orders unchanged.

## 3. When is a fixed order forced?

Assume every pair of positive speeds in an interval and every mixing proportion by flux can be tested. This is feasible in the ideal comparison by taking areas proportional to the desired flow shares divided by speeds. For fixed $q$ let $\psi(u)=(u/u_0)^{q-1}$, or $\ln(u/u_0)$ at one.

**Converse.** The equivalent area is exactly $A_q$ for every such test if and only if $h$ is an affine function of $\psi$ with nonzero slope.

**Proof.** Equality of the two equivalent speeds implies that $h\circ\psi^{-1}$ sends every weighted average of two inputs to the corresponding weighted average of the outputs. Its graph on every interval is the line segment joining its endpoints. Thus it is affine. Substitution proves sufficiency. This is the equality argument for [quasi-arithmetic means](https://arxiv.org/abs/1406.0064). $\square$

A local test also follows. Take speeds $u+\epsilon X$ sampled by flux with bounded $X$, zero mean and unit variance. Taylor expansion of the equivalent speed yields $u+\epsilon^2 h''(u)/(2h'(u))+o(\epsilon^2)$ if $h$ is twice continuously differentiable with nonzero derivative. Matching the power mean gives

$$
\boxed{q_{\rm local}(u)=2+\frac{u h''(u)}{h'(u)}.}
$$

If this is a positive constant on the speed range then integration gives precisely the power or logarithmic laws above. If it varies, this is only a second-order description of small contrasts. A negative value cannot describe a positive Hill order in this test. A single observed distribution cannot establish the converse.

## 4. The order of resource loss

Now treat each equal channel as a unit and use its mean speed, or equivalently its flow $F$ at fixed geometry. Let $\Delta P(F)$ be its pressure loss and $W(F)=F\Delta P(F)$ its dissipation rate. Prescribe total throughput $Q$ and shares $p_i$ in the bank. These may require separate downstream pressures or controls. Identical, unobstructed passive pipes between the same two reservoirs would divide flow equally.

A law $\Delta P=kF^m$ gives

$$
W_{\rm bank}=kQ^{1+m}\sum_i p_i^{1+m}
=\frac{kQ^{1+m}}{D_{1+m}(p)^m}.
$$

The [Darcy–Weisbach equation](https://handbook.ashrae.org/handbooks/F21/IP/F21_Ch03/F21_Ch03_ip.aspx) gives $\Delta P=f_D(\ell/d)\rho u^2/2$. At fixed geometry and fluid, Reynolds number is proportional to $F$. If $f_D\propto{\rm Re}^{-\beta}$ throughout the operating range, then $q=3-\beta$. Laminar pipe friction gives $q=2$. The fully rough high-Reynolds limit gives $q=3$ when the same friction factor applies to each channel. General turbulent friction need not be a power. A diameter change can move the flow between regimes.

For a linear plus quadratic pressure loss, as in a [Darcy–Forchheimer model](https://api.openfoam.com/2406/classFoam_1_1porosityModels_1_1DarcyForchheimer.html), let $\Delta P=aF+bF^2$ with both coefficients positive. Then

$$
\boxed{W_{\rm bank}=\frac{aQ^2}{D_2}+\frac{bQ^3}{D_3^2}.}
$$

Two orders coexist. The exact uniform equivalent count solves $W_{\rm bank}=aQ^2/N+bQ^3/N^2$. The local weak-contrast test gives $2+2bF/(a+2bF)$. The [earlier split test](../Generative-Orders-r1/Orders.md) instead uses the saving $B(F)=W(F)-2W(F/2)=aF^2/2+3bF^3/4$. Its estimate is $\log_2[B(F)/B(F/2)]$. The two finite tests can differ. They agree exactly for pure powers with positive split saving.

If the power budget is $W_0$ and the route law can be held fixed, the available flow for a pure loss law is $Q_{\max}=(W_0/k)^{1/q}D_q^{(q-1)/q}$. Alternatively a separate productive machine costing $e$ joules per new operation can use at most $[W_0-W_{\rm bank}]_+/e$ operations per second from the remaining power, provided the delivery itself is feasible. Higher order is relevant to generation here because of an explicit resource constraint.

## 5. When probabilities stand for unrealised alternatives

Take $N$ equal simultaneous streams, each routed independently with law $p$. If $X_i$ arrive at channel $i$, its actual flow is $QX_i/N$. With an identical quadratic dissipation coefficient $k$, the binomial second moment gives

$$
\frac{\mathbb E W}{kQ^2}=\frac1N+\left(1-\frac1N\right)\frac1{D_2(p)}.
$$

One mutually exclusive draw gives no dependence on breadth. With many concurrent draws the fluid expression emerges. Perfectly synchronised routings give the one-draw answer for any $N$. Another legitimate coupling is to size a common structure before learning what is demanded, as in [the adaptation calculation](Adaptation.md).

A fluid is a physical instance of the mathematics. Probability alone does not have viscosity. An application to Omega must identify what uses a common resource, what is conserved, how separate branches affect that resource, and which later distinction the saved work actually enables.
