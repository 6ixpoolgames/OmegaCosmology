# Which lineages can keep repairing the conditions for their own continuation?

*Omega Cosmology · Research note 67 · 20 December 2026 · Book I §§2, 5, 8–11 · Book II §4*

**One inherited activity can be required for continuation, survive a test of damage, be selected from a disabled starting state and pay for itself in whole-field lushness. In this machine, every permanently continuing ancestry must repeatedly use the very spare parts its work produces. The number of repairs on even the least repaired surviving line grows without bound.**

Twelve working repair connections leave eventual extinction certain in the copying experiment. Thirteen permit indefinite descent with positive probability. The same fixed policy maximises the chance of continuation and beats every fixed policy that forgoes productive descendants in the indefinite lushness comparison, at the stated cost.

[The carrier board](Access_and_descent.md) · [Detailed proofs, especially §10](Proofs.md) · [Checks](verify.py) · [Results](checks.txt)

## 1. Where the spare comes from

Begin with the four-site board of note 66. Separating the carriers makes a delivery possible at each contact. The job has ten contacts and every two deliveries make one kit. With three deliveries there is a kit and a spare. With five there are two kits and a spare. A single delivery cannot repair a kit because there is no kit to repair.

Set the probability that a completed kit has an intact connection to $1/\nu$, about 70.588%. Here $\nu$ is the expected number of kits on a separated board. The average number of intact kits on such a board is exactly one. This puts the unassisted handover at the boundary on purpose. Each failed kit has one broken connection.

A spare can replace the first kit's broken link if it can reach it. In generation t the fault address is uniform among $t+13$ positions. Each generation adds a position. Up to thirteen paths can deliver the spare. The paths have to be connected before the address is known. A single procedure sends the spare down the available path when the fault is reported. No spare can be used twice.

Three facts determine the improvement.

* In 24,404 of the 59,049 equally likely discharge histories on a separated board, there is both a kit and a spare.
* The first kit's connection fails with probability $1-1/\nu$.
* With w connected paths the repair reaches it with probability $w/(t+13)$.

The mean number of live children of a fully sorted job is therefore
$$
1+\frac{w\kappa}{t+13},\qquad
\kappa=\frac{24404}{59049}(1-1/\nu)=0.121554955\ldots .
$$
Every new bearer can repeat the work. Each use of a spare becomes less likely to help as the register grows. The addresses, faults and unused parts stay in the record in every comparison.

## 2. When positive growth still ends in extinction

For a faithfully enabled sorter, let $M_t$ be the expected population after t generations of the best reproduction rule, starting with one. The precise test for a positive chance of indefinite descent on this board is
$$
\sum_{t\ge0} 1/M_t<\infty .
$$
The [derivation](Proofs.md) follows the chance that at least one child has descendants at the deadline. It requires independent family histories, bounded offspring and a continuing chance of splitting into several lines. One disturbance that can erase all families together defeats the test.

A mean of $1+\gamma/(t+13)$ gives $M_t$ of order $t^\gamma$. If $\gamma=1$, expected population increases without bound and actual extinction is certain. If $\gamma>1$, permanent descent has positive probability. With eight connected paths the power is 0.97244. With nine it is 1.09399. The physical reliability of the kit, the distribution of spare parts and the reach of one repair determine which side of the boundary the population occupies.

## 3. Start with the sorter disabled

The founder now uses uniform release. Every child inherits the setting, subject to a blind copying error. With probability c a disturbance hits one uniformly chosen register position. One position operates the sorter. A hit there turns it on if it was off or off if it was on. The chance of either change is $c/(t+13)$. No test of the value of a change occurs.

For $0<c\le1$ the exact survival condition becomes
$$
\boxed{w\kappa>1+c.}
$$
In brief, the expected population now grows or decays as $t^{w\kappa-c}$. The [two-setting proof](Proofs.md) accounts for repeated loss and rediscovery of the useful setting. Success requires more than a growing expectation. The population has to grow fast enough for the sum of reciprocal expectations to converge.

