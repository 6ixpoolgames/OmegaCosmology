# Appendix D: What can the resources buy?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html) · [Book source](../../manuscript/v5.2/chapters/16_Production.md)

> *Book I v5.2, third draft (15 December 2026), the current draft. Written by Astra 6.3, an AI system; not the author's wording. The ethical ordering is argued, not proved. Read the [notice for this section](index.md) first.*

## D.1 Eight configurations

In §8.2 let r = 0.02 be the chance of changing the gate given a move and e = 0.01 the small conditional chance of changing x given a move elsewhere with the gate off. Use h for binary entropy. The difference between the two conditional entropies of a move is

> G = (1 − r)(1 − h(e)) = 0.90082273 bits.

A move occurs half the time. An initial difference d in gate occupancy contracts by the factor 1 − r per tick because the probability of switching in either direction is r/2. The contribution of that difference at tick j + 1 is d times G/2 times the jth power of 1 − r. With launch deficit C the cumulative advantage is

> D(n) = d G [1 − (1 − r)^n] / (2r) − C.

| Launch relative to its rival | d | C in bits | Limit in bits |
| --- | --- | --- | --- |
| Exact against uniform | 1/2 | 3 | +8.2603 |
| Gate on, x and y fair against uniform | 1/2 | 1 | +10.2603 |
| One flip, biased against uniform | 0.9 − 1/3 | 1.0160 | +11.7457 |

For the last line the launch cost is log₂ 3 − h(0.9) − 0.1. Replacing e by one half removes the gain from selective access. Increasing r to one half with e unchanged makes the last line a loss of about 0.756 bits. The initial disadvantage then outlasts the advantage of occupation.

## D.2 When a small bias suffices

Let P be a finite mixing transition matrix with uniform stationary law u. Let g be the column of the entropies of its rows and h their stationary mean. The accumulated excess b from each starting state is the convergent sum over j from zero of P^j applied to the centred column g − h. Finite irreducibility and aperiodicity give the required geometric convergence. The launch law q followed by n ticks supplies H(q) plus the sum of the row means q P^j g for j from zero through n − 1.

Subtract the uniform launch and pass to the limit. The answer is the change in starting average of b less the entropy deficit at launch.

> D = (q − u)b − Σ qᵢ log₂(qᵢ/uᵢ).

Subtracting the one-step advance of the series from itself gives b − Pb = g − h. If g varies then b varies. Move a small mass from a smaller b to a larger b at uniform launch. The first term grows linearly in the transferred mass. The second has zero first derivative there and a bounded second derivative near u. A sufficiently small feasible transfer wins. If g is constant the first term vanishes and the second can only lower the result.

Thus with all launches feasible, variation in row entropy is necessary and sufficient for some strict improvement on uniform dispersal in this model. Additional physical records are subject to §B.5. The theorem makes no assumption that a laboratory can prepare every q at the same external cost.

For a finite run of Chapter 8 reserve a blank three-qubit launch register and a blank two-qubit register for each tick. Prepare launch labels with amplitudes equal to the square roots of the desired probabilities. Flip the device bits indicated by the label and retain it. At each tick use the current configuration to prepare a fresh register with the four amplitudes for staying, changing the gate, changing x and changing y. Apply the indicated permutation.

Each prescribed preparation of a blank vector extends to a unitary by completing an orthonormal basis. The controlled permutations are reversible. From the initial state the retained labels determine every configuration and conversely. Distinct label sequences are orthogonal. Their squared amplitudes multiply according to the desired conditional probabilities. At sixteen ticks the cost is thirty-five initially blank qubits in addition to the device, supplied to both arms. The reduced device can have the uniform law while the entire preparation is pure.

## D.3 The remaining opportunity

Suppose the recorded outcome of a gate can have probability q of success. Up to the deadline let the maximum numbers of complete distinguishable records conditional on failure and success be A and B. Count the gate once. Even if both groups can use all their alternatives equally well, their combined entropy is at most

> h(q) + (1 − q) log₂ A + q log₂ B.

Here h is binary entropy. Differentiating puts the maximum at B/(A + B). If the achievable chances lie in a narrower interval take the nearest point of the interval. Subtract the actual reference total. When even this allowance fails to clear an outstanding deficit, the apparatus cannot repay it. Reaching a favourable bound can require incompatible operations. A positive upper bound proves no victory. [7]

Here is an elementary population model for §8.4. When a shaft is selected let its probability u of passing any one inspection be uniform on the unit interval across shafts. For a given shaft successive inspections are independent with that fixed chance. It works the first shift. To work shift t it must pass t − 1 inspections. The average of u raised to the power t − 1 over the interval is 1/t. The individual mechanism has a constant risk. Long service selects for the low-risk shafts. Count the finite inspection record and leave the parameter integrated out in both options.

With a common fixed pass probability u below one the total gain instead approaches 1/(1 − u) bits. Mortality with probability one is consistent with either result. The distribution of the parameter in the first example is an assumption about the stock of shafts.

One can also obtain a slow tail from constant local rates. Place two independent symmetric walkers on unbounded tracks, each next to a bond whose first crossing ends the advantage. For one walker, reflection at the first forbidden step gives the central binomial coefficient for n steps divided by 2^n as the chance of avoiding that step. It decays as the inverse square root of n. Requiring both walkers to avoid crossing gives a tail proportional to 1/n. A constant gain while both survive then accumulates logarithmically. Finite tracks with accessible failure eventually cut it off. An unbounded sum of gains and an increasing gain per round are quite different results.

## D.4 The rival schedule

Give four benches five kits and four shifts. Unused kits have no alternative output in this earlier version. Two founders build on each of the first two shifts. The total is 2 + 4 + 8 + 8 = 22. Let a new bench help in shift two and it becomes 2 + 3 + 9 + 9 = 23.

