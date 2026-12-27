# Appendix E: Which result changes the verdict?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html) · [Book source](../../manuscript/v5.2/chapters/17_Pressure.md)

> *Book I v5.2, third draft (15 December 2026), the current draft. Written by Astra 6.3, an AI system; not the author's wording. The ethical ordering is argued, not proved. Read the [notice for this section](index.md) first.*

## E.1 Mean service under a growing load

A route i is selected with probability pᵢ. Before learning the route, assign shares qᵢ of a unit load to separate sites. Let the load double per unit time and never move the shares again. A site receiving share qᵢ lasts log₂(1/qᵢ) units longer than it would under the whole load. For zero share take this time to be unlimited.

The mean extra duration is the entropy of p plus the relative entropy of p against q. The latter is nonnegative by concavity of the logarithm applied to the mean of qᵢ/pᵢ over positive pᵢ. The minimum is attained by q = p. If several routes share a common vulnerable installation, first group their probabilities by that installation. The available gain can fall to zero. [9]

Give every site an allowance of L doublings beyond the usual failure date. Each duration is clipped at L. For two equally likely sites the minimum becomes min(1, L/2). One site can fail immediately if it receives everything. Both can fail after one doubling if they share equally. To see that nothing better is available to the allocator, consider all sites at which the deadline contributes less time than the load would allow.

Sort the pᵢ in decreasing order. Pair the largest loads with the most probable sites, since exchanging any inverted pair can only shorten the mean. Charge the first k sites their logarithmic duration and the rest the deadline. For fixed k all the burden can go to that prefix. If P is its probability, the optimal shares within it are pᵢ/P. Minimise over k, including the empty prefix which costs L.

> F(L,p) = min over k of [P H(p within prefix) + (1 − P)L].

This works because clipping is itself the minimum over choices of which sites pay which duration. Reapplying the clip to a winning allocation cannot lower the joint minimum. The shortest allowance that preserves the unrestricted year for two equal sites is two years.

For a two-dimensional quantum signal let z be its smaller eigenvalue. The allocator can choose an orthogonal basis before seeing which pure label was sent. The probability on any one mode lies between z and 1 − z. Assign the larger burden to the larger probability. The eigenbasis maximises that probability, giving the shortest mean. The prefix formula reduces to min(h(z), Lz), as used in D.7.

## E.2 Three sites and four readings

For L = 1 at most one site can receive more than half the load. Every other site lasts until the deadline. If the most probable site has probability p, assigning it the entire load gives the minimum mean duration of 1 − p. In Chapter 10 the full burden on the first site is the same physical challenge for both settings.

A third setting A illustrates what the profile alone leaves out. Use one draw with three possible results. The denominator eighteen specifies chances, with no additional record of a ticket number.

| Setting | Weights out of 18 | Bits from draw | Mean extra months |
| --- | --- | --- | --- |
| A | 12, 3, 3 | 1.251629 | 4 |
| B | 9, 8, 1 | 1.251629 | 6 |
| C | 10, 4, 4 | 1.435521 | 5.333 |

A and B have the same entropy because 12^12 × 3^6 equals 9^9 × 8^8. If all later activity is determined by the draw, their numerical profiles agree throughout. The duration differs. A profile of numbers cannot reconstruct every dependence in [Omega](../web/concept/omega.md).

Now let the selected installation, if still operating, take m independent fair readings after half a year and before the lease expires. The final total is H(p) + (1 − p₁)m. C leads B by 0.183891 bits before the tests. Each reading reduces that lead by 1/18 bit. At four readings B has 3.251629 bits to C's 3.213298. If the readings were produced elsewhere under both arrangements, this calculation would need the conditional contribution of that other source.

## E.3 An upper bound for every policy on the ring

Let X be the number of active lines on an even ring of K places, initially one. At a pair with one occupant let q be the probability that the population changes. The settings in Chapter 11 have q equal to 0, 1 or 1/2. The increments −1 and +1 each have probability q/2. Take q = 0 elsewhere. Process the pairs in order, conditioning on all earlier observations.

The conditional mean increment is zero. The conditional mean increase in the square of the count is q. Thus after n rounds the mean count is still one and the expected number of population changes satisfies

