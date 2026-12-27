# How much can small trials miss when allocating repeated attempts?

*Working result for priority checks and independent review. No model evaluations have been run. [Numerical checks](verify.js).*

Suppose one configuration gets four independent tries. Every alternative looks worse when given one or two slots, even if we try pairs of different alternatives. Giving all four slots to different specialists can still raise success from just over 75% to 100%. The worst possible gap is exactly 25 percentage points, allowing ties in the trials.

The useful question is how to rule out large gains cheaply on a particular workload. The bound below uses the observed value of the last few incumbent attempts. When these add little, a small pilot can be informative.

## Setup

Draw a task from a fixed population. A configuration specifies a model, prompt and sampling rule. Each attempt costs one slot. A fixed list of $K$ configurations, with repetitions allowed, is chosen before seeing the task. Conditional on the task, outcomes of fresh attempts are independent, with arbitrary success probabilities by task and configuration. Score the list by the probability it contains at least one correct result. This is coverage. Delivering a correct final answer also requires a way to recognize it.

Write $x$ for the conditional failure probability of the incumbent and $F_j=E[x^j]$. Write $A=1-F_K$ for incumbent coverage, $B$ for the best fixed list's coverage, and $d=B-A$. For $1\le r<K$, let $g$ be an upper bound on the gain of **every** list replacing up to $r$ slots of the incumbent. This includes mixed replacements and repetitions. Take $0\le g\le 1$. Put $a=r/K$ and $b=1-a$.

## Three results

**1. One replacement tests all independent mixtures.** If $r=1$ and $g=0$, no rule that independently draws each of the $K$ configurations from the same fixed distribution improves on the incumbent. For a candidate mixture with conditional failure $z$, the one-slot gain is $E[x^{K-1}(x-z)]\le0$ by linearity. Convexity gives $x^K-z^K\le Kx^{K-1}(x-z)$. Conversely, a strict one-slot gain gives a positive derivative for mixing that challenger into the incumbent at zero. This settles the independent mixture problem at the population level.

**2. A bound for fixed allocations from short pilots.**

$$
d\ \le\ \min\left\{F_K,\ \frac{g}{a}+\frac{b}{a}(F_{K-r}-F_K)\right\}.
$$

Let $Z$ be the conditional probability that all attempts in an optimal fixed list fail. Choose a uniformly random subset of $r$ of its slots. For any realized list with at least one success, the subset contains a success with probability at least $a$, since it contains any particular successful slot with that probability. Complete the subset with $K-r$ fresh incumbent attempts. This pilot has failure probability at most $E[x^{K-r}(b+aZ)]$ and at least $F_K-g$. Use $x^{K-r}Z\le Z$ and $EZ=1-B$. Rearranging proves the bound.

The term $F_{K-r}-F_K$ is the additional coverage from the last $r$ incumbent attempts. If $K=8$, $r=2$, this increment is 0.5 percentage points and $g$ is 0.2 points, the largest possible gain of any fixed list is at most $4(0.2)+3(0.5)=2.3$ points. These are hypothetical inputs.

**3. Sharp worst case.** For $g=0$,

$$
\boxed{d\le B(1-r/K)^{K/r}.}
$$

For arbitrary $g$ and $B>0$, set $u_0=b^{1/a}$ and $f(u)=u-bu^b$. Then

$$
\frac{d}{B}\le \max\{u\in[0,1]: f(u)\le g/B\}.
$$

Both bounds are attainable at any prescribed $B\in(0,1]$. The sharp absolute bound without knowing $B$ is the same upper root with $B=1$. This follows because the root increases with $g/B$, and $f(u)/u=1-bu^{-a}$ is increasing on $[u_0,1]$, so scaling $B$ down cannot increase the attainable absolute gap. Equivalently, if $d>u_0$ then $g\ge Bf(d/B)\ge f(d)$.

*Proof.* Put $y=x^K$, $t=E[(1-Z)y]/B$, and $\ell=E[Z(1-y)]$. Then $d=Bt-\ell$. The random subset argument gives

$$
g\ge E[(1-Z)f(y)+Z(y-y^b)]\ge Bf(t)-a\ell.
$$

