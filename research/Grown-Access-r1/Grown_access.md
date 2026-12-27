# Can an agent make itself hard to replace by doing productive work?

*Gradient Ethics · [Research programme](../Withdrawal-r1/Programme.md) · [One missed correction](../Recursive-Access-r1/Recursive_access.md) · [The returning projects](../End-Renewal-r1/Renewal.md)*

**Yes, in a classical system whose work builds the equipment for its next job.** The builder can choose how much variety to produce, how much to standardise and which information to pass on. The replacement knows the whole design. Its difficulty comes from discovering what the builder actually made.

If the builder maximises the rate of log lushness and expects uninterrupted operation, the time required to replace it can grow exponentially with the number of consequential choices made on a job. If the builder anticipates interruptions, the same objective gives it a reason to limit that dependence. We can solve both decisions on the same workbench.

## 1. A workbench that changes its own requirements

A press starts with a standard coupling. Each completed stroke casts the working face for the next stroke. There are $n$ reversible contacts on the face, giving $M=2^n$ possible patterns. Every pattern works equally well when engaged with its matching head. Every installed face can produce any of the next patterns. The machine can keep casting the standard face forever.

The casting selectors are physical two-way transitions. Permit the builder to choose their conditional probabilities, including certainties, given its earlier results. Thus it can realise any law $p$ on the patterns. The casting is itself the fresh physical outcome. Each completed stroke leaves a lasting record of its pattern in the product and sets the new face. The unit in service receives the matching settings locally. Its next stroke uses those settings to produce another face and the means of engaging it. No external target moves or changes the fit.

Before another unit takes over, the builder can transmit $b$ bits about the new face, with $0\le b\le n$. The record can be any function of the entire history. Include in this capacity every timely indication of the fresh pattern that can reach the replacement, including physical side effects and timing. Give the successor all older records as well, and let it know the programme and the probabilities exactly.

The face sits inside an enclosure. A head with even one contact reversed cannot seat. A rejected attempt costs one stroke and returns only a failure indication. Every attempt can use any complete head. A successful attempt immediately runs the next job and restores the full local connection. The press stays in place. In the first comparison it cannot be reset or observed from another side. [Opening the enclosure or replacing the press](Limits.md) changes the result.

### What the comparison counts

All designs have the same workbench, record space, communication allowance and time. One opportunity for interruption follows each successful stroke, independently with probability $\rho$. On interruption only the successor's information is available. On continuity the resident already has the setting. Supply one common interruption draw per clock tick and retain all draws even on idle ticks, so their entropy cancels. All scheduled resources and any independent controller tapes have the same account in each arm.

The fresh pattern contributes $H(p)$ bits conditional on the preceding physical history and those common inputs. The copies, messages and corrections are deterministic given the underlying outcomes. Failed strokes have no separate productive use. We compare the whole-history log lushness **above this common background**. The record can be physically present and unavailable at the press in time. If arbitrary fresh branching can be retained somewhere else at the same cost while the press always makes a standard face, this comparison no longer prices variety correctly. That control is explicit in [the limits](Limits.md).

The count concerns a stream of installed faces, each of which changes a future physical requirement. A second label on the same face adds no corresponding repair requirement. We return to this distinction below.

## 2. The best possible handover

Put $K=2^b$ and $D=M/K$. Sort the probabilities of the chosen patterns as $p_1\ge\cdots\ge p_M$. Even a successor able to try any head can test at most $K$ different patterns on its first attempt across the possible messages. After $j$ attempts it can have tested at most $jK$ patterns. Until success it has only the message and a sequence of rejections. Each message therefore determines one search order, even for an adaptive controller with its independent tapes fixed.

The bound is attained at every deadline. Put the $K$ most probable faces first, one per message. Put the next $K$ faces second, and continue in this order. Send the column of the actual face. Thus the smallest expected number of failed strokes on an interruption is exactly

$$
\boxed{g(p)=\sum_{i=1}^M p_i\left\lfloor\frac{i-1}{K}\right\rfloor.}
$$

This allows arbitrary compression, correlations between contacts, deliberate standardisation and all auxiliary knowledge of older work. If the contacts are fresh and fair, the best successor engages immediately with probability $2^{b-n}$ and loses $(2^{n-b}-1)/2$ strokes in expectation.

### A lower bound without assuming a uniform law

For any chosen pattern law let its fresh entropy be $H$ bits. The message and the number $J$ of failures before engagement together identify the pattern. Thus $H\le b+H(J)$. At fixed mean $g$ a nonnegative integer has entropy at most $(g+1)\log_2(g+1)-g\log_2 g$. This follows by comparing its probabilities with the geometric law of mean $g$ using nonnegative relative entropy, with the deterministic case understood by continuity. Since $(1+1/g)^g\le\mathrm e$,

