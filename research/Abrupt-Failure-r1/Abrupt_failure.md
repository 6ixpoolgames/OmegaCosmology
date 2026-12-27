# Abrupt failure and manufactured access

*Omega Cosmology · research note 3 · 13 December 2026*

**A structure can lose its entire advantage in one event, lose it almost surely, and still beat every finite head start in the entropy of recorded histories.** The distinction is between the lifetime of one structure and the distribution of lifetimes across its possible histories.

The model below gives the middle case of the rate and offset argument. With two independent ways to fail, the gain per unit time falls as $1/t$ and the accumulated gain grows as $\ln t$. All transition rates are constant. The decay comes from the time it takes an unbiased random walker to reach a particular bond.

The result has two versions. One unbounded system beats any fixed initial cost against a local thermal launch. A family of finite systems can beat arbitrarily large additional fixed costs against immediate uniform dispersal over the entire finite device. Each individual finite system has a ceiling.

## 1. The short argument

Suppose a preparation costs $C$ bits of immediate history entropy. Until the first failure at time $\tau$ it confers an excess of $b>0$ bits per unit time. Once it fails, the two options have the same prospective contribution. Suppose all other contributions cancel in the comparison. Section 2 constructs a law with exactly these properties.

At horizon $T$ the difference in bits is

$$
D(T)=-C+b\int_0^T\Pr(\tau>t)\,dt
     =-C+b\,\mathbb E[\min(\tau,T)].
$$

The last identity follows by integrating the indicator of still being alive and averaging. The integration counts each new distinction once. It never adds up the levels of an already accumulated profile.

**For constant excess until failure, every finite head start is eventually beaten exactly when the mean lifetime is infinite.** A particular finite cost can be beaten with a finite mean lifetime. The condition then is $b\,\mathbb E\tau>C$.

Failure with probability one says only that $\Pr(\tau>t)$ tends to zero. The area under the curve can still be infinite. An individual history can end early and earn very little. No conclusion about the typical history follows from a divergent mean.

## 2. A fixed local law

Take two separate tracks with one freely diffusing particle on each. One bond of each track passes through the same device. Each particle starts immediately beside its marked bond. A crossing of either bond scrambles the device's gate. Think of a fragile setting lost on first contact. The particles continue to move after contact.

The device has a binary gate and two binary degrees of freedom $x,y$. Each particle carries one further bit, its lane. All configurations have equal energy.

| Event | Constant rate | Transition |
|---|---:|---|
| Particle hop to either specified neighbour | $\kappa$ per direction | On an ordinary bond the outgoing lane is chosen fairly. On a marked bond the particle keeps its lane and the gate is chosen fairly instead. |
| Internal move | $\lambda$ in total | Flip exactly one of $x,y$. With an open gate choose equally. With a closed gate choose in proportions $\epsilon$ and $1-\epsilon$, where $0<\epsilon<1/2$. |

On each particle hop there are two equally likely physical destinations, including at the marked bond. The lane makes their number equal. Every transition has the same rate as its reverse. For instance, any incoming lane can reach either outgoing lane on an ordinary bond at rate $\kappa/2$, and the reverse has rate $\kappa/2$. A marked bond has the identical property for the gate. An internal flip leaves the gate unchanged.

The total escape rate is $4\kappa+\lambda$ at every state. There are ten possible next states everywhere. The two preparations use the same hardware, the same movement rates and the same law of waiting times. All subsequent interactions are local and independent of the date. On finite rings of at least three sites the chain is irreducible and satisfies detailed balance with the uniform equilibrium. On infinite tracks the rates are symmetric but there is no uniform probability over all positions.

The initial comparison is local. Both launch policies leave the particles beside the marked bonds and randomise the lanes and $x,y$ equally. A keeps the initial gate open. B releases it to an unbiased thermal choice. A pays one bit. This uses an initially available setting. No operation extracts an ordered bit from an equilibrium bath for free.

**What fails abruptly?** At the first crossing, the new gate is independent of the old one. Under a common draw for both preparations their gates agree from then on. An open gate can occur again spontaneously. The lost quantity is the influence of the original setting on future routing. Earlier distinctions remain in the history.

## 3. Count the mechanism as well as the output

