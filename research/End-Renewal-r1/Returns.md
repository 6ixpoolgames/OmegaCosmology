# How a returning project learns about its surroundings

*Companion to [renewal](Renewal.md) and [the cost of a live override](../Compulsion-r1/Compulsion.md).*

**Start with an end that tells us nothing about the next job. Give a project that works a better chance of returning. The end in force can eventually predict the job with 95% accuracy even if every new founder chooses blindly.** A common controller with access to the same feedback can do better.

## 1. The field changes on its own

At round $t$ an external supply furnishes one of two types of drive, $T_t$. The first type is fair. The type changes between rounds with independent probability $\delta$, where $0<\delta<1/2$. No local decision affects the supply.

A workshop can pursue either project $L_t$. Each requires its own head. Once set, the project governs later adjustments of the means, including which route to take when the connections are exchanged. The drive arrives after the head is committed. A fit $L_t=T_t$ enables eight fresh independent fair trials. A mismatch leaves the eight positions idle.

Every round has a funded successor slot. A working coupling can trip a latch returning the current project to that slot. Let $s$ be the probability of return after a fit and $f$ after failure. Otherwise a new founder chooses either project with equal probability, independently of the supply and the past. The first founder starts the same way. Neither label receives a preference. The simplest latch closes on engagement and stays open otherwise, giving $s=1,f=0$.

Keep the supply innovations, prospective founders' choices, latch disturbances and any intervention tapes as common records, including unused draws. Count a fit only through the extra trials it enables. The latch and the operative end add no new entropy conditional on those records.

## 2. The exact filter

Write $p_t=\Pr(L_t\ne T_t)$, $z_t=1-2p_t$ and $k=1-2\delta$. The returning project contributes $+1$ for a current fit and $-1$ for a mismatch. A fresh choice contributes zero on average. The supply change multiplies the expected sign by $k$. Hence

$$
z_1=0,\qquad z_{t+1}=\frac k2[(s-f)+(s+f)z_t],\qquad
z_\infty=\frac{k(s-f)}{2-k(s+f)}.
$$

The slope is less than one. From the second round the installed end predicts the matching type better than chance exactly when $s>f$. With $s<f$ it predicts the opposite. If the supply is independently redrawn each round, $k=0$ and either effect disappears.

With the simple latch and $\delta=1/38$,

$$
p_{t+1}=\frac1{38}+\frac9{19}p_t,\qquad
p_t=\frac1{20}+\frac9{20}\left(\frac9{19}\right)^{t-1}.
$$

By round four the error is below one tenth. The limiting yield is $8(1-1/20)=7.6$ bits per round. Each incumbent eventually fails with probability one, since a supply change ends a successful run. The long-run expected fraction of rounds requiring new founders is $1/20$. The prediction survives turnover.

If interference independently displaces a returning project with probability $w$, the general recurrence for $z_t$ applies with $s=1-w$ and $f=0$. The limiting error stays below one tenth precisely for $w<5/81$.

**Break the link while preserving turnover.** Supply both arrangements with a second independent field having the same law as the first. In the control let a test contact on that field operate the latch. The real drive still determines output. The entire joint law of ends and tenures is unchanged by exchanging which field operates the latch. Now the ends are independent of the productive field. Output falls to four bits per round. The test needs an independent contact, supplied on both sides. The two fields and their records are never exchanged at the productive fitting.

## 3. What can a common controller do?

The controller can implement the return rule itself. It can also remember the last end and whether it worked. Together those facts identify $T_t$ exactly. Install that type next. From the second round the error is $\delta$, the minimum for any programme without information about the next independent change. This gives $148/19$ bits per round at $\delta=1/38$.

Even a calendar can beat blind independent replacement. Retain every success, but on a vacancy install the project prescribed for that date, alternating the two prescriptions. Write $b_t$ for the prescription and $u_t=\Pr(L_t\ne T_t,\ L_t=b_{t+1})$. A failed project produces a provisional mismatch with today's supply precisely on that event. Thus $p_{t+1}=\delta+ku_t$. For a mismatch at $t+1$ with $L_{t+1}=b_{t+2}$, a project of type $b_{t+2}$ must have succeeded at $t$ and the supply must have changed. Its success probability is $1/2-u_t$, since $T_t$ is fair and $b_{t+2}$ is opposite to $b_{t+1}$. Hence $u_{t+1}=\delta(1/2-u_t)$ and the limiting error is $3\delta/[2(1+\delta)]=1/26$.

## 4. The price of intervening in a running arrangement

Keep the simple latch and independent founders installed. Suppose the only way to change a provisional choice is to divert a service line worth $c$ other trials that round. The centre sees both the proposal and the current drive before deciding. It can use the full past. It cannot see the next supply change. Measure expected output relative to the untouched service line.

Let $a_t$ be the probability of correcting a proposal that differs from $T_t$ and $d_t$ the probability of spoiling one that agrees. Before intervention the chance of a difference is $p_t/2$. Thus

$$
p_{t+1}=\delta+k(p_t/2-a_t+d_t).
$$

Average over $N$ rounds at $\delta=1/38$, writing bars for the averages. The endpoint correction is bounded by a constant times $1/N$.

$$
\bar p=\frac1{20}-\frac95(\bar a-\bar d)+O(1/N).
$$

Since $p_{t+1}\ge\delta$, the net correction rate is at most $1/76+O(1/N)$. The cost rate is $c(\bar a+\bar d)$. Consequently the best sustained net yield is

$$
\boxed{7.6+\frac{\max(0,14.4-c)}{76}.}
$$

Never intervene for $c\ge14.4$. Below that threshold correct every wrong proposal and leave the others alone. This attains the upper bound because thereafter $p_t=\delta$ and $a_t=\delta/2$. One correction can prevent a succession of failures, so its break-even cost exceeds a single round's eight trials.

This price assumes the centre must use the service line. Free replacement of the founding rule changes the comparison. A costly intervention can be left unused while remaining physically possible. The filter establishes how informative ends can arise and be renewed. It gives no general reason to make them immune to correction.
