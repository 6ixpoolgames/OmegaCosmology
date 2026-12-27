# Audit of the access and criticality claims

27 December 2026 · [Independent checks](audit.mjs) · [Output](checks.txt)

**The strong result is a conditional optimization theorem. The proposed explanation of why evolution or agency would optimize that quantity remains unsupported.** The same reproductive history can sustain very different amounts of recorded breadth. Even the agreement of the best growth rates across orders depends on a control assumption that is singular in the long-time limit.

Scope covers [critical breadth](../Critical-Breadth-r1/Critical.md), its [earlier Shannon model](../Exploration-and-Criticality-r1/A_recurring_cycle.md), [access and production](../Generative-Access-r1/Access.md), [branching criticality](../Generative-Access-r1/Criticality.md) and the [reliability law](../Generative-Access-r1/Rates.md). This audit checks the recent argument. It leaves the wider manuscript, quantum claims, and publication priority unassessed.

## What the earlier account overstated

| Claim | Judgment |
|---|---|
| Criticality keeps the most possibility open | Established for a particular rate of growth of permanent records in a restricted system. Neither future controllability nor the breadth of every horizon follows. |
| Selection for persistence points toward this maximum | The proposed inference fails in the same system. Even the complete reproductive process can be identical at different breadth rates. |
| The agreement threshold independently corroborates a preference for criticality | It marks feasibility of an externally required distribution. The optimization problem is different. |
| The system avoids both extinction and saturation | The exhibited policy guarantees a remaining job. It visits full capacity and must then consume. Its allowed control range is essential. |
| Different Hill orders independently corroborate the result | Their rates are squeezed together by a single construction that nearly equalizes history probabilities on an exponential scale. This is one proof. |
| The experiment demonstrates production of access from physical resources | It demonstrates more efficient activation of prepaid machines with a specified payoff. The machine supply and output law were given. |
| Agency or an agentic singularity has been derived | No model here distinguishes deliberate action from a fixed feedback rule. The proposed interpretation requires additional theory. |

## 1. A direct test within the original board

Start both policies with one pending job. Use the same capacity $K$, time slots, environment, labels and scheduling. In the original construction every tick spends one job. An up move makes two new jobs and a down move makes none. At the last job the policy forces an up move.

Run the same up and down decisions in both policies. In A, split the probability of each down move equally among its nine permitted records. In B, always use its first permitted record. The other eight remain available. Couple the moves and the identity of each selected job. The entire stock trajectory, genealogy, realized births and deaths, and time to extinction agree path by path. Both policies can persist forever. The record labels have no feedback on subsequent work in either policy.

Let $\theta=\pi/(K+1)$. For a path ending at $y$ after $n$ decisions from $x$, exactly $(n+x-y)/2$ down moves occurred. The map from A to B merges $9^{(n+x-y)/2}$ equal-mass records per path. At fixed $K$ the endpoint correction is bounded independent of $n$. The exact limiting log Hill rates, above the common two environment bits per tick, are therefore

$$
R_q(A)=\log_2(6\cos\theta),\qquad R_q(B)=\log_2(2\cos\theta)
$$

for every $0\le q\le\infty$. Their difference is $\log_2 3$ bits per tick. This is a separation inside the original model, with the same initial resources. Neither persistence nor critical reproduction identifies the broader policy. It also shows how much work permanent distinctions do in the score. If those records are allowed to merge instead, the score has to be recomputed.

A simpler policy alternates certain reproduction and certain termination using one fixed terminal record. It survives indefinitely while adding zero history entropy above the environment. A filter based only on survival allows all three. The [older prototeleology result](../Strong-Prototeleology-r1/Strong_prototeleology.md) explicitly required bounded passive lifetime and did not claim that improving inherited prospects increases whole-field breadth.

## 2. How demanding is the 98.5% headline?