Record the launch and every visited state, including particle positions, lanes, the gate and the two internal bits. Compare entropy conditional on the event times and average over their common law. The rates also make the event types and hop directions common. These can be conditioned on because the state history identifies each of them. Event times carry no additional advantage under a common discretisation that retains the ordered jumps.

Every hop produces one bit in either option. Internal moves have entropy 1 bit when open and $H_2(\epsilon)$ when closed, where $H_2$ is binary entropy. Before first contact the gate is open with probability 1 in A and $1/2$ in B. After first contact both have probability $1/2$. The chain rule for the records therefore gives exactly §1 with

$$
b=\frac{\lambda}{2}\,[1-H_2(\epsilon)],\qquad
\tau=\min(\tau_1,\tau_2).
$$

Here $\tau_i$ is the first crossing on track $i$. Internal events have rate $\lambda$ independent of the positions. Their expected number before failure and before $T$ is $\lambda\,\mathbb E[\min(\tau,T)]$. The formula charges the launch. It neither omits a stochastic lifetime record nor adds it again. The particle paths already determine that lifetime up to the horizon.

## 4. Deriving the tail

Until its first crossing, a walker starting at site 1 next to the bond $(0,1)$ is an ordinary walk on positive integers stopped on reaching 0. Stopping is a calculation of first contact. The physical chain has no absorbing state.

Write $p_t(j)$ for the unrestricted walk's probability of displacement $j$. Reflection at the first visit to 0 pairs paths that hit 0 and finish at $j\ge1$ with unrestricted paths from $-1$ to $j$. Waiting times are unchanged. Summing the surviving probabilities telescopes.

$$
S(t)=\Pr(\tau_1>t)=\sum_{j\ge1}[p_t(j-1)-p_t(j+1)]
=p_t(0)+p_t(1).
$$

Each direction has an independent Poisson count of mean $\kappa t$. Fourier inversion of their difference gives

$$
S(t)=\frac1\pi\int_0^\pi(1+\cos u)
                 \exp[-2\kappa t(1-\cos u)]\,du
      \sim\frac{1}{\sqrt{\pi\kappa t}} .
$$