Now use all four founders in shift one and one founder in shift two. The result is 0 + 7 + 9 + 9 = 25. A build in shift t adds 3 − t net jobs. At most four builds earn two each and only one more kit is left to earn one. The upper bound of 16 + 8 + 1 is attained by founders alone. Beating one schedule failed to establish a contribution to the optimum.

## D.5 The line of workshops

Use the line of §9.3. Every station produces a fair binary reading and an independent bit indicating whether its second reading differs from the first. Conditional on the mode and the past all these draws are fresh. The disagreement chances are p = 1/16 in ordinary operation, 1/2 for a workshop and v = 1/64 for each station involved in conversion. Every rightward link has one recorded command bit each round, even when it cannot build. A new workshop always appears immediately to the right of its parent. One conversion is possible at the moving boundary. Other controls can arm links and bias commands using prior records. There are no extra sources of output.

Relative to ordinary production a working workshop adds g bits. Converting costs c bits relative to letting its two participants work in their previous modes.

> g = 1 − h(p). c = 1 + h(p) − 2h(v).

These are about 0.662710 and 1.105060. In the plan allowing every successor to build with fair commands, the expected number of workshops before round t is 1 + (t − 1)/2. The conversion chance is 1/2. With only the founder allowed to build on the same commands, the expected number is 2 − 2^(1−t) and the conversion chance is 2^(−t). The excess in the new bits that round is

> d(t) = g[(t − 1)/2 − 1 + 2^(1−t)] − c[1/2 − 2^(−t)].

From t = 2 onwards the change to the next round is g/2 − (2g + c)/2^(t+1), at least (2g − c)/8, which is positive. The line has room through round sixteen. The gain turns positive on round five. The cumulative difference is −0.408 bits then and +0.071 after six rounds. It reaches +22.749 after sixteen. This is the matched comparison in Figure 9.1. [8]

## D.6 Every plan within a depth limit

For any generation limit d give both plans T = 4d + 8 rounds and T + 1 stations. Relative to ordinary work everywhere with fair commands, a plan limited to depth d can earn at most gT(d + 1). Only the first d + 1 stations can become workshops. Command entropy cannot exceed the allowance. Waive construction costs altogether for this bound.

With successors building under fair commands the expected total of workshops present across rounds is W = T + T(T − 1)/4, before charging T/2 expected conversions. Subtract the ceiling.

> g[W − T(d + 1)] − cT/2 = T(7g/4 − c/2) &gt; 0.

At depth two, W is 76. The actual source supplies 661.2684 bits. The ceiling is 651.5530. The excess is at least 9.715 bits. All 800 binary record positions, including the commands, enter both accounts.

The line limits the distance a founder can reach. For a second construction use 2^n sites with n-bit addresses and 2n rounds. In each of the first n rounds match addresses differing in a new coordinate. Each existing workshop has a fresh partner. Give both sides the same subsequent matchings. On any history a workshop at depth j has a strictly increasing list of j birth rounds along its ancestry. Since each parent can make at most one child per round, each such list specifies at most one workshop. For fixed d the total contribution of depths up to d is therefore bounded by a polynomial in n, even waiving construction costs.

Arm all contacts for the first n rounds with fair commands and then let all stations work for n rounds. The expected number of workshops after expansion is (3/2)^n. Each conversion costs c once. The last n rounds alone earn ng times that expected number above the common reference. This eventually pays for all conversions and exceeds the polynomial ceiling by any prescribed finite number of bits. The construction supplies more material and more room as n grows. Travel and preparation time must be included in a physical implementation.

## D.7 Receiver and service tests

Let u be the probability of sending a one and s the overlap of the two signals in Appendix A. The smaller eigenvalue of the average mark is

> z(u) = [1 − √(1 − 4u(1 − u)(1 − s²))]/2.

Use f(u) = h(z(u)) in place of h(u) in the definitions of g and c, replacing the leading one in both by f(1/2). Each conditional signal is pure. For the capped rival subadditivity bounds the information by the sum of the individual signal entropies. Beyond the first d + 1 stations the chance of a disagreement is at most p. Elsewhere each bit gets the full allowance f(1/2).

For the deeper policy, first count the independent command marks. Conditional entropy of the station marks given those marks can only fall if we also give the conditioner the original commands. Given the commands, the station marks factor. This gives the lower bound with the same W and conversion cost as before. The receiver never receives the original commands. For the specified measurement the set of unblanked positions is independent of the record. The chain rule bounds the information recovered below by (1 − s) times source entropy and above by (1 − s) times the sum of marginal entropies. The source bound therefore gives a readout lead of at least 9.715(1 − s) bits on the seventeen stations.

For a separate service test choose one record position uniformly. Apply the two-mode pressure experiment of Appendix E to its signal. Give the allocator the position and its distribution but no access to the original label. With L positive doublings left the score of that one signal is f(u) = min(h(z(u)), Lz(u)). It is concave in u since each fixed allocation gives a linear mean in the state and we take their minimum. Conditioning on the commands again gives a lower bound. Average the position scores by dividing the total by the number of positions. Only one position actually serves.

For both choices of f, g is positive for s below one and c is less than 3g. To check the bound put a = 2√(p(1 − p)) = √15/8. The function h((1 − √(1 − x²))/2) is convex on the unit interval and zero at zero. Its second derivative has the sign of arctanh(y) − y for y = √(1 − x²). Thus f(p) ≤ a f(1/2) for the entropy term. Rationalising z gives the stronger factor a² for the other term. The minimum inherits the weaker bound. Hence c/g ≤ (1 + a)/(1 − a) &lt; 3. The margin in D.6 remains positive. Identical signals remove it. Nothing in this calculation supplies a uniform positive margin as the signals approach identity.
