# Extinction and the work that survives it

*Omega Cosmology · Research note 63 · 20 December 2026 · Book I §§8–12*

**Two structures can produce exactly the same results when tested alone and give opposite answers about risking the last line. What matters is what they can do together, what the substrate can do without them and how much risk they must take to make another producer.**

* In a finite ring with the replacement law of Chapter 11, we can calculate the optimal probability of continuation from the output at each population size. One physical arrangement requires certain continuation. A second leaves a chance of one in 96. A third selects one in 65.
* The same apparatus can switch from certainty to one in 96 when a fault report arrives earlier. Better information makes two producers more effective together.
* Even a rare way to establish a spare without risking the first line changes the indefinite result. A way to **restart after loss** can buy the same eventual production rate and still allow repeated losses of every working line.

[Derivations](Proofs.md) · [Verification program](verify.py) · [Recorded results](checks.txt) · [Original ring](../When-Play-Ends-r1/When_play_ends.md) · Book I, chapter 11

## 1. What goes extinct?

Losing a bearer can leave the work going. Losing every current bearer can leave a route back. Losing the last route to a particular kind of work can leave a very productive world.

Here a **line** is a capacity that can act and pass on the ability to act. Anyone can succeed the current bearer. First suppose the last loss closes every route back to this capacity. We will separately count everything the remaining substrate does. We then allow the capacity to return.

Only if the line accounts for every relevant kind of continuation does the result address the end of all such activity. A world in which the last organism dies can still have chemistry, radiation, and the means to start again. The comparison needs all three.

## 2. The cost of concentrating work

Start with one line on an even ring of K places. Pair neighbours, alternating the pairings. An empty pair stays empty. Two lines continue and do two independent bits of work. A line beside a vacancy can pass to exactly one site chosen fairly, fill both or neither on a fair draw, or give each site its own fair draw. The last choice earns an extra bit. The expected number of lines stays one under every policy.

Now let the lines operate actual equipment before each round of succession. Even a completely vacant ring runs the competing uses of that equipment. In a stable population of x lines, let $G(x)$ be the best mean output of the equipment per round. Include ordinary work on unused parts and all the ancillary records. Average over the placements reached by the ring with x lines. Count succession separately.

The relevant number for each positive x is

$$
1+\frac{G(x)-G(0)}x.
$$

The first bit is the work of succession. The other term is the **net additional production per line**. It is a consequence of the replacement law. No preference for cheap work or for survival was added to lushness.

If the largest number occurs at just one size m, **every policy maximising whole-history breadth in the indefinite comparison leaves a probability $1/m$ of continuing**. The best mean rate is the empty rate plus that largest number. A policy attaining the best rate can try to reach m, then keep the count fixed. Every policy maximising the full indefinite comparison also has to earn the best rate. The proof handles the finite lead, which decides the original ring when the rates tie.

Why divide by m? To leave m working lines on the successful histories from one initial line, this ring must lose everything on the others. The chance of reaching m before zero is exactly $1/m$. Nothing can be transferred from a history that fails to a history that succeeds.

## 3. Two switches and a physical carrier

Give each line one contact. Two neighbouring contacts can act in sequence on the same fresh carrier. The carrier has two equal-energy routes. Each enabled contact rotates the two amplitudes by 15 degrees. Only the final route leaves a distinct record. It directs the carrier to the corresponding one of two receivers. Without a lasting intermediate record, the rotations add or cancel before any probabilities are assigned.

A single contact gives a probability of $\sin^2(15^\circ)$ for the second route. Two contacts acting in the same direction give $\sin^2(30^\circ)$. Two opposite contacts restore the original state.

Every unused contact and every unused carrier has an alternative job. Each produces an independent record with chances $1/64$ and $63/64$. A controller can bypass a contact if doing so helps. Supplying a carrier to a pair uses its alternative job once. A second contact can work on that same carrier.

| Contacts available | Best extra bits over those other uses |
|---|---:|
| One, either direction | 0.122349 |
| Two in the same direction | 0.462933 |
| Two in opposite directions | 0.122349 |

Opposite contacts are best used one at a time. The second line adds nothing at this carrier. In the other arrangement the second contact adds considerably more than the first. Every isolated test of either contact gives the same output probabilities.

For two-contact groups write u for the first line's net output and v for the net output of both. The decisive quantity is

$$
v-2u.
$$

