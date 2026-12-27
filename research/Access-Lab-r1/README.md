# Access Lab 01 · Which workflows can lose capability?

*Research prototype. [Audit](audit.mjs) · [Exact example](study.mjs) · [Controls](controls.mjs) · [Checks](test.mjs)*

An operator wants to replace a model while leaving existing retry rules alone. A deployment team sets an acceptable drop in verified success. This note asks whether **any workflow in a declared class** can lose more than that. The previous audit let the operator redesign both systems for the best aggregate score. The answers need not agree.

## 1. Where the router gets its information

Freeze a distribution of tasks, an observable class $Z$ available before the first call, and a finite list of permitted plans. A plan can have up to $K$ calls. It stops at the first verified success. The only feedback is binary. Conditional on task and configuration, attempts are fresh independent draws. Charges permit direct substitution. A deterministic plan is specified by the list it would follow if every attempt failed. Error text, latency-triggered routing and imperfect grading need richer models.

For task $T$, let $d_a(T)$ be the chance of verified success under plan $a$ minus that chance after the switch. Include a plan with zero difference. A router can choose one plan per observable class. Then the largest mean loss is

$$
L_Z=E_Z \max_a E[d_a(T)\mid Z].
$$

Each class can attain its own maximum. Randomization cannot raise it. This is a worst-case average across tasks for the declared router family. It does not bound each individual task. A finer observation can always ignore extra information, so the loss can only rise as the router learns more. For a single universal plan and a router with full rate information the endpoints are

$$
\max_a E[d_a(T)]\ \le L_Z\ \le E_T \max_a d_a(T).
$$

This is the practical connection to [the fallback study](../Withdrawal-r1/Fallback.md). Exactly which old responses were available depends on what a decision maker could observe before committing. The score here is explicit verified success. No ethical measure enters the test.

## 2. An exact obstruction when the relevant information is missing

Consider a population of independent tasks. The evaluator gets only paired binary attempt records, no informative task features and no way to revisit the same latent task beyond the draw cap. The router being assessed knows each task's success rates. The outgoing model A has per-task success $p$, and replacement B succeeds with probability $1/2$ on every task. Allow up to $K\ge1$ attempts, including abstaining from use of A.

For $p\ge1/2$ and $k\ge1$, the loss from replacing $k$ calls to A is

$$
2^{-k}-(1-p)^k\ \le\ (p-1/2)k\,2^{1-k}\ \le\ p-1/2.
$$

This follows by factoring the difference of powers. For $p<1/2$ the best loss is zero. Other unchanged calls can only attenuate a positive loss. A single call when $p>1/2$ attains the upper endpoint. Thus the full-information target is $E[(p-1/2)_+]$ for every $K\ge1$.

| Population | Distribution of $p$ | Full-information loss |
|---|---|---:|
| Low | $1/8,1/2,7/8$ with weights $1/9,7/9,1/9$ | $1/24=4.167\%$ |
| High | $0,3/8,5/8,1$ with weights $1/30,14/30,14/30,1/30$ | $3/40=7.5\%$ |

Both laws are symmetric about $1/2$ and have identical moments through degree five. For any ordered binary record with $r$ hits and $s$ misses, its probability is $E[p^r(1-p)^s]$. The program checks every such equality for $r+s\le5$ using integer numerators. B supplies no information about $p$. Even infinitely many independent new tasks under this cap leave a five-point decision unresolved. A sixth success has different probabilities in these two worlds. Six draws do not solve the general problem.

**Any fixed positive cap $m$ has the same kind of obstruction.** Pick $m+1$ distinct points in $[0,1/2]$ and one point above $1/2$. Evaluation of any degree-$m$ polynomial at the high point is a linear combination of its values at the low points by polynomial interpolation. Move the combination to the other side. The resulting signed measure integrates every such polynomial to zero. The constant polynomial makes its positive and negative masses equal. Normalize those parts separately. The two probability laws have the same record probabilities through $m$ but only one places mass above $1/2$. This argument gives a nonzero gap. Its size can shrink with $m$.

These examples concern unobserved heterogeneity. They do not prevent a direct audit of a frozen router on new tasks, or of a menu selected on measured classes.

## 3. An upper test for every policy in the declared class

Collect independent paired task rows with signed bounded scores $D_i(a)\in[-1,1]$ unbiased for the plan's coverage difference. A complete set of trials per configuration can serve many plans. For $f$ failures among $m$ trials the probability of an all-failure subset of $k$ is $\binom f k/\binom m k$. Multiply across configurations and subtract from one. When substitution merges two configurations, combine their requested counts before computing this ratio. No extrapolation beyond the observed depth is allowed.

At a loss tolerance $0\le\delta<1$, use a fixed stake $0<\rho\le1$ and form

