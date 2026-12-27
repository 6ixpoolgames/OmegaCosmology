# When maximising lushness closes almost every immediate future

*Omega Cosmology · Research note 61 · 19 December 2026 · Book I §§8–10 and 12 · Book II §4*

**Give the same apparatus one season and its optimum uses about 4,868 bits of history in the first job. Give it enough seasons and the first job approaches one bit. Almost all the probability goes to the only two histories that deliver every component. Those components produce further builders.**

* At three seasons the optimal first job already gives up over 230 bits against the best rival without effective control of the launch. Over the full three seasons it gains over 2,022 bits.
* Each additional builder can prepare more boards. The optimal excess in **bits** grows by an exponential order with base about 3.0082 per season. Every fixed limit on the number of generations eventually loses.
* The effect depends on the opportunity cost of engaging the copying mechanism. At a price of 595 bits the advantage can compound. At 596 bits a separate lottery can still add a small amount, but the total gain stays bounded.

[Apparatus](Carriers_and_copies.md) · [Proofs](Proofs.md) · [Certified bounds](checks.txt) · [Horizon calculations](horizons.txt)

## 1. Let the copyist control the contact

[Note 60](Carriers_and_copies.md) used a fixed physical interaction. A move delivered a component and could occur only at a contact with a vacant destination. The fixed interaction made enough use of its alternatives for reproduction to require a gain in breadth against the stated rival.

Now grant a controller every probability distribution on the exits allowed by the same conservation laws. It can make a move certain wherever a vacancy permits one. It can use its past and the time left. No controller can add an outlet, use a charge twice or put two carriers on one site.

One board begins with a template. Each complete copy can operate one further board next season. Each parent has room for four such boards since even the most successful parent carrying spare parts cannot complete a fifth copy. The entire tree of boards exists in both arms. A board without an engaged template runs the best unassisted programme of note 60 and releases its preparation stock. Heat, ordinary operations and unused sites all enter the account.

The template can prepare the two carriers in any of the six placements. It also directs the incorporation of the delivered components into a further working template. Delivery to an untemplated board leaves the products in place. The ability to assemble another controller from them has to be transmitted. This is an assumption about the physical mechanism of inheritance.

Every comparison starts before the first preparation. Both sides have the same stock for the same number of seasons. As the deadline recedes, the size of the common installation increases. The proof uses a finite apparatus for each deadline.

## 2. Count every way of continuing

A board receives 3,072 fuel units. It can deliver any number from zero through 3,072. A copy takes 960. Let $W$ be the additional history bits available next season from the successors a particular present history produces, including any incomplete assembly passed on.

Consider two complete histories of the current job. If the first opens ten additional bits of subsequent history compared with the second, the optimal policy gives the first **1,024 times the probability** of the second. All else enters the calculation through the number of histories and their consequences.

The reason is simple. Give a history with continuation value $W$ weight $2^W$. Divide by the sum of all the weights. Every other assignment loses exactly its relative entropy from this distribution in the combined score for the present and the future. This follows by expanding the logarithm. It gives a backward calculation with no need to list all possible future policies.

This argument needs control over the probabilities. An agent that lacks the means to realise these weights has a different optimisation problem. The fixed mechanism in note 60 already gives a positive result with much less control.

## 3. The horizon changes the action

The table starts a fresh parent with no spare parts. The preparation price is 32 bits. All gains compare with the best unassisted use of the same boards. Each row solves the decision again with the stated time left.

| Seasons left | Expected parts in first job | Most likely number of complete copies | First job gain, bits | Whole tree gain, bits |
|---:|---:|---:|---:|---:|
| 1 | 1,022.47 | 1 | +563.20 | +563.20 |
| 2 | 1,023.03 | 1 | +563.19 | +1,126.39 |
| 3 | 1,920.43 | 2 | −230.01 | +2,022.77 |
| 4 | 1,934.94 | 2 | −251.53 | +3,819.64 |
| 5 | 2,880.13 | 3 | −3,082.22 | +8,376.91 |
| 8 | 2,890.51 | 3 | −3,129.55 | +186,158.30 |

