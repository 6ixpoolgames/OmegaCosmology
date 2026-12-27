# Chapter 6: The way back

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v51/06-the-way-back.html) · [Book source](../../manuscript/v5.1/chapters/06_Recovery.md)

> *Book I v5.1, second draft (14 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; the ethical ordering is a thesis, not a result. Read the [notice for this section](index.md) first.*
>
> **TL;DR**
>
> **Making a record harder to destroy can make a mistake easier to correct.**
>
> - Learning what was lost, rebuilding a capability and reversing a history are different tasks.
> - A remedy for each possible fault can leave a curator unable to act. The curator must be able to tell which remedy to use, or have one that works across the uncertainty.
> - The same bit can be cheap to read and expensive to undo, or expensive to read and cheap to undo.

A curator receives a shipment from two depots. One puts a white label on spring wheat and a black label on winter wheat. The other does it the other way round.

Both depots have sent a copy of their instructions. Someone has lost the packing list.

## 6.1 Two depots

Let the variety and the depot each be decided by a separate fair draw. The curator sees white. The sample is either spring wheat from the first depot or winter wheat from the second. The odds are even.

| Sample | Depot | Label under local rules | Label under a common rule |
| --- | --- | --- | --- |
| Spring | First | White | White |
| Spring | Second | Black | White |
| Winter | First | Black | Black |
| Winter | Second | White | Black |

There is a perfectly good decoding procedure for each depot. There is no procedure that uses the label alone and always gets the right answer across both. A curator who tosses a coin can do as well on average as either manual.

Put a common convention in place. We still have four equally likely shipments, half the labels are still white and both depots still send both kinds of wheat. The curator can now identify every sample.

This is the smallest useful example of **[robust recovery](../web/concept/robust-recovery.md)**. Specify the range of things that can go wrong, the information available when the repair must be made and the standard the repair has to meet. Find one procedure that meets that standard throughout the range. A procedure can run tests and respond to what they reveal. Its instructions cannot begin by consulting the answer to a question the tests never settle. [6]

## 6.2 Three meanings of recovery

We have recovered the identity of the seed. Suppose we learn that the entire consignment has been cooked in transit.

There are at least three different things the curator might ask for.

The first is an answer. Which variety was in the shipment? A legible label can suffice.

The second is a capability. Can we plant that variety next season? An unlabelled duplicate at the farm might solve this problem even while the curator is still trying to answer the first question. Plant the contents of both bags.

The third is a restoration of the earlier physical condition. Even an excellent replacement for the lost consignment will leave the surplus fuel used to deliver it, the delay and the curator's memory of the incident to be dealt with.

Insisting on complete reversal would make a great deal of successful medicine look futile. Accepting any surviving account of the loss as a repair would give an equally peculiar view of the achievements of a hospital records department.

## 6.3 The false backup

A seed bank maintains a duplicate catalogue at a second site. The catalogue is encrypted. The only key is at the first site.

An inventory records two copies of the catalogue. A safety rule demands that at least one copy survive the closure of a site. The rule is applied correctly and permission is given to close the first site.

Call this *[phantom recoverability](../web/concept/robust-recovery.md)*. An available remedy appears in the model used to authorise the decision. Try to carry it out and an indispensable step is missing. In this case the missing step is opening the surviving copy. In the two-depot example it was identifying the convention.

Two precautions follow immediately. Try the recovery from the condition in which it will be needed. And give the person attempting it only the evidence and equipment that will be available then. A rehearsal in which the designer quietly supplies the missing fact is an excellent way to certify a useless arrangement.

A backup does something particularly interesting to our account of breadth. It can make a record far harder to lose while contributing no fresh uncertainty whatever. To see why it may still be worth paying for, we must follow the record into its uses.

## 6.4 Where is the bit?

Consider a bit copied faithfully into a hundred registers. Any one suffices to read it. To leave no evidence of the bit anywhere in these registers one must reach all one hundred, directly or through something that can affect them. A reset that leaves a copy in the apparatus has merely moved the problem if the apparatus is included in the enquiry.

There is a quantum example with the opposite behaviour. Prepare a superposition of all the registers reading zero and all of them reading one. Put the bit in the relative sign between the two terms. A measurement on any ninety-nine of the hundred has exactly the same statistics for either sign. A suitable joint reading recovers it perfectly.

Yet a phase change at a single register takes one of the two preparations into the other. Given control of which preparation to correct, one local operation suffices to bring it into agreement with its counterpart. The same fixed reversible operation applied indiscriminately to both would preserve their difference. The instruction about which case we have is a resource. Appendix C follows the record of that instruction as well. [5]

The number of places we must reach to learn a fact can therefore bear very little resemblance to the number we must reach to align two alternatives. A price quoted for making a distinction disappear needs to say who knows what and where the comparison will be made afterwards.

## 6.5 The opportunity to correct

A doctor will pay for a diagnostic result that arrives before an operation. The laboratory may be able to supply a much more accurate answer the following day.

One way to see what an error costs is to draw the set of corrections still available at each stage after it occurs. At first we can change the shipping manifest. Then we can recall the truck. Then we can send a second shipment. At last we can wait a year. The error itself may be a mark in the wrong column of a form.

Each correction has a physical price and a chance of success. Some restore the next crop and sacrifice another use of the truck. Some restore only the chance of learning how the first crop failed. These differences belong in the histories under comparison. They are among the reasons a cheap local error can be an expensive way to use up the future.

We will need to decide how much of this structure survives reduction to a number. The two depots supply a useful test. The common convention has solved the curator's problem. So far it has left the number and probabilities of the shipments exactly as they were.
