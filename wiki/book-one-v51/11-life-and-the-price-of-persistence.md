# Chapter 11: Life and the price of persistence

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v51/11-life-and-the-price-of-persistence.html) · [Book source](../../manuscript/v5.1/chapters/11_Life.md)

> *Book I v5.1, second draft (14 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; the ethical ordering is a thesis, not a result. Read the [notice for this section](index.md) first.*
>
> **TL;DR**
>
> **A crop has the unusual property that part of the harvest can pay for the next sowing.**
>
> - Persistence can retain the physical means of doing something again. A long life by itself establishes no rate of branching.
> - A process can go on responding in a world where the next event is certain. A process that must keep answering fresh questions is a stronger case.
> - Some models force a persistent relation to outgrow an extinguished rival. The result depends on what has ceased and what can still branch.

A farmer who sells the entire harvest can have a remarkably good year. To learn anything useful from the accounts we should enquire where next year's seed is coming from.

## 11.1 A condition of the next crop

Separate a particular grain from the crop and follow the conditions required for the crop to recur. Some have little to do with this year's harvest. Some are altered by growing it. One of them, a supply of viable grain of the right variety, can be produced by the very process that requires it.

The correspondence extends a long way. A crop can support the people who look after it. They can put aside grain against a bad season, discover how to grow it on different land and arrange to teach their children. What persists through a century of agriculture can include a relation among organisms scarcely any of which were present at the beginning.

This is one reason to take the future of living structure seriously in the comparison with the furnace. To estimate the contribution of the first crop by the variation in its grain weights would be to end the calculation at an unusually unfortunate place.

## 11.2 What selection keeps

Suppose many arrangements occasionally arise in a field. Some last an hour. A few help restore the conditions of their own recurrence. A visitor arriving at a randomly selected time encounters a sample biased towards the latter. Where the arrangements also produce descendants, differences in the chances of replacement can have much larger effects.

The [persistence filter](../web/concept/persistence.md) is already at work. The visitor needs no evidence that the field was seeking to produce a farm. Nor can we infer that whatever dominates the sample has the greatest concern for the future of the field. A lineage can persist for a very long time by removing the conditions of persistence of its competitors.

A further difficulty concerns our measure. Set a heavy stone on a stable ledge. Under the conditions of a suitable model its prospects of remaining there can be excellent. It may also be extraordinarily easy to forecast its entire future.

Give the stone a clockwork companion that moves up and down the ledge. The number of changes has increased. If the next movement is always settled by the previous ones, the breadth of the history may be exactly as before.

## 11.3 The recording and the regulator

Film a regulator responding to a run of disturbances. Replace the regulator with a device that plays back the sequence of adjustments. Repeat the run exactly. An observer who looks only at the adjustments will be hard pressed to say which device is in use.

Vary one disturbance. The regulator adjusts to the new condition. The recording faithfully adjusts to the old one. What survived in the regulator was a relation between disturbance and response. Its effects become visible when circumstances vary.

A farmer can spend a lifetime making the same adjustment every year and maintain this capacity throughout. The competence is real. The amount by which it increases the breadth of the history depends on the supply of disturbances, the possibility of successful correction and what the success permits. A regulator that keeps a tank at one level can remove variation from every water level we measure.

A stronger case arises if the relation must meet fresh, physically distinguishable alternatives in order to continue, and the result of meeting them is to secure the means of answering again. How little machinery would suffice?

## 11.4 The returning pulse

Consider a pulse travelling between a stationary relay and a reflector moving slowly away. The pulse outruns the reflector. Each encounter with the reflector gives the returning pulse one of two labels with equal chances. On its arrival at the relay a transfer restores the relay's ability to send the pulse out. The transfer must match the label. The two successful operations take slightly different times. A mismatch lets the pulse escape.

This example can be specified with three particles on a line, a finite set of internal conditions per particle and local reversible updates. It needs an indefinitely long stretch of empty line. Its most useful trick is the relation between successive arrival times. In suitable integer units an arrival numbered s is followed by one numbered either 2s or 2s + 1. [11]

Write the number in binary. The next arrival appends the label as its last digit. The pulse and the receding reflector have done the work of a growing register. After about a thousand time units we have room for about ten binary answers, after a million for about twenty. The precise clock and the reason these alternatives can be treated as separate histories are in Appendix C.

This is very slow growth. The rate per unit time tends to zero. The total still beats every fixed offset.

Fix the relay's response in advance. It can be lucky once, twice or for a very long time. The chance of passing ten encounters falls to one in 1,024. A first mismatch on encounter j has probability 1/2^j and carries j bits of surprise. Its delay grows in proportion to 2^j. The average surprise sums to just two bits while the mean time of escape is infinite. A large mean lifetime can be a poor guide to the breadth earned during it.

## 11.5 The survivor's rival

What competition has the relay beaten? In the given geometry the number of distinguishable positions and internal states available to a fixed number of particles with bounded speed grows at most polynomially in time, when the alternative histories must leave mutually orthogonal records. A rival whose full law is carried on a countable list of completed histories uses an asymptotically negligible fraction of the available logarithmic growth. Put nearly all its probability on a finite shortlist. Only the arbitrarily small remainder can keep taking advantage of the growing room. Appendix C makes the estimate precise.

That class includes rivals whose fresh branching eventually ceases on almost every run, however late. It leaves out an important rival. Route the pulse around the relay and carry the charge needed for the return on the pulse itself. The relay ceases to renew itself. The labels continue. The two records of labels tie at every horizon.

There is a second difficulty for the relay. Give every encounter a fixed minimum risk of permanent loss. Even a very small risk eventually defeats the loop. We have to explain the repair of the repair mechanism.

The lesson for the farmer is quite specific. We have a reason to defend the means of another sowing where their loss would also end what they make available. We need a different reason to insist on the survival of this particular farm when the seed, the knowledge and the work can pass intact into other hands.
