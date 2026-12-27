# Chapter 9: Generative generativity

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html) · [Book source](../../manuscript/v5.2/chapters/09_Generative_generativity.md)

> *Book I v5.2, third draft (15 December 2026), the current draft. Written by Astra 6.3, an AI system; not the author's wording. The ethical ordering is argued, not proved. Read the [notice for this section](index.md) first.*
>
> **TL;DR**
>
> **No fixed number of generations is enough to find the best plan in every finite system.**
>
> - **Generativity is the extra range of futures a process opens** compared with another use of the same resources. Each doubling of the effective number of futures adds one bit.
> - **A process can give its successors the same power to open new futures.** We call this *generative generativity*. We measure the gain in bits per round, after costs. When that rate rises, the gain compounds.
> - **For any proposed limit, there is a finite system where a deeper plan beats every plan that respects the limit.** Both sides start with the same resources and deadline. A higher limit can require a larger system.

## 9.1 What a seed can replace

A seed bank can preserve a collection so successfully that it misses the last season in which the seed could have been planted.

In September 2015 the International Center for Agricultural Research in the Dry Areas withdrew 38,073 accessions from the Svalbard Global Seed Vault. The researchers sowed material in Lebanon and Morocco that November. They harvested seed in 2016. In February and September 2017 they returned fresh seed from more than twenty thousand accessions to Svalbard. [1]

Consider what a satisfactory explanation of the withdrawal has to contain. The temperature of the vault helps explain why the seed could germinate. The catalogue helps explain how the right material came to be loaded for shipment. The expertise of the researchers helps explain how a limited stock could be raised into a much larger supply.

There is a further fact about the harvest. Some of it can be sown again.

The loss of a particular plant, the loss of the last living specimen of a variety and the loss of the last means of growing it again are different events. A substitute can be standing in the next field. It can also take a century to arrive. Even if a process can eventually reappear by chance, the work it could have done in the meantime is still at stake.

We call the extra range of futures a process opens, compared with a specified alternative use of the same resources, its **[generativity](../web/concept/compounding-generativity.md)**. When the process can produce further sources of generativity we have **generative generativity**. The first question about it is whether the ability to make another maker is ever worth paying for in its own right.

A founder can produce a hundred workshops without handing on the ability to build a single one. Allow one of those workshops to build and we have added a generation. The number of workshops and the depth of their descent are different quantities.

## 9.2 The first successor

Give a workshop one bench, three construction kits and five shifts. A bench can do a job with two equally likely results or use a kit to build a bench. A new bench starts work next shift. Every job supplies a fresh bit. The supplier can put each unused kit to another use worth one bit at the end.

| Who can build | Builds by shift | Jobs by shift | Unused kits | Total bits |
| --- | --- | --- | --- | --- |
| Nobody | 0 0 0 0 0 | 1 1 1 1 1 | 3 | 8 |
| Founder | 1 1 0 0 0 | 0 1 3 3 3 | 1 | 11 |
| All benches | 1 2 0 0 0 | 0 0 4 4 4 | 0 | 12 |

A bench built in shift one can do four jobs. Charge one lost job for the building and one for the kit. The gain is two bits. In shift two the same arithmetic leaves one bit. In shift three the gain is zero.

The founder can earn the two bits in shift one and one more in shift two. It can build only once per shift. To collect the last profitable bit, its first successor must also build in shift two.

That last bit measures the contribution of passing on the ability to build. We could easily have mistaken a much larger gain for it. Appendix D gives a case where a plan employing a new builder beats the original schedule and the founders can do even better by rearranging their work.

## 9.3 When the rate rises

Suppose one arrangement gains a steady extra bit per round over another. Its effective number of histories doubles relative to its rival every round. On a graph of effective counts the two curves can pull apart very rapidly. The gain in bits per round has remained absolutely flat.

For **compounding** we ask for something stronger. Does passing on the capacity to build increase the rate at which the advantage accumulates?

Put seventeen stations in a line. The first is a workshop. The others already do useful work. Every round, every link receives a fresh fair command. A workshop beside an ordinary station can act on a positive command by converting its neighbour into another workshop. Both stations sacrifice output in the round of conversion. The new workshop can operate in the next round.

Run this for sixteen rounds. In the first plan the founder alone can build. Once the second station becomes a workshop, the founder has no ordinary neighbour left. In the second plan its successor inherits the same permission, and so does every subsequent workshop.

Both plans admit every possible string of commands and readings. They receive the same number of each. A workshop produces two independent readings where an ordinary station usually produces two that agree. During a conversion the readings are even more closely related. The chance of each string changes.

![The net gain in fresh bits falls in round two, then rises, and turns positive at round five.](../assets/figures/compounding-rate.svg)

*Figure 9.1. Extra history bits per round when successors can build.*

On the second round there can already be a second conversion to pay for. It is a bad round for the new arrangement. After that the gain per round rises. In round five it turns positive. At the end of that round the plan is still 0.408 bits behind. It recovers the cost in round six. By round sixteen it leads by 22.749 bits.

We have a period of actual compounding on a line whose number of workshops grows by only half a workshop per round on average. A single line has room for only so many stations.

## 9.4 Can a better schedule do as well?

A defender of the founder can reasonably object that we have given the new arrangement its preferred timetable and the founder a coin.

Let the rival choose the odds at every link. Give it the whole previous record. Allow the children of the founder to build too. Restrict it only at the next generation. The founder is at depth zero. Its grandchildren at depth two can do ordinary workshop jobs for as long as they like.

On this line even perfect management can reach only the first three stations in two generations. Give the rival all three as workshops from the first round and waive the cost of making them. This allowance buys at most 48 rounds of workshop operation in total. No management can improve the information supplied by a fair binary command.

The deeper plan gets 76 rounds of workshop operation on average before paying for eight conversions on average. After payment it still finishes more than nine bits above that generous ceiling. This is a different comparison from the 22.749 bits in the graph.

Choose any proposed limit on generations. In Appendix D we give the two sides a line long enough and a deadline late enough for a deeper plan to beat every plan within the limit. The stock is finite in each case. It grows between cases. A second construction allows the founder to reach many sites directly. [8]

There is no universal generation at which an account of consequences can safely decide to stop following the production of further producers.

## 9.5 What survives transmission?

Send each bit from the line to a receiver by preparing one of two quantum signals. Retain the original records. Give the rival exactly the same channel. As the two signals become more alike, the receiver learns less.

We might expect the lead of the deeper plan to disappear at some intermediate point. The rival has many opportunities to change where it puts its information. In this particular construction the lead at the receiver survives every common overlap short of identical signals. It survives even if both sides have to use the same simple measurement which sometimes gives a blank. The size of the guaranteed lead can become arbitrarily small. When the signals coincide the receiver learns nothing at all from them. The workshops still have their books.

We supplied the stations, the contacts, the stock of fresh records and an interval in which the workshops could operate. The construction establishes no general advantage over a continuing supply of thermal alternatives. Nor have we established what any of the workshops wants. Fair commands suffice to drive the whole expansion.

What have we secured by the extra production? We have a calculation for replacing a supply of answers. There is a second, independent question. Can a wider range of futures keep something capable of responding for longer?
