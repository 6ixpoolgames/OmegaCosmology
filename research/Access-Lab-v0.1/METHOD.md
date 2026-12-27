# Coverage loss under substitution

Version 0.1.0 · fixed-horizon design · [implementation](migration.mjs) · [tests](verify.mjs)

## Estimand

Take one independent task row $i$ with pre-call group $z_i$. For each model with $n$ trials, $f$ failures and budget $1\le k\le n$, compute

$$
\widehat C_i(k)=1-\frac{\binom{f}{k}}{\binom{n}{k}}.
$$

The ratio is zero for $f<k$. A uniformly chosen subset misses with exactly that probability. With conditionally IID attempts and fixed sample sizes, averaging over the original draws gives the desired probability of at least one success in $k$ attempts. See [Chen et al., section 2.1](https://arxiv.org/pdf/2107.03374#page=3). A user who never verifies or correctly selects an answer has a different endpoint.

The paired score $D_i(k)$ is the current coverage estimate minus the candidate estimate. It lies in $[-1,1]$. Set $D_i(0)=0$ to represent no exposure. The two model scores can be dependent within a row. Tasks must be independent. Multiple trials within a task never serve as extra tasks.

For the policy test, take the maximum average signed drop across functions $\pi$ mapping each declared group to a budget. For the observed group design the target is

$$
L=\max_\pi \frac1N\sum_i E[D_i(\pi(z_i))].
$$

For IID sampling from a population the corresponding target is $\max_\pi E[D(\pi(Z))]$. Fixed scope maps all groups to one label. Group scope targets $\max_{z,k} E[D(k)\mid z]$ over the specified groups, using the fixed-design group averages for a fixed suite. A rule with information beyond its group may do worse. Include every protected group in the design. A supremum over arbitrary unseen tasks cannot be inferred here.

## Two one-sided tests

Use the approach of [Waudby-Smith and Ramdas](https://arxiv.org/abs/2010.09686) for bounded means. The stakes are $1,0.7,0.4,0.2,0.1,0.05,0.025,0.0125,0.00625$ with equal weights. For tolerance $0\le d<1$ and a fixed policy put $x_i=D_i(\pi(z_i))$.

For clearance the null is $L\ge d$. Use factors $1+\rho(d-x_i)/(1-d)$. They are nonnegative. Under this null choose a fixed population maximizer. Its expected product is at most one. Indeed, independence makes it the product of expected factors and their arithmetic mean is at most one. This proof works for independently drawn, nonidentical rows with a fixed group design as well as IID population draws.

For each stake minimize the product over policies, then average the minima across stakes. This statistic is bounded by the mixture for the true maximizer, so its expectation under the null is at most one. The minimum separates by group. For group scope take the maximum of the upper bounds computed within each group. The single fixed worst group suffices to justify that upper bound. No simultaneous coverage claim for the individual rows of the report is needed.

For harm the null is $L\le d$. Use factors $1+\rho(x_i-d)/(1+d)$. The same expectation argument holds for every fixed policy. Average their products with a prior chosen before seeing the data. Half the prior is uniform over common budgets. Half chooses each group's budget independently and uniformly. For each stake define $P_{zk}$ as the product of the harm factors for group $z$ and action $k$. The prior gives

$$
\frac12\left(\frac1{K+1}\sum_k\prod_z P_{zk}\right)
+
\frac12\prod_z\left(\frac1{K+1}\sum_k P_{zk}\right).
$$

This is a sum over predetermined policies, not a fitted winner. It is computable in linear time in the number of rows times budgets per stake, without listing $(K+1)^G$ policies. For group scope, average the group-specific products uniformly over groups and actions instead. The latter argument conditions on preassigned group sizes or the observed label sequence with independent within-group draws.

Each test rejects above 40, giving a one-sided error bound of $1/40$ by Markov's inequality. Both tests are monotone in $d$ in opposite directions. Invert by bisection for 40 steps, retaining conservative endpoints. Combining the two directions gives at least 95% coverage for the one declared target under the assumptions. If the endpoints cross, withhold a verdict. The order of CSV rows cannot change the selected prior. No adaptive stopping claim is required.

The reported estimate maximizes over sample averages. It can be upward biased, especially with many small groups. Base decisions on the interval. A narrow limit may require thousands of tasks. The program cannot infer that a missing model call failed, that an outcome-dependent label was available in advance or that a reused test suite was independent.

## Validation design

[Simulation code](validation.mjs) compares the policy test with simultaneous Hoeffding bounds and two versions of the [Maurer–Pontil empirical Bernstein bound](https://arxiv.org/pdf/0907.3740#page=2). The stronger version, EB+, uses the same fixed-maximizer argument as the clearance test to avoid the multiplicity adjustment on its upper endpoint. Its lower bound still accounts for searching over policies. The full [count table](validation.txt) includes the boundary, positive controls, hidden labels, equal independent models, deterministic controls, seed, sample size and uncertainty notes. It compares the policy mode. Group mode has algebraic tests, not a separate performance study.

[Why LLM Routing Is Hard](https://arxiv.org/abs/2612.26120) examines apparent specialization and what a router can observe. [RouteGuard](https://arxiv.org/abs/2608.07583) studies certification of routing gains. Access Lab asks how badly a one-for-one substitution can hurt existing retry policies on measured groups. The software applies existing statistical techniques. No claim of a new universal inference law follows.

## Data provenance

The specialist and equal-rate CSVs are deterministic simulations created by examples.mjs. The sparse CSV is the first 64 specialist tasks. The hidden CSV is the same specialist panel with a single label. The stable demo uses high underlying success rates and differs from the equal-rate 50% validation population. Demo sizes and configurations were chosen for illustration.

The pilot CSV is a derived table of paired per-task counts from two earlier local runs. Current is Gemma 4 E4B, candidate is Qwen3.5 9B. Each had four direct attempts on each of 32 four-number and 32 three-number puzzles. Only the plain instructions were included. The grader required an exact expression, and all rows including unsolved tasks remain. The easier set followed a low success rate on the first set. Do not use the pilot to justify a model migration.