A positive sign means the lines generate more together than they could separately. A negative sign means they compete for the same opportunity. Because the lines move, even slight persistent differences recur. A third contact can have a different sign again. Three aligned turns take the carrier to an equal split. After costs they provide 0.535540 bits. The third contact adds less than the second.

| Arrangement on 96 places | Lines eventually present if any | Probability of indefinite continuation |
|---|---:|---:|
| Opposite turns in pairs | 1 | 100% |
| Aligned turns in triples | 65 | 1.5385% |
| Aligned turns in pairs | 96 | 1.0417% |

These are three tests of which physical features control the answer. Within each, all policies get the same equipment. In the triples case the surplus carrier stock runs its ordinary job. With inert equipment after closure the pair verdicts persist, and the triples select 40 lines. That case allows literal terminal closure of the model's entire production.

## 4. What earlier information can cost

Keep the hardware and introduce the same independent fault in every run. The second contact reverses on 40% of rounds. The fault occurs and is recorded even when the contact goes unused. Report it after the line positions are fixed.

| When the fault report arrives | Best net bits with both lines | Twice the solo gain | Optimal continuation |
|---|---:|---:|---:|
| After commitment | 0.138422 | 0.244698 | 100% |
| Before commitment | 0.326699 | 0.244698 | 1 in 96 |

An early report lets a controller bypass an opposing turn while using both aligned turns. The physical record of the fault counts in both cases. The controller can still keep a line alive with certainty. The gain from doing joint work now justifies the risk under the stated objective.

The effect holds over a range of fault probabilities, approximately 26.90% to 64.08%, excluding the endpoints. Each is an optimum under a different information constraint. No rule has been given access to the fault before it is physically reported.

## 5. Two ways to get another chance

Take the late-report case. Add one recorded opportunity per round with probability p of success, however small. Supply it whether used or unused. Compare two mechanisms separately.

**A spare before loss.** Once in a successful round the controller may turn a line and a vacancy into two lines with certainty. This forgoes the ordinary random output of that interaction. It can wait for these opportunities without risking its last line. Filling the ring eventually becomes possible with certainty.

**A restart after loss.** If a round starts empty, a success starts a new line for the next round. A working population has the original rules. Repeated attempts can eventually fill the ring with certainty here too.

In both devices achieving the best indefinite rate requires eventually filling the ring. With the spare, every maximiser avoids losing the last line. With restart, every maximiser reaches a full ring before the first loss with probability only $1/K$. It suffers **$K-1$ complete interruptions on average** before permanent establishment. The expected number of empty rounds is $(K-1)/p$.

At 96 places and p of one in a thousand that is 95,000 empty rounds. All ordinary production still counts during those rounds. Equality of rates gives no equality of whole histories.

A finite lease can change the choice. Here is the best extra output per round over an empty ring, optimised separately at each deadline on six places with $p=1/16$. The same opportunity record is counted on both sides of each subtraction.

| Rounds | No additional route | Spare before loss | Restart after loss |
|---:|---:|---:|---:|
| 8 | 1.8519 | 2.0215 | 1.9816 |
| 32 | 1.3897 | 2.4274 | 2.1217 |
| 128 | 1.1892 | 4.3553 | 3.3473 |
| 512 | 1.1391 | 5.8781 | 5.2929 |
| Limiting rate | 1.1223 | 6.4153 | 6.4153 |

## 6. What to look for in a real structure

Measure what the substrate produces alone. Add each component separately. Then let them act together. Include the best competing uses of everything the arrangement ties up. Repeat the test over time, including the new contacts the arrangement can build and how quickly other processes would replace it. A signal that only copies an earlier outcome adds no fresh bit. A deterministic connection can still change the production of everything downstream.

The three important measurements are the gain from a first working route, the change in that gain when other routes are already present, and the risk of getting from one working route to several. Only the first can be estimated from trials on an isolated producer. [Note 61](../Carriers-and-Copies-r1/Future_builders.md) already gives an example where much of the gain comes from the work of later generations.

The ring isolates one part of the extinction problem. Its population law, routing limits, continuing supply, and the physical source of its records matter. Real descendants can retain machinery or alter the substrate after the last original line goes. That state must be included in the calculation. It is an open empirical question which interactions dominate in a biosphere. Whether the last independent opportunity for valuation deserves protection even against a genuine gain elsewhere remains the ethical question in Chapter 11.
