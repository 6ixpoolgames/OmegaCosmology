# What can all continuations distinguish?

*Companion to [the geometry of ethical relations](Geometry.md) and [which distinctions can still change a response](../Ties-and-Continuations-r1/Response.md).*

**If a later device can read the complete history, sufficiently varied continuations can distinguish the absence of any one feasible history law.** With a smaller reading, even an unlimited supply of later work can leave that absence undetectable. The distinction turns on what survives into the account and what the next device can use.

## 1. Fix the comparison

Start at one physical present. At a common cut in time let $X$ be the complete retained record so far on a common finite alphabet. Each arrangement has a nonempty finite menu of feasible plans. A plan includes its responses at every earlier deadline. It induces a probability law $P$ on $X$. Count the actual costs and all physical random selectors in the record and the work still available. A choice between plans on paper adds no fresh entropy.

The later device can read $Z=z(X)$. Include any noise in making this reading in the earlier record. For each plan keep the pair

$$
p=\operatorname{law}(Z),\qquad h=H(X)=H(p)+H(X\mid Z).
$$

Write $A,B$ for the menus of such pairs. The device appends conditional history entropy $k_z$ in bits. Given any complete prefix its contribution depends only on the reading, under the same rule on both sides. The chain rule gives the optimum

$$
V_A(k)=\max_{(p,h)\in A}\{h+p\cdot k\}.
$$

Allow all real tables $0\le k_z\le b$ as tests. Fractional bits can be modelled by a biased binary trial alongside whole fair trials. Each test is known when the plan is selected. The menus stay fixed across tests. If announcing a test changes participation, or a device draws on earlier resources differently across plans, establish the new feasible comparison first.

The reading must have the same meaning in both arrangements. A policy name, a hypothetical response to an unmade request or a hidden person's intention is unavailable unless the device can actually read a corresponding record. Even a retained record can arrive too late.

## 2. The largest directed lead

Define $D_b(A,B)=\max_{0\le k\le b}[V_A(k)-V_B(k)]$. It can be negative. With $\mathrm{TV}(p,q)=\tfrac12\sum_z|p_z-q_z|$,

$$
\boxed{
D_b(A,B)=\max_{(p,h)\in A}
\min_{(q,g)\in\operatorname{conv}B}
\{h-g+b\,\mathrm{TV}(p,q)\}.}
$$

Here $\operatorname{conv}B$ consists of averages of **both** the law and the earlier entropy of B's plans. Replacing the averaged entropy by the entropy of the averaged law would change the test.

**Proof.** Exchange the two maxima over the table and the A plan. For a fixed A plan, list its advantages against the individual B plans as a vector

$$
x_j(k)=h-g_j+(p-q_j)\cdot k.
$$

We want $v=\max_k\min_j x_j(k)$. The vectors form a compact convex set disjoint from the open region where every coordinate exceeds $v$. A separating hyperplane gives weights $\alpha_j$ with $\sum_j\alpha_j x_j(k)\le v$ for every table, after normalisation. Indeed the weights must be nonnegative because the upper region extends without limit in each coordinate. Normalise to sum one and take the infimum over that region. Conversely at a table attaining $v$ every weighted average is at least $v$. Thus $v=\min_\alpha\max_k\sum_j\alpha_j x_j(k)$.

For fixed weights write $(q,g)=\sum_j\alpha_j(q_j,g_j)$. Set the table to $b$ wherever $p_z>q_z$ and zero elsewhere. This maximises the average advantage and gives the formula.

The weights certify a bound. B need never conduct a lottery. For each particular table at least one actual B plan performs at least as well as its weighted average.

## 3. With no common ceiling on the tests

To dominate A on **every** bounded table, B must meet the following test for each $(p,h)$ in A. Some average of B's pairs must have exactly the same visible law $p$ and earlier entropy at least $h$.

Sufficiency follows immediately. For necessity, let $b$ tend to infinity in the formula. The earlier entropies stay bounded. Any sequence of minimising averages with nonpositive advantage must have $\mathrm{TV}(p,q)\to0$ and $g\ge h$. Compactness gives the required average. In geometric terms one recovers the convex hull of the pairs with all points vertically below it included.

### Reading the entire history

If $Z=X$, the criterion simplifies to **actual inclusion of laws**. Suppose $P=\sum_j\alpha_j Q_j$ matches the target law. Its earlier entropy exceeds the average of the component entropies by

$$
H(P)-\sum_j\alpha_j H(Q_j)
=I(J;X)=\sum_j\alpha_j D_{\rm KL}(Q_j\Vert P),
$$

where $J$ is the mathematical component index and $X$ has law $Q_j$ conditional on $J=j$. The gap vanishes only if every positive-weight component already has law $P$. Thus B dominates A on all these tests exactly when B can realise every complete law A can realise.

More precisely, for a single A law $P$, the supremum of its lead over B is the least $I(J;X)$ among exact mixtures matching $P$. If none exists, the lead is unbounded. This follows by the same compactness argument, since any exact mixture gives a finite upper bound and any bounded sequence of optimal advantages forces the mismatch to zero. The information gap measures what a formal average leaves out. An actual selector recorded alongside $X$ contributes to the joint entropy $H(J,X)=H(P)+H(J\mid X)$ and has to be physically available and paid for.

There is also a direct separating test. For a strictly positive target $P$, choose $k_x=C+\log_2 P(x)$ with $C$ large enough that the table is nonnegative. Then

$$
H(Q)+Q\cdot k=C-D_{\rm KL}(Q\Vert P).
$$

Only the target attains $C$. For a target with zeros, use $(1-\epsilon)P+\epsilon U$ inside the logarithm, with $U$ uniform. The divergence from the target to this approximation tends to zero. For each different B law it tends to a positive number or infinity. Since B is finite, one sufficiently small positive $\epsilon$ separates them all. The table may require a large bank and fine control of its outputs.

## 4. A threshold at two bits

A produces a fair binary record $X$. B chooses either fixed value. With the whole record readable,

$$
V_A=1+(k_0+k_1)/2,\qquad V_B=\max(k_0,k_1).
$$

The largest A lead is one bit. The largest B lead is $b/2-1$. Below two bits A wins every test. At two B can tie. Above two, directing all the work to one value lets B win. Mixing B's two plans equally reproduces the fair law on paper, with exactly one bit of mutual information between the index and the record.

Now include a second retained bit $Y$. A keeps $Y=0$. B generates a fresh fair $Y$ alongside its fixed $X$. Both now have one bit of earlier entropy. If only $X$ is readable, B weakly wins every test. If $Y$ can reach the device, supply $b$ bits precisely on $Y=0$. A wins by $b/2$.

The earlier [response theorem](../Ties-and-Continuations-r1/Response.md) treated common recorded inputs and equal base costs. Here the hidden part of the prefix contributes to the result even when the next device cannot use it. A universal verdict over a smaller physical class of tests requires only the inequalities for that class.