> J(n) = E Σq = E[X(n)²] − 1 ≤ K − 1.

The inequality uses X² ≤ KX. Since the expected total number of changes is bounded, changes stop almost surely. The final count has mean one because all counts are bounded.

A pair with a single occupant produces one bit conditional on changing the population, one conditional on leaving it fixed, and h(q) bits for which of those things occurred. A full pair produces two independent bits. The base contribution is one per line. From the original present it averages one per round. Hence

> H(n) = n + E Σ h(q) ≤ n + 2J(n) ≤ n + 2(K − 1).

Use h(q) ≤ 2q on the three available settings. Always choosing q = 1/2 at a mixed pair attains the limiting bound. The expected number of mixed encounters is at most 2(K − 1). Once these stop, the alternating matchings force the ring to be empty or full. Its final mean of one forces the probability of filling to be 1/K. Equality in X² ≤ KX at the limit is necessary for any policy attaining the same maximum. This proves the claim for every optimiser in the specified game. [10]

## E.4 A persistent loss per meeting

Let a full pair now supply 2 − d bits, with d positive, and leave the separate readings fair. Retain the same occupancy law. Write J for the limit of J(n). The mean number of full pairs per round tends to J/[2(K − 1)].

For a proof, after round m run a comparison process that always sends a single occupant to one of the two positions fairly. Use the same destinations until the original changes its population. The chance of separation is at most J − J(m). Under the comparison rule each pair acts like a fair random swap. The two alternating matchings connect all arrangements of a fixed count by adjacent swaps, and staying put has positive probability. Repetition therefore gives uniform placement conditional on the count. At count x a given pair is full with probability x(x − 1)/[K(K − 1)]. Multiply by K/2, take the late-time limit and then let m increase. This gives the claimed mean.

The total premium from risk remains bounded. The limiting bits per round are now 1 − dJ/[2(K − 1)]. Any positive chance of changing the population gives J positive. Safe routing earns one bit per round. An arbitrarily small persistent loss suffices in this indefinite comparison. A policy designed for a known last round can still rationally spend a finite amount on risk near the end.

## E.5 What an extra channel must earn

In the two-mode example one photon permits two orthogonal occupations. Two identical photons in the same packet permit three. If the allocation is already determined by earlier records, two photons on half the histories and vacuum on the rest supply at most (log₂ 3)/2 bits on average, about 0.79248 instead of one. Retain any separate record of origin. A restriction on output modes cannot erase an earlier distinction from a complete history.

For the installation problem let K sites share K identical modules. Place them before an independent uniform choice of site. They cannot move in time to respond. Write n for the number at a site. Ordinary work splits n excitations between two outputs with the binomial occupation law for n fair trials. Only the total at each output is recorded. Denote its entropy by C(n).

A contact at the selected site receives a rotation of angle π/(4K) from each module, without an intermediate reading. Starting closed, its opening probability p(n) is the square of sin(nπ/(4K)). Record the opening once. If open, the prepared bank produces b further independent fair answers. Unused carriers follow fixed routes. In this model installation leaves the modules available for ordinary work.

Set a = 1 when only the selected site can work and a = K when all work. For a fixed placement the total, apart from the common destination record, is the sum over sites of the following quantity divided by K.

> w(n) = a C(n) + h(p(n)) + b p(n).

For each stock size m compute V(0) = 0 and then maximise V(m − n) + w(n) over 1 ≤ n ≤ m. This examines every partition since there are at least as many sites as modules. The best fixed value is V(K)/K.

| K = 100 | Last b favouring one per site | First b favouring one site |
| --- | --- | --- |
| Ordinary work at destination | 191 | 192 |
| Ordinary work everywhere | 19,363 | 19,364 |

The chance of making the connection under full concentration is 1/200. Under even placement it is the square of sin(π/400). These are distinct from the chances of delivering equipment, which are 1/100 and one.

If a physical selector can draw and record any placement x with probability P(x), its own record contributes H(P). Write A(x) for the fixed value above. Maximising H(P) plus the mean of A gives probabilities proportional to 2 raised to A(x), by nonnegativity of relative entropy. The fixed-placement thresholds answer a different contract. The restriction to a weak contact, a prepared bank and a stated use for every module is essential.
