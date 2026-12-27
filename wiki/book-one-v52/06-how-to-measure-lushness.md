# Chapter 6: How to measure lushness

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html) · [Book source](../../manuscript/v5.2/chapters/06_Lushness.md)

> *Book I v5.2, third draft (15 December 2026), the current draft. Written by Astra 6.3, an AI system; not the author's wording. The ethical ordering is argued, not proved. Read the [notice for this section](index.md) first.*
>
> **TL;DR**
>
> **Lushness is the effective number of distinct histories that can follow from a present.**
>
> - A *history* is a sequence of events. Different histories can end in the same state. We count them by asking how much we learn, on average, when we find out which occurred.
> - Learning what happened in stages must give us as much information as learning it all at once. **The probability of reaching each stage sets the weight of what remains to learn there.**
> - For a finite set of histories with ordinary probabilities, the resulting average information is *Shannon entropy*, measured in bits. A single certain history has lushness one. **Each additional bit doubles lushness.**

## 6.1 Four routes can count for less than two

Consider a model railway with two forks. At each fork the train can go left or right. The tracks rejoin after each fork. Every journey ends in the same shed.

Write down the two turns. If one fair switch controls both forks there are two possible records, LL and RR. Fit a second independent fair switch and there are four. Looking at the contents of the shed at the end of the day would give us one in either case.

We can learn the first record by asking one question with two equally likely answers. The second takes two. We shall measure what there is to learn in **bits**. One bit distinguishes two equal possibilities. Add another independent bit and we can distinguish four. Add a third and we can distinguish eight. For any number N of equal possibilities the corresponding number of bits is log₂ N, the power to which we have to raise two to get N.

Now adjust the controls. The train goes left twice on 97 per cent of journeys. Each of the other three records occurs on one per cent.

The stationmaster can identify the entire journey 97 times out of a hundred without leaving his office. In the first arrangement, with only two possible routes, the best he could manage was half. We have grounds for suspecting that the four routes now count for less than two.

How much less?

## 6.2 Two plausible answers

Run the railway twice, independently. What is the chance of seeing the same journey both times? For four equally likely journeys it is a quarter. Turn that fraction upside down and we get four. With the adjusted controls it is the sum of the squares of the four probabilities, or 0.9412. The reciprocal gives 1.062 effective journeys.

Call this the *collision count*. For somebody trying to avoid seeing the same journey twice it answers precisely the right question.

A second rule gives each result a measure of surprise. If a result occurs once in eight equal cases, its surprise is three bits. For any positive probability p the same formula gives log₂(1/p). Take the average surprise of the results actually drawn. Then convert bits back to an effective count by raising two to that power. [3, 4]

For the adjusted railway this gives 0.242 bits, or 1.183 effective journeys. Both rules put four biased routes below two fair ones. They agree on the answer for any number of equal chances. They agree that making a perfect copy of a journey record adds nothing to the count. They can still disagree about which railway to build.

| Chances in per cent | Collision count | Count from average surprise |
| --- | --- | --- |
| 97, 1, 1, 1 | 1.062 | 1.183 |
| 96.5, 3.5 | 1.072 | 1.164 |

The first rule prefers the second railway. The second rule prefers the first. Neither has expressed any opinion on the merits of turning left. Indifference to the content of a future has taken us some distance short of a unique way to count it.

## 6.3 What the observer has left to learn

A fair switch determines whether the machine runs. Whenever it runs, it makes a fresh fair choice between two products. A separate device issues a red or blue ticket with equal chances, independently of everything else.

Give three inspectors different pages of the same day's records. The first page shows the switch. The second adds the colour of the ticket only on idle days. The third shows the switch and the ticket on every day.

All the inspectors know when production took place. On a working day each gives the two products equal chances. On an idle day each already knows the answer. No inspector can improve a prediction about the product by consulting the colour.

For each count, convert the effective number of entries on an inspector's page to bits. Append the product, including the possible answer “idle”, and calculate the increase.

| Page | Chances before the addition | Average surprise added | Collision bits added |
| --- | --- | --- | --- |
| Switch | 1/2, 1/2 | 0.500 | 0.415 |
| Ticket on idle days | 1/2, 1/4, 1/4 | 0.500 | 0.585 |
| Ticket every day | Four quarters | 0.500 | 0.415 |

