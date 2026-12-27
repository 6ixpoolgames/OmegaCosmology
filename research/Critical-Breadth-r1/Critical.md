# How much possibility stays open at criticality?

[Recurring cycle, note 71](../Exploration-and-Criticality-r1/A_recurring_cycle.md) · [Earlier derivations](../Exploration-and-Criticality-r1/Proofs.md) · [Numerical checks](checks.txt) · [Code](verify.mjs)

**One policy approaches the fastest possible growth of retained history breadth at every Hill order once a productive capacity is available. Almost every use of that capacity must leave nearly one successor in expectation for a policy to approach the ceiling at Shannon order or higher.** The number of pending jobs can still fluctuate substantially. It is the conditional reproduction rate that must remain within a narrow band.

This extends the earlier Shannon example. It addresses the geometry of actual work. A different [network calculation](../Generative-Access-r1/Criticality.md) concerns the criticality of proposed work before agreement.

## Board and observable

Take the board of note 71 with $K$ places for pending jobs. Specialize its random environment to exactly one uniformly chosen open direction out of four each tick, independent across ticks and hidden until after commitment. The full environment is retained in every history, including when nobody searches. This detail matters at orders other than one.

At each tick choose one operation using the earlier record. The choice itself has no extra lottery. Within the operation the probability law on the allowed records is controllable. Each recorded outcome is permanent.

| Operation | Records | Effect on stock $x$ |
|---|---|---|
| Ordinary activity | Five | Unchanged |
| Search | Four directions | Add one if the chosen direction is open and space remains |
| Work | Nine ways to finish, one way to reproduce | Spend one job. Finishing gives zero successors. Reproduction gives two. |

Work needs a job. At full capacity the reproducing outcome is unavailable. All policies have the same time, power, control, record slots and workspace. They may let the stock vanish and return to search. No bonus is attached to survival.

Write $H_q$ for the logarithm in bits of the Hill number of the whole history including the environment. At zero this is log support size, at one Shannon entropy and at infinity the negative log of the largest mass. Report the excess rate $H_q/n-2$ after $n$ ticks. The environment supplies two common bits per tick. This subtraction is a common shift of complete-history scores. It does not assume that the work and environment are independent.

Take the long-time limit at fixed capacity before increasing capacity. The upper bounds below allow history dependence and policies chosen for the deadline. Lower bounds use fixed policies for each capacity.

## 1. A common ceiling

Give a history ending at stock $x$ a counting weight $3^x$. The factor three follows by minimizing $9/z+z$ over $z>0$. Each unit of existing capacity can turn into nine distinguishable endings or one continuation with two children.

For each particular environmental opening, the total weight of the possible children of a history, divided by its weight, is at most

$$
5\quad\text{for ordinary activity},\qquad
3+3=6\quad\text{for search},\qquad
9/3+3=6\quad\text{for work}.
$$

Search has three misses and a hit. At the upper boundary the totals can only fall. Including the four possible openings and iterating, the support of any policy's complete record has size at most $3^{x_0}24^n$ because each final weight is at least one. Every Hill order $0\le q\le\infty$ therefore has excess rate at most $\log_2 6+x_0\log_2(3)/n$. The factor three is a counting device derived from the permitted transitions. It adds no value term for an unspent job.

## 2. One policy attains the ceiling in the limit

Start at any $1\le x_0\le K$ with $K\ge2$. As one candidate policy, work and choose to stay between one and $K$ jobs. The upper bound allowed all competing policies to leave this region.

Set $\theta=\pi/(K+1)$, $u_x=3^x\sin(x\theta)$ for $1\le x\le K$, $u_0=u_{K+1}=0$, and $\lambda_K=6\cos\theta$. Then

$$
9u_{x-1}+u_{x+1}=\lambda_K u_x .
$$

