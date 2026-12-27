# Can the same operation fund a successor and open more futures?

*Omega Cosmology · Research note 60 · 19 December 2026 · Book I §§8–10 · Book II §4*

**Yes. In this apparatus, a lineage that replaces itself using a fixed physical interaction must outperform an entire class of alternative uses of the same stock. Here a carrier can move only when it has a vacant destination. The move delivers a component to a successor. The same conservation law that permits this delivery also opens a third possible outcome for the fuel.**

* Every unused unit of fuel already has two ways to discharge. The comparison also charges the lineage 32 bits per job for preparing to copy. At replacement the remaining advantage exceeds **8.28 bits per active job**.
* The fixed interaction can support a growing population. Loading the same machine at equilibrium leads to extinction under that interaction. The carriers, the fuel and the inherited parts are all counted.
* A controller with more freedom can produce many successors while sacrificing almost every present alternative. [Note 61](Future_builders.md) shows why maximising the breadth of the **entire** history can require just such a sacrifice.

[Physical model and proofs](Proofs.md) · [Exact checks](verify.py) · [Results](checks.txt) · [Sharp boundary and reversal](Replacement_threshold.md) · [Source problem](../Source-and-Selection-r1/Source_and_selection.md)

## 1. What had to change

In [note 59](../Source-and-Selection-r1/Source_and_selection.md) we could hold the family tree fixed and change the answer by adding switches whose outcomes had no effect on the family. The question was whether the very operation required for transmission could pay for what it displaced.

Here the only record of a successful transfer is a component that can go into a new assembly. Take that exit away and no successor can be completed.

This is a new apparatus. We retain the distinction between the work done in one generation and the work that makes further generations possible. The particular evolutionary law of [note 58](../Evolving-Feedback-r1/Evolving_feedback.md) stays in that experiment.

## 2. What one unit of fuel can do

Arrange four sites in a square. Put two carriers on the square. At most one can occupy each site. Couple the sites in pairs, first across the rows.

Each pair receives one unit of fuel. It can leave in either of two neutral outlets, A or B. Both retain their outcomes and all their energy. A third way out requires the carrier to change sides. The fuel then leaves through the delivery outlet C with a charge that compensates the move. Its sign tells us which way the carrier went. A delivered unit can power one stage of assembly.

| Occupation of the pair | Physically allowed products | Why |
|---|---|---|
| Empty | A, B | No carrier can move. |
| Both sites occupied | A, B | Neither carrier has a vacant destination. |
| One carrier | A, B, one of the two signs of C | The occupied site fixes the direction of the possible move. |

The two neutral exits and the delivery contact have equal coupling strengths. We give them the time that divides the fuel equally between the two neutral outlets when a move is impossible. The [interaction calculation](Proofs.md) gives the following probabilities.

| Contact | A | B | C | History bits |
|---|---:|---:|---:|---:|
| Empty or full | 0.5000 | 0.5000 | 0 | 1 |
| One carrier | 0.1972 | 0.4014 | 0.4014 | 1.5190 |

No controller chooses a probability in this calculation. The physical quantities are a coupling and an elapsed time. The probabilities follow from evolving the allowed joint states. The occupation of the fuel outlets records the history even if nobody reads it.

Call the probability of delivery at a working contact $a$ and the extra entropy of that contact $g$. For an entire job let $M$ count delivered units. If there are $2T$ contacts, their total conditional history entropy is exactly

$$
2T+\frac{g}{a}\,\mathbb E M,\qquad \frac{g}{a}=1.29299733\ldots
$$

Every working contact adds $g$ bits and supplies $a$ expected units. The identity survives correlations between rounds because both statements hold conditional on the past. It applies to the distribution before the job. Observing a large delivery on a particular run does not establish its entropy.

## 3. Give the furnace a good hand

Start both programmes with the same two carriers, fuel, outlets, time and preparation equipment. There are six possible placements of the carriers. A uniform launch places one in each row in four of the six. For a comparison more demanding than uniform release, allow **any** launch law that achieves this separation with probability at most two thirds. Allow this rival to choose the best possible probabilities of all subsequent legal exits, using its entire past.

