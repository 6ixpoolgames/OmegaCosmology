# A general test for whether persistence pays

*Omega Cosmology · Research note 69 · 20 December 2026 · Book I §§8–11*

**A process that continues has to replace the capacities it spends. This fact alone puts a bound on the extra possibilities it generates only through a physical relation between replacement and the other uses of the same resources. The relation can be tested one operation at a time.**

In a system with finitely many kinds of productive capacity, list what each operation consumes, what it can leave to its successors on average and how many extra history bits it earns over the competing use of the installation. Find the least and greatest gains among combinations that replace what they consume. These give two bounds for every adaptive programme with sustained work. Under the accessibility conditions below, both bounds are sharp.

[Physical example](Universal_surplus.md) · [Calculations](Proofs.md) · [Checks](checks.txt)

## 1. The common balance

Begin with a finite stock of capacities. A capacity is something whose presence changes which later work can actually be done. Its original bearer can disappear. Different kinds can have different descendants. A builder and a source of parts may each need the other. One job may consume several inputs.

Fix the physical resolution, the common stock through each deadline and the alternative against which net production is measured. Specify **additive accounts** with these properties.

* A job can be selected using all earlier results. Its conditional mean change in the stocks is a vector v of outputs less inputs. Stocks stay nonnegative. Record unproductive withdrawals too.
* Its gain d is its conditional joint history entropy less the contribution displaced on that job. Summing and taking expectations gives the complete gain against the common alternative. This follows directly for separate supplied sites with a fixed idle law. If the work changes future alternative uses, those changes must enter the account. The test cannot simply subtract the same idle output twice.
* The possible pairs $(v,d)$ lie in a specified bounded set. Use its closed convex hull K in finite dimension. This permits averages of observed decisions for analysis. No ability to implement arbitrary lotteries is assumed.

Write $X_n$ for the remaining vector of stocks, $N_n$ for the number of jobs, and $R_n\ge0$ for stocks withdrawn without further work. An unproductive withdrawal that itself changes entropy must be counted as a job. With a finite expected number of operations at each horizon,
$$
\mathbb E\sum v=\mathbb E X_n-X_0+\mathbb E R_n,\qquad
\Delta H_n=\mathbb E\sum d .
$$
These identities are the only dynamics needed for the first result. Dependence, shared history, experimental failures and changing controls are allowed.

Define
$$
L=\min\{d:(v,d)\in K,\ v\ge0\},\qquad
U=\max\{d:(v,d)\in K,\ v\ge0\}.
$$
All vector inequalities are coordinatewise. When the feasible set is empty there cannot be unbounded expected work from the fixed initial stock. Otherwise whenever $\mathbb E N_n\to\infty$,
$$
\boxed{L\le\liminf_n\frac{\Delta H_n}{\mathbb E N_n}
\le\limsup_n\frac{\Delta H_n}{\mathbb E N_n}\le U.}
$$

**Proof.** Divide the two identities by $\mathbb E N_n$. The resulting pair belongs to K. The average change in each stock is at least $-X_{0,i}/\mathbb E N_n$. Thus every limit point is feasible. Compactness gives the conclusion, including the empty-set case. This remains true when a different programme is chosen for each deadline.

* If $L>0$, sustained work forces an eventual whole-field surplus.
* If $U<0$, sustained work forces an eventual deficit. Any positive probability of permanent descent that requires infinitely many jobs is enough.
* If $L<0<U$, the balance permits both signs. The physical accessibility of the combinations matters.
* A zero endpoint gives no strict verdict from the leading ratio alone.

No extra ethical weight has been placed on a job or a successor. The ratio determines the sign when bounded away from zero. The original comparison still uses the total joint history entropy. Two positive programmes can differ greatly in total gain.

## 2. A certificate that covers every programme

The lower bound is strictly positive **if and only if** there are nonnegative numbers $w_i$ and $\epsilon>0$ such that every admitted job obeys
$$
\boxed{d\ \ge\ \epsilon+w\cdot v.}
$$
Here the feasible set is nonempty. Conversely $U<0$ holds exactly when there are nonnegative w and $\epsilon>0$ such that $d\le-\epsilon-w\cdot v$ for every job. Use a separate w in each test.