Give each individual work record that leads from $x$ to $y$ probability $u_y/(\lambda_K u_x)$. The identity normalizes the ten probabilities, with boundary zeros. This is the [maximal entropy random walk construction](https://arxiv.org/abs/0810.4113) on the directed graph with nine downward records and one upward record.

The probability of every supported complete history telescopes to

$$
\Pr(\text{history})=\frac{u_{x_n}}{u_{x_0}(4\lambda_K)^n}.
$$

At fixed $K$ the numerator and the initial factor stay between two positive constants. Thus even the largest probability has exponent $\log_2(4\lambda_K)$ and the number of supported histories has that same exponent. All intermediate orders are squeezed between the two. This establishes a single policy with excess rate $\log_2\lambda_K$ simultaneously at **all orders**. The gap to the upper bound is at most

$$
-\log_2\cos\frac{\pi}{K+1}=O(K^{-2}).
$$

The bound holds uniformly in the order. It permits choosing a different order for the full history at each deadline. It does not settle a rule that changes the local aggregation operator inside a history.

### Where the policy puts the probability

The mean number of successors at occupancy $x$ is

$$
m(x)=2\frac{u_{x+1}}{\lambda_Ku_x}
=1+\tan\theta\cot(x\theta).
$$

At one job this policy makes two successors with certainty. At full capacity it makes none. Far from both boundaries it approaches replacement. In the interior the single reproducing outcome receives about half the probability. The nine ways to finish share the other half. Uniform random choice among the ten would leave only 0.2 successors on average.

The occupation law averaged over time is proportional to $\sin^2(x\theta)$ by detailed balance of the up and down transitions. Each fixed-width boundary layer therefore takes a vanishing share of productive time as $K$ grows. The distribution over stock itself spans a substantial fraction of the workspace.

### Why the number nine is dispensable

Use $a$ ending records and $b$ reproducing records, both positive. Replace $3$ by $z=\sqrt{a/b}$ and six by $B=2\sqrt{ab}$. For $a\ge b$, the same common ceiling and constructive proof apply whenever ordinary activity has at most $B$ records and search with $M$ directions and exactly $k$ uniform openings has $M-k+kz\le B$. Weighting by $z^x$ gives the bound because $a/z+bz=B$. The work policy uses $u_x=z^x\sin(x\theta)$ and $\lambda_K=B\cos\theta$. Summing the $b$ upward probabilities again gives the same $m(x)$ as above. The policy approaches a half of the total probability on each class in the interior, regardless of how many records either class contains.

The reason is visible in the continuation weights. Reproduction leaves *two more jobs* than finishing. The weight ratio for any one reproducing record to any one ending record tends to $z^2=a/b$ in the interior. Multiplying by the number of records in each class cancels their unequal immediate counts. This accounts for the balanced probability without imposing a constraint on the mean number of successors.

## 3. Why near-optimal policies must also approach balance

Let $w=\log_2 3$ and let $p^*$ give the reproducing outcome probability $1/2$ and each ending probability $1/18$. For a given past, call the next operation's recorded output law $p$ and the next stock change $\Delta x$. Define its loss in bits by

$$
\ell=\log_2 6-H_1(p)-w\,\mathbb E[\Delta x\mid\text{past}].
$$

For work, direct substitution gives $\ell=D_2(p\Vert p^*)$, where $D_2$ here denotes ordinary relative entropy with base-two logarithms. This includes forced zeros at capacity. For search the loss is at least $\log_2(6/4)-w/4>0$. For ordinary activity it is at least $\log_2(6/5)>0$. The chain rule and telescoping give the exact accounting identity

$$
\frac{H_1}{n}-2
=\log_2 6 +w\,\frac{x_0-\mathbb E x_n}{n}
-\frac1n\sum_{t<n}\mathbb E\ell_t .
$$

On a work tick with conditional mean $m$, merging the nine endings to one category gives $\ell\ge(m-1)^2/(2\ln 2)$ by the binary relative entropy bound. This also follows by differentiating $1-H_{\rm bin}(m/2)$ twice and using its minimum curvature at one.

For any $q\ge1$, $H_q\le H_1$. Hence any policy within $\delta$ bits per tick of the ceiling at such an order has an expected fraction of ticks spent either on other operations or on work with $|m-1|\ge e$ of at most

$$
\frac{\delta+w x_0/n}{
\min\{\log_2(6/5),\ \log_2(6/4)-w/4,\ e^2/(2\ln2)\}}.
$$

For example, at $K=256$ a policy matching or beating the constructed rate at any order from one to infinity must in the long-time limit spend at least 98.5% of its ticks in work with conditional mean within 0.1 of one. Alternating forced reproduction with forced consumption replaces exactly one on time average, but even uniform selection of endings gives only $\log_2 3$ bits per tick above the environment. It loses a full bit compared with the limiting ceiling.

For $0\le q<1$ the same policy still achieves the ceiling in the limit. Necessity for the typical history fails. Use a first ordinary record to route a small positive fraction to the productive policy and the rest to ordinary output forever. At fixed sufficiently large $K$, the larger exponential rate dominates the order-$q$ power sum despite its small fixed weight. Most physical histories can then avoid critical work.

### What is still necessary below order one

For each fixed $0<q<1$ the critical band is necessary on the histories carrying the order-$q$ power sum. Let $P$ denote the actual complete-history law and $Q(f)=P(f)^q/\sum_g P(g)^q$ its reweighting. Use $D$ for relative entropy in bits. The identity

$$
H_q(P)=H_1(Q)-\frac{q}{1-q}D(Q\Vert P)
$$

and the support bound show that approaching the full ceiling $\log_2 24$ in rate requires both $H_1(Q)=n\log_2 24+o(n)$ and $D(Q\Vert P)=o(n)$. Here and below $K$ is fixed for the long-time estimate and the rate deficits then vanish as $K$ grows.

At each history let $Z$ sum $3^{\Delta x}$ over all permitted joint outcomes of the environment and the chosen operation. Normalize those weights to a reference distribution $R$. It need not be a physically allowed lottery. The counting argument gives $Z\le24$. Writing $Q_t$ for the next-step law under $Q$ given the past, the chain rule gives

$$
n\log_2 24-H_1(Q)+w(x_0-\mathbb E_Q x_n)
=\sum_{t<n}\mathbb E_Q\left[\log_2(24/Z)+D(Q_t\Vert R)\right].
$$

Every term on the right is nonnegative. Ordinary activity, search at capacity and work at capacity have $Z<24$ by a fixed gap, so they occupy a vanishing fraction of ticks under $Q$. On the others the average total variation from $R$ vanishes by the relative entropy bound and Cauchy–Schwarz. Under $R$, interior work has drift zero and search has drift $+1/2$. Since the stock is bounded, the time-averaged drift under $Q$ vanishes. Thus search also occupies a vanishing fraction. Finally $D(Q\Vert P)=o(n)$ gives vanishing average total variation between the two conditional next-step laws under $Q$. The actual work decisions must therefore have $m$ close to one at almost all ticks under that reweighting. At order zero the divergence term disappears and the argument cannot constrain the physical probabilities.


## 4. When the initial stock is empty

Compare all policies separately from the same empty start. For $0\le q\le1$ the limiting best excess rate is still $\log_2 6$. For $1<q<\infty$ it is exactly

$$
\boxed{
\log_2\min\left\{6,\ \max\left\{5,\ 4(3/4)^{-1/(q-1)}\right\}\right\}.
}
$$

At infinity it is $\log_2 5$.

**Upper bound.** Track only histories that never acquire a job. Normalize the order-$q$ power sum by $4^{n(1-q)}$ for the environment. On those histories ordinary activity multiplies the subtotal by at least $5^{1-q}$ and search by at least $(3/4)4^{1-q}$ because each direction misses three of the four openings. These lower bounds use convexity at $q>1$ and hold at every past. The subtotal therefore stays at least the smaller factor raised to $n$. Taking logs and dividing by $1-q<0$ gives the stated upper bound after including the universal support ceiling.

**Attainment.** One policy performs ordinary activity uniformly forever. Another searches uniformly until the first hit and then uses the policy of §2. For $q>1$, put $a=(3/4)4^{1-q}$ and $b=\lambda_K^{1-q}$. Group histories by the first hit time. The normalized power sum is bounded above and below by positive constant multiples, at fixed $K,q$, of

$$
a^n+\sum_{j=1}^n a^{j-1} b^{n-j}.
$$

The first hit supplies a fixed positive factor. The dominant exponential factor is $\max(a,b)$, including at equality. This gives the claimed rate after taking the better policy and increasing $K$. At one the expected search time is four ticks, so search costs a vanishing fraction of the deadline. Orders below one follow by the entropy bounds. At infinity the upper bound follows by comparison with finite orders and ordinary activity attains it.

The upper ceiling is reached from empty for orders through $1+\ln(4/3)/\ln(6/4)\approx1.710$. Beyond that, long runs of missed discoveries matter. At order two the best factor above the environment is $16/3$ instead of six. These are two separate optimization problems. Giving one policy a free first job would change the present.

## Scope

The result assumes retained records, finite storage for pending work, fresh power and record capacity over time, a fixed search process, and controllable outcome distributions. The first-job policy can remove the last risk of losing all jobs by putting probability zero on termination there. A mandatory error floor would change that result. The model shows a regime where critical work follows from optimizing breadth. It neither proves that selection optimizes whole-field breadth nor identifies all critical phenomena with this mechanism.