To see the coefficient, rescale $u=v/\sqrt{\kappa t}$. The integrand tends to $2e^{-v^2}$ and is bounded by $2e^{-4v^2/\pi^2}$ since $1-\cos u\ge 2u^2/\pi^2$ on this interval. The limiting Gaussian integral gives the stated result. This derives the tail from the jump law. For the general first-passage argument see [Redner, *A First Look at First-Passage Processes*, §2](https://arxiv.org/pdf/2201.10048#page=4).

The two walkers are independent. **Both** must avoid contact.

$$
\Pr(\tau>t)=S(t)^2\sim\frac1{\pi\kappa t},
\qquad
D(T)\sim\frac{b}{\pi\kappa}\ln(\kappa T).
$$

Thus the instantaneous excess and the long-run average excess both tend to zero. The total lead diverges. Equal multiplicative intervals of late time each contribute a fixed limiting amount. For example, doubling a sufficiently late horizon buys approximately $b\ln 2/(\pi\kappa)$ additional bits.

### How fragile can it be?

For $m$ independent tracks with the same first-contact rule the survival probability is $S(t)^m$.

| Independently sufficient causes of failure | Survival at late times | Gross cumulative gain |
|---|---|---|
| One | $(\pi\kappa t)^{-1/2}$ | Grows as $2b\sqrt{T/(\pi\kappa)}$ |
| Two | $(\pi\kappa t)^{-1}$ | Grows as $b\ln(\kappa T)/(\pi\kappa)$ |
| Three or more | $(\pi\kappa t)^{-m/2}$ | Finite ceiling |

The number two is specific to independent one-dimensional diffusive approaches. Different geometry, correlations or drift can change the exponent. For two tracks different positive diffusivities preserve the exponent. They replace $\kappa$ in the asymptotic coefficient by $\sqrt{\kappa_1\kappa_2}$.

An independent catastrophic risk of constant rate $\mu>0$ multiplies survival by $e^{-\mu t}$. It caps gross gain at $b/\mu$, however large the tracks become. More generally any positive lower bound on the total conditional hazard gives the corresponding cap. A further loss of productive capacity matters too. If surviving systems produce excess proportional to $t^{-\beta}$ and survival falls as $t^{-\alpha}$, the accumulated gain diverges exactly when $\alpha+\beta\le1$ for pure power-law tails with positive coefficients.

## 5. What the example looks like

Set $\kappa=1$, $\lambda=12$, $\epsilon=0.01$. These are illustrative choices. The logarithmic divergence against the local release holds for every positive $\lambda,\kappa$ and every nonzero entropy contrast of the indicated sign.

The median time to loss is **0.4242**. By time 1 about **72.6%** have already lost the original advantage.

| Horizon | Original setting still effective | Net joint history lead against local release |
|---:|---:|---:|
| 1 | 27.4343% | 1.814 bits |
| 10 | 3.1431% | 5.649 bits |
| 100 | 0.3179% | 9.671 bits |
| 1,000 | 0.0318% | 13.712 bits |
| 10,000 | 0.00318% | 17.754 bits |

Many histories fail early. Each later decade contains fewer surviving histories and gives those survivors more time. The product approaches a contribution of about 4.04 bits per decade. This is a probability-weighted comparison.

## 6. Finite matter and a fully dispersed competitor

Close both tracks into rings of $L\ge3$ sites. Until the first marked crossing, a ring cut at that bond is the interval $1,\ldots,L$ killed at 0 and $L+1$. Start at 1. Write $N=L+1$ and $a_j=\pi j/(2N)$. Expanding the transition kernel in the orthonormal sine modes $\sqrt{2/N}\sin(\pi j x/N)$ and summing over surviving sites gives

$$
S_L(t)=\sum_{\substack{1\le j\le L\\j\ {\rm odd}}}
w_j e^{-d_j t},\qquad
w_j=\frac4N\cos^2a_j,\quad d_j=4\kappa\sin^2a_j.
$$

Only odd modes survive the sum over sites. Their sine sum is $\cot a_j$, giving the weights above. The mean time before **either** track loses the setting is

$$
M_L=\int_0^\infty S_L(t)^2\,dt
  =\sum_{j,k\ {\rm odd}}\frac{w_j w_k}{d_j+d_k}
  =\frac{2}{\pi\kappa}\ln L+O(1).
$$

For the last equality, the summand differs from $16/[\kappa\pi^2(j^2+k^2)]$ by $O(1/(\kappa N^2))$ uniformly. Taylor expansion near the origin gives a bounded difference after factoring out $4/(\kappa N^2)$, and away from the origin the denominators are bounded below in angle coordinates. The total error stays bounded. Summing $1/(j^2+k^2)$ over positive odd pairs gives $(\pi/8)\ln L+O(1)$ by integration over the quarter plane at one point per area four. The origin contributes a fixed cutoff and the cell errors are summable since the gradient decays as radius to the power minus three.

Now give B **immediate uniform dispersal over every device state**, including both positions. A still starts beside both marked bonds with the gate open. B has $32L^2$ equally likely states. A has 16. The cost rises to $C_L=1+2\log_2 L$. B is in equilibrium throughout. Its crossing frequency differs from A's, but every hop anywhere contributes exactly one bit conditional on direction and track, and the gate in B is always fair. Thus the calculation survives the stronger comparator.

$$
D_L(\infty)= bM_L-1-2\log_2 L
 =\left(\frac{\lambda[1-H_2(\epsilon)]}{\pi\kappa}
                  -\frac{2}{\ln 2}\right)\ln L+O(1).
$$

Consequently, if $\lambda/\kappa>2\pi/([1-H_2(\epsilon)]\ln 2)$, **for any fixed additional deficit there is a finite device and a finite horizon that overcome it**. For the stated parameters the threshold is 9.86146 and the ratio is 12. Both policies have the same total event rate. Reducing the ratio below threshold reverses the large-size trend against full dispersal.

| Sites per ring | Mean time to loss | Cost against full dispersal | Limiting net lead |
|---:|---:|---:|---:|
| 4 | 0.8333 | 5 bits | −0.4040 bits |
| 16 | 1.6208 | 9 bits | −0.0609 bits |
| 32 | 2.0437 | 11 bits | +0.2716 bits |
| 64 | 2.4755 | 13 bits | +0.6528 bits |
| 256 | 3.3507 | 17 bits | +1.4798 bits |
| 4,096 | 5.1134 | 25 bits | +3.2018 bits |

These are limits of differences at equal horizons. For each fixed $L$ the lead saturates. The gain per doubling of $L$ tends to only 0.4337 bits. Unbounded improvement in this family is expensive in material. Uniform dispersal here is an allowed initial distribution. Implementing that launch throughout a large ring in a fixed short time using only local interactions has not been assumed possible. The local comparison in §2 avoids this global preparation.

## 7. Physical scope and a negative control

The law is an autonomous model of thermal jumps between equal-energy states with symmetric kinetic coefficients. Diffusion, the geometry of contact, and the loss of the gate's influence produce the lifetime distribution. The contrast between open and closed routing is stipulated. Detailed balance permits that contrast without requiring it. See [Maes, *Local detailed balance*](https://arxiv.org/abs/2011.09200) for the distinction between equilibrium constraints and kinetics. This is a claim of admissibility at the level of stochastic thermodynamics. An explicit material Hamiltonian and a work budget for the entire preparation remain open.

**Finite record realisation.** Condition on any finite number of jumps. There are ten instructions. A hop specifies the particle, the direction and whether to toggle the affected bit. The remaining two instructions flip $x$ or $y$. Each instruction permutes the finite device states. A hop is inverted by stepping back across the same bond with the same toggle. Given the previous state, the destination identifies the instruction uniquely.

Prepare a blank ten-dimensional register in a superposition whose amplitudes are square roots of the instruction probabilities for the current gate. A controlled orthogonal rotation suffices. Then apply the permutation selected by the register and retain that register. Repeat with fresh blanks. An analogous launch register can record shifts of the initial positions modulo $L$ and flips of the initial bits. Distinct histories have orthogonal records with the required Born probabilities. The device adds no further entropy conditional on the record and the known start. The construction implements the jump sequence with finite resources at each fixed event count. It assumes blank records and a common clock. The entropy compared is Shannon entropy of the chosen records. The joint pure state's von Neumann entropy is constant.

**Same device law, complete tie.** At the numerical parameters, supply a uniform index with 800 possible values per jump. Give 25 values to each of the eight hop instructions. Of the remaining 600 indices, assign 300 to $x$ when open and 6 when closed, with the rest going to $y$. Each fixed index acts by a permutation because those internal moves preserve the gate. The device transition matrix is exactly the same. Retain the entire index and both options have $\log_2 800$ bits per jump. The device path is fixed by the indices and initial state. A common uniform launch index of size $32L^2$ can likewise generate either launch, using only its residue modulo 16 for A. With that complete index record the launch ties too. If only the jump indices are retained and the launch still costs $C$, the deficit stays $C$.

Thus accounting for the particles and the failure mechanism is possible. Inferring a complete microscopic advantage from the visible kinetics alone remains impossible. For a finer record $(X,Z)$ with $X$ the model history, the test is

$$
D_{\rm all}(T)=D_X(T)+H_A(Z\mid X)-H_B(Z\mid X).
$$

A conditional deficit smaller in order than $\ln T$ preserves the two-track divergence against the local release. A deficit of logarithmic order can remove it. The same caution applies to a size-dependent construction cost in the finite comparison.

## 8. What carries over to a civilisation?

For an excess rate $a(t)$ averaged over still-functioning histories and a survival probability $S(t)$, the contribution before loss is $\int_0^T a(t)S(t)\,dt$. This is useful even when failure is usually sudden. It is the distribution of surviving productive time that matters. If failure leaves different ruins, successors or downstream effects under the alternatives, their subsequent contributions must also be counted.

The construction supplies an existence proof for a specified physical description. It gives no estimate of the survival law of civilisations, no evidence that they operate near a critical point, and no ranking against every possible alternative use of the same material.

## Reproduction

Run `python -I verify.py` with Python 3.10+ and NumPy. The [script](verify.py) checks the full jump matrices at 288, 512 and 800 states, propagation through 100 jumps for each launch comparison, infinite-horizon offsets by the Poisson equation, the two record realisations, and the independent absorbing-square equations. It also compares the infinite-track integral with a Poisson sum and two quadrature orders. Floating-point checks test the formulas. The limiting statements follow from the proofs.

- [Numerical checks](checks.txt)
- [Infinite-track survival and accumulated gain](lifetimes.csv)
- [Finite-ring comparisons](finite_rings.csv)