At $K=256$ the bound is correct **in long-run expectation** for policies attaining at least the constructed rate at a fixed order $q\ge1$. Its allowable shortfall from the upper bound is only 0.000107793 bits per tick. It is neither a frequency measured in an evolving population nor a prediction about arbitrary successful systems.

On the same board, force reproduction at one and termination at capacity. Elsewhere use reproduction probability 0.555 through stock 128 and 0.445 above it. Choose the nine endings uniformly on termination. The mean offspring counts are 2, 1.11, 0.89 or 0. **No tick falls inside the stated band.** The stationary Shannon rate is 2.576217 bits per tick against the ceiling 2.584963. The difference is 0.008746 bits per tick. This is a small rate difference that compounds exponentially in effective counts. It does not contradict the bound.

For $q<1$ even exact limiting rate optimality need not put typical physical histories in the band. An arbitrarily small fixed chance of entering the productive policy can dominate the power sum. Below one the necessity result for positive orders uses histories reweighted by $P^q$. At order zero only the support matters.

The physical stock balance explains part of the result directly. With bounded stock and no search, births must average one per work decision over time. With outcomes restricted to zero or two children, that forces half of the realized moves to be reproductive asymptotically. **What needs the entropy proof** is concentration of the conditional probabilities near one half at almost every tick, plus the comparison against using search to replenish stock. The result about almost every conditional decision is stronger than inventory conservation.

## 3. A small change to the control assumptions

In this section change one rule for every competitor. Whenever work is selected, require total probability of producing no successors to be at least $\varepsilon>0$, however small. A nonproductive outcome consumes one job. Start with the same positive stock $x_0$ in both arms. Keep the original four search directions, one open. The shared environment remains uniform. 

**For every fixed $q>1$, the long-run excess rate of any policy is bounded by**

$$
\min\left\{\log_2 6,\ \max\left(\log_2 5,\ 2+\frac{\log_2(4/3)}{q-1}\right)\right\}.
$$

At order two this is 2.415037. From order $1+\log(4/3)/\log(5/4)$ upwards, including infinity, ordinary activity forever attains the upper bound of 2.321928. It can do so without ever working or searching. The claim concerns rates. Other policies can tie.

**Proof.** Restrict the complete-history power sum to paths on which every search misses and every work tick leaves no children. Normalize by the factor $4^{n(1-q)}$ for the uniform environment. Ordinary activity and unsuccessful search contribute local factors at least $5^{1-q}$ and $(3/4)4^{1-q}$ respectively by convexity. Work contributes at least $c=\varepsilon^q 9^{1-q}$. On these paths there can be at most $x_0$ work ticks. With $b$ the smaller of the first two factors, the restricted sum is at least $c^{x_0}b^n$. This follows by induction on remaining ticks and current stock. On a work step the lower bound for the rest of the path gains one factor $1/c$, compensating for the work step. Earlier choices may depend on all earlier records. Take logs, divide by $n(1-q)$ and send $n$ to infinity at fixed initial stock. Combine with the original support bound. The infinite-order statement follows by monotonicity and the ordinary policy.

For $\varepsilon\le1/2$, search uniformly when empty and use reproduction probability one half in the interior, with termination forced at capacity. Its Shannon rate at $K=256$ is 2.581555 and tends to $\log_2 6$ with increasing capacity. Thus the common optimum **value** across orders is lost. This does not prove that no policy can simultaneously attain the different order-specific optima.

A separate finite-horizon calculation optimized min entropy for $K=64$, one job and 20,000 ticks.

| Mandatory probability of no offspring | Best excess min-entropy rate |
|---|---:|
| 0 | 2.582762 |
| $10^{-12}$ | 2.323964 |
| 0.01 | 2.322303 |

