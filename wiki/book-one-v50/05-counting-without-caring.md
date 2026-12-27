# Chapter 5: Counting without caring

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v50/05-counting-without-caring.html) · [Book source](../../manuscript/v5.0-d1/chapters/05_Counting_without_caring.md)

> *Book I v5.0, first draft (13 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; an editorial first draft with the publication review outstanding. Read the [notice for this section](index.md) first.*
>
> **TL;DR**
>
> **Lushness is the effective number of distinguishable histories. Four equally likely histories count as four. As one becomes nearly certain, the effective count approaches one.**
>
> - The count uses the probabilities of histories at a specified resolution. Changing their names or appending impossible histories changes nothing.
> - Requiring a consistent calculation in stages selects a particular count. Its logarithm is **Shannon entropy**.
> - A faithful copy adds no independent breadth to an existing record. Its presence can still change what happens later.
> - Distributions with different consequences can share an effective count. The complete description remains in Omega.

Two routes lead from a store to a field station. The first has an all-weather bridge. The second crosses a ford passable on one day in a hundred. We should be reluctant to describe the station as having two equally serviceable routes. We should be equally reluctant to describe it as having only one on the day the bridge fails.

The problem is familiar in another setting. Consider two islands each supporting a hundred species of tree. On one island the population is evenly divided among the species. On the other nearly every tree belongs to a single species. A botanist can report the same number of species on both islands and still require a measure of how diverse the populations are. One solution is to ask how many equally common species would give the observed diversity. [5]

We shall ask the corresponding question about histories. How many equally probable histories would give the breadth of the distribution we have?

## 5.1 What is being counted

Choose a horizon and specify which histories the description distinguishes. For example, record the state of each of two bridges at noon on each of seven successive days. The same final pair of open bridges can follow a week of uninterrupted service or six days of isolation. The daily observations distinguish those histories. An observation on the last day alone combines them.

A history can be made more detailed by recording more properties at each observation, or by observing more frequently. We shall call these the *grain* and the *cadence*. Together with the horizon they specify what the count refers to. Recording the bridge every hour and recording the ford once a year would give us an impressive means of deciding the result in advance.

For the moment take a finite set of possible records. Assign each record its probability under one option. If alternative microscopic paths produce the same record we add their probabilities before counting. The resulting list sums to one. The calculation requires no description of what any entry means.

## 5.2 Counting in stages

An initial division gives two equally probable routes. On one of them the subsequent course is fixed. On the other there are four equally probable continuations. We have five histories, one with probability one half and four with probability one eighth each.

There is a natural unit in which to do the calculation. One fair binary division supplies one bit. Two successive independent fair divisions give four histories and supply two bits. Three give eight and supply three. Measuring in bits allows us to add the contributions of successive independent divisions where the corresponding numbers of histories multiply.

In the example we get the first bit in every case. Half the time we reach the route on which two further bits are available. The contribution of the second stage, averaged over the routes by which it is reached, is one bit. The total is two bits, equivalent to four equally probable histories.

We obtained the answer by adopting a rule. When a division is followed by further divisions, take the breadth in bits of the first division and add the average breadth in bits of the subsequent divisions. Weight each by the probability of reaching it. A branch available one time in a thousand contributes its subsequent breadth one time in a thousand.

Now require the same answer however we group the histories. A calculation made by continent, then country, then town must agree with one made directly over the same towns with the same probabilities. This is a substantial restriction on what counts as breadth.

## 5.3 The effective number

With ordinary counting for equally probable cases, continuity in the probabilities and indifference to names and impossible cases, the rule for stages fixes the answer. Call the probabilities p and their breadth in bits H. For each history, multiply its probability by the logarithm to base two of the reciprocal of that probability. Add the results. Omit entries of zero probability.

> H(p) = Σ pᵢ log₂(1/pᵢ)     ·     L(p) = 2^H(p)

H is Shannon entropy. Raising two to that power gives the effective count L. [6, 7] The proof for finite distributions occupies a few paragraphs in Appendix A. It explains why the rule for stages matters. Other measures of diversity are available if we change that rule.

| Probabilities of four histories | Bits | Effective count |
| --- | --- | --- |
| 25%, 25%, 25%, 25% | 2.000 | 4.00 |
| 50%, 25%, 12.5%, 12.5% | 1.750 | 3.36 |
| 97%, 1%, 1%, 1% | 0.242 | 1.18 |
| 100%, 0%, 0%, 0% | 0.000 | 1.00 |

A nonintegral count is as unexceptional here as a nonintegral average. A count of 1.18 describes a distribution in which one history is very likely, with appreciable room for alternatives. It does not specify which history is likely.

Other applications of the same mathematics count different things. The entropy of a distribution of states at noon, the entropy of a record of seven successive noons and the thermodynamic entropy produced in maintaining the bridge have different definitions. A measurement of any one of them is insufficient to supply the other two.

## 5.4 Copies and consequences

Return to the two laboratories in Chapter 3. The first report supplies one bit. In the copying arrangement the second report is certain once we know the first. Its conditional contribution is zero. In the independent arrangement the second supplies a further bit. The joint counts are two and four respectively.

The distinction gives a precise answer to an apparent objection to the seed vault. A perfect duplicate made under a fixed copying procedure supplies no independent information about which original we have. Why pay to make it?

Because the stores can fail separately.

Suppose a collection is always destroyed in one of two disasters and its duplicate survives one of them. Knowing the original contents fixes the contents of the duplicate before either disaster. It does nothing to make the capacity to grow wheat after the first disaster equivalent in the two arrangements. Copying changes the law of later events.

The same point applies to a true and a false record. A device that reliably prints the opposite of a binary result adds exactly as much conditional breadth to the result as one that reliably prints the result itself. Anyone familiar with the convention can recover the same information. A discrepancy appears when a recipient applies the wrong convention and acts on it. A label can be wrong, remain unread and do very little. A single mistaken use can change an entire harvest.

## 5.5 What a finer description can change

Every refinement divides one or more recorded histories into subcases. Under the rule for stages the increase in bits is the average breadth within those subcases. It is nonnegative. A more detailed account cannot give a smaller count for the same option at the same horizon.

The order of two options can nevertheless reverse. Suppose a coarse instrument records two equally likely outcomes under A and one certain outcome under B. A finer instrument finds no further distinctions under A and eight equally likely histories inside B's single outcome. A led by one bit. B now leads by two.

This gives us a practical test. If each coarse outcome under B can conceal at most two fine histories, the hidden contribution under B is at most one bit. A coarse lead greater than one bit for A then survives every such refinement. A small lead may require more work.

The governing comparison uses every physically distinguishable history. Finite observations are estimates or bounds on that comparison. Where enlarging the description fails to settle a stable difference, the finite calculation has yet to establish a verdict about the whole. Choosing a convenient scale after looking at the result would deprive the test of its force.

## 5.6 What the count forgets

Consider a fair coin that selects which of two machines will run. One machine can rebuild the workshop after a failure. The other cannot. At the instant of selection the count is two. Interchanging the machines leaves it two. If everything afterwards follows deterministically from that toss, every later count is also two, however elaborate the machinery.

The implications are exact. A deterministic rearrangement of the same histories cannot manufacture independent branches merely by making the histories complicated. Its contribution to later breadth depends on what further alternatives become accessible and with what probabilities.

An explanation of the workshop can require a distinction absent from its count. The central thesis asks something more specific of the count than an explanation. It asks whether the ordering by breadth over everything that follows is also the ordering of the value that remains within reach. Before considering that question we need to settle how much of what follows we are going to count.
