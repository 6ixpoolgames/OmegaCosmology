# What do all relative betterments have in common?

*Omega Cosmology · Working theorem · 21 December 2026*

**Every end can disagree with its opposite about what ought to happen. Both can benefit from the same ability to tell what is happening and respond.** This gives a direction no end in a specified class can oppose, and a conditional uniqueness theorem for how much is at stake in a distinction. The scalar that results is log lushness. The theorem does not make everyone prefer the same world.

[Asymmetry and access](../Asymmetry-and-Access-r1/Asymmetry.md) · [Observer argument](../Observer-Relativity-r1/Observer_relativity.md) · [Whole-field balance](../Universal-Law-r1/Balance.md) · [Numerical checks](checks.txt) · [Code](verify.py)

## 1. Why the arrows cannot simply be added

Take two available courses from one physical present. At a fixed end let $p,q$ be the laws of a common record of consequences, with zeroes where necessary. For any bounded score $f$ with values in $[0,1]$, the relative improvement is

$$
d_f=\sum_x(q_x-p_x)f(x),\qquad d_{1-f}=-d_f.
$$

A linear average invariant under exchanging every end with its opposite is zero. The vector of all changes need not vanish. Its opposite components cancel. If every score weakly prefers $q$, both laws agree on every event and hence are identical. This concerns all conceivable scores, with neither an assumption that all have actual bearers nor a uniform prior over them.

## 2. A direction shared by conflicting ends

Let $X$ be a condition. A response $a$ can be chosen from a finite set. The conditional expected consequences for a given end are represented by any bounded table $u(a,x)$. The table may already include later effects of the response. Its entries must remain the same for the comparison being made. Write

$$
V_u(p)=\max_a\sum_x p_xu(a,x).
$$

A fair signal $S$ gives conditional laws $p,q$ of $X$. Without the signal the law is $m=(p+q)/2$. The gain from being able to condition the response on the signal is

$$
G_u(p,q)=\tfrac12 V_u(p)+\tfrac12 V_u(q)-V_u(m)\ge0.
$$

The same response as before is always available. This proves the inequality for every end, including $1-u$. When $p\ne q$, choose an event $E$ on which the chances differ. One response earns its indicator, the other earns a constant halfway between the two chances. The best response switches and the gain is strictly positive. The complementary objective can also switch in the opposite direction.

This is a result about *optional response*. The recipient must be able to ignore the signal, incur no additional cost and still do everything previously possible. An actuator can implement a response table without representing a goal. If the new signal changes the environment, the agent, the menu, exposure to others or who can exist, the instrumental inequality alone does not settle the policy comparison.

The fair signal below is an analytical calibration of a rule on finite laws. It is not a coin giving one half of the moral weight to each policy. When evaluating an actual course, keep its own probabilities.

## 3. A physical test of neutrality

Suppose that after $X=i$ there is a further result $Y$ with law $r_i$. It can depend strongly on $i$. The only restriction is that it has this same law for both signal values once $i$ is fixed. Keep the entire record $(X,Y)$ and write $(Kp)_{ij}=p_i r_i(j)$.

For **every** response table $w(a,i,j)$ on the larger record, set

$$
u(a,i)=\sum_j r_i(j)w(a,i,j).
$$

For each action, both conditional expectations and the unconditional expectation are exactly preserved. The observer chooses after seeing $S$ and before seeing $X,Y$. Therefore

$$
G_w(Kp,Kq)=G_u(p,q).
$$

Conversely any old table can be used unchanged by ignoring $j$. This reduction is simultaneous for all available actions. It requires neither ranking ends against one another nor simulating the later physical event. It establishes equality of the possible uses of the earlier signal under the stated response model. The new record may have considerable additional value when it is itself revealed.

## 4. Which scalar respects this geometry?

Suppose $F(p)$ scores what is available to be resolved in a finite record. We seek a single continuous scale, invariant under relabelling and impossible cases. Give certainty zero and one fair binary distinction positive standing. Use its size as the unit.

Two substantive requirements connect the scale to §2.

1. **Accounting in stages.** Resolving the fair signal first receives the credit remaining after subtracting what can still be resolved in each case, averaged across the two equally likely cases. Its credit is
   $$J_F(p,q)=F((p+q)/2)-[F(p)+F(q)]/2.$$
   This mirrors the telescoping identity for each response problem. For example $B_u(p)=\sum_i p_i\max_a u(a,i)-V_u(p)$ is the gain from a perfect reading. Its residual satisfies $J_{B_u}=G_u$.
2. **Equivalence of use.** The credit of the signal is nonnegative and stays unchanged by the reversible reduction of decision tables in §3, so $J_F(Kp,Kq)=J_F(p,q)$. This constrains how significance is assigned to the signal, even when the two complete records have different sizes.

Neither the logarithm, the count for an arbitrary uniform draw, nor the weighting of unequal branches has been prescribed. We have assumed a common cardinal scale with fair averaging of the remaining stakes. The existence of a single scale that inherits these properties of the individual problems is the bridge. A raw sum over all preferences is unnecessary.


### Proof

Fix any such $K$ and set $A_K(p)=F(Kp)-F(p)$. Equality of signal credits rearranges to

