# Deriving Hill order from the work of expansion

*Study 21 · [Research programme](../Withdrawal-r1/Programme.md) · [Which area carries the flow?](Flow.md) · [Channels that adapt](Adaptation.md) · [The whole tree](Depth.md) · [Checks](checks.txt)*

**The order is the pressure response to compression if we measure breadth by the work of expansion.** For a positive pressure law whose relative response is unchanged by common rescaling of density, the order is the logarithmic slope of pressure against density. The rate of growth of log breadth is the pressure-weighted mean of local expansion rates.

The derivation uses a compressible fluid with an equation of state. [The earlier pressure study](../Higher-Orders-r1/Pressure.md) uses a deadline and hostile allocation. The pressure in that problem has a different definition.

## 1. A test that starts with mechanics

Take positive material parcels of fixed masses $m_i=M p_i$, with $\sum_i p_i=1$, in volumes $V_i$. Use the actual mass density $\rho_i=m_i/V_i$. All parcels obey the same positive continuous pressure law $P(\rho)$ along the chosen thermodynamic path. Assume uniform conditions within each parcel. The fluid does quasistatic work $P_i\,dV_i$ during an expansion. Fix the pressure reference physically, for example by measuring work relative to vacuum. For work against a surrounding pressure use the appropriate net pressure and test its scaling anew.

Give each parcel separately the same infinitesimal **fractional** expansion $dV_i/V_i$. Its work coefficient is $B_i=P_i V_i$. Pressure alone would weight an equal absolute displacement. The volume factor is essential.

Suppose that uniformly compressing every parcel by the same factor leaves the ratios $B_i/B_j$ unchanged for all positive densities and scale factors tested. On the full positive domain this requires

$$
\frac{P(cx)}{P(cy)}=\frac{P(x)}{P(y)}.
$$

Fix a reference density $\rho_0$. With $F(z)=P(z\rho_0)/P(\rho_0)$ the condition is $F(cz)=F(c)F(z)$. Taking logs in log-density coordinates gives the continuous additive equation. Thus $P(\rho)=K\rho^q$. Strictly increasing pressure gives $q>0$. Conversely every such power law passes the test. The scale hypothesis can fail. It is a property to test in the physical system.

$$
\boxed{q=\frac{d\ln P}{d\ln \rho}
=\frac{\rho}{P}\frac{dP}{d\rho}
=\frac{\text{bulk modulus along the specified path}}{P}.}
$$

At fixed composition and temperature an [ideal gas obeys $P\propto\rho$](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/astrophysical-fluid-dynamics/8B7C81A038428F3A4D5B7F27177FB7C0). An ideal gas on a common isentrope with constant heat-capacity ratio instead has a power-law exponent $\gamma$. Equal volumes with a density ratio of two then have work coefficients in the ratio $2^\gamma$. A varying local slope is a local property, with no guarantee of one common order.

## 2. Integrating the measured weights

Write $\theta_i=\dot V_i/V_i$ for the local fractional expansion rate. Normalise the total work rate by the work coefficient for an equal fractional expansion of every parcel. This gives a quantity with units of inverse time,

$$
R=\frac{\sum_i P_i\dot V_i}{\sum_i P_i V_i}
=\sum_i w_i\theta_i,\qquad
w_i=\frac{p_i^q V_i^{1-q}}{\sum_j p_j^q V_j^{1-q}}.
$$

No entropy weight was supplied. These are the shares of pressure work for equal fractional expansions. Now ask for a volume $\mathcal V$ whose fractional rate of change is $R$ under every independent deformation at fixed $p$. Put $S_q=\sum_i p_i^q V_i^{1-q}$. For $q\ne1$, differentiating gives $\dot S_q=(1-q)S_q R$. At one integrate $R=\sum_i p_i\dot{\ln V_i}$. Fix the integration constant by requiring the effective volume to equal actual volume when density is uniform, $V_i=p_i V$. Then

$$
\boxed{\mathcal V_q=
\begin{cases}
\left(\sum_i p_i^q V_i^{1-q}\right)^{1/(1-q)},&q\ne1,\\[4pt]
\displaystyle\prod_i (V_i/p_i)^{p_i},&q=1 .
\end{cases}}
$$

The gradient specifies the result up to a factor depending on $p$ alone. Uniform-density calibration fixes that factor for **each** law. This choice of operational quantity and calibration is explicit. The result is unique under them.

For equal cell volumes $V_i=v$, $\mathcal V_q/v=D_q(p)$. At one this is exactly $\exp[-\sum_i p_i\ln p_i]$. For unequal volumes the basic variable is concentration per unit available volume. Arbitrary subdivision of a uniform cell preserves $\mathcal V_q$. Counting labels instead of physical units would miss that invariance.

