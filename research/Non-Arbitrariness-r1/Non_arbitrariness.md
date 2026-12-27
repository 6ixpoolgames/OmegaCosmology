# Where the argument for non-arbitrariness is exposed

*Omega Cosmology · Research audit · 21 December 2026*

**There are anonymous rivals that preserve every unanimous instrumental verdict of the recent signal theorem, yet reverse a persistent whole-field comparison. Their weakness is a reversal of their own signal ranking when the only branch where a decision matters is reached. This gives us a reason to defend consistency in stages that does not assume an arithmetic mean.**

[Prior theorem](../Relative-Betterments-r1/All_relative_betterments.md) · [Geometry and compensation](../Physical-Adjustability-r1/Geometry.md) · [Balance law](../Universal-Law-r1/Balance.md) · [Checks](checks.txt) · [Code](verify.py)

## 1. The exposure

The probability of a branch is derived in the prior proof from equal credit for equivalent signals and a common cardinal scale of what remains to resolve. Each individual expected-payoff problem admits that accounting. The step requiring justification is that a single measure representing the field of possible uses must inherit it.

There is a second step after that. Even a critic who accepts the full measurement theorem could keep Shannon for measurement but decline to value a gain in one part of the field as sufficient compensation for a smaller loss elsewhere. That is the [ethical exchange question](../Physical-Adjustability-r1/Geometry.md). The examples below distinguish these two issues.


## 2. One present, two policies, three productive branches

A fair three-way record selects a branch. The course chosen before the draw sets how many fresh, consequential, fair binary results the common apparatus produces in each round. There are six slots per round. The unused slots are deterministic, no random tape is discarded and the outputs are retained. Assume the common budget pays for all six slots and neither course has other differences. The first record persists. A branch never has to win another draw to retain its rate.

| Course | Rates on the three branches | Mean bits per round |
|---|---|---:|
| A | 1, 5, 5 | 11/3 |
| B | 2, 2, 6 | 10/3 |

For any finite duration $T$ the complete record has $2^{Tr_i}$ histories of probability $1/(3\cdot2^{Tr_i})$ on branch $i$. The formula uses the whole record, including the initial fork. The indefinite limit assumes the supply can continue for the specified duration.

Shannon ranks A ahead by $T/3$ bits. Consider the Rényi family of record scores, with order $\beta>0$,

$$
H_\beta(p)=\frac{1}{1-\beta}\log_2\sum_x p_x^\beta,\qquad
H_1=H.
$$

Both sides of order one challenge the same verdict. Every member treats labels alike, counts uniform laws in the same units, respects independent addition and increases under a genuine split. For $\beta>1$ high-probability individual histories weigh more heavily. For $\beta<1$ low-probability histories weigh more heavily.

| Order | A after two rounds | B after two rounds | Higher |
|---|---:|---:|---|
| 1/2 | 10.503826 | 10.754888 | B |
| 1 | 8.918296 | 8.251629 | A |
| 2 | 5.158698 | 6.167110 | B |

The totals are

$$
H_\beta(T)=\frac{\log_2\sum_i2^{(1-\beta)Tr_i}-\beta\log_2 3}{1-\beta}.
$$

Taking the largest exponential leaves an error in the numerator between zero and $\log_2 3$. Dividing by $T$ and taking the limit gives the minimum rate for $\beta>1$, the mean for $\beta=1$, and the maximum for $\beta<1$. Thus the limiting A-minus-B rate is **minus one on both sides of order one, and plus one third at order one**. For either side, $T|\beta-1|>\log_2 3$ suffices for B to win. At any fixed finite end the score remains continuous in $\beta$. Taking the long-duration limit first changes the result.

This proves a sensitivity of persistent mixtures, with all branches producing. It does not predict that a particular physical system sustains those mixtures. A rival can use these scores for ethical ranking without disputing Shannon's measurement of complete breadth.

