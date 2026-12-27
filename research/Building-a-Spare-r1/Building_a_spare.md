# Can a builder manufacture its own route out of the extinction gamble?

*Omega Cosmology · Research note 64 · 20 December 2026 · Book I §§8–12*

**Yes. A builder can use part of its operating time to try for a spare while retaining the means to replace itself if the attempt fails. In this apparatus one extra clock slot changes the chance of uninterrupted descent under the indefinite optimum from one in 96 to certainty. The time required to exploit that slot increases exponentially with the size of a copy.**

* The ordinary interaction can produce either a quick uncertain delivery or a slower certain one. The same working material funds replacement and expansion.
* A copy that takes k components needs $3k$ clock slots to guarantee one successor. With $3k+1$ slots it can guarantee one and sometimes produce two. The sharp boundary survives optimisation over all permitted feedback schedules.
* A deadline can make risking the last line optimal even when safe expansion is physically possible. A small chance of destroying the assembly can reverse the indefinite verdict too.

[Proofs](Proofs.md) · [Checks](verify.py) · [Results](checks.txt) · [The ring](../Extinction-and-Production-r1/Extinction_and_production.md) · [The cost of requiring continuity](Price_of_continuity.md)

## 1. Remove the supplied opportunity

In this family of distinguishable physical records, lushness at a deadline is $2^H$, where H is their joint history entropy in bits. Maximising H gives the same ranking. For the indefinite comparison we compare fixed programmes by their cumulative difference in H as the horizon recedes, including any finite lead that remains. The question is whether that ranking protects the last producer.

[Note 63](../Extinction-and-Production-r1/Extinction_and_production.md) supplied a rare external opportunity to establish a second line. Here there is no such signal. A lone builder can authorise an assembly job instead of the usual handover. The builder retires at the end of the job. Only its successors can authorise the next one.

There are L time slots and one incoming fuel unit per slot. A component is delivered when the fuel goes through a contact that moves a carrier to a vacant site. Two other discharges leave the carrier where it was. The [interaction](Proofs.md) uses the allowed products of [note 60](../Carriers-and-Copies-r1/Carriers_and_copies.md), with a sign control and a different contact time. We can apply a sequence of equal pulses before the outcome enters the record. Holding a unit for further pulses takes time from the same job. Intervening fuel still discharges through an alternative route.

| Slots spent on one unit | Best probability of delivering its component |
|---:|---:|
| 1 | 25% |
| 2 | 72.8553% |
| 3 | 100% |

The last row follows from interference between the available routes. It requires the stated timing and coherent control. At discharge the controller knows the result and can change the schedule. One unit can supply at most one component.

At handover, every k delivered components can start a successor. There are two places. There is no carry between jobs. An incomplete assembly has no means of continuing. All its physical products remain counted. The time available, the access to the outlets and the absence of carry are part of this comparison.

## 2. How the builder creates a spare

Take a copy requiring four components. Give the machine twelve slots. Four slow deliveries guarantee replacement. Any early attempt to save time runs a risk. On the history where every uncertain delivery misses there is no longer time to complete the copy.

Give the same machine thirteen slots. Try one quick delivery.

* Failure leaves twelve slots for four certain deliveries.
* Success leaves twelve slots with only three deliveries required for replacement. It has three slots to spare.

Each quick success saves two slots compared with a certain delivery. Continue trying while there is time to recover from a miss. When the reserve is exhausted, secure replacement. Enough early successes make a second copy possible. Every successful copy can use the same procedure.

The general rule is simple. **Attempt a faster route only if a failure still leaves enough time to finish the indispensable work.** A schedule using this rule need never sacrifice the last line. The optimum probability of a spare among safe schedules also uses two-slot pulses.

| Components per copy | Slots | Best chance of a spare per safe attempt | Mean attempts to the first spare |
|---:|---:|---:|---:|
| 1 | 4 | 25% | 4 |
| 2 | 7 | 10.37% | 9.65 |
| 4 | 13 | 0.856% | 116.8 |
| 8 | 25 | 0.00689% | 14,511 |
| 16 | 49 | $5.43\times10^{-9}$ | 184 million |

The table starts with one line on a single pair. All entries are calculated before observing the outcomes. For independent attempts at the best safe probability, the wait is geometric. No adaptive sequence can lower its expectation while retaining certainty. This is the wait from one line to two. Later growth has its own cost.

## 3. Put it back in the ring

