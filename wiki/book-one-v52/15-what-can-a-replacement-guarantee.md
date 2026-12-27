# Appendix C: What can a replacement guarantee?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v52/15-what-can-a-replacement-guarantee.html) · [Book source](../../manuscript/v5.2/chapters/15_Delivery.md)

> *Book I v5.2, third draft (15 December 2026), the current draft. Written by Astra 6.3, an AI system; not the author's wording. The ethical ordering is argued, not proved. Read the [notice for this section](index.md) first.*

## C.1 A calendar of fair draws

Write a(t) for the number of independent fair binary answers that have arrived by date t and b(t) for the number owed. Count the empty prefix at date zero. A reserve of r independent answers suffices exactly when r + a(t) is at least b(t) on every date. There must be enough strings to fill the order by then. Conversely, store the answers and issue each once.

> Least reserve = max over t of [b(t) − a(t)].
>
> Stock left at T, less the advance = a(T) − b(T).

With a(t) = 3 max(0, t − 4) and b(t) = 2t, the largest shortfall is eight at t = 4. The balance at t = 24 is twelve.

## C.2 A contract for arbitrary finite signals

Let X be a finite supply of signals and Y a promised sequence on the same finite calendar of T dates. Either can have dependencies across time. H(X,t) denotes the entropy of the supply through t. Put

> D = max over 0 ≤ t ≤ T of [H(Y,t) − H(X,t)].

Take n independent copies of each law. A converter sees the supply only as it arrives. It can use memory, deterministic calculation and binary draws whose conditional probabilities it can set exactly. It has enough time for the conversion. The delivered joint law must be exact, with all deadlines met. Minimise the expected number C(n) of extra draws. Each draw costs one operation even if the odds are very unequal. [12]

Let V(X,t) be the variance of the surprise of the prefix of X, calculated on its positive support. Let K be the sum of two quantities, one for each process. For each, sum its prefix variances over dates and take the square root. Then

> nD ≤ C(n) ≤ nD + K√n + 2T.

For the lower bound, the input prefixes supply nH(X,t) bits. Each further binary operation contributes at most one bit conditional on all that came before it. Decisions to continue or stop are fixed by the available answers. Padding the unused branches of the decision tree with deterministic steps counts the information in stopping too. The promised prefixes require nH(Y,t) bits. Take the largest deficit.

## C.3 A construction meeting every deadline

Treat the whole batch as a single supply and a single order. At a given date group cases by the prefix already delivered. Within each group use an interval whose length equals the probability of that prefix. Partition the interval twice.

The first partition has one piece for each supply prefix available now. Its length is the joint probability of that supply prefix and the deliveries already made. We can calculate it from the preceding joint law and the next conditional probabilities of the supply. The second partition has one piece for each possible extension of the delivered prefix, with length equal to its required probability including the prefix.

Choose any fixed ordering in each partition. For an input piece of length u meeting an output piece of length v over a length w, issue that extension with probability w/u. The overlaps sum to the right mass on both sides. This rule uses no future input. The intervals are arithmetic devices. We have yet to pay for every actual draw.

On the realised history let a and b be the surprises of the current supply and delivery prefixes. Let d be the conditional surprise of the delivery prefix given the supply prefix under this construction. Write d′ for its value one date earlier. It starts at zero. The next supply is independent of earlier conversion decisions given its own past, so u has surprise a + d′. The surprise of v is b. The joint mass is w. Subtraction gives

> d = max(d′, b − a) + g, g = log₂(min(u,v)/w).

Charge each nonempty overlap the smaller length to whichever interval ends first. If the endpoints coincide choose either. Each interval can be charged only once, by at most its own length. Over all groups the two partitions have total length two. The mean of 2^g is therefore at most two, so the mean of g is at most one. Iteration bounds the expected final d by the expected largest realised deficit plus T.

For a row of probabilities p, assign each positive answer a binary word of length log₂(1/p) rounded up. The sum of two raised to the negatives of these lengths is at most one. Place the corresponding intervals, largest first, side by side starting at zero. Their binary addresses give words none of which begins with another complete word. At each fork set the odds according to the total remaining probabilities on either side.

An answer then takes at most one operation beyond its surprise. The row surprise is log₂(u/w) = d − d′, so over all dates the cost is at most the final d plus T. For n independent orders each prefix surprise has variance n times its single-order variance. The largest absolute deviation across dates is bounded by the square root of the sum of squared deviations. Taking expectations on both sides of the conversion bounds the expected largest deficit by nD + K√n. This proves the claim.

## C.4 Repayment

Advance r fair bits per copy before the first deadline and ask for s fair bits per copy at the end, independent of the entire delivery. Round batch totals down to whole bits. Write Δ = H(X,T) − H(Y,T). The advance shifts the supply surprise by a constant. The final payment shifts the last demand by a constant. Apply the preceding bound and divide by n. The limiting rate of extra draws beyond the advance is

> max(0, D − r, s − r − Δ).

Choose r = D and s = D + Δ. No greater net return than Δ is possible without a positive rate of outside supply. A real physical comparison must include the implementation of these switches, their time and their storage. The operation count alone cannot certify a net gain for the entire installation.

## C.5 When the next request depends on the answer

In Chapter 7 let J count matches among n tests booked in advance. J is binomial with n trials and probability one half. Deliver the first answers directly. Pool the second morning's n draws and buy max(0, 2J − n) more. The mean shortfall is at most √n/2 by symmetry and the variance of 2J − n. Per specimen this tends to zero. With requests selected to match, J = n. The extra cost is exactly n and the entropy deficit proves necessity.

In the more general contract a request can change the supply itself. Work backwards from each deadline. At each public history take the largest, over the permitted requests, of the reply entropy less the fresh private supply entropy plus the mean remaining requirement after that reply. Deduct the independent supply available by the deadline and take the largest positive shortfall. This is the corresponding rate under the finite independent supply conditions of the technical treatment in working note 53. Its uniform construction for coordinated enquiries lies beyond the passive proof above.

The scope of the promise is part of the result. A field measurement, a delivery of water and a message describing the delivery can have the same distribution and answer three quite different contracts.