These numbers let a loss on one job be accounted for by the stock it consumed. They are calculated from the physical data. They are absent from the objective. Summing the first inequality yields $\Delta H_n\ge\epsilon\mathbb E N_n-w\cdot X_0$. The second gives $\Delta H_n\le w\cdot X_0-\epsilon\mathbb E N_n$. A large initial inheritance can pay only a finite amount in either direction.

**Necessity.** Suppose $L>0$ and choose $0<\epsilon<L$. Consider the closed set B of points with $v\ge0$ and $d\le\epsilon$. It is disjoint from the compact convex set K. Take closest points $x\in K$ and $y\in B$. Such points exist since a bounded part of B suffices. Put $(a,b)=x-y$. Moving either point towards another point of its set cannot decrease squared distance at first order. Hence the linear functional $(v,d)\mapsto a\cdot v+bd$ is at least its value at x throughout K and at most its value at y throughout B. The separating gap is $\|x-y\|^2>0$. B is unbounded towards increasing stocks and decreasing gain, so $a\le0$ and $b\ge0$. Since K contains a point with nonnegative stocks, strict separation excludes $b=0$. Divide by b and take $w=-a/b$. Applying the same argument to $-d$ proves the upper test.

This is an exact test for the implication from the balance. If the job list includes merely imagined operations, the lower test is conservative. Failure to certify a surplus on that larger list need not demonstrate an attainable loss.

## 3. When the two bounds are attainable

The following conditions suffice. They are used only for sharpness.

1. A finite list of jobs is available each generation on separate addresses. Outcomes of distinct jobs are independent conditional on the chosen operations. Family sizes are bounded. At a given deadline every policy receives the same sufficient equipment, including all unused sites.
2. Inputs of the same type can be used interchangeably. The programme may schedule integer batches, retire surplus and stop. The complete cost of routing and storage is already included. No stock is borrowed from a future outcome.
3. From the common founder there is a positive probability of reaching any required finite starting batch of the needed types on a finite prefix. On failed attempts the programme may stop. There is some combination of jobs giving a strictly positive expected change in every required stock.

Under these conditions **every attainable average in the replacement interval can be approximated by fixed programmes with positive probability of indefinite continuation**. In particular the sign test in §2 is necessary as well as sufficient for a uniform strictly positive gain per expected job among such policies.

To prove this, take a feasible combination with the desired d. Mix its numerical proportions slightly towards the strictly positive combination and approximate them by rational proportions. This moves d arbitrarily little and leaves strict slack in all types. Interpret the proportions as a finite batch of integer numbers of each kind of job. Write u for its total input vector. Without loss of generality every required type is consumed somewhere in the batch. Types never needed may be dropped. The mean outputs exceed $(1+2\delta)u$ for some $\delta>0$.

After reaching enough stock, in season t schedule $k_t=\lceil K_0(1+\delta)^t\rceil$ such batches. Stop if the output cannot supply the next season. For sufficiently large $K_0$, the mean overshoot above $k_{t+1}u$ is bounded below by a positive multiple of $k_t$ in each required type. Conditional variance in each output is at most a constant times $k_t$ by independence and boundedness. The conditional probability of any shortage is thus at most $C/k_t$ by the second moment bound and summing over types. Choose $K_0$ large enough that $\sum_t C/k_t<1$. This gives positive probability of indefinite work. Every scheduled season uses exactly the same proportions, including the season of a possible failure. The finite starting cost divided by expected jobs goes to zero. No free randomisation of the controls was needed.

A bottleneck, incompatible spatial locations, a sterile founder, an exactly critical process or inability to expand the working population can invalidate this construction. The forward inequalities still hold whenever the accounts in §1 hold. To apply the test to a more general field, physical compatibility must be demonstrated explicitly.

## 4. Example with two dependent capacities

