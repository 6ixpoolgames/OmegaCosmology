# How much of the last fix must survive?

*Companion to [recursive access](Recursive_access.md).*

**In one and two dimensions a replacement can wait at the last known location and eventually recover contact with probability one. In three dimensions, with a fixed number of probes per tick, even a fixed number of backup bits can become almost useless after a long absence.** The number of bits needed for a given chance of recovery can be calculated to within an additive constant.

Start the walk at $S_0=0$ in $d$ dimensions. At each step every coordinate independently changes by $+1$ or $-1$ with equal probability. All steps are independent. After $m\ge1$ unobserved moves the first search, at tick $t=0$, tests positions for $S_m$. Tick $t$ tests at most $q\ge1$ positions for $S_{m+t}$. A miss tells the searcher only that the position tested was wrong. Allow arbitrary repositioning between tests. After first contact the ordinary mechanism can keep following.

An optional backup has at most $M=2^b$ values. It can depend on the whole walk through step $m$, with no information about future increments. Include in this allowance any timely evidence beyond the last known origin. Independent shared randomness can be fixed throughout an upper bound.

## 1. Why dimension matters

Let $p_j$ be the largest probability of one location after $j$ moves along a single coordinate. The central binomial probabilities give

$$
p_0=1,\qquad p_{2r-1}=p_{2r}=\binom{2r}{r}4^{-r},
\qquad \frac1{2\sqrt r}\le p_{2r}\le\frac1{\sqrt{2r+1}}\quad(r\ge1).
$$

Both inequalities follow by induction. At $r=1$ they hold, and the squared ratio of successive even terms is $(2r+1)^2/(2r+2)^2$, between $r/(r+1)$ and $(2r+1)/(2r+3)$.

The expected number of visits to the origin, counting the start, is $1+\sum_{r\ge1}p_{2r}^d$. It diverges for $d=1,2$. If the probability of ever returning were $u<1$, the probability of at least $k$ further returns would be $u^k$. At every return the subsequent increments are fresh. The expected count would then be $1/(1-u)$, a contradiction. The walk therefore visits the origin infinitely often almost surely. A single waiting probe suffices after any finite absence. This gives no fixed recovery deadline.

For $d>2$ and no backup, list the probes the controller would send if every answer were a miss. Its first success must be on this list. At tick $t$ a specified position carries probability at most $p_{m+t}^d\le(m+t+1)^{-d/2}$. Summing bounds the probability of ever finding the target by

$$
q\sum_{t\ge0}(m+t+1)^{-d/2}
\le\frac{2q}{d-2}\,m^{1-d/2}.
$$

No independence between the hits on that list is assumed.

## 2. A backup has two limits

There is a separate list of probes for each backup value. For any one probe number at tick $t$, ignoring which backup was actually sent gives at most $M$ candidate positions. This bounds its chance of hitting by $M(m+t+1)^{-d/2}$.

Now grant the searcher the entire missing past. Conditional on that past and the backup, its probe on the list is fixed. The next $t$ increments still spread the position out. This gives a second bound of $(t+1)^{-d/2}$. The argument conditions on the past before search, without conditioning on the event that earlier probes missed.

Write $P^*$ for the best probability of ever recovering and put $\lambda=M/(m+1)^{d/2}$. For $d>2$,

$$
\begin{aligned}
P^*&\le q\sum_{t\ge0}\min\{\lambda,(t+1)^{-d/2}\}\\
&\le q\int_0^\infty\min\{\lambda,x^{-d/2}\}\,dx
=\boxed{\frac d{d-2}\,q\,\lambda^{1-2/d}}.
\end{aligned}
$$

The integral splits at $\lambda^{-2/d}$. A better backup narrows the initial search region. It cannot keep narrowing the region occupied by subsequent unobserved moves.

## 3. A search of the same order

Let $R=\max(1,\sqrt m\,M^{-1/d})$ and choose a constant $A>\sqrt{3d}$. The backup maker can inspect $S_m$ for this construction. Divide the box $[-A\sqrt m,A\sqrt m]^d$ into $\lfloor M^{1/d}\rfloor$ equal intervals per axis. Send the cell containing $S_m$, using any existing label for an outlier. This fits in $b$ bits. Each cell has half-width at most $2AR$.

Search for $N=\lfloor R^2\rfloor$ ticks. For each probe independently select a uniform lattice position inside the box of half-width $3AR$ around the reported centre. There are at most $(6A+1)^d R^d$ positions.

* Each coordinate at step $m$ has variance $m$. The probability of an initial outlier is at most $d/A^2$ by the second moment bound.
* At tick $t<N$ each coordinate has moved from its initial search position by a displacement of variance $t\le R^2$. The expected fraction of ticks when some coordinate has moved more than $AR$ is at most $d/A^2$. The probability that more than half the ticks are lost this way is at most $2d/A^2$.

Thus with probability at least $1-3d/A^2$ the target lies inside the search box on at least half the ticks. Conditional on any such walk, the independent probes have at least $qN/2$ chances to hit. Using $N\ge R^2/2$ gives

$$
P^*\ge(1-3d/A^2)
\left[1-\exp\!\left(-\frac{qR^{2-d}}{4(6A+1)^d}\right)\right].
$$

Some fixed collection of search lists does at least as well as this average over lists. No uncharged random source is necessary. Precise positioning and the ability to use the lists on time remain assumptions.

Combining the bounds, the best recovery probability for $d>2$ lies between positive dimension-dependent multiples of

$$
\boxed{\min\left\{1,\ q\left(\frac{2^b}{m^{d/2}}\right)^{1-2/d}\right\}.}
$$

In particular, for fixed $q$ and any required probability strictly between zero and one, the minimum backup size is

$$
b_{\min}=\frac d2\log_2 m+O(1).
$$

For sufficiency at high probability simply report the exact position inside a box of half-width $A\sqrt m$ and probe it immediately. The outlier probability is at most $d/A^2$. In three dimensions doubling the absence costs about one and a half more bits at this scale. With no backup the probe budget for a fixed success probability grows on the order of $\sqrt m$.

The backup need only identify a useful location. A path containing $dm$ independent binary steps can be largely forgotten. An existing follower that keeps receiving each turn can avoid the search altogether. The obstruction is the interruption of the means of obtaining the next piece of evidence.
