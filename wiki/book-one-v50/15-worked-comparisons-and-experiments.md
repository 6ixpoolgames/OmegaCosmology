# Worked comparisons and experiments

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v50/15-worked-comparisons-and-experiments.html) · [Book source](../../manuscript/v5.0-d1/chapters/15_Comparisons.md)

> *Book I v5.0, first draft (13 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; an editorial first draft with the publication review outstanding. Read the [notice for this section](index.md) first.*

The first two comparisons can be reproduced from the specifications below with a calculator. The remaining results record two finite-model experiments from the [Omega](../web/concept/omega.md) research programme. The names given to the model options identify physical rules. They carry no assignment of moral merit.

## B.1 A gate with an adjustable failure rate

Let p be the opening probability. Conditional on opening, N continuations are equiprobable. Closure supplies a single continuation. The record distinguishes closure from every history on the other side. Write h(p) for the binary entropy of p and 1 − p.

> H = h(p) + p log₂ N

The first term records the gate. The second records what can follow. There are N + 1 histories. By the upper bound in A.2 the maximum occurs when each has probability 1/(N + 1), which requires p = N/(N + 1).

For N = 64 a reliable gate gives six bits. With one per cent failures, h(0.99) is about 0.08079 bits and the second term is 5.94 bits. The sum is 6.02079 bits. The excess is strictly positive and the function continuous, so the result is stable in a neighbourhood of that failure rate.

If opening and closure instead supply conditional breadths A and B in bits, the total is h(p) + pA + (1 − p)B. Differentiation at an interior maximum gives opening odds of 2^(A − B) to one. The second derivative is negative throughout the interior. For any fixed finite difference, the optimal failure probability in this model is positive. It can be extremely small.

The result assumes p can be set without other changes. A mechanism for selecting the failure rate, the opportunity to bypass the gate, any costs of a failure and any ability to decline entry all belong in an applied comparison. The model is a test of the objective under its assumptions.

## B.2 A check on compounding

At the start of a shift let S count installed stations and B count builders. The number of stations independently choosing between two jobs is S − B. Add S − B bits to the profile, then set the next S to S + B. Installation is deterministic. The identities of the builders are fixed by the policy.

| Policy from four stations | Builders by shift | Cumulative bits after each shift |
| --- | --- | --- |
| All work | 0, 0, 0, 0 | 4, 8, 12, 16 |
| Original builders | 2, 2, 0, 0 | 2, 6, 14, 22 |
| Builders build builders | 2, 3, 0, 0 | 2, 5, 14, 23 |

The third policy uses one extra kit. The comparison supplies the same five kits to each and assumes an unused kit has a fixed history. Allow the spare kit under the second policy two independent binary uses on the final shift. That policy now finishes with 24 bits and the third with 23. A conclusion about the advantage of using a kit depends on specifying the alternative use.

## B.3 How to read the experiments

For a sampled finite Markov process let the transition probabilities at a step form a matrix P. Starting with the distribution of states at the preceding observation, compute the entropy of each row and average these entropies using the probabilities of occupying the corresponding states. This is the conditional contribution of the step. Advance the state probabilities by P and repeat. A change of law during the run requires the appropriate matrix at the affected steps.

The calculation measures the joint history at the sampled resolution. Events that occur and reverse between observations can be invisible. An exact calculation of the specified distribution remains a calculation at that cadence. It is distinct from following every continuous-time event and from estimating entropy by counting repeated sample paths.

The figures below are taken from the two preregistered comparisons reported on 29 November 2026. [12] The initial construction model has a route by which a particular pair assists construction and a subsequent route by which a resource can be captured. An early intervention favours the helper pair AA, a competing pair AB or neither. Two conditions maintain or remove the external supply after the initial pulse. The experiment removes the two enabling links while retaining the underlying channels.

## B.4 Which part of the lead required the helper?

At elapsed time 4,096 and observation spacing 0.25, the following differences are in bits of sampled history. A positive entry favours AA. Both removals refer to the same two links in each supply condition.

| Supply | Enabling links | AA minus idle | AA minus AB |
| --- | --- | --- | --- |
| Maintained | Present | +119.68 | +108.29 |
| Maintained | Both removed | +58.02 | −94.94 |
| Short | Present | +97.39 | +61.35 |
| Short | Both removed | +180.54 | −38.15 |

The claim that the two links were necessary for a lead over the idle option fails directly. The claim that the links affected the comparison with the competing pair survives. The sign against AB reverses in both supply conditions.

A useful accounting identity separates the expected sampled event count M from the number of bits per expected event b = H/M, for positive M. With subscripts 1 and 2 for the compared options,

> H₁ − H₂ = (M₁ − M₂)b₂ + M₁(b₁ − b₂)

Under the short supply with both links present, the reported contributions against idle are +117.82 and −20.42 bits. Rounding the terms separately accounts for the hundredth of a bit discrepancy with the table. The positive lead is carried by the count of events despite a smaller number of bits per expected event. The decomposition uses option 2 as the reference. It is an identity, not by itself a causal analysis.

These results concern a fixed repertoire and two specified rates of intervention. They give no demonstration of indefinite compounding.

## B.5 An internal constraint and an external monitor

The second model has 1,152 states. The initial intervention sets either an internal restraint or an external monitor. In family A the two arrangements yield the same conduct under the specified observation, but the monitor must respond to attempts and is unavailable for certain other activity while engaged. The parameter k sets the rate of that alternative activity when available.

The table reports internal restraint minus external monitoring at observation 1,000. The two columns have different elapsed times because their observation intervals differ. Comparisons of signs at the two cadences must retain that qualification.

| Free activity rate k | Spacing 0.5 | Spacing 1.0 |
| --- | --- | --- |
| 0 | −19.70 | −14.48 |
| 0.03 | −14.00 | −9.76 |
| 0.10 | −4.68 | −2.88 |
| 0.30 | +11.71 | +6.95 |
| 1.00 | +34.88 | +16.55 |

At the reference setting the monitor generates the broader joint history. Between the tested rates 0.10 and 0.30 the order changes. A second family allowing breaches and matching one feature of conduct approximately produced the same pattern of signs. Its conduct distributions were not demonstrated equal.

The model names *Accepted* and *Coerced* identify which physical setting was activated. No participant's experience of agreement or compulsion was measured. In family A a reset expenditure does not change observed conduct. The comparison isolates an opportunity cost of enforcement and a contribution of enforcement activity. A claim about the comparative value of consent requires a substantially richer account.

## B.6 A discriminating experiment

A next comparison should give an active regulator, a replay of its recorded actions and an unregulated alternative the same initial resources and the same distribution of disturbances. Declare the resolution, resource accounting, stopping rule and tests of recovery before running the comparison. Vary the range of processes that successful recovery permits, including processes capable of maintaining the regulator.

Measure the full history, event counts, the probability of restoring each capacity after disturbance and the resources left for other uses. Report where those rankings disagree. Repeat with the feedback path interrupted and with the opportunity to build further regulators removed. The separate interventions distinguish a change made by control from one due to additional activity.

This is a proposed test. The tables above report no result for it.