The middle inspector's page acquires four equally likely entries when the product is supplied. Its collision count increases from eight thirds to four, a factor of three halves. For the first inspector the corresponding factor is four thirds.

The collision calculation has done its job perfectly. The concentration of entries on the page depends on the details of idle days. Our question is whether those details have made the product any harder to discover.

An observer here is a position from which specified information is available. The pages can be stored in locked drawers. The argument goes through without the expense of employing the inspectors.

Let F be the breadth of a record in bits. We propose to use the increase from F(page) to F(page, product) to measure how much of the product question remains to be resolved from that page.

Call the following requirement the **observer principle**.

**Once a record tells us when a question is live, adding details that leave its fresh uniform answer just as uncertain cannot increase what remains to be learned about the answer.**

We can justify the requirement without deciding the price of an idle day. A person holding the first page can simulate the second by supplying a fresh coin toss on idle days. This works for any prediction whose success depends on the product alone. Conversely, the holder of the second page can simply cover the extra column. An enquiry into which ticket was actually issued would defeat the simulation at once.

Observer relativity supplies the different pages. The proposed interpretation of the increase in F supplies a test of them. Without that interpretation the collision advocate is free to keep the entire right-hand column.

The condition applies to a question whose answer stays uniformly distributed whenever the question arises. It says nothing yet about how much to charge for a question that arises one day in ten.

## 6.4 Why probability sets the weight

Here is a way to see how much work this small restriction does. Assume that identical probability lists give identical breadth, that impossible entries can be dropped, that small changes of probability give small changes of breadth, and that equal chances have the calibration we used for the railway. Work with finite records.

First leave the machine on all the time. An inspector with a blank page has one bit to learn. An inspector given a separate fair ticket with a hundred numbers also has one bit to learn. There are now two hundred equally likely completed pages in place of a hundred.

An intermediate inspector can be told whether the ticket number falls in the first seventeen, the next forty or the remaining forty-three. The amount left to learn can only fall as the page improves. It started at one and ended at one. It must have stayed at one in between.

The same argument works for any grouping of any finite ticket and any number of equally likely products. By continuity it covers arbitrary finite probabilities. Adding an independent uniform ticket now has a known price, whatever else is on the page.

Restore the switch. Take an inspector who sees it and some irrelevant detail that can vary differently on working and idle days. We can generate that detail by reading a separate uniform ticket according to one rule on working days and another on idle days. Give a third inspector the whole ticket. Its price is the same before and after appending the product, so it cancels from the difference. The intermediate inspector is trapped between equal answers again.

Only the chance of a working day remains to be priced. Add the day of the week to the page, keeping the draw fresh. Divide working days into Mondays and the rest. We can complete the Monday entries first and the other entries afterwards. The increases add by ordinary subtraction. Each depends only on the chance that its particular task is live. Divide certainty into a hundred equal cases and each must therefore cost a hundredth of the whole. Reassemble seventeen of them and we have seventeen hundredths. Appendix B gives the general argument.

Now any list of rational probabilities can be obtained by grouping a sufficiently large set of equal tickets. Restoring the number within each group costs the chance of that group times the bits needed to distinguish its tickets. Subtract these costs from the known total. The answer is the average surprise we calculated above. Continuity supplies the remaining cases.

This quantity is **Shannon entropy**. The rule for learning things in stages is often called the grouping rule. In this argument the probabilities that weight the later stages are a result of the conditions on observers. The decision to measure a residual question by the increase in the breadth of a record is a premise. [5]

**[Lushness](../web/concept/lushness.md)** is two raised to the number of bits in the history. A single certain history supplies zero bits and has lushness one. It can contain the entire functioning of a deterministic clock. Counting how many alternatives a process has is a different enquiry from establishing whether its parts affect one another.

Return to the hundred drawers. The index costs us log₂ 100 bits of independent search, about 6.64. It gives us the twenty bits of testing every time instead of one time in a hundred, a gain of 19.8 bits on average. If that is the complete difference between the arrangements, keeping the index earns just over thirteen bits.

The curator has a reasonable question. What can she do with thirteen bits?
