# Can a lineage have to make its own conditions of continuation?

*Omega Cosmology · Research note 55 · 18 December 2026 · Book I §§2.2, 8 and 9 · Book II §4*

**A pattern that exhausts its means of continuation under every passive alternative can last indefinitely only by repeatedly improving what its successors inherit. In a family of finite systems, we can also prove a minimum amount of generativity required for replacement.** Every original bearer retires. No participant is paid for breadth.

The first claim needs a specified causal intervention and a uniform bound on passive lifetime. The second needs a physical relation between what a line produces and how its successors start. The distinction is consequential. A pattern can maintain its own prospects while reducing the breadth of the complete field.

[Derivations](Proofs.md) · [Reproducible checks](verify.py) · [Recorded results](checks.txt) · [Previous result](../Selection-for-Generativity-r1/Selection_for_generativity.md)

## 1. A proposed meaning of strong prototeleology

The original formal seed concerns a distinction whose identification with another would lose a consequence. The earlier analysis of proto-valuers asks whether a process's activity improves the prospects of transmitting a recoverable pattern under perturbation. The following is a proposed stronger test. It leaves compatibility with other processes and subjective wanting open.

1. Identify a **capacity** that can pass between bearers, and an observable test of its transmission. No individual has to survive.
2. Specify an **activity** through which the capacity might affect later conditions. Disable that route while keeping the common supply and every competing use admitted by the comparison.
3. Measure, at each present, the best expected remaining lifetime of the capacity with that route disabled. Call this V.
4. Let the actual process act for one step. Disable the route again. How much more expected lifetime does the actual step leave than the best disabled step would leave from the same present?

Call the last quantity G. It can be negative. It measures a causal effect on the prospects inherited by successors. The process need have no representation of V or G.

**If V is bounded across reachable states, every indefinitely continuing lineage must earn an average of at least one period of G per live period, with probability one on continuation.** If no step can leave more than 20 extra periods, at least one step in 20 must help in the long run. These steps can be irregular and some steps can be harmful.

The reason is simple. Even the best disabled action spends one period of remaining lifetime on average. The initial stock can cover only a finite shortfall. The [finite-time identity and pathwise proof](Proofs.md) also give a test for systems whose eventual loss is certain. Conditioning only on lucky survivors would lose the distinction.

For a finite set of states and interventions we can check the premise. Repeatedly remove states from which every passive choice has some chance of leaving the remaining set. If a live set remains, there is a way to stay there passively. If it empties, the best passive lifetime is uniformly bounded. This test makes no reference to lushness.

## 2. Let the workshops charge their own receivers

In [note 54](../Selection-for-Generativity-r1/Selection_for_generativity.md) a supplied reserve determined whether spreading pulses helped a construction rule reproduce. Here both receivers start empty. Failure can leave no successor.

Use seventeen stations for sixteen rounds. Each starts in ordinary production except for a founder workshop at one end of an occupied line. A workshop can turn its neighbour into another workshop. A new workshop can build in turn if its inherited limit permits. Each conversion takes a round from both participants. The inherited rule builds on a fair positive command whenever it can. In testing the strongest rivals we also let them schedule every build in response to the earlier record.

A station sends two equal pulses each round. The first goes left or right with equal chances. A working workshop sends the second the other way half the time. An ordinary station does so once in sixteen. Either participant during a conversion does so once in sixty-four. These production laws are unchanged from [note 30](../Local-Generativity-r1/Local_line.md).

After production two different output pairs are drawn uniformly without advance notice. The first charges the two receivers. Each holds at most one unit. The stored unit survives to the second pair with probability $\rho$. The second pair fires the receivers. Each port with at least two units starts one successor. The parent retires.

If the firing pair stays together, exactly one successor starts. If it splits, each receiver needs its own earlier charge. Let w be the probability that the charging pair split **given that the firing pair split**. This conditional probability matters because the pairs came from the same history.

When firing splits, the expected number of successors is $\rho(1+w)$. At storage survival $7/8$, the lineage gains on replacement exactly when

$$
w>1/7.
$$

The feedback is physical. The work of one season changes the probability that two receivers are ready to transmit the rule that made them ready. The next generation has to do it again.

| Depth limit under fair commands | Earlier split given a later split | Mean successors | Probability of indefinite descent with unlimited sites and faithful copying |
|---:|---:|---:|---:|
| 0 | 8.779% | 0.995749 | 0 |
| 2 | 12.565% | 0.998101 | 0 |
| 3 | 14.006% | 0.999656 | 0 |
| 4 | 15.149% | 1.001142 | 6.51% |
| 9 | 17.202% | 1.004316 | 19.37% |
| 10 | 17.216% | 1.004338 | 19.45% |
| 16 | 17.205% | 1.004320 | 19.39% |

With adaptive timing, three generations can suffice. No schedule limited to two generations can do it. More generally **for every fixed limit d**, with at least 16 rounds and at least eight rounds per allowed generation, every programme under that limit falls short of replacement. The unrestricted fair rule exceeds it on the same line. Longer lines require more resources.

## 3. Work backwards from replacement

How little extra breadth could a line generate and still replace itself on average?

All histories count. An unused line keeps producing at all seventeen stations. We subtract that common production once. Each extra bit doubles the effective number of histories in the retained record model.