$$
U_n(\delta,\rho)=\prod_z\min_a\prod_{i:Z_i=z}
\left(1+\rho\frac{\delta-D_i(a)}{1-\delta}\right).
$$

For any fixed policy the product with its own actions is nonnegative. At $\delta=L_Z$, the product for a true population maximizer is a mean-one martingale under IID sampling. The displayed minimum is bounded above by that product at every time. The same domination holds after mixing over fixed stakes. Ville's inequality bounds the chance the mixture ever crosses $1/\alpha$ by $\alpha$. Inverting the monotone test gives an anytime upper bound for IID tasks. For independent nonidentical rows at a **single fixed horizon**, define the objective over their equal mixture. Independence and arithmetic–geometric mean bound the maximizer's expected product by one, giving the fixed-horizon guarantee.

The computation sums logs for every class, selects the smallest sum per class, then sums across classes. Its time per stake is linear in rows times plans. There is no explicit penalty for the number of routers. More granular classes and larger menus can still make clearance much harder. A separate search over favorable class definitions, menus or replacement mappings after inspecting validation outcomes is outside the claim.

### Evidence of harm

For IID tasks, choose a complete map from classes to plans using past rows only. Our example takes the highest cumulative paired gain per class so far, with a zero action for ties at zero. Let $Y_i$ be the new paired outcome under this map. If $L_Z\le\delta$, its conditional mean given the past is at most $\delta$. Thus

$$
\prod_i\left(1+\rho\frac{Y_i-\delta}{1+\delta}\right)
$$

is a nonnegative supermartingale. The map can improve between tasks. Selecting today's action after seeing today's outcomes would invalidate the argument. Mix fixed stakes as above. For a two-sided decision use $\alpha=0.025$ on each side. Clear or flag only when the corresponding test crosses 40. Withhold the verdict if neither or both cross. The guarantee is for each prespecified audit. The script compares each scheduled endpoint and does not combine separate tests on different populations.

## 4. Experiments

**Existing logs.** Weight the two synthetic puzzle sets equally. Map each Gemma prompt to the corresponding Qwen prompt and leave the Qwen calls alone. Include every count vector across four configurations totaling zero through four calls. This gives 70 plans. The worst empirical loss was zero with a common plan, 0.521 percentage points with a separate plan by puzzle size, and 7.813 points when selecting independently on each row. This last quantity is an in-sample stress test exposed to severe selection bias. Swapping in the reverse direction gave 12.5, 12.5 and 25 points. The 95% one-sided upper calculation by size for the first direction was 11.79 points. The design was exploratory and the second set was added after seeing the first, so these figures have no prospective coverage claim.

**Synthetic controls.** Each of 200 repetitions per world uses four attempts per model and task. The plan can use A alone zero to four times before substitution. Two equally common task classes swap A and B success rates. The same paired observations are reused for the hidden and visible versions of the 60/40 world. Only the information available to the router differs. The decision tolerance is two percentage points.

| World | Actual loss | Cleared at 8,192 tasks | Harm flagged at 512 tasks | Unresolved at 8,192 tasks |
|---|---:|---:|---:|---:|
| Equal independent 50/50 copies | 0 | 170 | 0 | 30 |
| 60/40 specialists, class hidden | 0 | 144 | 0 | 56 |
| 60/40 specialists, class visible | 10 pp | 0 | 200 | 0 |
| 52.1/47.9 specialists, class visible | 2.1 pp | 0 | 0 | 200 |

For the 60/40 example a router can use A once in the class where it gains 20 points and avoid it elsewhere. The one- and two-attempt gains there are equal. Higher counts reduce the gain. With hidden classes the two success curves agree in the aggregate at every budget. This control does not include mixed A/B lists. Those can introduce other gains even when the class is hidden.

All 200 runs with equal copies were unresolved at 512 tasks. The high cost of clearance is the main engineering obstacle. The simulation uses known probabilities and no real model calls. The counts demonstrate behavior in four controlled settings, not a guarantee about other workloads.

## 5. Reproduction and related work

Run `node test.mjs`, `node study.mjs` and `node controls.mjs` from this directory with Node.js 24. The public study script runs the exact example. The descriptive replay of two earlier puzzle sets uses separate model logs and is excluded from this edition. No additional packages or network are required. Code uses ordinary floating-point arithmetic, with exact small-integer checks for the paired example. The software is a prototype, not a production gate.

The components draw on [betting confidence sequences](https://arxiv.org/abs/2010.09686), [finite rollout moment restrictions](https://arxiv.org/abs/2609.09245), [RouteGuard](https://arxiv.org/abs/2608.07583) and [Why LLM Routing Is Hard](https://arxiv.org/abs/2612.26120). The research question is whether one can affordably bound the harm of a substitution across an entire permitted retry family. No novelty claim has been established.
