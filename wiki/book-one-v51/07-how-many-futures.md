# Chapter 7: How many futures?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v51/07-how-many-futures.html) · [Book source](../../manuscript/v5.1/chapters/07_Counting.md)

> *Book I v5.1, second draft (14 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; the ethical ordering is a thesis, not a result. Read the [notice for this section](index.md) first.*
>
> **TL;DR**
>
> **A thousand copies of one answer leave exactly one question answered.**
>
> - Counting destinations alone gives an almost impossible alternative as much weight as a routine one.
> - An effective count asks how many equally likely histories would give the same breadth. Its logarithm measures breadth in bits.
> - Several counts fit these requirements. They disagree when the probabilities differ.

Imagine sending a botanist to survey two islands. Each has a thousand trees and ten species. On the first, every species has a hundred representatives. On the second, nine species have one representative apiece.

The report comes back. The islands are equally diverse.

## 7.1 Two islands

There is a good question to which this is the right answer. How many species would a sufficiently diligent botanist find on each island? There is another good question to which the answer sounds absurd. How much variety should we expect to encounter in an afternoon on each island?

A count of species gives each of the last nine trees on the second island extraordinary importance. The death of one reduces diversity by a tenth. The death of five hundred members of the abundant species leaves diversity unchanged.

Now pick a tree uniformly at random and report its species. On the first island we face ten equally likely answers. On the second a person who always gives the same answer can be right 991 times in a thousand.

Ecologists have a useful way of stating the difference. Express the diversity of the actual population as the number of equally abundant species that would give the same diversity. This is an *effective number*. It need not be an integer. There is quite a choice of measures that can be expressed this way. [7]

We want the corresponding number for distinguishable histories. A second expedition to the first island, tasked with identifying each individual tree, would confront a thousand equally likely answers. We must say which differences the count is to retain before we count them.

## 7.2 What a bit buys

How many possibilities are there in a fair draw from eight numbered tickets? Eight. How much must a person learn to identify the winning ticket? With well chosen yes or no questions, precisely three answers will do.

The first question divides the pile in half. The second divides the surviving half in half. The third settles the matter. Double the original pile and we need one more question.

We will express breadth in **bits**. For equally likely alternatives the conversion from effective number to bits is the base two logarithm.

| Effective number | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- |
| Breadth in bits | 0 | 1 | 2 | 3 |

An independent second draw from eight tickets gives sixty-four ordered pairs. In bits the answer is six. Arithmetic that would otherwise involve enormous products can often be done by addition.

One certain history has breadth zero and effective number one. It can include a million years of changing weather, the appearance of life and the composition of the complete works of a very determined novelist. The figure concerns the spread of a law over histories. Every constituent event in a fully determined history can have an elaborate explanation.

Zero effective histories would mean an empty list. There is no probability distribution of total mass one on that list. Even a process that comes to a permanent stop has a history that includes the stop.

## 7.3 Two reasonable counts

One way to compare the islands is to draw a tree, put it back and draw again. How often do we get the same species?

On the first island the chance is one in ten. On the second it is a little over 98 per cent. For equally abundant species the reciprocal of this chance is precisely the number of species. Applying the same rule to the second island gives an effective number of about 1.018. This is the *inverse collision* count.

A second approach gives each result a measure of surprise. A result that occurs once in eight equally likely cases takes three bits to specify. Give a result of probability p the corresponding surprise, log₂(1/p), and take the average surprise of the results actually drawn. Converting back from bits gives about 1.074 effective species on the second island. [7, 8]

The two methods agree about the more diverse island. They can disagree even about the order of two populations. Consider a third island with two species in proportions 97 to 3. Its effective numbers are about 1.062 and 1.144 respectively. Both put it above the second island. Change the proportions to 99 to 1. Now the collision count puts it just above the second island and average surprise puts it below.

The collision calculation is particularly easy to defend. For a curator worried about unwittingly collecting the same thing twice, it answers precisely the right question.

## 7.4 The copy test

Ask a printer to make a thousand copies of the record of a draw. Sample a future of the complete printing works. It contains a thousand sheets giving the same answer.

A second independent run matches the entire bundle exactly when it matches the first sheet. Selecting a particular bundle also takes exactly the information needed to select the first sheet. Both methods pass the copy test.

Now arrange for each sheet to contain the result of its own independent draw. The chance of matching all the sheets becomes the product of the individual chances. The surprise of the bundle is the sum of the surprises on the sheets. Both methods again give the expected answer.

In a real works we may have acquired a great deal of additional variety in the distribution of ink on the paper. If the history includes the ink, include its variation too. The test concerns a copy faithful in every respect being counted.

## 7.5 One question still open

The two methods pass another elementary test. Exchange the signals high and low, the names of the species or the identities of two people receiving equal chances. A change of names can have no effect on either calculation.

This is about as far as an appeal to neutrality among the contents of the future will get us. We could favour the most likely outcome, the chance of a collision or the average surprise without ever looking inside an outcome. Even the decision to calculate breadth solely from a list of probabilities has restricted the competition considerably.

We have a better test available. Suppose I have seen some of the evidence and you have seen everything I have seen and a little more. We both have one particular question left to answer.

Under what circumstances could the extra evidence have left you with *more* to learn?
