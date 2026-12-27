# What the network charges for a rare success

*Study 24 · [Common code](Composition.md) · [Generated breadth](Production.md) · [Checks](checks.txt)*

**Every cut puts a limit on how many full histories can be distinguished once the exterior is known. Taken together these limits determine the best weight of simultaneous success up to a fixed factor.** For a fixed network that factor disappears from exponential rates. No independence of the source is needed for the finite bound.

## 1. A finite linear programme

Use [the network and codes](Composition.md) already specified. Choose any required subset $T$ of receivers. Keep the cuts $\mathcal W_T$ excluding at least one member of $T$ and containing a source vertex. Let $K_T=|\mathcal W_T|$. Use arbitrary nonnegative weights $a(x)$ on the source support. These can be probabilities or measured production conditional on success. Let

$$
F_T(a)=\max_c\sum_x a(x)\mathbf1\{T\subseteq S_c(x)\}.
$$

Compute $L_T(a)$ by maximising $\sum_x a(x)u_x$ subject to

$$
0\le u_x\le1,\qquad
\sum_{x:x_{W^c}=y}u_x\le2^{C_W}
\quad\text{for every }W\in\mathcal W_T\text{ and exterior }y .
$$

The variable is an analytical relaxation of whether a history can be served. No physical branch has been divided. For $T=\emptyset$ the value is simply $\sum_x a(x)$.

**Theorem.**

$$
\boxed{\frac{L_T(a)}{1+K_T}\le F_T(a)\le L_T(a).}
$$

The upper bound follows from the exterior argument in [the common-code proof](Composition.md). A real code supplies a feasible zero-one vector. For the converse take an optimal fractional vector. Use the same random local tables. Two different labels conflict if any required receiver obtains identical input tuples on them. Independently mark each label $x$ with probability $u_x$. Assign independent continuous priorities and keep a marked label if it has lowest priority among itself and its marked neighbours.

Given that $x$ is marked, the expected number of marked conflicting neighbours is at most