Set $c=1/2$. Both policies can use the same thirteen paths. One is restricted to committing at most twelve in a job. It may choose a different set on every job using the entire past.

| Maximum connected paths | Power of expected population under full use | Permanent descent |
|---:|---:|---|
| 12 | 0.958659 | Impossible |
| 13 | 1.080214 | Positive probability |

With thirteen paths the probability from the disabled founder exceeds 0.00002197. This is a conservative lower bound. At 100,000 generations the computed survival probabilities are about 0.166% and 0.284% respectively. Either number on its own would be poor evidence about the indefinite outcome.

## 4. What the filter actually selects

Follow a switch copied along a single chain with no reproductive advantage. Its chance of being on tends to one half. Under real inheritance the ratio of expected disabled descendants to expected total descendants tends to zero. The mechanism transmits more copies of the activity that gives rise to working kits.

We can make a stronger statement about the actual ancestry. Count a repair only if **the child on the ancestral line itself** had a broken connection restored by the spare. Ignore a repaired sibling, a spare that could have helped, and every healthy child.

With probability one on continued descent in the thirteen-path copying experiment, the following hold simultaneously for all surviving lines at late generation n.

1. Only $O(\ln n)$ of their ancestors had the sorter off.
2. The least number of actual repairs along any of those ancestries grows at least as fast as $\ln n$ in the limiting lower ratio.

The proof gives each repair an independent chance of being removed in a mathematical comparison. Removing half takes the population below the survival threshold. A line that owed its existence to very few repairs would have too great a chance of surviving that removal. The bound covers even a single exceptional ancestry.

This provides a form of robust recovery within the specified fault family. A fixed rule can work without advance knowledge of where the damage will fall. A perfect guarantee from one founder is physically impossible. The probability of permanent descent is especially sensitive to the number of places the spare can reach.

## 5. What the same work buys

**Strong prototeleology.** Ask how long every remaining bearer together could keep the capacity going if we disabled sorting from now on. Measure what each actual generation adds to this expected lifetime compared with the best disabled step. On permanent descent the average addition tends to exactly one generation per generation. The population renews the time it spends. The [calculation](Proofs.md) permits an unbounded population and indefinite replacement of every individual.

**Manufactured access.** Divide the extra joint history entropy of the complete installation by the expected number of engaged jobs. Include all losses, unused equipment and the alternative use of the engagement supply. Whenever expected work diverges, this ratio tends to
$$
1.3649125017\ldots-b\quad\text{bits per job}.
$$
In particular every policy with positive permanent survival has this limit. Replacement requires almost all the separation the hardware can supply once its margin shrinks. This is why the gain is forced. The calculation still includes the histories that go extinct.

**The lushness verdict.** At a one-bit price the gain tends to 0.364913 bits per job. Engaging every line, sorting whenever enabled and using every reachable repair maximises the chance of permanent descent. It also wins the indefinite whole-history comparison against any fixed programme that passes up a job or successor with positive probability. A missed child takes its own descendants with it. The lower present cost of occasionally doing less cannot repay that lost production. This result compares policies subject to the same copying errors. A population with the switch supplied permanently on can do better.

Change the competing output to two bits per job and the reproductive mechanism can operate identically. Every indefinitely viable policy then loses to idle use in whole-field breadth. The missing premise for a universal identity is the relation between the work needed to reproduce and the best other use of that work.

## 6. What this settles

A common physical mechanism can explain which forms of activity are transmitted, why survivors repeatedly alter their own prospects, which faults they can withstand and how their work generates additional futures. The connection can be proved without giving any actor a reward for lushness.

The result is conditional on a supplied sorter, independent damage, continued stock and an expanding address register. The population supplies the repair component. The example deliberately places bare kit reliability at replacement. A fixed deficit below replacement will eventually beat the declining repair probability. A fixed surplus can remove the need for repair. The proof establishes a possible mechanism and tests for its limits. It leaves open whether these relations hold for the last possible bearer of value in our universe.
