# Chapter 7: What greater lushness can buy

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v52/07-what-greater-lushness-can-buy.html) · [Book source](../../manuscript/v5.2/chapters/07_Replacement.md)

> *Book I v5.2, third draft (15 December 2026), the current draft. Written by Astra 6.3, an AI system; not the author's wording. The ethical ordering is argued, not proved. Read the [notice for this section](index.md) first.*
>
> **TL;DR**
>
> **We can measure a gain in capacity before we know what anyone will use it for.**
>
> - A new source of random signals may supply more in total and still miss an early deadline. A reserve can cover the gap.
> - A *lushness profile* tracks the effective number of distinct histories up to each date. Each doubling adds one bit. **In large batches, the biggest shortfall in bits tells us how much to borrow per order.**
> - **The final lead measures what remains after repayment.** This covers every use of the signals alone. If one answer can change the next request, we must allow for every permitted follow-up.

## 7.1 A customer with a deadline

A laboratory supplies a customer with two fair binary draws every morning shift. The draws are independent. The customer can use the first to allocate work and the second to check a result, or feed both into a machine whose construction is a commercial secret.

A replacement laboratory offers three such draws every morning for the same fee. It needs four mornings to install the equipment.

The customer declines.

At a meeting the supplier explains that over the twenty-four mornings left on the contract its machine will supply sixty draws. The old laboratory can supply only forty-eight. The customer agrees with the arithmetic. The first order is due tomorrow.

Imagine a much more demanding customer. She insists on the right to change her use of the signals every morning. The supplier will never be told what she does with them. Can it guarantee that any procedure she can run with the old supply will work with the new one?

There is a way to give that guarantee which requires no estimate of the probability of her taking up any particular occupation. Give her the same joint distribution of answers, on the same dates, in the same relation to everything else she can consult. If her entire dependence on the supplier passes through those answers, every use of them comes with the guarantee.

The condition about everything else is important. If the old laboratory was reporting the weather at sea, the new one will have some work to do besides supplying the right proportion of rainy days.

## 7.2 How much to borrow

Borrow eight independent fair answers from a reserve. Send the customer two each morning while the equipment is being installed. Once it starts, send two of each morning's three new answers to the customer and put the third aside.

At the end of the twelfth morning the reserve can be restored in full. At the end of the twenty-fourth there are twelve further answers to spare. The returned answers are independent of everything the customer has received. She cannot use the returns to predict the contents of a shipment.

![Cumulative breadth in bits. The two workshops tie at shift 12 and 24 bits.](../assets/figures/workshop-v52.svg)

*Figure 7.1. Installation earns back its cost at the end of shift twelve.*

Could a cleverer arrangement borrow seven? By the fourth morning the customer must be in a position to distinguish 256 equally likely strings. Seven fair answers allow at most 128. Nothing the new laboratory does on the fifth morning can make up the difference on the fourth.

A **[lushness profile](../web/concept/lushness-profile.md)** gives the effective number of distinct histories up to each successive date. Plot it in bits and the largest vertical shortfall of the new supply below the promised one tells us how much to borrow. The difference at the last date tells us what remains after repayment.

Both quantities answer questions the customer had good reason to ask before hearing of [lushness](../web/concept/lushness.md). We can make the final surplus as large as we like by extending the contract. We will still need eight answers by Thursday.

## 7.3 A use we have yet to invent

Real supplies can come in bursts. A laboratory may have several possible results on the first day, with very different programmes of work on the second. Two replies can be correlated. A conversion that gives the right odds for each reply separately can fail every customer who uses the first to interpret the second.

In this case the largest shortfall in average information need not give the exact bill for one order. A supplier who has to deliver an independent fair answer cannot in general obtain it from one biased draw. The shape of the probabilities matters.

There is a useful result when the laboratory can serve many independent orders together. Give it a finite calendar, known laws for the supply and the promised service, storage and time to convert one sequence of signals into another. Let it buy additional binary draws at probabilities it can set. Count each draw it actually buys. It must produce the exact law of the promised answers, with every deadline observed.

As the number of orders grows, the least average outside supply per order approaches the biggest shortfall in bits. With an adequate advance, the best final balance per order after repayment approaches the difference between the two final totals. Appendix C gives the construction.

The averaging concerns the bill. The contract remains exact at every batch size. That distinction matters to a customer whose business depends on a rare combination of answers.

This gives us a reason to keep a profile even when we ultimately compare two histories at a single last date. A positive final balance can describe a service which it was quite impossible to introduce with the reserves available.

The laboratory has supplied something useful before we have identified a single use for it. We know exactly why the guarantee travels from one customer to another. We also know where it stops.

## 7.4 The second question

The customer now asks to place the second order after seeing the first result.

A laboratory classifies each specimen as A or B with equal chances. On the second morning the customer may request test A or test B. A matching test returns two new independent fair answers. The other reports a blank. Here the entire service consists of the reports. The customer has no separate specimen against which to check them.

The laboratory gets one fair draw per specimen each morning.

If the customer books every test in advance, about half will match. The second morning's supply covers the average demand. Some batches will require a top-up. In large batches the average top-up per specimen goes to zero.

Now let the customer read the first report. She books the matching test every time. Each specimen needs two fresh draws on the second morning. The supplier has one. The shortfall is exactly one bit per specimen, however large the batch.

Nothing has changed in the distribution of the first report. The extra demand comes from the physical ability to act on it. A promise to meet any list submitted on Monday is considerably cheaper than a promise to meet any permitted order on Tuesday.

In making the more expensive promise the supplier has to allow for the most demanding permitted enquiry. In counting what happened in the laboratory on Tuesday we have to use the enquiry actually made. Confusing the two would credit a laboratory with every test it could have been asked to perform.

One further bill is outstanding. We supplied the laboratory with equipment, time, a store and a means of making draws at chosen probabilities. What were all those things doing before we requisitioned them?
