# When survival requires manufactured access

*Omega Cosmology · Research note 66 · 20 December 2026 · Book I §§2, 5, 8–11*

**The work that enables a lineage to continue can force a measurable increase in whole-field lushness. We can calculate the least increase from the physical operation the lineage has to repeat. We can also change the competing use of the equipment and lose that conclusion while keeping every probability of reproduction intact.**

In one example the policy maximising lushness approaches the best chance of permanent descent that the equipment permits. That chance is only 6.43%. A claim that the optimiser sacrificed the last line needs a safer feasible policy from the same present.

[Derivations](Proofs.md) · [Numerical checks](checks.txt) · [Programme](verify.py) · [The case with actual repairs](Narrowing_margin.md)

## 1. Give every concept a separate test

Follow a capacity through its successors. Every bearer can retire and be replaced. The capacity is lost when no successor can exercise it again. Other uses of the equipment continue.

| Question | Independent test |
|---|---|
| Strong prototeleology | Disable one route by which activity can improve the conditions of descent. How much expected lifetime would the last use of that route leave behind if we now disabled it? |
| Persistence filter | Which activities occur repeatedly in the ancestry of those still present? How does inheritance change their representation? |
| Robustness | Can a single procedure meet a stated success standard across the specified faults with the information actually available? |
| Manufactured access | Do later distinctions repay what was spent to make them accessible, including the best displaced use of every idle site? |
| Extinction | What is the chance of any descent under the lushness optimum, and how much better could any physically permitted programme do? |

Each test measures a different effect. The link is that the same physical operation can enter all four accounts. [Note 55](../Strong-Prototeleology-r1/Strong_prototeleology.md) supplies the disabled-route test. [Notes 60–62](../Carriers-and-Copies-r1/Carriers_and_copies.md) supply the carrier mechanism. [Note 65](../Building-a-Spare-r1/Price_of_continuity.md) gives the replacement cost under more extensive control.

## 2. A single operation with two consequences

Take two carriers, two rows with two places each, and five rounds. Each row receives one fuel unit each round. A full or empty row admits two neutral products. A row with one carrier admits those same products and a third. The carrier can move into the vacancy and the fuel can deliver a component to assembly. The allowed exits are equally likely. Each component is a distinct recorded product. Two components make a kit. Every new kit can operate the same equipment. A job ends after ten contacts.

Uniform loading separates the carriers between rows with probability two thirds. A sorter can increase this probability q up to one. Once loaded, the carriers remain in their rows. When separated, every one of the ten contacts has the additional outlet. Otherwise none does. The sorter changes which contacts can work. It cannot select their products.

**What can follow?** Counting complete kits on separated jobs gives a mean of $\nu=83653/59049$, about 1.41667. A kit's connection survives with independent probability s, learned only after the job. The mean number of viable successors is

$$
m(q)=s\nu q.
$$

**What did it cost?** Full sorting reduces the six possible placements to four. That costs $\log_2(6/4)$ bits. The extra chance of working with three exits instead of two earns $10\log_2(3/2)/3$ bits. The difference is 1.364913 bits. Engaging the template also spends an opportunity worth b bits. At $b=1$ the gain from a fully sorted job is **0.364913 bits**, with all its failures included.

An unused site still runs the contacts with uniform loading and takes the b bits. An engaged site with the sorter disabled can still attempt assembly. These are different controls. One measures the gain over the alternative use of the installation. The other tests which activity the lineage depends on.

## 3. What damage makes necessary

Set $s=0.72$. Uniform loading gives 0.680002 expected successors. Full sorting gives 1.020003. Give the controller every earlier result. It may vary q across jobs, use only some of its equipment and retire lines.

* **Ancestry.** With probability one on permanent descent, every sufficiently late surviving ancestry has used the sorter in at least 95.1% of its generations. The proof bounds even the existence of a single exceptional descendant. It counts the preparation actually used.
* **Causal maintenance.** At any date measure how long the current population could last on average if it lost the sorter. Full sorting earns an average of 1.05136 generations of that passive lifetime per generation along a continuing population. One pays for the passage of time. The remainder increases the protection already accumulated by the descendants.
* **Robustness.** Full sorting is a single rule that needs no forecast of damage. If every kit's independent reliability lies between 72% and 100%, the worst-case chance of permanent descent from one founder is 6.42965%. No rule can improve this guarantee. With the sorter disabled the chance is zero throughout that range.
* **Whole-field gain.** At a price of one bit, the long-run lower bound for every policy with a positive chance of permanent descent is 0.28461 extra bits per engaged job. The ratio uses the expected number of jobs and the entropy of the complete installation. It includes all the histories that failed.

The proof of the last claim is short. At least $1/(s\nu)$ mean separation is needed to replace each engaged parent, apart from the initial stock. For each q the output gain lies above the straight line joining the gains at uniform and fully separated loading. This follows from concavity of the physical history entropy. The line at replacement is 1.2846115 bits above uniform. Subtract the one-bit price. The [full inequality](Proofs.md) keeps the finite founding cost and any terminal population.

## 4. When the signs come apart

There are two prices. The first is the least gross increase forced by sustained activity. The second is the greatest gross increase compatible with at least one expected successor. Both follow from the same curve of output against mean reproduction. It is the hardware that supplies that curve.

| Kit reliability | Lower price in bits | Upper price in bits | Best chance of permanent descent |
|---:|---:|---:|---:|
| 90% | 0.48172 | 1.37737 | 60.89% |
| 72% | 1.28461 | 1.37737 | 6.430% |
| 71% | 1.34115 | 1.37662 | 1.920% |
| 70.7% | 1.35843 | 1.37108 | 0.526% |
| 70.6% | 1.36422 | 1.36612 | 0.056% |

Below the lower price every indefinitely viable policy eventually pays. Between the prices, a growing policy can earn a net surplus while another growing policy incurs a net loss at repeated late deadlines. Above the upper price every policy with a positive probability of permanent descent eventually loses against leaving the installation to its alternative work.

There is a more precise extinction verdict. Below the upper price, maximising whole-field lushness for increasingly distant deadlines makes the chance of continuation approach the largest physically attainable chance. Above it, that chance tends to zero, even when a viable rule exists. The equality and retirement cases are in [§4](Proofs.md).

At 70.7% reliability give the idle board a fair discharge and a second binary one with probability $1/14$ of its less likely outcome. The price is 1.371232 bits. This falls just above the upper boundary. A single job can still earn a surplus. Continued descent remains possible. The whole-field optimiser nevertheless lets its probability tend to zero. The same births and damage with a one-bit price put the entire installation on the other side.

## 5. What this does to the last-line objection

In Chapter 11 survival with certainty was possible on the same ring. That made the optimiser's risk a real sacrifice. Here any one job can fail even with full sorting. The best comparison is with the largest attainable probability of continuation. At the lower price lushness recovers that probability. At the higher price it can give it up.

The two prices converge as the best feasible production approaches replacement. The next question is what happens **along one history** when the room for error shrinks and the population has to use its own spare parts to remain above replacement. [Note 67](Narrowing_margin.md) answers that question.