An equivalent check starts from the [barotropic pressure potential](https://www.math.ucdavis.edu/~hunter/notes/ham.pdf). Since $de/d\rho=P/\rho^2$, the integrated reversible work done by the fluid from state A to B is

$$
W_{A\to B}=\begin{cases}
\displaystyle\frac{K M^q}{q-1}\left[\mathcal V_q(A)^{1-q}-\mathcal V_q(B)^{1-q}\right],&q\ne1,\\[5pt]
\displaystyle KM\ln\frac{\mathcal V_1(B)}{\mathcal V_1(A)},&q=1 .
\end{cases}
$$

The logarithm at one is the isothermal ideal-gas work relation when $K$ has the corresponding thermodynamic meaning. Heat supplied to hold temperature fixed must be accounted for. This work potential is not the internal energy of an isothermal ideal gas. A larger volume describes an expansion, with no implication that it can be obtained without the required resources.

## 3. A stronger converse for the rate

The scaling hypothesis has a direct experimental alternative. Demand that the normalised work rate $R$ be the logarithmic derivative of **any** state volume under independent changes to the parcels. Put $z_i=\ln(V_i/V_0)$ and $q_i=d\ln P/d\ln\rho$ at parcel $i$. For differentiable positive pressure, $\partial_{z_i}\ln B_i=1-q_i$. Thus for $i\ne j$,

$$
\partial_{z_j}w_i-\partial_{z_i}w_j=w_iw_j(q_j-q_i).
$$

A state function has equal mixed derivatives. Therefore any two independently adjustable parcels must have the same local exponent. If arbitrary pairs of densities can coexist in the test, that exponent must be constant over the connected range. Integration gives the same power law as above.

**A variable local order can make the normalised expansion rate path dependent.** Compressing one chamber and expanding another, then reversing the steps in a different order, can give a nonzero integral of $R$ around a closed loop. The ordinary unnormalised reversible work $\sum_i P_i(V_i)dV_i$ still integrates to zero on that loop. The normalising factor changes during the experiment. There is no free energy from a cycle. A one-parameter path or a constraint forbidding independent variation can hide this test.

## 4. Moving fluid and the rate of breadth

For a smooth positive probability density $f$ on a fixed periodic domain in fixed volume units, let

$$
\partial_t f+\nabla\cdot(f u)=\kappa\Delta f,\qquad
w_q=f^q/\int f^q,\qquad \kappa\ge0.
$$

Here $u$ is the velocity of transport in the selected space. The pressure in the material interpretation is $P(M f)$. Diffusion is an added model for a spreading density. Define $\mathcal V_q=(\int f^q)^{1/(1-q)}$ with the logarithmic limit at one. At fixed order,

$$
\boxed{\frac{d\ln\mathcal V_q}{dt}
=\langle\nabla\cdot u\rangle_{w_q}
+q\kappa\langle|\nabla\ln f|^2\rangle_{w_q}.}
$$

Multiply the continuity equation by $q f^{q-1}$ and integrate by parts. The transport term gives $(1-q)\int f^q\nabla\cdot u$ and diffusion gives $q(1-q)\kappa\int f^{q-2}|\nabla f|^2$. Divide by $(1-q)\int f^q$ and use continuity at one. This is the same method as in [entropy balance calculations for advection and diffusion](https://arxiv.org/abs/1911.00693).

Pure transport of conserved mass reproduces the pressure work rate at the selected order. For divergence-free transport with no diffusion all these fine-grained volumes stay constant, even if the density develops intricate filaments. Diffusion can increase them. This is a statement about a density on the specified space. To count complete histories one must retain the history record. A distribution over current endpoints may merge earlier distinctions.

### If the measured order changes with time

For a single common $q(t)$, also add

$$
\dot q\,\partial_q\ln\mathcal V_q
=-\dot q\,\frac{\int w_q\ln(w_q/f)}{(q-1)^2}.
$$

Differentiate the log of the power integral. At one the coefficient of $\dot q$ tends to $-\tfrac12\operatorname{Var}_f(\ln f)$ by Taylor expansion. An order change alone can move the reported value while the physical distribution is fixed. This term must be isolated before attributing a measured increase to generativity. Spatially varying exponents face the separate integrability test in §3.

## 5. Scope for Omega

The pressure-work test is meaningful where probability shares correspond to a conserved distribution over physically measurable capacity and one can measure or derive the return to widening one region. A pair of exclusive futures need not share a physical reservoir. A conserved probability law alone supplies neither the pressure law nor the reference volumes. The calculation identifies the additional physical relation that would make one Hill order intrinsic to this particular comparison. It cannot by itself establish the ethical priority of maximising that comparison.
