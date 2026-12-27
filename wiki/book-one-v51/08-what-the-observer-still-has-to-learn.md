# Chapter 8: What the observer still has to learn

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v51/08-what-the-observer-still-has-to-learn.html) · [Book source](../../manuscript/v5.1/chapters/08_Observers.md)

> *Book I v5.1, second draft (14 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; the ethical ordering is a thesis, not a result. Read the [notice for this section](index.md) first.*
>
> **TL;DR**
>
> **Learning the serial number of an idle machine should leave you with no extra work in discovering what it produced.**
>
> - Compare records of the same experiment. A finer record can reveal details without revealing anything further about the answer.
> - Assume the increase in breadth needed to add that answer cannot then grow. With finite calibration and continuity, this fixes the probability weights.
> - The resulting count is lushness. The argument selects a measure of breadth under stated assumptions. An ethical comparison needs a further argument.

A factory pays an inspector to find out what came off a machine. On days when the machine is idle the inspector has very little to do. Consider a proposal to make the inspector's job more difficult by supplying some additional information on those days.

## 8.1 The switch and the ticket

A fair switch determines whether the machine runs. Whenever it runs, it makes a fresh fair choice between two products. A separate device issues a red or blue ticket with equal chances, independently of everything else.

Give three inspectors different pages of the same day's records. The first page shows the switch. The second adds the colour of the ticket only on idle days. The third shows the switch and the ticket on every day.

All the inspectors know when production took place. On a working day each gives the two products equal chances. On an idle day each already knows the answer. No inspector can improve a prediction about the product by consulting the colour.

For each of the two counts in Chapter 7, calculate the breadth of an inspector's page in bits. Append the product, including the possible answer “idle”, and calculate the increase.

| Page | Chances before the addition | Average surprise added | Collision bits added |
| --- | --- | --- | --- |
| Switch | 1/2, 1/2 | 0.500 | 0.415 |
| Ticket on idle days | 1/2, 1/4, 1/4 | 0.500 | 0.585 |
| Ticket every day | Four quarters | 0.500 | 0.415 |

The middle inspector's page acquires four equally likely entries when the product is supplied. Its collision count increases from eight thirds to four, a factor of three halves. For the first inspector the corresponding factor is four thirds.

The collision calculation has done its job perfectly. The concentration of entries on the page depends on the details of idle days. Our question is whether those details have made the product any harder to discover.

## 8.2 The observer principle

An observer here is a position from which specified information is available. The pages can be stored in locked drawers. The argument goes through without the expense of employing the inspectors.

Let F be the breadth of a record in bits. We propose to use the increase from F(page) to F(page, product) to measure how much of the product question remains to be resolved from that page.

This is the step on which the argument turns. Accept it and a modest requirement follows.

**Once a record tells us when a question is live, adding details that leave its fresh uniform answer just as uncertain cannot increase what remains to be learned about the answer.**

We can justify the requirement without deciding the price of an idle day. A person holding the first page can simulate the second by supplying a fresh coin toss on idle days. This works for any prediction whose success depends on the product alone. Conversely, the holder of the second page can simply cover the extra column. An enquiry into which ticket was actually issued would defeat the simulation at once.

Observer relativity supplies the different pages. The proposed interpretation of the increase in F supplies a test of them. Without that interpretation the collision advocate is free to keep the entire right-hand column.

## 8.3 Where the weights come from

Here is a way to see how much work this small restriction does. Assume that identical probability lists give identical breadth, that impossible entries can be dropped, that small changes of probability give small changes of breadth, and that equal chances have the calibration of Chapter 7. Work with finite records.

First leave the machine on all the time. An inspector with a blank page has one bit to learn. An inspector given a separate fair ticket with a hundred numbers also has one bit to learn. There are now two hundred equally likely completed pages in place of a hundred.

An intermediate inspector can be told whether the ticket number falls in the first seventeen, the next forty or the remaining forty-three. The amount left to learn can only fall as the page improves. It started at one and ended at one. It must have stayed at one in between.

The same argument works for any grouping of any finite ticket and any number of equally likely products. By continuity it covers arbitrary finite probabilities. Adding an independent uniform ticket now has a known price, whatever else is on the page.

Restore the switch. Take an inspector who sees it and some irrelevant detail that can vary differently on working and idle days. We can generate that detail by reading a separate uniform ticket according to one rule on working days and another on idle days. Give a third inspector the whole ticket. Its price is the same before and after appending the product, so it cancels from the difference. The intermediate inspector is trapped between equal answers again.

Only the chance of a working day remains to be priced. Add the day of the week to the page, keeping the draw fresh. Divide working days into Mondays and the rest. We can complete the Monday entries first and the other entries afterwards. The increases add by ordinary subtraction. Each depends only on the chance that its particular task is live. Divide certainty into a hundred equal cases and each must therefore cost a hundredth of the whole. Reassemble seventeen of them and we have seventeen hundredths. Appendix A gives the general argument.

## 8.4 Lushness

The ticket establishes a rule sometimes introduced as the *grouping axiom*. The breadth of a first result and a subsequent result together equals the breadth of the first plus the breadth within each case weighted by the chance of that case. Here grouping is a conclusion. The observer requirement and the assumptions about finite records are the premises.

In bits the unique answer under these conditions is Shannon entropy. In effective numbers it is what we shall call **[lushness](../web/concept/lushness.md)**. For probabilities p over the distinct histories the two expressions take the following form. [8, 9]

> H = sum of p log₂(1/p) over positive p. L = 2^H.

Return to the gate with eight destinations. Passing it buys three bits. Improving its chance of opening from one quarter to three quarters leaves the uncertainty of the gate unchanged and adds half of three bits to the whole.

## 8.5 What the count forgets

The two depots in Chapter 6 still supply two bits under either convention. Now ask the curator to select a treatment. Correct treatment allows a trial with eight equally likely fresh results. Incorrect treatment kills the seed and ends the trial.

With common labels the total is five bits. With local labels and a fixed guess about the depot, half the samples survive. The total is two plus half of three, or three and a half bits. The advantage of recovery has appeared in the future use of the information.

Change the trial. Suppose the correct treatment produces one certain harvest and the incorrect one a certain failure. Keep the four initial histories distinct throughout. Both profiles can now remain at two bits for ever despite the difference in the number of harvests.

The full description still tells us exactly who was able to grow wheat. A count at every horizon can lose that information at *every* horizon. This is the difficulty we take with us into the argument about value.