At each step let $V_y$ be the remaining optimal excess min entropy at stock $y$. The nine endings have total capacity $A=9\cdot 2^{V_{x-1}}$ and the reproducing outcome has $B=2^{V_{x+1}}$ or zero at the upper boundary. Maximizing the worst record yields $\log_2\min(A+B,A/\varepsilon)$, with the second term omitted when the floor is zero. The recurrence compares this with ordinary activity and uniform search, with search valued at two bits plus the worse continuation. This supplies a check separate from the asymptotic proof.

The singularity arises from taking a long horizon at fixed positive error. Sending the error to zero at a fixed horizon is a different limit. At short deadlines the zero-error model can still give a useful approximation for some scores.

## 4. The board was favorable to criticality

The earlier [recurring-cycle calculation](../Exploration-and-Criticality-r1/A_recurring_cycle.md) already located the Shannon transition near a discovery probability of 0.369. The all-order example specializes to 0.25, a regime already known to favor renewal. It also starts with one job for the common ceiling, whereas the original search problem started empty. The all-order note solves the empty case separately. Presenting only the positive-start result as corroboration oversells it.

As a check, use the same board for all candidates with two uniformly chosen open directions out of four. Each search now succeeds with probability one half. Search uniformly when empty, otherwise reproduce with probability one third, choosing endings uniformly. At capacity terminate. The mean is two thirds on interior work ticks. Searching balances a deficit of one third per work tick with one half per search tick. In the large-capacity limit the work share is $3/5$ and the excess Shannon rate is

$$
\frac25\,2+\frac35\left[H_{\rm bin}(1/3)+\frac23\log_2 9\right]=2.6189475\ldots
$$

This exceeds the $\log_2 6$ limit for policies spending almost all ticks doing work with conditional means tending to one. The upper boundary correction vanishes because the up-to-down odds in the interior are one half. This is a different environment with the same rules for each contestant. The aim is to test transfer across environments.

## 5. Two different critical points were rhetorically combined

In [the agreement problem](../Generative-Access-r1/Criticality.md), the required work tree is externally specified. At the three-station feasibility threshold the *individual proposals* in one optimal construction have mean offspring one. The required completed jobs have mean offspring only $2p_*\approx0.134$. Neither quantity is the reproduction rate of the population of commissioned machines.

One can test a stronger reading by explicitly allowing the binary split requirement $p$ to vary on $[0,1/2]$. Keep the number $d$ of sockets per leaf. The expected leaves $L_h$ and inverse success price $K_h$ start at one and satisfy

$$
L_{h+1}=1-p+2p L_h,\qquad
K_{h+1}=1-p+2\sqrt{p(1-p)}K_h+pK_h^2 .
$$

For $p>0$, $\sqrt{p(1-p)}\ge p$ makes $K_h>L_h$ by induction for all positive depths. Expected next machines equal $dL_h/K_h<d$. Always stopping achieves $d$ because a stop already gets a leaf and its sockets. If the workload is freely chosen, this apparatus rewards the trivial job for this particular objective. The comparison changes the workload specification. It refutes the extrapolation that the agreement threshold itself maximizes renewal. It does not refute the fixed-target access theorem or settle the maximum of the full Hill profile.

## 6. Did the access experiment manufacture anything?

The two exact agreement probabilities survive. The two policies differ in an important respect. One must keep the distribution correct after every round. The other's unfinished records can have a different distribution. Both are feasible for an observer who only requires completed work to be correct. The second is inadmissible when the intermediate report must itself be representative. The 2,166,784 tape inputs exhaust one engineered finite example. They are neither independent datasets nor tests against real hardware.

In the original example, changing the common number of prepaid sockets per leaf gives these expected numbers of successor machines.

| Sockets | Calibrated at each stage | Calibrated on completion |
|---:|---:|---:|
| 1 | 0.2734 | 0.5293 |
| 2 | 0.5469 | 1.0586 |
| 3 | 0.8203 | 1.5879 |
| 4 | 1.0938 | 2.1172 |

