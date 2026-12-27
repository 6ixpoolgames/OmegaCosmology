# Which distinctions can still change a response?

*Companion to [What a tie can conceal](Ties_and_continuations.md) · With Sol*

A complete record of what has happened and a record that can reach a decision before it becomes irreversible answer different questions. The following results express a difference of access entirely in terms of possible future branching. They give an operational comparison for stipulated finite systems.

[Earlier geometry of revision](../Geometry-of-Revision-r1/Geometry_of_revision.md) · [Earlier comparison of readings](../Relative-Betterments-r1/All_relative_betterments.md) · [Checks](checks.txt) · [Code](verify.py)

## 1. A common continuation

Fix a common present, finite deadlines and an existing process. Let $X$ be the condition capable of affecting a subsequent device. A response is a time-ordered sequence $a$ of physical actions. The device can access $(X,a)$ only after the required actions are committed. It obeys the same conditional rule under all policies. It can append from zero to $b$ bits of fresh conditional history entropy according to the pair. All existing records are retained.

Use $z=(X,a)$ and write $k(z)$ for that conditional entropy. If an executable plan has prior complete history entropy $h$ and induces law $p$ on $z$, its final log lushness is

$$
h+\sum_z p(z)k(z).
$$

This is a direct consequence of the chain rule. It charges for the action and its causes once, including any recorded random sources used by the plan. Plans listed on paper produce no independent outcomes. For the sharp upper envelopes below allow every table $0\le k(z)\le b$ as an analytical continuation. For an actual device use the table it implements. The identity presumes no additional path from earlier records to the device beyond $z$.

For two *fixed* plans of equal $h$, the largest attainable lead in either direction is

$$
b\,\mathrm{TV}(p,q)=\tfrac b2\sum_z|p(z)-q(z)|.
$$

Give the full amount precisely on the cells with $p(z)>q(z)$. The complementary device reverses the sign. Thus a difference between two fixed laws is enough to make a tie fragile under suitable extensions. It alone supplies no preferred direction. If every test in this class ties, the laws at that interface coincide. A smaller physical interface can leave more ties.

## 2. The geometry of all feasible responses

First suppose both arrangements face the same exogenous complete input $X$. All plans are deterministic and retain the input, so they have the same base entropy. Let $F_A,F_B$ be their actual nonempty finite sets of response functions $f:X\to a$. Each function must obey the deadlines, memory limits and available channels. Policies may be coupled across branches. There is no presumption that choosing the best action separately on each branch yields a possible policy.

Define a directional mismatch by

$$
d(A,B)=\max_{f\in F_A}\min_{g\in F_B}P[f(X)\ne g(X)].
$$

For any one continuation let $V_A(k)$ denote the largest achievable added entropy in A and likewise for B. Then

$$
\boxed{\max_{0\le k\le b}\{V_A(k)-V_B(k)\}=b\,d(A,B).}
$$

**Proof.** For an A plan attaining the first maximum at a specified $k$, B can approximate its answers by the closest available plan. Additional production agrees wherever the two agree and differs by at most $b$ otherwise. For sharpness choose a maximally unmatched $f$ and set $k(x,a)=b$ exactly when $a=f(x)$, zero otherwise. A achieves the full amount and B loses exactly the indicated fraction.

Thus A can match every B plan in every such continuation precisely when $d(B,A)=0$ for $b>0$. Equality in both directions recovers equality of feasible response functions on the support. For strict inclusion, the larger menu can never lower the attainable ceiling with equal base cost and common consequences, and some continuation separates them. If the menus are incomparable, there are continuations in each direction. This uses every possible table as a test, without averaging over them or designating one response as morally correct.

If A has a fixed base deficit of $c$ bits across all its plans relative to B, the largest net lead becomes $b\,d(A,B)-c$. A tie at the threshold is still a tie. Where different plans incur different costs the fixed-offset simplification is unavailable.

### Merging

Suppose an arrangement has a single deadline and sees a partition of the input states. All responses constant on each cell are available. With enough action labels to identify the A cells,

$$
d(A,B)=1-\sum_{D\in B}\max_{C\in A}P(X\in C\cap D).
$$

B predicts the most probable A cell within each of its own cells. Reproducing the A label reproduces every A response. An A plan that gives each cell its own label makes this upper bound exact. For a fair bit, loss of the ability to distinguish its two values changes the mismatch from zero to one half.

Even with just two possible replies, any merging by B of two positive states A can separate gives $d(A,B)>0$. Conversely if A cannot separate any pair merged by B, every A plan is already possible in B, under the stipulated menu assumption. This identifies when an ability has been excised. Restrictions on which local actions can coexist in one plan require the full function-set test.

### Corrections and deadlines

