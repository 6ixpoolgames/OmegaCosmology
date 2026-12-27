# Appendix B: Worked comparisons

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v51/17-worked-comparisons.html) · [Book source](../../manuscript/v5.1/chapters/17_Comparisons.md)

> *Book I v5.1, second draft (14 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; the ethical ordering is a thesis, not a result. Read the [notice for this section](index.md) first.*

## B.1 The workshop and its lease

With a deterministic end at shift t, the two totals in bits are 2t and 3 times the greater of zero and t − 4. Their difference, replacement less original, is −8 at four, −4 at eight, zero at twelve, +4 at sixteen and +12 at twenty-four. Identical additional conditional contributions after closure preserve this difference.

Suppose instead an independent fair draw fixes closure at eight or sixteen, and the closure is recorded. Each option acquires one bit for the draw. The old workshop supplies a further average of (16 + 32)/2 = 24 bits. The new one supplies (12 + 36)/2 = 24. Both totals are 25. If relocation changes the chance of closure the same draw can no longer be taken for granted.

## B.2 Failure without a gradual loss of output

Here is an elementary population model for §9.4. When a shaft is selected let its probability u of passing any one inspection be uniform on the unit interval across shafts. For a given shaft successive inspections are independent with that fixed chance. It works the first shift. To work shift t it must pass t − 1 inspections. The average of u raised to the power t − 1 over the interval is 1/t. The individual mechanism has a constant risk. Long service selects for the low-risk shafts. Count the finite inspection record and leave the parameter integrated out in both options.

With a common fixed pass probability u below one the total gain instead approaches 1/(1 − u) bits. Mortality with probability one is consistent with either result. The distribution of the parameter in the first example is an assumption about the stock of shafts.

A separate construction obtains the slow tail from motion at constant local rates. Put two independent symmetric walkers next to marked bonds on unbounded tracks. End the influence of the initial gate setting at the first crossing by either walker. For one walker the probability of avoiding a crossing through n discrete jumps is the binomial coefficient for choosing the integer part of n/2 from n, divided by 2^n. Reflect the part of a path after its first visit to the forbidden neighbour. Subtracting these paths from the unrestricted paths to each allowed endpoint leaves a sum of adjacent differences of binomial coefficients, which telescopes to the central one.

The single survival probability therefore falls in proportion to the inverse square root of n. Two independent survival requirements multiply to give order 1/n. With independent Poisson jump clocks of constant positive rate the same orders hold in elapsed time, by concentration of the jump counts around their means. A constant additional rate until first contact gives logarithmic accumulated gain. In the reversible gate model contact randomises the gate, so the influence disappears even though the gate can open again. Finite rings eventually cut off this growth. [10]

## B.3 Eight configurations

In §10.3 let r = 0.02 be the chance of changing the gate given a move and e = 0.01 the small conditional chance of changing x given a move elsewhere with the gate off. Use h for binary entropy. The difference between the two conditional entropies of a move is

> G = (1 − r)(1 − h(e)) = 0.90082273 bits.

A move occurs half the time. An initial difference d in gate occupancy contracts by the factor 1 − r per tick because the probability of switching in either direction is r/2. The contribution of that difference at tick j + 1 is d times G/2 times the jth power of 1 − r. With launch deficit C the cumulative advantage is

> D(n) = d G [1 − (1 − r)^n] / (2r) − C.

| Launch relative to its rival | d | C in bits | Limit in bits |
| --- | --- | --- | --- |
| Exact against uniform | 1/2 | 3 | +8.2603 |
| Gate on, x and y fair against uniform | 1/2 | 1 | +10.2603 |
| One flip, biased against uniform | 0.9 − 1/3 | 1.0160 | +11.7457 |

For the last line the launch cost is log₂ 3 − h(0.9) − 0.1. Replacing e by one half removes the gain from selective access. Increasing r to one half with e unchanged makes the last line a loss of about 0.756 bits. The initial disadvantage then outlasts the advantage of occupation.

## B.4 When a small bias suffices

Let P be a finite mixing transition matrix with uniform stationary law u. Let g be the column of the entropies of its rows and h their stationary mean. The accumulated excess b from each starting state is the convergent sum over j from zero of P^j applied to the centred column g − h. Finite irreducibility and aperiodicity give the required geometric convergence. The launch law q followed by n ticks supplies H(q) plus the sum of the row means q P^j g for j from zero through n − 1.

Subtract the uniform launch and pass to the limit. The answer is the change in starting average of b less the entropy deficit at launch.

> D = (q − u)b − Σ qᵢ log₂(qᵢ/uᵢ).

Subtracting the one-step advance of the series from itself gives b − Pb = g − h. If g varies then b varies. Move a small mass from a smaller b to a larger b at uniform launch. The first term grows linearly in the transferred mass. The second has zero first derivative there and a bounded second derivative near u. A sufficiently small feasible transfer wins. If g is constant the first term vanishes and the second can only lower the result.

Thus with all launches feasible, variation in row entropy is necessary and sufficient for some strict improvement on uniform dispersal in this model. Additional physical records are subject to §A.5. The theorem makes no assumption that a laboratory can prepare every q at the same external cost.

## B.5 Which bench did the building?

Each entry gives the total through the corresponding shift. The construction policy in §12.2 uses five kits. Restricting construction to the original pair uses four.

| Policy | First | Second | Third | Fourth |
| --- | --- | --- | --- | --- |
| Work only | 4 | 8 | 12 | 16 |
| Original pair builds | 2 | 6 | 14 | 22 |
| New bench builds too | 2 | 5 | 14 | 23 |

At the fourth shift an alternative use of the last kit supplying more than one additional independent bit would reverse the order of the last two rows. Releasing both policies from the four-shift deadline also changes the comparison.

## B.6 Two numerical experiments

In the November experiments the law at each observation interval was represented by a transition matrix. Average its row entropies using the current state distribution, advance that distribution and repeat. The reported totals count the joint history of the sampled states. A change undone between observations can be entirely invisible. [12]

The first table is for elapsed time 4,096 and spacing 0.25. AA is the favoured pair, AB its competitor. The two removals disable assistance in construction and the subsequent resource capture. Positive entries favour AA.

| Supply | Links | AA less idle | AA less AB |
| --- | --- | --- | --- |
| Maintained | Present | +119.68 | +108.29 |
| Maintained | Removed | +58.02 | −94.94 |
| Short | Present | +97.39 | +61.35 |
| Short | Removed | +180.54 | −38.15 |

Divide each total by its positive expected sampled event count to obtain bits per expected event. Holding the idle figure per event fixed, the extra event count in the third row accounts for +117.82 bits against idle. The changed figure per event applied to the AA count accounts for −20.42. The hundredth of a bit difference in the sum is rounding. This decomposition depends on the reference used. The intervention on the links tests a causal claim that the arithmetic alone cannot.

The second experiment uses a 1,152-state model. An internal restraint and an external monitor produce the same observed conduct in the first family of comparisons. While the monitor responds to attempts it is unavailable for other work. Vary the rate k of that work. Entries give internal restraint less monitoring in bits at observation 1,000.

| k | Spacing 0.5 | Spacing 1.0 |
| --- | --- | --- |
| 0 | −19.70 | −14.48 |
| 0.03 | −14.00 | −9.76 |
| 0.10 | −4.68 | −2.88 |
| 0.30 | +11.71 | +6.95 |
| 1.00 | +34.88 | +16.55 |

The sign changes between the two tested rates 0.10 and 0.30 in both columns. The columns end at different physical times. The experiment isolates an opportunity cost of monitoring. Its observations contain no measure of anyone's experience of consent or compulsion.