The last step is Jensen's inequality for convex $f$ on the success-weighted task law and $y^b\le 1-b(1-y)$. Write $u=d/B$. If $u\le u_0$ the claim holds. Otherwise $f'(v)=1-b^2v^{-a}\ge a$ on $[u,t]$, so $Bf(t)-a\ell\ge Bf(u)$. The upper root is unique on $[u_0,1]$ for $g/B\in[0,a]$ since $f(1)=a$. Above this range take 1. The example then uses only $aB$ of the permitted gain $g$.

*Attainment.* Make a fraction $1-B$ of tasks unsolvable by any available method. Divide the rest equally into $K$ types. Specialist $i$ succeeds exactly on type $i$. On each solvable task let the incumbent fail with probability $x=u^{1/K}$ where $u$ is the upper root, capped at 1. One attempt per specialist gives $B$. Replacing $s$ slots with distinct specialists gives gain

$$
B[u-(1-s/K)u^{1-s/K}].
$$

Repetition cannot improve it. The function $w u^w$ has no interior minimum on $[b,1]$ because its log is concave. Thus the largest gain for $0\le s\le r$ is at one of the endpoints, hence at most $g$. The full gain is $Bu$. The $B=0$ case is trivial.

For a strict example take $K=4$, $B=1$, $x=0.70$. At 0, 1, 2, 3 and 4 distinct replacements the best coverage is respectively 75.99%, 74.275%, 75.5%, 82.5% and 100%. Every one- and two-slot trial hurts. At $x=1/\sqrt 2$ the two-slot trial ties and the exact 25-point bound is attained.

## What to test

The main question is whether the second bound can justify stopping an expensive search on real data. A candidate pilot uses the [OSCA result files](https://github.com/LeiLiLab/OSCA) or [repeated MATH samples](https://huggingface.co/datasets/ScalingIntelligence/monkey_business). First check task matching, common grading, run counts and sampling independence. Prefer configurations with comparable costs. Keep token and latency costs separately visible. These sources have not been evaluated here.

Freeze the incumbent and configuration menu before evaluation. For budgets 4 and 8, estimate gains for all one- and two-slot replacements. On a small enough menu enumerate every full allocation separately. Use independent tasks for selecting and judging allocations. Compare against the best single configuration, greedy addition and OSCA. Include tasks on which everyone fails. Report bounds, residual gain, evaluation cost, and the fraction of pilots that can exclude a practically important gain. Compare with spending the same evaluation budget testing full allocations directly.

For a basic simultaneous upper bound, on each of $N$ independent tasks score each pilot $S$ with $K-r$ common incumbent tries and $r$ other slots, including incumbent fillers. Write $I_j$ for failure of the first $j$ incumbent tries and $J_S$ for success of at least one of those $r$ other tries. Use fresh independent outcomes for the other slots conditional on the task. Form

$$
W_S=I_K-I_{K-r}+a^{-1} I_{K-r}J_S.
$$

The same subset proof gives $d\le\max_S E[W_S]$. Each $W_S\in[-1,1/a]$. For $L$ pilot lists, with probability at least $1-\delta$,

$$
d\le\max_S\overline W_S+(1+1/a)\sqrt{\log(L/\delta)/(2N)}.
$$

This follows from Hoeffding and a union bound. Sharing trials across lists is allowed. The bound may be vacuous, especially with few tasks. Test variance-sensitive alternatives before recommending the method. Failure to detect a significant gain does not establish $g=0$.

## Prior work and origin

* [OSCA](https://arxiv.org/abs/2410.22480) already optimizes mixed allocations. [Learning Stratified Policies](https://arxiv.org/abs/2611.23154) trains complementary policies. [SPLIT](https://arxiv.org/abs/2610.23255) treats imperfect verifiers. The question here is what limited replacement tests can certify.
* [Swap local search for maximum coverage, Theorem 3](https://ir.cwi.nl/pub/25094/1-s2.0-S0167637716000419-main.pdf#page=3) gives the unrestricted relative gap $(K-r)/(2K-r)$ in the worst case of $K$ differing slots. The repeated, conditionally independent incumbent is a material restriction here. Check earlier symmetric coverage, randomized rounding, correlation gap and allocation results before claiming priority. The one-slot comparison has a familiar coverage factor.
* The motivating work studied [what smaller groups can miss](../Deception-r1/TriangleLaw.md) and [how the same capacity produces different results when the downstream rule changes](../Network-Orders-r1/Production.md). This is a separate derivation for a verifiable success event. No entropy interpretation, philosophical premise or stationary hidden-state model is required.
