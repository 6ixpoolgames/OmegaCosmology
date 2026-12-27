# The formal core

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v50/14-the-formal-core.html) · [Book source](../../manuscript/v5.0-d1/chapters/14_Formal_core.md)

> *Book I v5.0, first draft (13 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; an editorial first draft with the publication review outstanding. Read the [notice for this section](index.md) first.*

These results specify the calculation for finite descriptions and the conditions under which some limits are available. All logarithms are to base two. Bits are units of log count. Physical time and observation steps are interchangeable only after a cadence has been specified.

## A.1 Histories and options

Fix a present s. Each admissible option a supplies a probability law on paths from s under a common physical law. Distinctions needed to implement a belong in the description. Write X(t) for the joint record through observation t. A history x is a value of that record. Let p(x) be its probability under the specified option. The same recording rule applies to all options.

The record at t is recovered by deleting later observations from a longer record. Probabilities must agree under this deletion. The probability of any prefix is the sum of the probabilities of its extensions. This consistency permits comparison across horizons and excludes changes in the meaning of the record halfway through a calculation.

The profile in bits is H(t) = H(X(t)). Its effective count is L(t). For a single distribution p we use

> H(p) = −Σ pᵢ log₂ pᵢ     ·     L(p) = 2^H(p)

The sum is over positive probabilities, with zero contributions defined by continuity. H is zero for a certain record, so L is one. A complete absence of admissible histories supplies no probability distribution. It cannot be treated as a certain outcome without declaring an absorbing record for termination.

## A.2 Why this count

Let F be the logarithm of a proposed positive count on finite distributions. Assume invariance under relabelling and adjoining zero probabilities, continuity on each finite probability simplex, and F = log₂ n on n equiprobable cases. For a partition into groups with probabilities q, assume F equals F(q) plus the sum of the within-group F values weighted by their respective group probabilities. This last condition is the rule for stages.

Take a rational distribution p with positive entries nᵢ/N. Divide N equally likely elementary cases into groups of sizes nᵢ. Counting directly gives log₂ N. Counting via the groups gives F(p) plus the weighted logarithms of the group sizes. Consequently

> F(p) = log₂ N − Σ pᵢ log₂ nᵢ = −Σ pᵢ log₂ pᵢ

Every finite distribution is a limit of rational distributions of the same length. Continuity extends the result, with the zero convention at the boundary. Conversely, writing each elementary probability as a group probability times a conditional probability and expanding the logarithm verifies the grouping rule. This proves existence and uniqueness under the requirements in Chapter 5. It is a finite version of the grouping argument for Shannon entropy. [6, 7]

For m positive entries the probability-weighted average of the logarithms of their reciprocals is at most the logarithm of their weighted average, by concavity of the logarithm. The latter average of reciprocals is m. Hence 1 ≤ L ≤ m, with the upper equality precisely at the uniform distribution. If the largest probability is at most 1/k, every reciprocal is at least k and L ≥ k.

## A.3 Histories, parts and copies

Write H(Y | X) for the average of the entropies of Y at each X, weighted by the probability of X. Applying the rule for stages gives

> H(X, Y) = H(X) + H(Y | X)

A deterministic function of X contributes zero conditional entropy. An independent Y contributes H(Y). Exponentiation turns the addition of independent contributions into multiplication of effective counts. The general rule multiplies by a probability-weighted geometric mean of conditional counts.

The difference H(Y) − H(Y | X) is the mutual information. It is nonnegative by concavity of entropy, since the unconditional distribution is a mixture of the conditional ones. Summing separate entropies therefore overcounts joint entropy by precisely the mutual information in the two-part case. Repeated conditioning supplies the corresponding rule for any finite number of parts.

For a background B and a remaining record R, the difference between options equals the difference in H(B) plus the difference in H(R | B). A common law for B cancels the first term. Dropping the conditioning in the second requires additional grounds. Equal energy supplies establish neither equality.

## A.4 Resolution and bounds

Let C be a coarse record determined by a finer record X. Since adjoining C costs zero given X, H(X) = H(C) + H(X | C). If a coarse outcome c conceals at most m(c) fine possibilities, the missing contribution lies between zero and the average of log₂ m(c). Denote that upper bound by U for each option.

Given a coarse difference D between A and B, the fine difference lies between D − U(B) and D + U(A). A strictly positive lower bound or strictly negative upper bound certifies the order. Known lower bounds on the missing contributions tighten the interval. An interval containing zero does not certify a tie.

These inequalities are statements about nested descriptions. Comparing two unrelated instruments requires a common refinement and the appropriate projection from it to each instrument. A finer temporal record is nested only if it retains the observations used in the coarser record.

Neither the existence of a finest physical grain nor the convergence of an unlimited sequence of refinements follows from the finite result. For continuous variables an arbitrary choice of coordinates or bin width can change an entropy calculation. An application beyond finite records needs a physical account of distinguishability or a demonstrated invariant comparison under refinement.

## A.5 Accumulation and volume

Let h(j) be the entropy of the observation at step j conditional on all earlier observations. The empty record is fixed. The rule for stages gives H(t) as the sum of h(j) from 1 through t. If the observations are a full Markov state, only the previous state is needed in each conditional distribution. A projection of a Markov process can require the whole observed past.

For two options the difference D(t) is the sum of the differences of the increments through t. The volume rule compares this sum at the physical end of the process, or its limit where the limit exists, including a limit of either sign growing without bound. It does not sum H(t) over t. Such a sum would assign the increment at j a multiplicity of t − j + 1 in a window ending at t.

Suppose H(t) = rt + b + e(t), where e(t) tends to zero. Subtract the two expansions. A nonzero difference of rates determines the eventual sign. At equal rates the difference tends to the difference of offsets. One sufficient condition for the expansion is absolute summability of h(j) − r. Then b is the infinite sum of those deviations and the remainder is the negative of the tail. Periodic deviations need not satisfy this condition.

A bound on the absolute sum of all omitted differences smaller than the magnitude of the computed lead certifies its sign. Without such a bound the sign at a selected date is a finding about that date.

## A.6 Uncertain duration

Let T be a nonnegative integer duration independent of the potential process, with finite support for this derivation. Include T in the record and use the same law for it on both sides. Counting first over T yields H(T) plus the average of H(t) under that law. The first term cancels. Interchanging the finite sums in the second gives

> E[H(T)] = Σ Pr(T ≥ j) h(j)     for j starting at 1

The identity extends to nonnegative increments by increasing finite truncations. Infinite comparisons require a separately justified difference. If the closing mechanism depends on the state or the intervention, use the joint law of duration and observed history. Conditional on an unusually long life, the histories of a failing machine need not resemble unconditioned histories run to that date.

For the installation policy of Chapter 6 with a fixed operating deadline t, the difference in bits is 3 max(t − 4, 0) − 2t. A random deadline equally likely to fall at shifts 2 and 22 gives a mean difference of three bits from the differences of −4 and +10. Substituting the mean deadline of 12 gives zero. The duration distribution can matter even when its mean is known.

## A.7 The limit of the result

A permutation of the probabilities among outcome labels preserves H. Changing the conditional laws beyond those outcomes can break the equality. If their conditional entropies agree at every subsequent horizon, the equality can persist. A full account of recovery or intervention can therefore require distinctions absent from the profile.

The uniqueness proof in A.2 characterises a measure under a rule of composition. It supplies no premise equating an ordering by that measure with an ordering of value. That premise is the subject of Chapters 11 and 12.