## 3. These rivals survive strong tests of neutrality

Let $X$ be a finite condition with prior $p$ and $S$ an available signal with conditional columns $w_s(x)=P(S=s\mid X=x)$. For $\beta>0$ other than one, put

$$
N_\beta(w)=\left(\sum_x p_x w(x)^{1/\beta}\right)^\beta,\qquad
U_\beta(X;S)=\frac{\log_2\sum_s N_\beta(w_s)}{1-\beta}.
$$

Use the symmetric score $R_\beta(X;S)=[U_\beta(X;S)+U_\beta(S;X)]/2$, recalculating priors in each direction. At one use ordinary mutual information. Each direction tends to that quantity at one by differentiation. At a perfect reading $S=X$, the score is $H_\beta(X)$. At independence it vanishes. Products of independent experiments multiply the sums inside the log and hence add scores.

### Why no unanimous decision test rejects them

Replacing $S$ by a stochastic function $T$ of $S$ alone cannot increase either direction.

- In the forward direction each new column is a nonnegative combination of old columns. For $\beta<1$ the function $N_\beta$ obeys the triangle inequality. For $\beta>1$ the inequality reverses on nonnegative columns. To see this, divide each nonzero column by its own $N_\beta$ and form the mixture with weights proportional to its contribution. Apply convexity or concavity of $z^{1/\beta}$ pointwise. Equality in each mixture requires proportional nonzero columns on the support. Sum over new columns and include the sign of $1-\beta$.
- In the reverse direction each conditional chance $P(X=x\mid T)$ averages the corresponding chances given $S$. The same convexity or concavity applied to that conditional average gives the claim.

If one output merges signals with different posteriors on $X$, the first comparison is strict. Otherwise the original posteriors can be recovered and all optimal decision values agree. The finite separation argument in [the prior note, §5](../Relative-Betterments-r1/All_relative_betterments.md) proves that superiority on every finite decision problem implies such a stochastic degradation. So these scores respect all of those weak and strict comparisons.

Replacing $X$ by $(X,Y)$ where $Y$ depends only on $X$ once $X$ is known also preserves the score of the old signal. The two descriptions can be converted to each other by dropping $Y$ or supplying it conditionally. This concerns their decision information, without claiming that a simulated history is physically interchangeable with an actual one.

Thus the rival scores pass the equivalence of use test in the recent derivation. They can also account for successive increases by telescoping $R_\beta(X;S,T)-R_\beta(X;S)$. They depart from the identification of the remaining credit with the probability-weighted scores of the individual conditional problems.

### A small test of the exact premise

A fair signal distinguishes left from right. On left only, a second fair result is supplied. The first signal still has one bit of credit under every score here. The conditional second task is a fair bit half the time and nothing half the time. Whole scores on $(1/2,1/4,1/4)$ give extra credit of 0.543107, 0.5 and 0.415037 at orders 1/2, 1 and 2. Only the middle one pays exactly for the chance of delivery. The Shannon theorem remains correct under its stated assumptions.


## 4. An ordinal objection to the whole rival family

Here is a test that never specifies how many units one branch should contribute.

**If two plans share a first reading, and differ only in which test will be run after one answer, a strict conditional preference for that test must survive at the start.** Hold fixed the cost, the conditional problem and all consequences outside the branch. Assume no advance response that uses the choice of test, no earlier commitment cost and no change in the first signal. This is a proposed consistency requirement for a scalar ranking of signals.

There are four equally likely elementary cases. On one, the first reading is stop and $X=1$. On the other three, the reading is live and $X$ is respectively 1, 2 or 3. On stop there is no further decision. On live, plan A tests whether $X=1$ and plan B tests whether $X=2$.

In the live branch the two experiments are permutations. At the start, take the three complete signal labels to be stop, live yes and live no. The joints of $X$ with those labels are

