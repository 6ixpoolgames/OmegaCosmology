# When does maximising lushness select criticality?

*Omega Cosmology · Research note 71 · 20 December 2026 · Book I §§5, 8–11*

**If discovering new productive capacities is sufficiently difficult, maximising the long-run growth of lushness can require each use of a capacity to leave one successor on average. This requirement holds at almost every productive decision as the available space grows. It holds across a range of discovery probabilities. When discovery becomes easy enough, the same objective favours letting productive lines run down and finding new ones.**

A successor can itself produce successors. In the scarce regime, any fixed limit on how many generations can do this incurs a strict loss in the best attainable rate. Even so, on every finite board in the solved example, the optimal policy eventually loses every family it ever discovers. It keeps the means of discovery.

[When saturation favours randomness](Saturation_and_discovery.md) · [Proofs](Proofs.md) · [Code](verify.py) · [Checks](checks.txt) · [Earlier replacement result](../Universal-Surplus-r1/Replacement_balance.md)

## 1. What does a new discovery buy?

A discovery opens a way to do work that was previously unavailable. Call one use of that opportunity a job. A job can generate further jobs. The board has space for K pending jobs and starts empty. In each tick the controller can choose one of three operations.

| Operation | Immediate distinguishable records | Change in pending jobs |
|---|---|---|
| Ordinary activity | Five records | None |
| Search | Four directions | Gain one job on a hit if there is room |
| Work | Nine terminal records and one reproducing record | Use one job. The reproducing outcome leaves two new jobs |

The controller may set probabilities over the records available within an operation. It can use the past to choose an operation. There is no independent random instruction channel. Work requires a job. At full capacity the reproducing route has insufficient space. Each search direction has the same chance r of being open, hidden until after the choice. The randomness of that environment is present under every policy and counted once.

Lushness here is the effective number of distinguishable retained histories, two raised to their joint entropy in bits. Compare programmes from the same start through common deadlines. The rate is the growth of the logarithm of lushness per tick. No extra points accrue to a hit, a surviving family or a successor.

A search gives at most two immediate bits. Ordinary activity offers $\log_2 5$ bits. **The controller has to give up immediate lushness to search.** At $r=1/4$ a search is inferior with one, two or three ticks left. It first wins with four. Disconnect the power to generate successors while keeping all ten outcomes at the first job. Now a search loses at every deadline. [The finite comparison](Proofs.md) is in §7.

## 2. What happens after a hit?

**Theorem 1.** For this board with $K\ge5$ and $0<r<1$, a fixed programme beats every genuinely different fixed rival at all sufficiently late deadlines, with the deadline depending on the rival. Search uniformly when there are no jobs. Whenever there is a job, work on it. Set the probability of producing successors according to the number of jobs already waiting, as given in §3 of the proofs.

At $r=1/4$ and large K this has three consequences.

* **Establishment.** With one job, the optimum produces about 1.407 successors on average. The chance of reaching half capacity before the line disappears approaches $11/27$, about 40.7%.
* **Continued production.** Far from empty and full, each job leaves almost exactly one successor on average. This is the sense of **criticality** used here. The expected change in the stock of jobs per operation approaches zero. Almost all productive time is spent in this range.
* **Crowding.** One slot below capacity the mean tends to one half. At capacity it is zero. As space opens up, the optimum changes again.

These are responses to occupancy. A family may revisit the same conditions many times. There is no clock commanding it to pass through a sequence of stages.

Why does the first distinction matter? Uniform sampling of the ten work records gives just 0.2 successors per job. Even a rule producing exactly one successor in expectation at every interior state reaches L jobs from one with probability only $1/L$. In that case the hitting probability from x is the linear function $x/L$, as can be checked by averaging the two neighbouring values. **The initial bias towards growth is what gives a lone discovery a substantial chance of reaching scale.** Criticality alone would lose that chance.

## 3. How often does the cycle repeat?

Every family ends almost surely at fixed finite K. Search resumes and eventually finds another job. The time between successful discoveries consists of a run of work and a mean of $1/r$ search ticks. The following values come from the exact solution with K equal to 256. The common contribution of the hidden openings is omitted from the rates.

