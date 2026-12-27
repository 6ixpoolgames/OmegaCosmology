# Which observer principle?

[Main theorem](Ordinal_exchange.md) · [Previous rival family](../Non-Arbitrariness-r1/Non_arbitrariness.md) · [Numerical witnesses](checks.txt)

## 1. Four different commitments

| Requirement | What it rules out |
|---|---|
| Relabelling leaves a comparison unchanged | A premium attached to a name |
| Random labels supplied from the existing signal alone, with that signal retained, preserve its standing about the target | A premium for reporting redundant detail |
| A common conditional subdivision of the target cannot reverse the ordering of two tests | Repricing the earlier tests because the same state now has additional subcases with no new bearing on their use |
| Comparing two relations survives exchanging what is read and what is learned, even when the new receivers differ | An exchange rate peculiar to each target |

The first two do not imply the third. The third follows from the restricted role exchange of §4 in the main theorem. The first three together do not imply the last.

### Calibration

One sufficient basis for the benchmark boundary is a continuous complete transitive order within each fixed target, strictly respecting unanimous improvements in finite decision problems and insensitive to mutually simulable signals. Any informative test beats a blank. A perfect reading beats any imperfect test. For the latter, predicting the exact state with unit reward for success gives a strict witness whenever some posterior is nondegenerate. Comparing against the strictly increasing continuous family of flagged perfect readings now gives a unique crossing. No representation of differences in value is needed.

The main theorem only requests the crossing and the strict comparisons on either side. This is real work. For instance, a test that always distinguishes whether a uniform three-state target is state one, but never separates states two and three, is incomparable with every interior benchmark if we require actual simulation in one direction. Any positive chance of perfect disclosure can tell two and three apart on some trials. Any positive chance of a blank fails to answer the first question on some trials. Pure unanimous decision dominance is therefore too weak for the calibration.

### A weaker form of swapping under extra regularity

For a complete continuous order respecting strict improvements on unanimous decision tests, it suffices to **forbid strict reversals** on exchange. Suppose $S$ beats $T$ about $X$. Slightly dilute $S$ by replacing it with an independent draw from its output marginal with probability $\epsilon$. Call this $S'$. The marginal is unchanged and for small enough $\epsilon$ the strict comparison with $T$ survives. After exchange the diluted reading of $X$ about $S'$ is at least as good as the other reading. But the original reverse reading strictly beats the diluted one. In that direction the dilution is just a small independent replacement of the reported $X$ with its marginal. Since the original relation was informative, this loses some ability to respond. For instance, guess the indicator of an event whose chance varies across reports, using a constant outside option equal to its prior probability. Its expected improvement over the outside option shrinks by $1-\epsilon$. Transitivity gives strict exchange for the original pair. This argument works also when the required comparisons have both marginals fixed.

## 2. Why conditional subdivision matters

Put $B(p)=2\log_2\sum_i\sqrt{p_i}$, the order-half Rényi entropy. Consider the score
$$
J(X;S)=B(p)-\sum_s w_s B(p_s).
$$
It is anonymous and calibratable. Strict concavity of $B$ follows from strict concavity of the square root and increasing concavity of the logarithm. Thus a degradation merging different posteriors strictly lowers the score. It respects strict conditional substitution by telescoping, and appending an independent unread target changes nothing by independent additivity of $B$.

For prior $(.33,.34,.33)$ compare tests of whether the first or the second outcome occurred. Divide only the first target outcome into two equal subcases. The tests still reveal precisely the same old events.

| Target | Test one | Test two |
|---|---:|---:|
| Original | 0.914945 | 0.924891 |
| With subcases | 0.956380 | 0.937875 |

A conditional subdivision reverses the verdict. Treating only independent backgrounds as irrelevant leaves this rival alive.

## 3. The remaining freedom across targets

The following rule agrees with **all** Shannon comparisons for a common question, even after conditional refinement:
$$
R(X;S)=B(p)\frac{I(X;S)}{H(X)}.
$$
At certainty take zero. This is a positive rescaling at each nonconstant prior. It respects strict conditional substitution because the change in mutual information has the same sign before and after reaching the branch. It passes every swap of comparisons where both marginal laws match. It treats all blanks alike. Its perfect readings score $B(p)$.

Consider two alternative settings of a source on the same three outcomes. Their laws are $p=(.49,.49,.02)$ and $q=(.75,.125,.125)$.

| Law | Perfect Shannon reading | Perfect rescaled reading |
|---|---:|---:|
| $p$ | 1.121441 | 1.248523 |
| $q$ | 1.061278 | 1.307280 |

On a common target containing both labels, reading the first beats reading the second. Upon exchanging roles the rescaled rule reverses that judgment. The two target laws now differ. This is the exact freedom that survives if observer relativity means only comparing answers to one question.

### Alternative to the stronger exchange

Once the fixed-target order is determined, suppose appending an independent, unread variable to a target preserves the standing of that test in comparisons with other targets. Embed $(X;S)$ and $(Y;T)$ in the common analytical target $(X,Y)$ using an independent coupling. Mutual information for each is unchanged. The fixed-target comparison transfers immediately. This alternative requires preservation of standing even when only one of the compared questions is extended. It concerns the relevance of the signal. The independent record still contributes its own entropy to a complete world.

A final distinction remains. One can keep mutual information as the ranking of signals and use $B$ as the ranking of whole worlds. This pair of rules escapes every test aimed solely at signals. Excluding that possibility requires an argument that the same ordering governs the ethical comparison of complete futures. It cannot be excluded merely by renaming the observables.
