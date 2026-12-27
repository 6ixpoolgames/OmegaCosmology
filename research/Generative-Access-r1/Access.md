# When access produces further access

27 December 2026 · Research draft · [General law and proof](Rates.md) · [Criticality and precision](Criticality.md) · [Checks](checks.txt)

A process can reproduce itself on average under one coordination policy and die out under another, even when both produce **exactly the same distribution of completed work**. The difference can be calculated before running either policy. It comes from how the machines distribute the risk of failing across earlier and later decisions.

This is a resource calculation for a specified class of machines. Three quantities can be measured separately.

- **Access** is the probability of obtaining a required shared record in one attempt. Its price $K$ is the reciprocal of the largest such probability. It measures attempts with independent restarts and a fixed specification.
- **Generativity** here is the distribution of further attempts the completed record enables. The stock of available machines and the rule for activating them are physical inputs.
- **Lushness** is the Hill profile of the full specified consequence record. It includes failed attempts. We will derive it for a concrete production rule.

## A five-history experiment

Put three stations on a path. One source supplies a random proposal to the left and centre stations. A second, independent source supplies a proposal to the centre and right stations. Endpoints report their proposals. The centre passes only if its proposals agree. The only shared test of success is that everyone passes. Each decision uses fresh sources. A station can use previously agreed labels. No station can send a proposed label to the others to settle that decision.

On a successful run, the stations must agree on the following work order. Stop with probability 0.9, or split into two ordered jobs with probability 0.1. Each job follows the same rule once. At the depth limit every remaining job becomes a leaf automatically. The five possible records are below.

| Completed record | Required probability | Number of leaves |
|---|---:|---:|
| Stop | 0.900 | 1 |
| Split, then both stop | 0.081 | 2 |
| Split, then only left splits | 0.009 | 3 |
| Split, then only right splits | 0.009 | 3 |
| Split, then both split | 0.001 | 4 |

These are probabilities conditional on successful completion. The experiment generates a shared random work order. It does not report the state of an independently existing world.

**First policy.** Require the target frequencies among all records that have passed so far, after each round. Each source proposes a split with probability $1/4$. Agreement costs a factor $(3/4)^2+(1/4)^2=5/8$ and the split frequency on agreement is $1/10$. If the first round splits, two further agreements are needed. If it stops, pass a final independent gate with probability $(5/8)^2$ to avoid changing the earlier frequencies. The best success probability is

$$
s_{\rm step}=(5/8)^3=125/512.
$$

**Second policy.** Require exactly the same five frequencies on completed runs. Allow unfinished work to have different frequencies. Each source proposes a split at the root with probability $8/23$. Each source for a child still uses $1/4$. Both sources proposing stop has probability $225/529$. Both proposing split and completing the two children has probability

$$
(8/23)^2(5/8)^2=25/529.
$$

Thus $s_{\rm final}=250/529$. The required one-in-ten split frequency is restored on completion. The later lottery is harder on work that branches. The optimal policy proposes that work more often at the start.

Both policies are admissible if only completed work must be calibrated. If the first announcement must also be a reliable sample, only the first policy qualifies. Both optima follow from the [proof](Rates.md). In this example there is also a short proof. For each complete record $t$, any successful pair of endpoints must both produce $t$. For one decision with unconditional agreeing weights $a_i$, independence and Cauchy–Schwarz give $\sum_i\sqrt{a_i}\le1$. Conditional on the agreed record so far the same inequality applies again. Iterating gives $s\le(\sum_t\sqrt{P(t)})^{-2}=250/529$. With the first round calibrated, all supported first-round labels must have equal chances of subsequent success. The two-job branch limits this chance to $(5/8)^2$.

## Can the process renew itself?

Give each leaf two sockets. On success each socket activates one reserved copy of the original machine for the next generation. On failure none activates. Reserve the same maximum space, energy allotment, time slots and source tapes for both policies. This rule describes a payoff supplied by the apparatus. It is independent of the policy. The more general calculation below lets the number of sockets vary.

The target has 1.12 leaves on average. Each active parent therefore commissions an expected $2(1.12)s$ successors.

| Policy | Success per attempt | Expected successors |
|---|---:|---:|
| Calibrated after each round | 24.4141% | $35/64=0.546875$ |
| Calibrated on completion | 47.2590% | $560/529=1.058601\ldots$ |

One rule puts the process below replacement. The other permits growth. Even the better policy falls below replacement if the work order has three rounds and the other parameters stay the same. Its mean becomes about 0.859. Completing the extra decisions costs more than the extra leaves return.

For an arbitrary finite-depth work order with target $P$, let $B(t)$ be the number of next attempts enabled by record $t$. Assume the only output of a failure is its retained record. Independent reproductions have mean