$$
A_K((p+q)/2)=[A_K(p)+A_K(q)]/2.
$$

By repeated bisection the equation extends to every dyadic weight. Continuity extends it to every weight. Thus $A_K$ is affine. Evaluate it on each certain outcome $e_i$. Only the further record $r_i$ remains, so $A_K(e_i)=F(r_i)$. Consequently

$$
\boxed{F(Kp)=F(p)+\sum_i p_iF(r_i).}
$$

This derives the weight of any later distinction from the chance of reaching it. It uses an ideal comparison space of descriptions. No apparatus is required to interpolate between actual policies.

Now $J_F\ge0$ and continuity imply concavity. Symmetry and concavity imply a uniform law maximises $F$ on each finite alphabet, by averaging the permutations of any law. Adding impossible cases shows $a_n=F(U_n)$ is nondecreasing. Grouping a uniform draw gives $a_{mn}=a_m+a_n$. Set $a_2=1$. For $2^k\le n^j<2^{k+1}$ monotonicity gives $k\le j a_n\le k+1$. Let $j$ increase to obtain $a_n=\log_2 n$.

Finally take rational $p_i=n_i/N$ with positive entries. Resolve each branch into $n_i$ equally likely subcases. The resulting law is uniform. Therefore

$$
F(p)=\log_2 N-\sum_i p_i\log_2 n_i
=-\sum_i p_i\log_2 p_i .
$$

Continuity completes the result. Conversely substituting this expression gives the required grouping and unchanged signal credit. Concavity gives the nonnegative sign. In effective-count units, $2^{F(p)}$ is exactly lushness. The argument uses the standard grouping characterisation after deriving its premise. No historical priority is claimed.


## 5. Does this number respect all unanimous instrumental verdicts?

Yes, with a common condition, prior and set of allowable finite tasks. This is a separate check from the uniqueness proof. Let $S$ and $T$ be two finite signals about $X$. If $S$ permits at least as high an optimal expected result as $T$ in **every** finite decision problem about $X$, then

$$
H(X)-H(X\mid S)\ \ge\ H(X)-H(X\mid T).
$$

If some problem is strictly improved, the inequality is strict.

**Proof.** Take the possible outputs of $T$ as an action set. All joint laws of $X$ and a randomised action based on $S$ form a compact convex set $C$. Randomisation here just takes convex combinations of response tables. It cannot improve the best expected payoff over the deterministic maximum.

Let $t$ be the actual joint law of $X,T$. If $t$ falls outside $C$, take a closest point $c$ in Euclidean distance. The table $t-c$ has expectation under $t$ strictly above its expectation at every point of $C$. Indeed $(t-c)\cdot(z-c)\le0$ for $z\in C$ by differentiating squared distance along the segment from $c$ toward $z$. Using $T$ as the action therefore beats every rule based on $S$, a contradiction. The payoff table can be rescaled to $[0,1]$.

So a randomised action based on $S$ reproduces the joint law of $X,T$. In this representation every posterior given $T$ is an average of posteriors given $S$. Concavity proves the displayed inequality. Equality requires that all posteriors in each positive mixture coincide, by strict concavity. Then every optimal decision has the same expected value under both signals. This proves the strict claim.

This orders *information useful for response about the same condition*. An entropy comparison of two arbitrary worlds does not imply unanimous benefit. A person who already knows which of two switches to operate has no instrumental need for a reading. If the correct switch becomes random, a reading may become indispensable while the best attainable success remains exactly the same.

## 6. A discriminating test and the ethical boundary

A fair signal tells whether $X$ is left or right with certainty. On the left alone, add a fresh fair draw about which the original signal tells nothing further once left is known. The original signal has the same decision uses by §3. Total log lushness rises from one bit to one and a half. The original credit stays one and the new draw gets half a bit.

The anonymous concave score $F(p)=1-\sum_i p_i^2$ gives the original signal credit $1/2$ before and $3/8$ after. Even a symmetric rule that gives positive credit to all informative signals can fail equivalence of use. The extra requirement has real force.

The earlier [observer derivation](../Observer-Relativity-r1/Observer_relativity.md) began with a uniform logarithmic scale and constrained outstanding information. Here the test starts with what an early signal can do across every finite expected-payoff table. It derives the uniform scale as well. Both arguments require a bridge from an observer's question to a single scalar on the field.

**What has been established?** All fixed ends share a weak interest in retaining a usable distinction when it can be ignored without cost. Under §§3–4 the unique continuous additive-in-stages measure of the unresolved distinctions is log lushness. For two courses with the same origin the difference of those measurements is the Omega comparison. In the interior the change along a probability displacement $d$ is $-\sum_i d_i\log_2 p_i$ since $\sum_i d_i=0$.

**What is still proposed?** The ethical rule gives greater standing to the complete field with greater effective breadth, after counting who exists, what can be read, the ability to respond, and every downstream cost. Identifying what is available to be distinguished does not guarantee a receiver, a feasible response or an actual gain in anyone's objective. The theorem supplies no prior over possible valuers and no requirement that a future be preferred merely because occupants are more uncertain. The priority of the whole-field measure when the ends and their bearers change is the remaining ethical claim.
