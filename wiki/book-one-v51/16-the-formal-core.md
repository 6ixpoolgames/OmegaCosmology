# Appendix A: The formal core

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/book-one-v51/16-the-formal-core.html) · [Book source](../../manuscript/v5.1/chapters/16_Formal_core.md)

> *Book I v5.1, second draft (14 December 2026), now archived and replaced by [Book I v5.2](../book-one-v52/index.md). LLM-written draft; the ethical ordering is a thesis, not a result. Read the [notice for this section](index.md) first.*

## A.1 The object counted

Fix the present, the implementation of an available course a, the physical resolution and a horizon t. Write X(t) for its history, with law P under a. A later history determines the earlier prefix. For the finite arguments assume a normalised law on a finite set of jointly distinguishable histories. Write an absent participant as an explicit outcome where its existence varies. Keep correlations. Different options need a common criterion of distinction, including the distinctions made by the apparatus implementing them.

Given a family of consequence reports on these histories, let C be the tuple of their answers. Include joint tests and the responses of interest under admissible continuations. Equal C defines an equivalence relation. Any description from which every answer can be recovered determines C, and C determines every answer. Two coarsest sufficient descriptions thus determine each other on their realised ranges. This proves uniqueness up to names for the specified family. Whether a particular family separates all the histories that matter is a physical and philosophical question.

There is no prior over courses in this definition. Where a selector runs, include its actual law and record. A fixed course can itself respond to events. The comparison is between the resulting laws, including the costs of selection.

## A.2 An observer condition

Let F be a continuous function on each finite probability simplex, unchanged by a permutation or the insertion of zero entries. Give a uniform law on m points the value log₂ m. For records X and Y of one experiment put

> R(Y given X) = F(X,Y) − F(X).

This is a definition by subtraction. It implies telescoping along a chain of refinements. It supplies no probability weights for the increments.

Suppose X determines a flag G. A finer record Z determines X. On inactive cases Y is fixed. On active cases Y has m equiprobable answers even conditional on Z. Require the increase R for Z to be at most the increase for X. The reason for identifying this increase with an outstanding question is given in §8.2. Allow finite uniform auxiliary experiments, their groupings and the indicated refinements. In particular F treats two realisations of the same list of probabilities alike.

## A.3 From refinement to a price for a draw

Let U be a uniform ticket with N faces. For rational probabilities pᵢ = nᵢ/N, group the faces in lots of nᵢ to make X. Let Y be an independent uniform m-way answer. Refine a constant record to X and then to U. The two extreme increases are log₂ m and log₂(Nm) − log₂ N. They agree. The intervening increase equals both. Thus adjoining an independent uniform answer adds log₂ m to any rational record. Continuity extends the identity to arbitrary finite laws.

Now let G control whether the m-way question is active. For rational conditional laws generate X given G by grouping a separate independent ticket U with a common denominator for the two laws. Generate the active answer independently of U. The observer condition gives

> R(Y given G) ≥ R(Y given X) ≥ R(Y given G,U).

The price of adjoining U to G equals the price of adjoining it to (G,Y), by the previous paragraph. Cancel these equal terms in the last increase. Both inequalities are equalities. Approximation covers arbitrary conditional laws, omitting null cases. The price of the draw can therefore depend only on m and the probability p of activity. Write it as g(p) for fixed m.

Take disjoint sets of cases A and B, identified in the starting record, of probabilities x and y. Reveal the draw on A first, with a fixed blank elsewhere. Then reveal the draw on B, with a blank elsewhere. In the second step the first answer is extra detail in cases where the second question is idle. Together with the record the two revelations determine the draw on the union and conversely. The two differences telescope.

> g(x + y) = g(x) + g(y). g(1) = log₂ m.

Hence g(k/N) = (k/N) log₂ m by repeated addition. Continuity gives g(p) = p log₂ m. The probability of a disjoint union was supplied by the probability model. The corresponding additivity of increments was derived.

## A.4 Grouping and composition

Split each positive case of rational law pᵢ = nᵢ/N into nᵢ equal pieces, one case at a time. The final law is uniform. The price just obtained yields

> F(p) = log₂ N − Σ pᵢ log₂ nᵢ = −Σ pᵢ log₂ pᵢ.

Set the zero terms to zero by continuity. Rational laws are dense, so this fixes F throughout every finite simplex. Write the answer as H. Expanding the logarithm of a joint mass pᵢ times its conditional mass gives

> H(X,Y) = H(X) + Σ pᵢ H(Y given X = i).

This expression satisfies the original observer condition with equality in the specified fresh experiments. We have existence as well as uniqueness. The effective count L is 2^H. Independent records multiply their counts. A deterministic copy has zero conditional breadth. The increase for a general conditional record is a probability-weighted average in bits, hence a weighted geometric mean as a multiplier of counts.

A two-stage check on [universal admission](../web/claim/universal-admission.md) is instructive. Let a fair source set a switch and let a second bit agree with it with probability 0.51, symmetrically. Both marginals are fair. If the first bit alone is declared exempt whenever its origin is thermal, then revealing it first leaves h(0.51) bits for the second, where h denotes binary entropy. Revealing the second first gives one bit if the same exemption deletes the first contribution. The difference survives however small the dependence. A source-based exemption needs a different account of composition.

## A.5 Extending a record and a horizon

Write a complete record as (X,Z). Its lead over a rival is the lead on X plus the difference between the two conditional breadths of Z given X. A measured lead d is secure if an independent bound on the omitted disadvantage is strictly smaller than d. A claim about a limiting positive lead needs a bound that preserves a positive margin in the limit. Large equal marginal entropies of Z do not supply that bound.

For successive prefixes the increase at step j is the conditional breadth of the new record given its prefix. The difference D(t) of the accumulated breadths is the sum of the differences of those increases. Compare D at a physical end, or use its limit in the extended reals. For profiles of form rt + b plus an error tending to zero, compare r first and then b. If a common stopping record is retained and the new contribution at j conditional on that record differs by d(j) whenever j is reached, its average difference is d(j) times the chance of reaching j. A change in the stopping law requires a new joint calculation.

## A.6 The gate and the pressure calculation

Let the opening chance be p and the number of uniform inside answers n. With one failure answer the breadth is h(p) + p log₂ n. Its derivative for interior p is log₂(n(1 − p)/p). The maximum occurs at p = n/(n + 1), where all n + 1 outcomes are equiprobable. The gain over certainty is log₂(1 + 1/n).

For Chapter 13 let route i have probability pᵢ greater than zero, failure threshold Dᵢ at least one, and preassigned share qᵢ of a unit burden growing at r doublings per unit time. The shares sum to one. Failure occurs at time (log₂ Dᵢ − log₂ qᵢ)/r. Subtract the time under full burden on that route. The average extra duration multiplied by r is

> Σ pᵢ log₂(1/qᵢ) = H(p) + Σ pᵢ log₂(pᵢ/qᵢ).

The last sum is nonnegative. Use ln u ≤ u − 1 with u = qᵢ/pᵢ and sum with weights pᵢ. Equality requires q = p. A zero share on a positive route gives infinite mean duration under the specified sole cause of failure. Thus the smallest mean gain is H(p)/r. For a partition into shared failure groups, sum the probabilities within each group before applying the argument. Overlapping vulnerabilities or adaptive reallocations require a different model.