A fixed postprocessing of the answers cannot increase the mismatch if applied to both sets. Two matching response transcripts remain matching. On the other hand, losing a channel before a binding action can shrink just one set. If a later record reopens a distinction, it affects subsequent actions only. An admissible response function cannot rewrite an earlier output. This gives a test of irreversibility relative to the specified action, resource budget and time.

## 3. Noisy signals across several deadlines

Now let the target $X$ and the accessible reports $S_1,\ldots,S_T$ have a fixed joint law $P_A$ under A, and similarly $X,R_1,\ldots,R_T$ with law $P_B$ under B. The prior of $X$ is common. The reports are exogenous. Action choices do not change later reports. Take any common finite reply alphabets, with all deterministic rules using the reports received so far and prior answers. The device sees $X$ and the transcript of replies after the last deadline. The complete initial entropies of the two systems are counted separately.

For a mathematical comparison, let $K$ range over mixtures of deterministic procedures generating imitation reports $\hat S_t$ from $R_1,\ldots,R_t$ in time. The mixing index is independent of the original experiment. No later report can be used to revise an earlier imitation. Define

$$
\delta(A\mid B)=\min_K\mathrm{TV}(P_A(X,S),P_B K(X,\hat S)).
$$

For clarity, $P_B K$ is the joint law obtained by keeping $X$ and applying $K$ to the B reports alone. Then

$$
\boxed{\sup_{\text{reply alphabets},\,0\le k\le b}
\{V_A(k)-V_B(k)\}=b\,\delta(A\mid B).}
$$

This is a finite sequential version of comparing experiments by the error of simulation, here expressed in bits of subsequent production. The following proof is self-contained.

**Upper bound.** B can be compared with the mixture obtained by imitating A's reports and then using A's rule. The expected continuation of the mixture is within $b\delta$ of A because for a function in $[0,b]$ only the positive part of a probability difference can supply a gain. Some deterministic member of the mixture does at least as well as its average. No randomising device or uncounted physical history is required.

**Lower bound.** Write $p=P_A$ and let $C$ be the convex hull of all imitated joint laws. It is compact and finite-dimensional. The total variation distance to $C$ is the greatest separation of $p$ from $C$ by a test $0\le u\le1$,

$$
\delta=\max_{0\le u\le1}\left[p\cdot u-\max_{q\in C}q\cdot u\right].
$$

The upper bound follows by taking a closest $q$. To see the other direction when $\delta>0$, take any $0<r<\delta$. In the affine plane of vectors summing to one, the closed ball of half-$\ell_1$ radius $r$ about $p$ is disjoint from $C$. Allow signed vectors in the ball. Join the nearest two points of the sets in Euclidean distance. The vector directed from $C$ to the ball gives a strictly separating linear functional, by differentiating squared distance toward any other point of either set. Shift and scale its coefficients to have minimum zero and maximum one. Its minimum on the ball is $p\cdot u-r$, attained by moving $r$ from a maximum to a minimum coordinate. This exceeds its maximum on $C$. Let $r$ increase to $\delta$ and use compactness of the cube. For $\delta=0$ take a constant test.

Choose reply alphabets equal to the A report alphabets and a continuation $k=b u$. A can report its received sequence. Every B reply law belongs to $C$. The separation is therefore attained by this test, proving the lower bound.

A perfect simulation at each deadline **separately** need not give one compatible simulation through time. The earlier report that B would have to imitate may depend on information that only becomes available later.

## 4. Check on the two-mode apparatus

In [the example](Ties_and_continuations.md) A receives $G$ early and the reading $X$ or blank late. B receives $R$ early and the same late reading. A can simulate B analytically by drawing an independent $R$ and passing through the late report, so $\delta(B\mid A)=0$.

In the other direction use $R$ as the imitation of $G$. When it is zero report blank at the end. When it is one report the actual late answer if available, otherwise use a fair guess. The simulated and intended joint laws differ in total variation by $1/8$. The wrong answer occurs exactly with probability $(1/2)(1/2)(1/2)$ and removes that mass from correct answers. The two-mode device attains a difference of $1/2$ bit with capacity four, so the upper bound is tight.

## 5. Boundaries

The complete past need never be erased. The relevant question is what can travel to a particular response by a particular deadline. If the physical world has no comparator that can receive a specified condition after the response, it may not be able to realise the separating device. If controls reshape later signals, §3 requires a different interactive model. Section 2 still applies when the entire system is deterministic conditional on a shared retained input and the allowed plans have been specified.

In all cases the continuation is announced before choosing a response plan. Knowledge of which future environment will arise cannot be granted retroactively. These comparisons state what can be done with specified opportunities. They do not require a universal maximising policy or assert that a good use is made of any ability.