At three seasons the probability of producing exactly two children exceeds $1-2^{-125}$. The first job loses between 230.008 and 230.022 bits. An [integer calculation](verify.py) encloses the three-season advantage between 2,022.769 and 2,022.771 bits. The other rounded entries are [numerical evaluations](horizon.py) of the same recurrence.

There is a small trap even in the first row. Expected completed copies at the deadline average about 0.9923. A small chance of failing to complete even one dominates the tiny chance of making two. But the same policy produces about 1.065 kits of parts on average. After charging every stranded partial assembly, the expected number of complete copies plus the fractions carried forward exceeds one. If the one-season rule is repeated it can sustain a growing lineage.

## 4. Why the one remaining bit matters

A full job delivers 3,072 units. This makes three builders and leaves 192 parts. Only one child can inherit the unfinished assembly. Five such remainders make a further builder.

A missed delivery can therefore cost a whole builder several generations later. At a sufficiently long horizon the future work of that builder dominates any possible gain on the present board. The [proof](Proofs.md) follows the remainder through all five positions in the cycle and bounds the contribution of every competing history together.

Only two launches let every delivery go through. Put the carriers at opposite corners of the square. Each can move in its own row. When the contacts turn through a right angle, both can still move. The other diagonal works equally well. With both carriers moving every time, all subsequent positions and signs are fixed by the initial diagonal.

**At the 32-bit price, as the horizon grows, the optimal first-job distribution tends to equal probabilities on these two histories.** The same conclusion holds on every fixed early generation reached from a fresh founder. The speed of convergence depends on the resources and the preparation price.

The gain in later production has a physical cause. More carriers can be placed in working configurations by assemblies that can themselves make further assemblies. On this tree the optimal excess grows as $\Theta(\lambda^n)$, with $n$ seasons and

$$
\lambda^5=2(\lambda^4+\lambda^3+\lambda^2+\lambda)+4,\qquad
3.00818554<\lambda<3.00818555.
$$

The number of boards provided grows faster, as $4^n$. The excess can become a vanishing fraction of total history bits even while its absolute size grows without bound. We have measured the extra work of the lineage.

## 5. What stops the process?

The unrestricted one-job maximum is 4,868.193 bits. The best unassisted job supplies 4,272.993 bits. Their difference, about 595.2003 bits, is the exact break-even price for engaging a template when the engagement decision has no separate random source.

Below this price, a policy can repeatedly use the one-job optimum and pay its costs. At every fixed depth there is a ceiling on how many times a builder can do this. Increasing the deadline eventually makes that ceiling binding. Above the price, even the final job loses against releasing the stock. Working backwards, there is no profitable future use to justify an earlier investment. At equality the gains tie.

A further physical choice matters. Suppose an engaged or retired outcome can itself be recorded by a fresh switch available only to a board with a template. Giving a very small probability to engagement can now pay for the information in that lottery. Even with this extra concession, at a price of 596 bits or more the **entire** advantage from one fresh founder stays below two bits, at every deadline. At 595 or less a growing gain remains possible. The exact real-valued transition for this second apparatus is a separate question.

## 6. Consequence for prototeleology

Here the two directions meet, with different scope.

* Under the fixed interaction, continued replacement requires enough productive contacts to earn a positive whole-field return against the specified alternatives.
* Under full control, maximising the whole return can require repeated transmission of the capacity to make further producers. The immediate history can become almost completely predictable in the process.

This second result is about an optimum. The population in note 60 has no access to the backward calculation. The result supplies no general licence for a particular controller to close other people's options. It depends on an actual accounting of what the closure buys, whether the capacity can be copied, what the same resources could do elsewhere and how long the gain can last. Other hands can have the opposite sign.

[Proofs and scope](Proofs.md) · [Source and selection](../Source-and-Selection-r1/Source_and_selection.md) · [Sharp test for survival](Replacement_threshold.md) · [Generative ratchet](../Generative-Ratchet-r1/Generative_ratchet.md)
