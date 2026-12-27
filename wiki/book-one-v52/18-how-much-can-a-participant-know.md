# Appendix F: How much can a participant know?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v52/18-how-much-can-a-participant-know.html) · [Book source](../../manuscript/v5.2/chapters/18_Correction.md)

> *Book I v5.2, third draft (15 December 2026), the current draft. Written by Astra 6.3, an AI system; not the author's wording. The ethical ordering is argued, not proved. Read the [notice for this section](index.md) first.*

## F.1 A comparison from inside the field

A participant observes X. The rest of the record is Z. At a fixed horizon let the difference in bits on X between two courses be d. The complete difference is

> d + H(Z given X, first course) − H(Z given X, second course).

The conditioning uses each course's own probabilities. A large exterior can cancel. A single conditional bit can decide the comparison. If the second conditional term exceeds the first by at most r and d &gt; r, the first course wins. For an indefinite comparison we need the resulting lower bound to stay strictly positive in the limit.

Here is a pair of districts in which the records available to the school cannot decide. The school can release a place or retain it. Release gives a fixed local result. Retention lets the school run one new fair test. In district one that is the whole difference. In district two the rejected applicant uses a place elsewhere and displaces a course with two independent fair tests. The course would have run under release. Hold all other conditional contributions equal within each district.

| Retain less release | School sees | Rest given school | Complete |
| --- | --- | --- | --- |
| First district | +1 | 0 | +1 |
| Second district | +1 | −2 | −1 |

The decision maker knows the local law under either action. Choosing the same action in both districts sacrifices a bit somewhere. A policy retaining with chance p under the same independent recorded selector in both has regret at least max(p, 1 − p) relative to a participant able to use the same selector and act on district information. The selector record cancels under that stipulation. Counting a lottery only on the uninformed side would change the question.

A report about the district can remove the error. Its own acquisition and whatever the reporting delay rules out must enter a new comparison. The conclusion concerns the limits of the observations. No claim about who ought to govern the school follows from the table alone.

## F.2 Two standards of success

Start with two suppliers, one holding each of two standards. A change in the location of the preferred crop changes the action. A change in the standard changes which crop is saved. This is the operational distinction between revising a means and revising an end in this example.

The four possible orders of two successors are AA, AB, BA and BB. Each order is a physical delivery. For as long as the standards differ, AB and BA preserve both. Giving equal probability to all four maximises history entropy and halves the probability that both remain. A policy retaining both with certainty can make one fair choice between AB and BA. It gives up one bit each generation.

Once the suppliers agree, they can still receive different orders. The activity of the selected workshop leaves a distinct record and can affect its other work. If all physical consequences of the choice of supplier disappear on agreement, the four-way count disappears too. If new designs can be written from scratch, agreement can cease to be permanent. Both restrictions are needed for the result in Chapter 12. [11]

## F.3 One more workshop each generation

Take n(t) = t + 2 workshops in generation t. Each new workshop receives its standard from one working supplier in the preceding generation. Every supplier can fill all its orders. Each order can be sent to any of the n(t − 1) suppliers. The highest possible number of fresh bits in generation t is therefore

> n(t) log₂ n(t − 1).

Independent uniform orders attain this bound conditional on every past. The same policy maximises every prefix, even against programmes that can coordinate their orders. Each finite comparison supplies the same sites and records to both programmes. An indefinite run requires continuing supplies.

Follow the ancestry of all workshops at date T backwards. When k descendants choose uniformly among n possible parents the expected number of distinct parents is n[1 − (1 − 1/n)^k]. This follows by summing the chances of receiving an order. Conditional on how many ancestors we have traced, their own earlier orders are still independent and uniform.

Put y = k − 1. The expected number of parents less one is the sum of (1 − 1/n)^i for i from one to y. This sum is at most the integral of exp(−z/n) from zero to y, which is at most y/(1 + y/(2n)). The last inequality follows by differentiation. The rational upper bound is concave.

Write b(j) for the expected number of distinct ancestors in generation j less one. Averaging the bound gives

> 1/b(j) ≥ 1/b(j + 1) + 1/[2n(j)].

If a b vanishes there is already only one ancestor. Otherwise the harmonic sum diverges as T grows. At the founders b(0) is exactly the probability that both standards survived. It tends to zero. Since the loss is permanent, agreement eventually occurs with probability one.

## F.4 What would pay for disagreement?

There is a surprisingly inexpensive way to protect both standards. If a fraction x of the current generation holds one of them, write v(x) = x(1 − x). Under independent uniform orders the expected value of v at the next fraction y is (1 − 1/n)v(x), where n is the number of successors. This follows from the variance of a binomial proportion.

Multiply the ordinary probability of each complete order by

> v(y) / [(1 − 1/n)v(x)].

The new probabilities sum to one. They give zero weight to the loss of either standard. Use them at every generation. On any history the ratios multiply and the intermediate v terms cancel. Since the initial v is 1/4 and no later value is larger, the probability ratio through T is at most (T + 2)/2. Its mean logarithm under the new law is the entropy lost against uniform orders. The cost is at most log₂((T + 2)/2) bits.

Now suppose the coexistence of both designs enables extra work worth a fixed positive number of fresh bits each generation, net of the uses forgone. Under protection this contribution grows linearly. Under uniform orders the probability of earning it tends to zero, so its cumulative mean divided by T tends to zero. The protected policy eventually wins that comparison. With only two workshops the cost of protection was linear too. The growth of the population changed the price.

This last argument compares two particular policies. It gives no automatic premium to disagreement, plurality or correction. Each can matter through what it allows the participants to discover and do.
