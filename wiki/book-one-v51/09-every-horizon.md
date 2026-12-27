# Chapter 9: Every horizon

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v51/09-every-horizon.html) · [Book source](../../manuscript/v5.1/chapters/09_Every_horizon.md)

> *Book I v5.1, second draft (14 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; the ethical ordering is a thesis, not a result. Read the [notice for this section](index.md) first.*
>
> **TL;DR**
>
> **A finite head start is beaten whenever the accumulated gain eventually exceeds every finite amount. The rate of gain can fall all the way to zero.**
>
> - The lushness profile follows histories from one present through successive horizons. Each new distinction contributes once.
> - A sustained positive rate advantage is sufficient. A sufficiently slow decline in the chance of retaining access can also suffice, even when every individual machine fails almost surely.
> - Some comparisons never settle. An arbitrary deadline can decide them either way.

A machine is due for replacement. The new one will handle twice as many kinds of order per shift. The installation will take four shifts.

The proprietor has a sensible question. How long is the lease?

## 9.1 A workshop closes for installation

Take a workshop that completes one of four equally likely jobs per shift. Its replacement completes one of eight. Each new job is a fresh draw. During installation the sequence of activities is fixed. Count the successive jobs, with all other contributions held equal.

In the first four shifts the existing workshop produces eight bits of history. The replacement produces none. Thereafter the replacement gains one bit per shift relative to its rival. Installation takes four shifts. Earning back the production forgone takes another eight.

![Cumulative breadth in bits. The two workshops tie at shift 12 and 24 bits.](../assets/figures/workshop-rate-offset.svg)

*Figure 9.1. Installation earns back its cost at the end of shift twelve.*

At shift twelve both workshops have produced twenty-four bits. At shift twenty-four the replacement leads by twelve bits. It then has 4,096 effective histories for every one of the older workshop's.

## 9.2 What accumulates

A photograph of the workshop on the final evening might show an empty bench under either lease. A photograph taken each evening could give us twenty-four pictures of the same bench.

Our object is the history up to the horizon. Start at the decision and extend the description one shift at a time. The new contribution is what remains unresolved about the next shift given everything that has happened so far. With the jobs independent, each operating shift adds the full two or three bits. Repeat the first order twenty-four times and all the breadth of the orders arrives in the first shift.

This sequence of effective history counts is the **[lushness profile](../web/concept/lushness-profile.md)**. We normally plot its logarithm because equal vertical distances then represent equal factors. An entry concerns all that has occurred since the common start. For a decision to be made halfway through the lease we start a new comparison with the history already in hand.

The four shifts of installation are economically interesting because the replacement acquired the capacity for a higher rate while adding nothing to the count. The installation crew could have left the building looking exactly as busy by making and unmaking the same connection for four shifts.

## 9.3 Rate and offset

Write t for the number of shifts. The original workshop supplies 2t bits. After installation the replacement supplies 3t − 12. Compare them at the same time and the difference is t − 12.

The coefficient of t is the advantage in **rate**. The remaining term is the relative **offset**. The twelve in this expression is the cost of missing four shifts at the replacement's own eventual rate. The actual lead of the old workshop on the fourth evening was eight bits.

For a fixed deficit D and a continuing advantage r greater than zero, choose any time greater than D/r. The advantage has paid the deficit. However large the deficit, however small the positive rate, the required time is finite.

There is a more useful version. The rate can vary. The precise condition for beating *every* finite deficit and staying ahead of it is that the accumulated excess tends to positive infinity. In particular a strictly positive gain in every shift can fail. Half a bit today, a quarter tomorrow, an eighth the day after and so on will never recover a single bit.

## 9.4 A machine that fails all at once

A proprietor objects that machines generally work until they break. A gradual decline in productivity is a poor description of a snapped shaft.

Let the shaft fail abruptly. Give it a chance of surviving to work shift t of 1/t, starting with certainty in shift one. A working shaft gains one extra bit each shift. After it breaks the two arrangements operate alike. To make the comparison exact, give both workshops the same recorded sequence of inspections ending in failure and give just one the use of the shaft while it passes. The inspection history contributes equally to both.

By shift ten only one machine in ten is still earning the extra bit. The chance of working for ever is zero. Nevertheless the gain through shift T, averaged from the original decision, is

> 1 + 1/2 + 1/3 + ... + 1/T.

Shift two contributes half a bit. From three through four we gain at least another half. From five through eight, at least another half. Doubling the horizon keeps buying at least half a bit. The total grows without bound while the gain per shift tends to zero.

Every individual lease almost surely earns a finite bonus. A proprietor with a large deficit can be almost certain to lose on a particular installation. The breadth calculation is made over the original law of histories. It makes no promise to the proprietor about which history will occur.

Appendix B gives a mechanism for this survival law and another with an abrupt failure and a finite return. The difference lies in the population of shafts still operating late in the experiment.

## 9.5 Volume

Where the process has a physical end, compare the total breadth acquired by then. Where it continues indefinitely, take the difference in bits through a common horizon and ask where that difference tends. A positive limit, including positive infinity, favours the first option in the subtraction. A negative limit favours the other. A zero limit gives a tie under this rule.

This is the **volume** comparison used here. Add the fresh contributions once. Summing the heights of the profile itself would count the first job again every evening for as long as the workshop stays open. A physical end date drawn by lot enters as part of the history. The chance of getting to shift twenty-four can then make quite a difference.

Adopting this comparison gives the distant future the same standing as the near future. It is a decision about how to compare histories across time. The probability calculation within a given horizon leaves us free to dispute it.

## 9.6 A comparison that never settles

Give one workshop a bit on the first shift. Give its rival two on the second, the first two on the third and so on in alternation. The lead changes hands every evening. Both profiles increase, both have the same limiting average rate and their difference alternates between one and minus one.

The comparison has no limit. We leave it unordered. Choosing the even evenings would be quite a service to the second proprietor.

We can now state the question raised by the furnace more accurately. Grant the furnace any finite lead it can earn by burning the collection. What grounds have we for expecting the collection to supply a continuing advantage over *everything the furnace can do next*?