$$
P_A=\tfrac14\begin{pmatrix}1&1&0\\0&0&1\\0&0&1\end{pmatrix},
\qquad
P_B=\tfrac14\begin{pmatrix}1&0&1\\0&1&0\\0&0&1\end{pmatrix}.
$$

Both have the same row and column probability lists up to permutation. Each matrix is equivalent to its transpose by relabelling. Put $c=2^{1-1/\beta}$. After multiplying the sum inside the logarithm by $4^\beta$, the two sums are

$$
W_A=2^{\beta+1},\qquad W_B=(1+c)^\beta+1+c^\beta .
$$

Using $2c^\beta=2^\beta$, the difference $W_B-W_A=f(c)-f(1)$ where $f(x)=(1+x)^\beta-x^\beta$. For $\beta>1$, $c>1$ and $f$ increases. For $\beta<1$, $c<1$ and $f$ decreases. Hence $W_B>W_A$ for all the rivals. The prefactor on the logarithm makes A win at orders above one and B win below one.

**No tie premise is needed.** For each fixed $\beta>1$ increase the chance of $X=2$ slightly in the live branch, taking the mass from $X=3$. The test in B is then closer to a fair binary split and strictly better conditionally, since a deterministic test has score $H_\beta$ of its answer. By continuity A still wins at the start. For $\beta<1$ increase the chance of $X=1$ instead. The reversal goes the other way.

| Order | Live distribution, in units of 1/300 | At the start A vs B | On live A vs B |
|---|---|---|---|
| 2 | 100, 103, 97 | 1.000000 vs 0.871186 | 0.847997 vs 0.864888 |
| 1/2 | 103, 100, 97 | 0.999919 vs 1.095193 | 0.963210 vs 0.958144 |

Shannon mutual information obeys the test by its chain rule. The difference at the start is exactly the chance of live times the conditional difference. Thus every other member of this particular family of symmetric signal scores violates even a strict ordinal condition. The perturbation can depend on the order.

**Scope matters.** This tests the ranking of signals about $X$. It is not a reversal of the complete record entropy in §2. When $X$ and the first reading are already retained, appending either deterministic test gives no further complete-history entropy. The test eliminates these signal extensions if the ordinal requirement is accepted. It does not eliminate every possible extension of a rival ethical rule. A critic can still use Shannon for information and another principle for whole futures.


## 5. Exposure register for Book I

| Priority | Choice under scrutiny | What would answer the objection? |
|---|---|---|
| 1 | When does a gain on one history compensate for a loss on another? | Justify why where the gain lands has no further ethical significance after all effects are included. The ability to subdivide a calculation proves an arithmetic fact. The ethical exchange needs its own argument. |
| 2 | Does the value of using a distinction also rank the worlds that supply it? | Explain why the complete geometry of possible response is the bearer of value even as the alternatives alter the recipients, available actions and ends. Universal usefulness of a free signal holds with a fixed task and optional response. |
| 3 | Why use the same cardinal accounting across stages? | Try deriving probability-weighted residuals from strict conditional consistency, invariance under equivalent experiments and independent composition. Section 4 excludes a substantial family. No uniqueness among all possible rules is asserted. |
| 4 | Which physical distinctions enter the law? | Give an operational criterion for consequential separation, jointly readable quantum records and stability of signs under admissible changes of resolution. A disagreement about the input is separate from the choice of scalar. |
| 5 | Which long-duration comparisons are stable? | Use actual finite ends where present. In an indefinite model distinguish averaging inside each branch, averaging across branches and taking the limit. Quantify duration and sensitivity before extrapolating. |

A useful next question is whether one rule can be required to value the addition of the same usable distinction consistently before and after its triggering condition is known, while remaining indifferent to the names and contents of all beneficiaries. The decisive case involves real gains and losses on different histories. A rule that handles only improvements everywhere leaves it open.

The signal constructions were developed with Sol. The derivations use standard entropy and information formulas. No historical priority, universal temporal limit or empirical validation is claimed.