An A job consumes one A and makes two B. It gives up a fair alternative draw and earns no fresh bit. A B job consumes one B and makes one A. It also makes one B with probability one half and has an independent fair routing choice. Its idle use is determinate.

| Job | Change in A | Mean change in B | Net bits |
|---|---:|---:|---:|
| Use A | −1 | 2 | −1 |
| Use B | 1 | −1/2 | 2 |

An A fraction x requires $1/5\le x\le1/2$ for replacement. The mean gain $2-3x$ is between 0.5 and 1.4 bits per job. The lower certificate assigns 1.5 to A and zero to B. Each row satisfies $d=0.5+1.5v_A$. The upper bound follows from $d=1.4-1.2v_B$. Starting from one A, full output on every B for a sufficient finite prefix supplies arbitrarily large batches with positive probability. The two types are mutually necessary. The negative return of every individual A job is compatible with a **compulsory positive return** for every continuing programme.

## 5. When the job set changes with time

Suppose the accessible stock changes and gains converge uniformly in distance to a bounded limiting set of pairs, with the number of possible jobs in every fixed initial segment uniformly bounded. Use the closed convex hull of the limiting set for §1. Indeed one can replace each actual pair after a sufficiently late date by a limiting pair within an arbitrarily small distance. The initial segment contributes at most a fixed constant divided by expected jobs. The same limit-point proof applies. The limiting set alone cannot tell us whether an indefinite line exists.

In [note 68, §4](Universal_surplus.md) the limiting pairs for a job on the carrier board are $(q-1,d(q))$, $2/3\le q\le1$. Granting all these controls even to an impaired lineage is a relaxation. With no positive change in the limit, the only average admitting replacement puts all mass at $q=1$. Thus
$$
L=U=d(1).
$$
This explains why every persistently productive strategy converges to the same net output per expected job in note 67, and why that output can have either sign. The usable number of repair paths decides survival through a term that tends to zero. The limiting gain decides whether this survival buys a surplus. The two questions can require different orders of the same physical calculation.

## 6. The last possible capacity

There are two distinct applications of the word “extinction”. Closure of one capacity can leave other sources of history working. The counterexample in note 68 relies on that possibility. Extinction of every possible source of further distinction leaves just one continuation of each closed history.

For literal closure there is a direct, general bound that needs no additive job model. Take any fixed policy and cut its histories at an earlier time m. Let $s_m$ be the probability of still having a route to future work. Let $A_{m,n}$ bound the conditional entropy attainable after any still-open prefix from m to n and $B_{m,n}$ bound it after already closed prefixes. By the chain rule
$$
H(n)\le H(m)+s_m A_{m,n}+(1-s_m)B_{m,n}.
$$
At literal closure take $B_{m,n}=0$. In particular, if $C_n$ is a common diverging bound on future bits after any open prefix, then $\limsup H(n)/C_n\le s_\infty$ by taking n to infinity before m. A continuing policy using a fixed positive fraction of that capacity cannot be beaten by one that closes almost surely. [Note 47, §§3–4](../Graceful-Failure-r1/Graceful_failure.md) proves the capacity result and shows how it can become weak when a few histories carry most of the production.

For a policy that closes the entire field by a fixed deadline the score is bounded thereafter. A continuing policy with unbounded history entropy eventually beats it. For almost-sure closure at a random date the stronger capacity issue matters. The presence of a reproducing structure alone supplies no positive fraction. This qualification also applies to a system whose surviving histories can expand very rapidly.

## 7. Limit of the conclusion

The lower certificate is a physical way of proving that a persistence filter must select some minimum net output under a specified technology. The counterexample rules out deriving a positive sign from persistence and a new productive exit alone. A lower bound on heat given off by a replicator, for example the one in [England's analysis of self-replication](https://arxiv.org/abs/1209.1179), concerns a different quantity. Applying one to this problem would also require the record law for that dissipation and an upper bound on what the same resources could produce otherwise.

The open empirical question is which jobs, successor stocks, repair routes and effective records are available from a given physical present. An independent ethical argument would still be needed to give unconditional priority to keeping a last line alive. Neither the balance identities nor their counterexamples settle that priority.
