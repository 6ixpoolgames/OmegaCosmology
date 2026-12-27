# Can a physical adapter tell us which order to use?

*Companion to [Study 19](Orders.md) · [Alpha and adapters](../Control-and-Adapters-r1/Control_and_adapters.md) · [Interactive comparison](Compare.html)*

**There is a test for whether a physical effect behaves like a Rényi order. It uses the point at which two equal interventions buy the same result.** The effect being compared must have a definition independent of our proposed entropy. Otherwise the test simply returns the order we put into it.

Write $q$ for Rényi order and reserve Alpha for the cosmology. The adapter supplies the law of development and the distinctions the physical implementation can make. At a common present this gives the histories and their probabilities for each intervention. A second question concerns the physical difference a further distinction can make. That difference can depend on the process using it.

## 1. Which probability is being weighted?

The call is A with probability $p$ and B with probability $1-p$. If A occurs a separate device produces $M$ equally likely records. If B occurs it does nothing. There is no finer retained record of how the call was drawn. A setting chosen beforehand doubles every outcome within A or doubles the outcome within B by supplying one fresh, fair binary distinction. The extra device acts either way.

At $p=0.99$ and $M=2^{14}$ the entire A side still has probability $0.99$. Each individual A history has probability $0.99/16384$. The **single B history is about 165 times as probable as any particular A history**.

At order two, the effective count is the reciprocal of the probability that two independent draws give the same complete history. This is a way of calculating a property of the law. It need not require the physical process to repeat. The two sides contribute

$$
C_A=M(p/M)^2=p^2/M,\qquad C_B=(1-p)^2.
$$

Giving an extra fair bit to one side halves that side's contribution. Split whichever contributes more. At thirteen background bits A contributes about $0.00011964$ and B contributes $0.00010000$. At fourteen A contributes $0.00005982$ and B still contributes $0.00010000$. B is now the larger source of concentration.

| At fourteen background bits | Serve A | Serve B |
|---|---:|---:|
| Actual chance the workshop operates | 99% | 1% |
| Number of possible complete histories | 32,769 | 16,386 |
| Increase in Shannon bits | 0.99 | 0.01 |
| Effective number of complete histories at order two | 7,697.62 | 9,105.76 |

The extra bits have to be real independent distinctions. A deterministic copy of a recorded bit supplies no extra split. The existence of the A machine does not guarantee that A will occur. Its production is guaranteed conditional on A. The choice is made before the call. After A is known, giving a free extra fair bit to A improves it at every positive order.

## 2. An order from a physical indifference point

Prepare a family of common-present comparisons. Let $R(M)$ be the odds $p/(1-p)$ at which serving A and serving B give the same independently measured effect. Assume a unique switch with A preferred at higher odds, otherwise this calibration may fail. In each comparison the two interventions face exactly the same draw and the same apparatus. Varying the odds between experiments is a test of a common law, not a ranking of different starting worlds.

At any finite positive order $q\ne1$, the sides contribute $p^q M^{1-q}$ and $(1-p)^q$ to the sum of powers. Splitting multiplies the chosen term by $2^{1-q}$. Whether $q$ is above or below one, the higher effective count results from splitting the larger term. At equality and in the Shannon limit,

$$
\boxed{R(M)=M^{1-1/q},\qquad
q=\frac{1}{1-\log R(M)/\log M}\quad(M>1).}
$$

Thus at $M=4$ an equal effect at even odds fits Shannon. Equality at $2:1$ fits order two. Equality at $4:1$ fits the limiting order infinity for this two-side comparison. From one calibration predict the rest. If $R(4)=2$, order two predicts $R(16)=4$ and $R(64)=8$. A switch seen only between adjacent integer numbers of bits generally bounds an interval of orders.

### When does a fixed exponent follow?

Suppose independent equal subdivisions have the same proportional effect on the required odds regardless of existing subdivision, so that $R(MN)=R(M)R(N)$. This is an additional physical hypothesis to test. Suppose $R$ is positive and nondecreasing on the positive integers. Then $R(M)=M^\kappa$ with $\kappa=\log_2 R(2)$.

Indeed set $k=\lfloor n\log_2 M\rfloor$. The inequalities $2^k\le M^n<2^{k+1}$ give $R(2)^k\le R(M)^n\le R(2)^{k+1}$. Take logarithms, divide by $n$ and pass to the limit. For $0\le\kappa<1$ the resulting order is $q=1/(1-\kappa)$. At $\kappa=1$ the two-side switch is the min-entropy one. A larger exponent cannot be represented by any positive Rényi order. Nonincreasing odds obey the reversed squeeze, allowing $0<q<1$.

This proves a representation of **these switches**. Other functionals can agree on all uniform subdivisions. For nonuniform A records with conditional probabilities $v_i$, a further test of the same order is

$$
R(v)=\left(\sum_i v_i^q\right)^{-1/q}.
$$

Additional tests should include unequal gains, time, shared constraints and the ability to substitute for lost records. A single fitted exponent does not establish a universal ethics.

## 3. The adapter can supply a real calibration

In [the pressure model](Pressure.md) define the effect as worst-case expected extra service time under the stated load allocation. Make **each** new terminal outcome a separately vulnerable route. With burden growing as $e^{gt}$ and independent expiry survival $e^{-\lambda t}$, $0\le\lambda<g$, the calculation gives $R(M)=M^{\lambda/g}$. Thus $q=1/(1-\lambda/g)$. A half-life of two burden doublings gives $q=2$.

An isolated record unable to support or protect a separate route does not meet this condition. If the $M$ labels all share one load and each intervention can create two physically separate routes on its selected side, the $M$ labels are irrelevant to this service. The switch is at even odds for all $M$ by symmetry and the route calculation. The same broader laws can host devices with different failure rates, common weaknesses and deadlines. These mechanisms may yield different orders or no fixed order.

## 4. A consistency check for mixing orders

If the aim is a count of the **same completed law** independent of the order in which it is described, freely changing orders between levels can fail. For a fair binary partition with child effective counts $u,v$, the fixed-$q$ recursion is

$$
F_q(u,v)=2\left[(u^{1-q}+v^{1-q})/2\right]^{1/(1-q)}.
$$

Use twice the geometric mean at one. Consider two fair readings with four equally likely cells. The first row has one terminal record in each cell and the second row has two equally likely terminal records in each cell. Group rows first, using Shannon at the top and order two within each row. The child counts are 2 and 4 and the result is $4\sqrt{2}$. Group columns first with the same orders. Each column gives $8/3$, for a total of $16/3$. The complete distribution is identical.

This objection applies to a claim of description independence. A physical process that actually uses one response at the first stage and another at the second may distinguish those stages. A theory of that process must retain their causal order and specify its composition rule. A fixed order for an entire adapter passes this test, as does retaining the family of counts until an actual use is specified. Neither option alone establishes a privileged order for our universe.