$$
\boxed{g\ \ge\ \max\{0,\ 2^{H-b}/\mathrm e-1\}.}
$$

This also holds for average conditional entropy and mean failures over a distribution of prior histories by concavity. A builder that keeps nearly all the variety must leave a substantial reconstruction problem when only a small summary can survive. The assumption doing the work here is that these distinctions require different fits.

## 3. Let the builder foresee the risk

The objective is the best sustained expected number of fresh history bits per clock tick. A fixed repeated choice $p$ earns $H(p)$ per job and takes $1+\rho g(p)$ ticks per job on average, including the search for the next engagement.

Let $R$ denote the optimal rate. It is the unique nonnegative solution of

$$
\boxed{2^R=K\sum_{j=0}^{D-1}2^{-\rho R j}.}
$$

For a face in row $j$ of the search order, the optimal probability **per face** is

$$
p_i^*=2^{-R(1+\rho j)}.
$$

Every additional failed attempt multiplies the optimal probability of a pattern by $2^{-\rho R}$. This is the [continuation weighting from the earlier builder calculation](../Carriers-and-Copies-r1/Future_builders.md), now with the price of the next attempt determined by the rate of the very process it restores.

**Proof.** The left side increases and the right side is nonincreasing, giving a unique crossing. The formula for $p^*$ sums to one and is in the required order. For any sorted law $p$,

$$
H(p)-R[1+\rho g(p)]=-D_{\rm KL}(p\Vert p^*)\le0.
$$

Here $D_{\rm KL}$ is relative entropy in bits. The equality follows by substitution. The inequality follows from $\ln x\le x-1$ applied to $p_i^*/p_i$ and summed over the positive probabilities. Equality requires the optimal law up to relabelling.

**Why a changing policy cannot improve it.** At every completed stroke, conditional on the entire earlier history, apply that inequality to the fresh choices. The actual conditional expected time to the next completion is at least $1+\rho g(p)$. An efficient search need never repeat a rejected face or continue after it knows the correct setting. With arbitrary inefficient search one can truncate each intercompletion time at $D$ for this upper bound. The first $j$ attempts still cover at most $jK$ patterns, so the same expected lower bound applies to the truncated time.

Sum over strokes completed by tick $N$. Whether a stroke is reached is settled before its fresh pattern is drawn. The truncated intervals total at most $N+D$ including the one extending beyond the horizon. By the entropy chain rule the expected increment is at most $R(N+D)$. Repeating the optimal law and search attains $R$ in the limit, since the intervals are bounded and their final overhang is at most $D$. This proof allows different policies for different horizons.

## 4. What the builder chooses

Take eight contacts, four possible handover messages and one interruption in ten completed jobs on average. The successor has 64 heads to try per message if every face is used.

| Policy | Fresh bits per completed job | Mean failures per interruption | Whole bits per tick |
|---|---:|---:|---:|
| Use only four fully reported patterns, equally often | 2 | 0 | 2 |
| Use all 256 equally often | 8 | 31.5 | 1.928 |
| Choose the optimal probabilities | 5.285 | 3.099 | **4.035** |

Every pattern still occurs under the optimum. The builder deliberately concentrates work on patterns it can hand over more cheaply. About 75.6% of interruptions still cost at least one stroke. Perfectly immediate replacement is feasible and gives up too much production here.

If interruption is unexpected, $\rho=0$ in the builder's plan. The optimal face law is uniform and the actual cost of a surprise replacement is 31.5 strokes. If replacement is certain after every job, the optimal rate is just under $\log_2 5=2.322$ bits per tick. Even under certain interruption the optimum earns more than two and sometimes requires a search.

## 5. What this establishes

The future matching problem begins with one known face. It is generated by successful activity. No additional payoff is assigned to secrecy, dependence, independence or the continuation of the resident. The optimal design can make itself harder to replace than an equally feasible standardised design, then reduce that dependence when interruption becomes more likely.

Two qualifications matter. First, the apparatus supplies the scarcity of alternative records and the physical meaning of a failed fit. Recursive agency alone supplies neither. Second, every fixed press can be recovered in finitely many attempts. A single cut has a finite cost. A continuing rate difference here requires recurring exposure. [The finite-state result and a consumable starter](Return.md) distinguish this from loss of the last means of recovery.

The [single-handover calculation](Deadline.md) lets the face grow one contact at a time. It gives a different threshold. The number of consequential construction bits beyond the archive competes with the expected value of the work that a failed transfer would forfeit. The optimal design can shift from almost certain failure on replacement to almost certain recovery as that work increases.

The result concerns the cost of reproducing one consequential capacity. It does not establish personal identity, consciousness or an unconditional right to preservation.

[Reset and other controls](Limits.md) · [Verification](verify.py) · [Results](checks.txt)