Use 96 places and the aligned contacts of note 63. Producers in company can open more possibilities per producer than a lone one. A programme can keep a single line safe for ever. It can also risk losing one to gain one. Under the old optimum the probability of filling the ring was one in 96. All other probability went to the empty ring.

Give both sides the same assembly equipment. Whenever it is unused, it does ordinary work. Its one-slot discharges give 1.5 bits per slot. A slower sequence displaces some of this output. Every mixed pair can choose the old handover or the new job. Once it commits the template to the job, it has to replace the parent from its deliveries.

There are two results.

**Up to $3k$ slots**, every assembly schedule has at least as much chance of losing a line as of adding one. This is stronger than the claim that no schedule guarantees a gain. It takes a separate proof, since two-slot deliveries produce more components per unit time on average than certain ones. The best available odds remain those of the original gamble. Every indefinite maximiser leaves a probability $1/96$ of continuation.

**From $3k+1$ slots**, the builder can repeat its safe attempts until it expands. It can reach the full ring with certainty and finite mean delay. A full ring gives the largest continuing output. A lost last line can never resume that work. Every indefinite maximiser must therefore avoid the loss altogether.

This argument protects the presence of at least one line. No particular individual has to survive. No bonus for survival enters the entropy calculation.

## 4. When waiting costs too much

Now give the ring only two places. Pay for every working slot through the final round. The number of rounds of work still available when the first job becomes worth attempting is surprisingly large.

| Components per copy | First horizon where starting an assembly is strictly optimal |
|---:|---:|
| 2 | 40 rounds |
| 4 | 835 rounds |
| 6 | 14,418 rounds |
| 8 | 214,867 rounds |
| 12 | 37,815,758 rounds |
| 16 | 5,652,574,389 rounds |

For shorter horizons in these examples the optimal programme uses the ordinary independent occupation draws while one line remains. The probability of at least one line after n rounds is $(1+2^{-n})/2$. The switch in the table concerns the first action. A finite programme that starts an assembly can still take a later risk. The [interval checks](checks.txt) certify the adjacent decisions on each side of the switch.

With one extra slot per job the physical time scale can be derived. Write $c=256/81\approx3.16$. For any sequence of deadlines n growing with k, if the number of rounds grows at an exponential base strictly below c, the optimum leaves continuation probability approaching one half. At a base strictly above c the optimum leaves continuation probability approaching one. The exact comparison at the boundary can depend on smaller factors. A calculation that treats an arbitrarily rare opportunity as already available misses this difference.

Requiring continuity through the deadline can be costly. At 16 components and a deadline of 900,000 rounds, the unrestricted optimum leaves just over a half chance of survival. The best programme guaranteeing a survivor gives up over **98,000 bits** of joint history entropy. It has to route its single line safely round after round. The hardware cannot take the ordinary gamble and keep only the outcomes where someone makes it. At fixed copy size this cost eventually falls to zero in the limit, as proved in [§6](Proofs.md).

## 5. Damage to the unfinished copy

Allow the entire assembly to be spoiled with probability one in a thousand. The fault is revealed after the commitment and is recorded in all arms. It affects the exposed job. The original handover can still be used without exposure. No independent restart is available.

| Components per copy, one extra slot | Best indefinite continuation probability on 96 places |
|---:|---:|
| 1 | 99.60% |
| 2 | 99.03% |
| 3 | 96.59% |
| 4 | 88.31% |
| 5 | 60.47% |
| 6 or more | 1.04% |

The operative comparison is the chance of manufacturing the extra line against the chance of losing the existing one. One in a thousand is a large hazard against an opportunity that occurs once in a million attempts. The fixed hazard here is a stress test. An unavoidable hazard affecting all lines would require a different calculation.

## 6. What this establishes about generative generativity

A builder capable of making further builders can use **successes already obtained** to finance further risk while keeping a sufficient reserve for failure. In the example the reserve is measured in clock slots. An early delivery frees time. The new builder inherits both the productive technique and the ability to make another builder.

The key physical questions are whether there is a reliable way to finish, whether the outcome of an attempt is known while that way is still available, and whether enough time remains for the attempt to pay. The apparatus supplies the drive, template mechanism, access to fresh material and coherent timing. It demonstrates a way to manufacture the opportunity. It leaves open how often real structures obtain this combination and how they protect it.

[Note 65](Price_of_continuity.md) asks how much whole-field breadth it can cost to insist that at least one builder always remains through a deadline.