$$
\boxed{m=s\,\mathbb E_P B,\qquad m_{\max}>1\ \Longleftrightarrow\ \mathbb E_P B>K.}
$$

For $d$ sockets per leaf the break-even value is $K/\mathbb E_P[\text{leaves}]$. At two rounds it is about 1.889 for the second policy and 3.657 for the first. Any common return strictly between these values separates their growth regimes. The advantage in success probability was derived without the socket assumption. Whether it crosses replacement depends on the actual return.

An initial machine has $m^g$ expected descendants in generation $g$ by conditional expectation. Under independent repeated trials with unlimited room this is a Galton–Watson process. Its extinction probability is the least fixed point of $f(z)=1-s+s\,\mathbb E_P z^{B(t)}$, obtained by iterating from zero. In the growing example the probability of indefinite survival is only about **7.61%**. A positive growth rate of the mean is compatible with frequent abrupt failure. Every finite comparison can use a finite reserve sized for the worst case. Infinite survival describes a limit with increasing reserves.

## Count the failures in the same present

Keep every input tape as a distinct part of the record, including tapes at unused slots. For the example take a uniform independent integer per pair source with size divisible by both 4 and 23. The same tapes implement both policies by deterministic maps. The [exhaustive check](checks.txt) uses two independent root draws from 92 possibilities each and four child draws from four possibilities each. Of the same 2,166,784 possible input assignments, 529,000 pass under the first policy and 1,024,000 under the second. The five frequencies conditional on pass agree exactly, by integer arithmetic. The extra gate can use the two unused child comparisons. Preallocate independent tapes for every possible parent up to a fixed generation limit $g$. Keep all auxiliary data deterministic given the tapes. Every tape assignment starts with equal weight.

Suppose each commissioned successor also opens one fresh fair binary distinction, recorded permanently. An inactive socket has one state. These are additional physical output degrees of freedom with the same activation rule and capacity in the two arms. The fair bit is generated only on activation. If its value is already in the retained initial tape, copying it gives no such gain.

Let $N_g$ be the total number commissioned through generation $g$, excluding the initial machine. Define $F_g(z)=\mathbb E z^{N_g}$. Independence gives

$$
F_0(z)=1,\qquad F_{g+1}(z)=1-s+s\,\mathbb E_P[(z F_g(z))^{B(t)}].
$$

Every initial tape atom with $N_g=k$ splits into $2^k$ equally weighted records. Hence the increase in log Hill breadth, in bits, is

$$
\boxed{\Delta H_r=\frac{\log_2 F_g(2^{1-r})}{1-r},\qquad
\Delta H_1=\mathbb E N_g=\sum_{j=1}^g m^j.}
$$

The successful runs are weighted by their physical frequency. All failed records remain. For the five-history experiment the mean gain after ten generations is about **1.20 versus 13.86 bits**. No logarithm of the expected number of machines was substituted for the entropy.

For two policies with the same $P$ and $B$, couple each potential parent to the same uniform success draw and the same conditional work order. Larger $s$ adds descendants pathwise under this coupling. It is a mathematical comparison of the count laws. The hardware need not contain a shared draw. The displayed formula then gives a gain at **every finite Hill order $r\ge0$** whenever the count strictly increases with positive probability. At infinite order a remaining unsplit atom can keep the maximum mass unchanged. At Shannon, the threshold for exponential growth in the number of generations is exactly $m=1$, with linear growth at equality. Other orders can have different growth thresholds.

This conclusion requires a uniform retained record, fresh output distinctions, and compatible failure effects. With nonuniform tapes, powers of their masses enter the [general accounting identity](../Network-Orders-r1/Production.md). Faster replication can then lose at some orders. If use of the reserve displaces other productive work, its counterfactual output must also be counted. If a failed parent can retry, its children or remaining opportunities belong in the offspring law.

## What the calculation establishes

The physical network fixes the price of an agreed decision. The dependence of future jobs on that decision fixes how prices compose. The production mechanism fixes what each success buys. In this model each part can be varied independently. A higher success probability has an order-independent consequence under the stated activation rule. The network order used to compute success does not dictate an ethical order.

The [general proof](Rates.md) also handles different networks at different stages and a requirement that the discrepancy from the target fall exponentially with the number of repetitions. The [branching calculation](Criticality.md) derives a critical point in the optimal source proposals and a separate critical point for actual reproduction. This work establishes neither universal ethical sufficiency nor a tendency of the universe to operate at criticality.

These are research results within a model. The calculations use ordinary branching processes, entropy and independent sources. They do not make a claim of publication priority or establish a new result about arithmetic tensor geometry itself.