| Hit chance per search | Mean successors at one job | Chance of reaching 128 jobs | Mean work ticks per discovery | Bits per tick |
|---|---:|---:|---:|---:|
| 0.25 | 1.4072 | 40.74% | 489,636 | 2.58486 |
| 0.36907… | 0.9999 | 0.613% | 255.16 | 2.58494 |
| 0.50 | 0.7706 | $6.36\times10^{-27}$ | 4.36 | 2.62397 |

**Theorem 2.** The threshold is $r_c=\log(6/4)/\log 3\approx0.36907$. For fixed r below it, mean work per discovery grows in proportion to $K^3$. At the threshold it grows in proportion to K. Above it the mean stays bounded as K grows. The chance of reaching half the workspace tends to a positive number, falls as $1/K$, or falls exponentially, respectively.

More reliable search can therefore increase the optimum rate while sharply reducing the duration of each family. Work remains worthwhile. Replacing what a job consumes has become cheaper elsewhere. The long-run comparison takes time to infinity at each finite capacity first. One cannot infer a short recurrence period at a large capacity or inevitable return after taking capacity to infinity first.

## 4. How much of this survives a change of board?

**Theorem 3.** Allow any finite set of recorded work outcomes and any finite number of successors for each. Some outcomes must deplete the stock and others must increase it. Suppose immediate uniform use would deplete it on average. Suppose also that the best work law averaging one successor earns more entropy than ordinary activity, which in turn earns more than a search. Keep the shared workspace, one operation per tick, fresh equal search opportunities, full control within each operation and the same record accounting.

Let $w$ be the increase in the logarithm of the odds, in bits, per extra successor that brings the mean to one when applied to uniform work records. Let R be the entropy of that balanced law and S the immediate entropy of a uniform search. The threshold is
$$
r_c=(R-S)/w .
$$
Below it, search cannot supply replacements cheaply enough to improve on the balanced law. At and below it every sequence of policies approaching the best limiting rate must use a distribution close to that law at almost every work tick. Above it, the optimum uses a lower mean and pays for the difference with a positive fraction of search ticks. The latter regime exists only if the threshold is less than one.

The proof charges each departure from the best distribution its exact cost in history bits. This rules out a competing explanation in which a steady stock simply averages across deliberate bursts of extreme growth and depletion. See [§6 of the derivations](Proofs.md), especially equation (8).

There is also a bound at a fixed capacity. With 256 places and a one-in-four hit chance, **any policy attaining the best long-run rate must spend at least 98.5% of all ticks, in long-run expectation, doing work whose conditional mean lies between 0.9 and 1.1 successors**. This counts search and ordinary activity against the bound. The individual outcomes still produce either zero or two jobs. Equation (10) gives the bound at any deadline from the achieved rate.

**Theorem 4.** Strictly below the threshold, every fixed upper limit on the depth of descent costs a positive amount of the limiting rate. A bounded family can supply only finitely many jobs per discovery. The policy must therefore spend a positive fraction of its time searching or doing ordinary work. Both carry a strict cost in this regime. Equation (9) bounds the loss for every depth.

This gives generative generativity a precise role. A process can generate more of the capacity to generate further capacity. The opportunity to keep doing this matters even in a world where no particular family persists forever.

## 5. What the result explains

In [note 68](../Universal-Surplus-r1/Universal_surplus.md) loss of the last template was irreversible. This board retains a substrate that can make another discovery. That is a substantive difference for the extinction problem. A result about the loss of one family on a productive substrate cannot settle the loss of the substrate itself.

The model also distinguishes three reasons for seemingly random behaviour. Equally productive directions favour an even spread of probability. Unpredictable openings can reward random search. Scarce discoveries can make it worth departing sharply from uniform activity to keep their consequences available. The earlier test worlds measured saturation of reachability. A direct test of this explanation would vary the probability of rediscovery and disable production of successors while retaining the immediate records, then measure search effort and the conditional number of successors at each occupancy.

The theorem concerns optimal policies on a supplied board with persistent records, finite working space and fresh inputs over time. The emergence of that policy under unguided physical dynamics, the fate of records that can merge again, and criticality in other senses such as a thermodynamic phase transition remain separate questions.
