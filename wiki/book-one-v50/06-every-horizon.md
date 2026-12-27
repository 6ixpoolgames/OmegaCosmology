# Chapter 6: Every horizon

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v50/06-every-horizon.html) · [Book source](../../manuscript/v5.0-d1/chapters/06_Every_horizon.md)

> *Book I v5.0, first draft (13 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; an editorial first draft with the publication review outstanding. Read the [notice for this section](index.md) first.*
>
> **TL;DR**
>
> **Lushness is a profile. A comparison at one date can favour the arrangement that is still spending its inheritance over the one that has begun to build.**
>
> - The breadth of a history in bits is the sum of the new conditional breadth supplied at successive steps.
> - We compare the **total contribution** over everything that follows. Each contribution enters once.
> - A sustained advantage in rate eventually outweighs a finite initial deficit. When rates converge, an accumulated difference can remain.
> - An exact tie is silent. Some indefinitely crossing profiles have no settled order.

Consider two workshops supplied with the same stock of material and the same length of service. The first can begin production immediately. The second will spend four shifts installing equipment. During installation it can produce nothing.

Which arrangement supplies the greater variety of production histories?

A decision to inspect at the end of the fourth shift is already a decision in favour of the first workshop. The question is how to compare the arrangements without concealing a preference in the date of the inspection.

## 6.1 The profile

Let H(t) denote the breadth in bits of the entire history through step t. We can obtain H(t + 1) by adding the average new breadth at the next step, conditional on the history already recorded. The effective count at each date is two raised to the resulting number of bits.

The sequence of these counts is the *[lushness profile](../web/concept/lushness-profile.md)*. Throughout the book we use bits to display profiles that would otherwise require very large numbers. A lead of ten bits at a given horizon means a ratio of 1,024 to one in the effective number of histories.

A history can acquire new distinctions or keep the ones it has. It cannot lose distinctions already present in the record. A system can lose every capacity it possesses and retain a large historical count. We can tell what has happened by inspecting the increments. Once the system has only one possible continuation after every surviving history, the increments vanish.

Nothing in this calculation requires an archive to survive inside the world. The destruction of the last record of a journey changes what can subsequently be discovered about it. It does not make travelling and staying home the same history.

## 6.2 The cost of installation

Give the first workshop four equally probable jobs each shift. Give the second a fixed installation sequence followed by eight equally probable jobs each shift. Assume the supply of work renews independently and all other contributions are common. The arrangements generate two and three bits per working shift respectively.

| End of shift | Immediate work | Installation first | Difference |
| --- | --- | --- | --- |
| 4 | 8 | 0 | −8 |
| 8 | 16 | 12 | −4 |
| 12 | 24 | 24 | 0 |
| 16 | 32 | 36 | +4 |
| 24 | 48 | 60 | +12 |

The second workshop has paid eight bits in forgone production by the end of installation. Once operating, it recovers one bit per shift relative to the first. Twelve shifts suffice to recover the cost. Beyond that point the lead compounds in effective numbers. By the twenty-fourth shift the ratio is 4,096 to one.

![Cumulative breadth in bits. The two workshops tie at shift 12 and 24 bits.](../assets/figures/workshop-rate-offset.svg)

*Figure 6.1. Installation earns back its cost after twelve shifts.*

The calculation distinguishes the time required to build from the time required to justify building. A project can be completed well inside its expected lifetime and still fail to earn its cost.

## 6.3 Rate and offset

For the first workshop the profile in bits is 2t. For the second, after installation, it is 3t − 12. The coefficient of t is the *rate*. The constant left after subtracting the continuing rate contribution is the *offset*. The offset of the second workshop is minus twelve bits because its own eventual rate, projected back across the installation period, would have supplied twelve bits. Its actual deficit relative to the rival at the end of installation was eight.

The distinction becomes important when the workshops eventually reach the same condition. Suppose both close after sixteen shifts and the premises subsequently undergo the same physical changes with the same conditional probabilities. The advantage of the second workshop remains four bits. No continuing difference in rate is required to maintain it. Both sets of histories acquire the same subsequent multiplier.

If the two workshops close after eight shifts the advantage is four bits in the other direction. The sixteenth shift is relevant only where there is some prospect of reaching it.

## 6.4 How much of the future to include

In a finite process with a known end, total each increment of conditional breadth up to that end. If the process enters a common continuation after that point, the difference is complete. We call the total breadth in bits the *volume* of the history tree over the interval.

An alternative calculation would add the heights of the accumulated profile at successive dates. This would count a bit acquired on the first day again on the second, again on the third and on every subsequent day. An early advantage would be paid repeatedly simply for having occurred early. The rule used here counts each new distinction once.

Where the duration itself is uncertain we include the possibilities of continuation and termination in the tree. For a common, independent closing date, the contribution of a shift is its conditional breadth multiplied by the chance that the workshop will still be operating. Uncertainty about the date makes the same contribution to both options when the date is recorded. Appendix A gives the calculation and explains why it changes if the installation itself alters the risk of closure.

This treatment leaves no discretion to disregard a distant consequence because it is distant. A small probability of reaching it already has a place in the calculation.

## 6.5 Comparisons without an end date

Take the difference between accumulated profiles at the same successive horizons. Where it settles to a positive or negative limit, that limit gives the order. A difference growing without bound in one direction gives the same clear verdict. We never need to subtract two completed infinite totals.

For profiles that settle into a constant rate plus a fixed offset, compare rates first. If the rates agree, compare offsets. A vanishing difference supplies no strict verdict. These statements require the stated behaviour of the remainder. Equal long-run average rates alone do not guarantee fixed offsets.

Suppose two machines take turns receiving the same run of orders. In odd shifts the first gains one bit relative to the second, in even shifts it loses one. The difference alternates between one and zero. Neither of the two proposed end dates has any special standing. A difference alternating between positive and negative values is more troublesome still. The limit rule supplies no answer in either case. A physical stopping law could supply one. Inventing such a law would add a premise.

The choice to use total volume is a commitment about comparison across time. The mathematics of counting in stages makes that commitment precise. It does not require anyone to adopt it.

## 6.6 The temporary advantages of failure

Give a machine one irreversible failure, with eight equally probable ways of failing in the first shift. Afterwards nothing further can happen to it. A second machine supplies two equally probable operations per shift for as long as it works.

At the end of the first shift failure leads by two bits. At the end of the third the profiles meet. The fourth gives the working machine the lead. If both are due to be dismantled after two shifts, the lead acquired by failure survives the entire comparison as described.

The qualification is important. We have no licence to extend the service life of a machine because we prefer it to win. Nor can we assume that a failure is followed by inactivity. A machine broken into pieces might keep an entire industry occupied for years. Its activity must enter on the same terms as any other.

The seed vault raises a harder version of this problem. For much of its working life the most useful thing a packet of seed can do is remain almost unchanged. Its contribution depends on the difference its presence makes to the accessibility of later histories.
