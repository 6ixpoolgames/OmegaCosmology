# When does the production of access select a Hill order?

*Study 20 · [Research programme](../Withdrawal-r1/Programme.md) · [Interactive experiment](Split.html) · [The physical experiment](Machines.md) · [Growth and expiry](Growth.md) · [Checks](verify.js) · [Results](checks.txt)*

**Measure how much extra work becomes possible when one route is split into two independent routes. Repeat at half the traffic. If the gain falls by a factor of four, the measured exponent is two. If the relative effects of subdivision settle into a stable pattern at low traffic, a Hill order follows for the entire distribution of routes.**

This is a conditional result about generating new access. It does not establish an order for the entire universe. In the [finite apparatus](Machines.md) every finite order on full histories can agree on a preference that is computed exactly by order three on the routes.

## 1. What the adapter must supply

Fix a present, feasible policies, physical budget, record of consequence and horizon. Take the probability law of the routes a single productive attempt can use. Write $p_i$ for the probability of route $i$ given that the attempt connects. Let $s$ be the chance of connection. An individual attempt then uses route $i$ with probability $s p_i$. Other experiments can use an intensity for $s$.

Here the measured quantity is the expected number of new, independently usable generators brought online. A generator might release one fresh physical bit or run another process. Its output and the way it competes with other generators have to be specified. Record every physical attempt as part of the complete history when that is the object to be scored.

Assume the production response at this horizon takes the form

$$
G_s(p)=\sum_i f(sp_i), \qquad f(0)=0.
$$

The same single-route response $f$ applies at each site. The yields add. These assumptions allow competition between attempts at the same site. Even the numbers of attempts at different sites can be correlated. A shared downstream bottleneck that changes each site's yield when another site receives traffic can invalidate the equation.

Take $f$ continuous and concave, with a positive gain from subdivision at sufficiently small traffic. The concavity gives the direction of the benefit. In [the capacity model](Growth.md) it follows from the mechanics. A design in which a pair must arrive together to start production can give the opposite sign. The direction cannot be read from the order alone.

## 2. Recovering the order without assuming the weight

Define a unit of gain by splitting one site evenly across two sites,

$$
b(s)=2f(s/2)-f(s)>0,
\qquad
A_s(p)=\frac{G_s(p)-f(s)}{b(s)}.
$$

This comparison assumes the sites already exist. If building or maintaining a second site consumes extra resources, include that cost in the original experiment.

**Theorem.** Suppose as $s$ tends to zero the normalised gain $A_s$ has a finite limit $A$ on every finite probability vector, continuous on each closed simplex. There is one finite $q>0$ such that

$$
\lim_{s\downarrow0}\frac{b(su)}{b(s)}=u^q,\qquad
A(p)=
\begin{cases}
\dfrac{\sum_i p_i^q-1}{2^{1-q}-1},&q\ne1,\\[5pt]
-\sum_i p_i\log_2 p_i,&q=1 .
\end{cases}
$$

Thus every strict ranking in the limit agrees with that Hill order and holds at sufficiently small positive $s$ for the given pair. A tie at leading order need not persist. No convergence uniform over all pairs is claimed.

**Proof.** Split one component of size $u$ according to a conditional distribution $r$. Direct subtraction gives the exact gain in units of $b(s)$,

$$
A_s(\ldots,u r_1,\ldots,u r_m,\ldots)-A_s(\ldots,u,\ldots)
=\frac{b(su)}{b(s)}A_{su}(r).
$$

For the fair binary split $A_{su}(r)=1$ identically. Apply the identity to $(u,1-u)$. The limit of the left side is a continuous function $w(u)$ with $w(0)=0$, $w(1)=1$. The ratio factors through any intermediate intensity $su$, so $w(uv)=w(u)w(v)$. A zero at positive $u$ would give zeros at all its successive square roots, contradicting continuity at one. Taking logarithms gives the continuous additive equation on the half-line, hence $w(u)=u^q$. Continuity at zero forces $q>0$.

Let $U_n$ be $A$ on $n$ equally probable outcomes. Refining each into $m$ equal descendants gives

$$
U_{nm}=U_n+n^{1-q}U_m=U_m+m^{1-q}U_n.
$$

Since $U_2=1$, for $q\ne1$ use $m=2$ to find $U_n=(n^{1-q}-1)/(2^{1-q}-1)$. At $q=1$ we have $U_{nm}=U_n+U_m$. Concavity and $f(0)=0$ make $n f(s/n)$ nondecreasing in $n$. Bounding $n^k$ between successive powers of two and dividing by $k$ now yields $U_n=\log_2 n$.

For positive rational probabilities $p_i=a_i/N$, subdivide component $i$ into $a_i$ equal parts. The resulting law is uniform and $U_N=A(p)+\sum_i p_i^q U_{a_i}$. Substitution gives the stated formula. Continuity extends it to all finite distributions. This also proves uniqueness, since $w(1/2)$ determines $q$. $\square$

The last step is the familiar generalised entropy grouping argument. See [Leinster on characterisations of entropy](https://arxiv.org/abs/1712.04903). The physical step here is deriving the grouping weight from measured production at different traffic levels.

## 3. From gain to effective count

Matching the limiting gain to that of an equally used collection of sites gives

$$
D_q(p)=
\begin{cases}
[1+(2^{1-q}-1)A(p)]^{1/(1-q)},&q\ne1,\\
2^{A(p)},&q=1 .
\end{cases}
$$

Substitution yields exactly the [Hill number](https://web.stanford.edu/group/rosenberglab/papers/GressRosenberg2024-BioSystems.pdf). The three distinct quantities are the physical output, its normalised gain, and the equivalent count. A larger equivalent count for one process can accompany a smaller output for another process with different constants.

At finite scale a practical estimate is

$$
q_{\rm split}(s)=\log_2\!\frac{b(s)}{b(s/2)} .
$$

It measures the response to a specified change in traffic. One ratio is never enough to establish a Hill law. Check $b(su)/b(s)$ at other fractions, unequal subdivisions, and predictions for full distributions. A term proportional to $s$ in $f$ cancels exactly. Multiplying every site's output by the same constant also cancels. Prerequisites such as equal costs and common site response remain testable.

For a fixed finite horizon there may be no usable single order. If the response has several powers, [the physical calculation](Machines.md) uses several orders. This can be easier to evaluate than fitting a variable exponent. If a policy changes the productive mechanism itself, evaluate both complete responses from the same present. Dividing each by a different baseline and comparing the resulting indices can erase the main effect of the policy.

## 4. Why this concerns the cosmology

For one specified physical record the adapter supplies its probabilities. For one downstream task it also supplies the productive response to a change in those probabilities. A Hill order can emerge at this second step. For a whole-history comparison the record includes the attempts, outcomes, interaction and costs. Applying the downstream order to that larger law requires another argument.

The [earlier pressure result](../Higher-Orders-r1/Pressure.md) derives an order for minimising service time under hostile allocation. [The growth result](Growth.md) derives another for creating independent working mechanisms. The same numerical ratio of rates has different meanings in the two experiments. Neither specifies the other.

A useful next physical test is to hold the single-attempt law fixed and alter only the way downstream routes merge. If generative output changes, its explanation needs the geometry of the interactions. The single-attempt probabilities alone cannot encode it.