$$
\sum_{W\in\mathcal W_T}2^{-C_W}
\sum_{\substack{x'\ne x\\x'_{W^c}=x_{W^c}}}u_{x'}
\le K_T.
$$

The proof uses the fixed-candidate cut collision bound. With $d$ marked neighbours the conditional chance of surviving the priority comparison is $1/(1+d)$. Convexity bounds its average below by $1/(1+K_T)$. The kept labels are distinguishable at every required receiver. Each can decode its own table entries to the corresponding kept label. This is an offline code design, with no marks or priorities transmitted at runtime. Some fixed choice attains the stated lower bound.

The factor can be loose. A single source with one cut budget gives the exact heaviest-label rule by direct coding. The merit of the bound is its independence of the support size, correlations, block length and edge capacities for a fixed graph. It is a statement of existence with unrestricted finite tables. It is not a computational efficiency claim.

### Every cut can fit the source and still leave half the weight inaccessible

Send a uniform four-valued record to four relays over one binary line each. Provide a receiver for each of the six pairs of relays, with one binary line from each member of its pair. No receiver can get more information than the pair of incoming relay bits, and simply forwarding each bit attains that information. Every cut separating a receiver from the source crosses at least two unit edges, since two edge-disjoint paths reach it. Thus $u_x=1$ for every label passes all the constraints.

An encoding is four binary words of length four, one per source label. Two labels served correctly at all receivers must differ in at least three positions. Otherwise two relays agree on both labels and their receiver cannot distinguish them. Three such words would have total pairwise distance at least nine. Each binary position contributes at most two to that total, so the maximum is eight. At most two labels can be served. Opposite words attain two. Hence $L=1$ and $F=1/2$. The [enumeration](checks.txt) checks all 65,536 assignments.

The obstruction can disappear when records are processed jointly. For two repetitions, split the four source bits into two pairs $a,b$. Send to the relays the two-bit strings $a,b,a\oplus b,a\oplus M b$, where $M(s,t)=(t,s\oplus t)$. Both $M$ and $I\oplus M$ are invertible over binary addition. Any two strings determine $a,b$. All six receivers succeed, with the same per-record edge capacities. Waiting for two records and processing them together is a genuine change to what the deadline permits.

## 2. Exact rate for repeated records

Let $p$ be the law of one full source tuple and take independent repetitions, with $C_W(n)/n\to c_W$. Let $v$ range over laws on the support of $p$. All logarithms are base two. Write $D(v\Vert p)=\sum v(x)\log_2[v(x)/p(x)]$ and $h_W(v)=H_v(X_W\mid X_{W^c})$.

$$
\boxed{
E_T(p)=\lim_{n\to\infty}-\frac1n\log_2 F_T(p^{\otimes n})
=\min_v\left\{D(v\Vert p)+
\max\big(\{0\}\cup\{h_W(v)-c_W:W\in\mathcal W_T\}\big)\right\}.}
$$

The first term charges for how rare a composition of records is. The second charges for the largest remaining excess over any cut at that composition. Both are calculated on the **same** trial law. Minimising each cut separately can miss the joint cost. The trial law is an empirical frequency in a probability calculation. Physical Born probabilities remain $p$.

**Proof.** Partition length-$n$ inputs by the empirical frequencies $v$ of the joint source letters. Within such a type every word has the same probability. There are polynomially many types, with total mass per type $2^{-nD(v\Vert p)+O(\log n)}$ by multinomial counting. For cut $W$, each nonempty fibre at a fixed exterior word in that type contains the same number

$$
N_W(v)=\frac{\prod_y (n v_{W^c}(y))!}{\prod_x (n v(x))!}
=2^{nh_W(v)+O(\log n)}
$$

of joint words. No more than the fraction $f(v)=\min(1,\min_W 2^{C_W(n)}/N_W(v))$ can succeed on that type. Conversely set $u=f(v)$ everywhere in the type and zero elsewhere. This satisfies all constraints at once. Thus the best type's mass times its fraction, divided by $1+K_T$, lower bounds success. The sum of those products upper bounds it. Polynomial factors vanish in the exponent, and empirical types approximate every supported law. For no constraints use $f=1$. This proves the formula.

One useful check involves two independent fair two-bit labels $X,Y$. Receiver A has a local copy of $Y$ and gets one bit from the holder of $X$. Receiver B has a local copy of $X$ and gets one bit from the holder of $Y$. Both must recover the complete pair. Send the first bit of each. Each receiver guesses the missing second bit from the second bit of the label it already holds. The two successes coincide. Both are right with probability $1/2$, the single-receiver upper bound. The largest cut deficit at the true law is one bit. By contrast, if the two lines terminate at a single joint receiver with neither label initially present, the cut enclosing both sources has deficit two. Recovering the same complete pair then succeeds on at most $1/4$ of the inputs, attained by sending the first bits and guessing zeros.

## 3. What replaces a single Hill order?

Introduce multipliers $\lambda_W\ge0$ with $\sigma=\sum_W\lambda_W\le1$. The unassigned weight multiplies zero. The maximum deficit equals the maximum weighted deficit on this simplex. Moreover

$$
D(v\Vert p)+\sum_W\lambda_W h_W(v)
=-\sum_x v(x)\log_2 p(x)
-(1-\sigma)H(v)-\sum_W\lambda_W H(v_{W^c}).
$$

This is convex in $v$ and affine in the multipliers, so the compact convex minimax theorem permits the two optimisations to be interchanged. Equivalently minimise the largest deficit plus relative entropy using an epigraph variable and convex duality. At an optimum only cuts attaining the maximum can have positive multipliers. An optimal $-\lambda$ is a subgradient of $E_T$ in cut capacities. Physical edge changes enter through all cuts they cross. Ties can leave several valid prices.

When $\sigma<1$ the minimising law is positive on the support and obeys

$$
v(x)^{1-\sigma}\prod_W v_{W^c}(x_{W^c})^{\lambda_W}
\ \propto\ p(x).
$$

Differentiate the preceding expression under normalisation. The positive entropy coefficient excludes a missing supported letter. With only a full-source bottleneck this reduces to $v\propto p^q$ with $q=1/(1-\sigma)$, recovering the scarce-capacity side of [Study 23](../Causal-Records-r1/Order.md). Partial cuts introduce marginal laws. At $\sigma=1$ use the variational formula directly.

**An explicit obstruction to one order.** Two independent 80/20 sources send over separate lines to one common receiver. Give the first line $H(16/17,1/17)$ bits per record and the second one bit. The optimal trial law is the product of $(16/17,1/17)$ and $(4/5,1/5)$. One way to see the value of the exponent is to factor the optimal success probability. Each incoming message pair has a product fibre. Its most probable input is the pair of local most probable inputs. Summing the maxima factors and the two encoders can be optimised independently. To see uniqueness of the minimiser, take multiplier $1/2$ on the first cut and zero on all others. The preceding stationarity equation holds for this product. Strict convexity at these multipliers gives a unique minimum. There the first deficit is zero, the other cut deficits are strictly negative, and the weighted deficit attains the maximum including zero. The two source laws were identical. Raising the full joint law to a common power would change them equally. No such order reproduces this response.

The weights in the dual concern transmission constraints, with no presumed valuation of the recipients. For both high and low capacity this note concerns the exponent of *success*. A zero exponent alone leaves its limiting probability undetermined. In particular, no general error exponent for all distributed networks is asserted here.