The difference in success is robust here. The dramatic split in growth regimes requires a return in a particular range. Furthermore, at any fixed cap $J$ on live machines with no dormant queue or outside restarts, every generation has probability at least $(1-s)^J$ of universal failure conditional on being alive. Both populations eventually die with probability one. This test keeps independent one-attempt parents. It leaves open systems with repair, immigration or shared fallback.

The ten-generation construction prepaid 153,391,689 possible parent tapes, each of size $92^2 4^4$. In its own accounting those tapes already carry about 3.23 billion common bits. The incremental 1.20 and 13.86 bits were correctly calculated. Their difference matters for an equal-baseline comparison. The **total** Shannon entropy grows as $\Theta(8^g)$ in both families of experiments because the reserve grows with the chosen horizon $g$. The threshold concerns incremental output. It gives no demonstrated efficiency advantage per installed machine in the large-horizon limit.

For a direct opportunity-cost test, retain the same assignment of all tapes and the same socket slots in both arms. Keep the output of one freshly generated fair bit per activated slot. Give each inactive slot $r$ fresh ordinary bits instead. With $S$ total possible slots and $N$ active, each retained input atom now splits into $2^{rS+(1-r)N}$ equal atoms. The larger success probability stochastically increases $N$. The ten-generation difference in Shannon bits, completion policy minus stage policy, becomes

| Idle output per slot | Difference |
|---:|---:|
| 0 | +12.65787 |
| 1 | 0 |
| 2 | −12.65787 |

The same ordering holds at every finite nonnegative Hill order by monotonicity of the corresponding exponential moment, with the sign reversal of the denominator above one. The alternative machines have different output capabilities across rows. This demonstrates which part of the result the activation law supplies. It does not overturn the arithmetic of the original apparatus.

## 7. Independence is a substantive physical hypothesis

The [fixed-depth proof](../Generative-Access-r1/Rates.md) passed this review conditional on its earlier graph agreement inputs, exact source independence, the ability to choose fresh sources and vetoes based on agreed history, and the stated order of limits. The reliability multiplier gives an effective order for this preparation task. It supplies no reason for an ethical order to equal that multiplier.

Here is a sensitivity check on independence. For an $n$-bit uniform target on a two-edge path, independent edge sources give exact success at most $2^{-n}$. Instead, with probability $e_n=n^{-2}$ give both sources the same uniform word. Otherwise give both a failure symbol. Accept the word whenever present. Success is $n^{-2}$ with exactly the required conditional law. Yet source mutual information in bits is only $H_{\rm bin}(e_n)+e_n n\to0$, since the two source values agree and this is their entropy. Their joint law also tends in total variation to the product of their marginals. The difference is concentrated on the rare event being selected. This changes an explicit premise. It shows why small average correlations alone cannot validate the predicted exponent experimentally.

## 8. What to carry forward

The counting bound and the comparison against competing uses of stock are useful. The distinction between balancing on average and balancing at individual decisions survives. The probability-of-agreement problem is separately well posed. The eigenvector construction is an application of established [maximal entropy random walk methods](https://arxiv.org/abs/0810.4113). Related error-tolerant operational interpretations of Rényi entropy occur in [source coding](https://arxiv.org/abs/1512.06499). This review does not resolve novelty of the heterogeneous network result.

The priority for a further test is to make record diversity causally relevant to subsequent survival through a separately specified environment. Compare policies from the same stock with matched reproductive histories under a control environment. Vary whether their different outputs actually improve response to a later disturbance. Charge storage, control and the alternative uses of the reserve. Let the selection rule see survival and offspring only. Measure the whole history profile separately. A positive result requires predicting which conditions make these quantities track each other before looking at the outcome.

Both original verification scripts reproduced their saved outputs. The [new calculations](checks.txt) use an independent stationary birth–death calculation and finite-deadline min-entropy optimization. Run **node audit.mjs** in this directory. Numerical agreement checks selected examples. It cannot certify the interpretation or replace the derivations.