A job lasts 1,536 rounds. For the first 1,528 the contacts run across the rows. During the last eight they alternate between columns and rows. Switching the direction lets a jammed pair separate. With the fixed interaction, uniform occupancy is stationary and repeating the schedule mixes all six placements.

The maximum history entropy of the rival, including its launch, is **4,272.993 bits** to three decimal places. We obtain that number by counting every completion from every initial placement. A shorter proof with a looser ceiling works too. Each working contact has at most three exits. The rival can have two working contacts on at most two thirds of its initial jobs on average. Give it every contact working during the last eight rounds.

We also supply a separate stock capable of yielding 32 independent fair outcomes. A board whose template is engaged uses that stock to run its preparation and copying mechanism. A board that forgoes this use releases the entire stock. This is an explicit opportunity cost. The apparatus does not derive the number 32 from a conversion between energy and bits.

## 4. Who can replace themselves?

A complete copy needs 960 delivered units. The parent retires. If there are enough parts for several copies, complete them all. If there is a child, it can take the remaining partial assembly with it. If there is no child, the partial assembly is stranded. Its physical record remains.

Compare two preparations under the fixed interaction.

**Uniform loading.** There are two working contacts with probability two thirds in every round. The expected yield is less than 0.857 of a kit per parent. Even crediting all carried parts, the population dies out with probability one under continuing independent trials.

**Separate the carriers.** Begin with one in each row. During the first 1,528 rounds both contacts work every time. Either carrier can change sides without blocking the other. Even ignoring all later deliveries, the expectation exceeds 1.277 kits, and the probability of failing to complete the first kit is below $3.34\times10^{-23}$. Counting the loss of unfinished work on failed lines, there is a strictly positive probability of indefinite descent under continued supply.

Both statements follow from tracking the number of parents plus the fraction of a kit each one carries. They allow each body to disappear after one job. The test concerns the transmission of an ability.

Now allow any preparation rule using the fixed contact law. It can depend on earlier generations. Start with a single complete parent and no spares. Let $C$ count active jobs through a common deadline, and let $V$ count live descendants there plus the fractions of kits they carry. For this comparison every eligible parent runs its job. Leave all unoccupied boards in their best alternative use. The gain in log lushness over giving **every** board to that alternative satisfies

$$
\boxed{\Delta H\ \ge\ 8.28\,\mathbb E C+
960\,\frac ga\,(\mathbb E V-1).}
$$

At replacement, $\mathbb E V\ge1$. Even a lineage that ultimately dies can run long enough to recover the founding allowance in this formula. All histories, including immediate failures, contribute at their original probabilities. No conditioning on eventual survival is used.

## 5. What the result buys

The strongest part of the calculation is the necessity statement. Given these contacts, a successful lineage has to deliver enough units. Delivering them requires enough occasions on which the carriers could move. Those occasions supply enough additional conditional entropy to cover the competing uses we admitted. No participant estimates the entropy.

The numerical example has slack. The same argument works with a range of contact probabilities and assembly costs. The [proofs](Proofs.md) give a test in terms of measurable quantities. [Note 62](Replacement_threshold.md) proves a sharp limit and shows how two growing rules can have opposite signs in the same apparatus.

Three limits matter.

1. The comparison is against equilibrium loading and a larger class of competitors with a ceiling on their ability to separate the carriers at launch. A rival that can prepare the same separation for free changes the answer.
2. The stock includes fresh fuel in a specified state, outlets whose products remain distinguishable, a finite clocked circuit for each finite experiment, and a template mechanism. The model accounts for the lost uses specified for those resources. It does not model the origin of that infrastructure or every possible way to rebuild it.
3. Changing the coupling changes the relation between delivery and entropy. A controller can direct every available unit to C with certainty if it has enough control over the interaction. A sufficiently well supplied copyist can therefore succeed at transmission while producing almost no local breadth.

That last possibility raises the reverse question. If a policy had to maximise the breadth of the entire history up to a specified deadline, how much present breadth would it give up to produce the next generation of makers?

[The answer for this apparatus](Future_builders.md) · [Definitions, derivations and limits](Proofs.md)