For sixteen rounds the minimum lies between **18.90428 and 18.90431 extra bits per occupied line**. The founder working without building contributes 10.60336 bits. Replacement therefore requires at least **8.3009 additional bits** above that founder.

To get the lower bound, grant every causal schedule, including one that waits to see how the early pulses went. At the last round there are two choices, build or wait. Work backwards, retaining the best possible return at each count of workshops and splits. A price on a successor lets us bound all policies with one inequality. Two actual policies mixed by a common lottery nearly attain it. The exact integer calculation is in [§5 of the proofs](Proofs.md).

A population can draw down earlier growth. Summing the inequality charges for the initial population once and allows seasons with very different construction levels. On increasingly long lines with the same loss rate, the sharp minimum at replacement tends to **0.037869 extra bits per station per round**. A line may concentrate its work in a small fraction of histories. The lower bound allows that too.

This is a requirement for sustained replacement within the apparatus. The rule with the greatest mean number of successors still need not maximise lushness.

## 4. Start without the ability to build

Give the population 2,048 places for lines and one occupied place. The founder works at depth zero. Its apparatus can be enabled by a copying change. On every transmission the limit moves up one with probability 1%, moves down one with probability 1%, and otherwise stays. Attempts to move outside the available range stay at the endpoint. No mechanism inspects which change helps.

All receivers start empty each season. All working parents retire. With the charging connection intact, **the single founder has more than a 1.38% chance of leaving descendants after a billion supplied seasons**. This is a rigorous lower bound. The proof checks seventeen inequalities and bounds the damage from running out of places.

### Did the survivors actually use it?

A population can earn a lot of breadth in branches that die out. Trace each surviving line back through its parents. Mark a season only when the parent actually built a workshop, that workshop built another, and that one built again. Permission to build earns no mark.

**Given that the population is still present after a million seasons, the probability that even one surviving line has 50,000 or fewer such seasons in its ancestry is below** $3\times10^{-24}$. The [proof in §7](Proofs.md) first bounds the probability of a surviving line with few marks, then divides by the independently established lower bound on survival. All present lines are covered at once, including lines with shared ancestors.

The persistence filter has selected for repeated use of the capacity within the ancestry of the survivors. No particular original workshop remains. The result does not say that each additional build helped.

### Disable the feedback

Now replace only the charging contact with an independent ordinary output. Both devices already produce and record this output. All the same construction rules remain available. After just 10,000 seasons, the chance of continued descent in this control is below $8\times10^{-20}$.

At 20,000 seasons, counting the whole field from the common starting population, the original connection has earned

* over **4,000 additional bits** against the independent ordinary charger, and
* over **2,500 additional bits** against every offered strategy limited to two generations, even with its own charging connection intact.

These bounds include failure, idle production, retained errors and overflow. They concern joint history entropy before any outcome is known. They are not typical gains experienced by a surviving lineage. The finite population eventually dies out with probability one. The cumulative lead persists while the limiting difference in bits per season is zero.

## 5. Where the condition changes

Vary only the probability that a stored unit lasts until firing.

| Storage survival | What can replace itself on long lines? |
|---|---|
| At most $32/41$ | All permitted strategies fall short. |
| Between $32/41$ and $16/17$ | Replacement is possible and requires a positive minimum of extra bits per occupied station-round. |
| At least $16/17$ | The founder can replace itself without building. Its extra bits per station-round tend to zero. |

The boundaries follow from the least and greatest attainable average split probabilities in the long-line limit. There is a range of losses for which the ability to make further generators becomes necessary. It does not have to be imposed as the aim of the process.

## 6. The boundary of the claim

One can keep every receiver outcome and every probability of descent unchanged while varying the physical production of the pulses.

* **Direct preparation.** The recorded pair is drawn with the stated law. This gives the positive results above.
* **Retained tickets.** At each operation, supply a fair first direction and an independent six-bit number. Use one, four or thirty-two of the 64 values to split the pulses according to mode. Retain the full number. Each operation supplies seven fresh bits. The difference in whole-field breadth is exactly zero.
* **Tickets only in ordinary production.** Give each operation room for the same seven bits. Ordinary preparation uses the full ticket, while a working workshop or conversion directly prepares a pair and leaves the spare registers blank. Nothing is discarded. Each active operation now supplies fewer fresh bits than an ordinary one. The same successful transmission mechanism reduces whole-field breadth relative to leaving those stations in ordinary production.

These are three different physical preparations. The control exposes why observations of reproduction alone cannot establish an increase in lushness. The common machinery, external drive, blank registers, routing operations and copying supplies are assumptions. The workshops manufacture the charge needed for handover. This does not establish the origin of the machinery or a victory over a thermal competitor.

**For the manuscript.** A persistence filter can favour a capacity that repeatedly changes the conditions under which that capacity can return in a successor. Under specified dynamics the filter can require generative generativity. The result gives no universal preference for the continuation of every other capacity, and no inference to felt desire or an obligation.

The environmental feedback has a precedent in [niche construction](https://link.springer.com/article/10.1007/s10682-016-9821-z). The tests here concern a stated counterfactual, a particular receiver and the full entropy budget of this model. No claim of priority is intended.
