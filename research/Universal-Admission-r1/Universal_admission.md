# Universal admission from consistent counting

*Omega Cosmology · research note 4 · 13 December 2026*

**Result.** Give one binary record the ordinary bit measure. Allow a second physical record to have any continuous measure of its own, including zero. If even weak tests can distinguish its alternatives through the first record, consistent counting in either order forces the second record to have its full Shannon breadth. No preference for greater breadth is needed.

The conclusion concerns admission to a joint calculation. Whether that calculation ought to govern an agent remains a separate question.

## 1. The smallest test

Let $X$ be the direction of a thermal fluctuation, equally likely left or right. Let $Y$ be a switch already admitted to the count. The switch agrees with the fluctuation with probability 0.51, symmetrically. Both marginals are fair. Write $h$ for binary entropy in bits.

Try a rule that gives the fluctuation no breadth under any distribution. Count the same joint history twice.

| First division | Contribution of the first division | Average remainder | Total |
|---|---:|---:|---:|
| Switch first | 1 | 0 | 1 |
| Fluctuation first | 0 | $h(0.51)$ | 0.999711442 |

The missing $0.000288558$ bits are exactly the mutual information. No new record was added in the second calculation. Only the order of the divisions changed. In particular, the second order need not correspond to a different causal experiment.

One may put the switch anywhere in the world and make its coupling as weak as desired. Every nonzero correlation in this binary test rules out assigning the fluctuation a fixed zero. A perfect copy would give the same argument with a discrepancy of one bit.

## 2. Why a small fixed weight also fails

Allow an arbitrary scale $w_X$ for each physical record and use $w_X H(X)$ for its breadth in bits. Let the scale stay fixed when conditioning. Counting $X$ and then $Y$, less counting $Y$ and then $X$, gives exactly

$$
\begin{aligned}
&w_X H(X)+w_Y H(Y\mid X)-w_Y H(Y)-w_X H(X\mid Y)\\
&\quad=(w_X-w_Y)I(X;Y).
\end{aligned}
$$

If their mutual information is positive in any allowed comparison, the scales must agree. The result is indifferent to the direction of influence. A common cause suffices.

Draw an edge between records that can share information. Every connected component must use a single scale. If all records connect to one calibrated record by finite chains of such tests, the choice of a unit there fixes the scale everywhere. This argument uses only one actual correlated law per edge. It assumes the scale model, which the next proof removes.

Equal scale is compatible with very different contributions. Two fair copies have one bit jointly. Two independent fair choices have two. The scale determines how to count a distinction, while the conditional law determines how much new breadth it supplies.

## 3. Full result without assuming a scale model

Fix a finite physical record $X$ with possible values $1,\ldots,m$. A value can be a whole trajectory. Let $p$ be its distribution and $F(p)$ its still unknown breadth. The hypothesis $F\equiv0$ is allowed at the outset. Assume the following.

1. **One calibration.** For the admitted readout $Y$, the breadth of a binary law is $h$. This can be obtained within the admitted class by the argument in Book I, Appendix A.2. The whole class of physical bearers need not be calibrated first.
2. **Consistency across contexts.** The breadth of $X$ depends on its own distribution through the same continuous function $F$ in every use of this record, including its use in a conditional branch. A certain record has breadth zero. The total consequences of $X$ may depend on everything else.
3. **Consistency across divisions.** In a joint experiment, the breadth of the first division plus mean conditional breadth of the second gives the same total in either order. Other records can be counted last in both orders. Their conditional term is then identical.
4. **Physical distinguishability.** At every nondegenerate distribution under consideration, at least one allowed binary readout is statistically informative about $X$. Its response need only distinguish two alternatives in the support. Use the full probability simplex, or any compact family of distributions closed under the conditional laws of the tests used.

For instance, one can have a collection of fixed readouts such that for each pair of distinct alternatives at least one readout has different response probabilities. The readout can be badly biased and arbitrarily unreliable. No ability to determine the entire record in one observation is required.

**Theorem.** Under 1–4, $F(p)=H(p)$ throughout the stated domain.

**Proof.** Let $q_y=\Pr(Y=y)$ and $p_y=\Pr(X=\cdot\mid Y=y)$. Sum only over outcomes of positive probability. Order consistency gives

$$
F(p)+H(Y\mid X)=H(Y)+\sum_y q_y F(p_y).
$$

Shannon entropy satisfies the same identity by the chain rule. Subtract the two equations and put $R(p)=F(p)-H(p)$. Thus

$$
R(p)=\sum_y q_y R(p_y),\qquad p=\sum_y q_y p_y.
$$

Suppose $R$ has a positive maximum. Among the distributions attaining this maximum choose one with greatest $\sum_i p_i^2$. Such a choice exists by continuity and compactness. It is not a point mass, since $R$ vanishes on point masses.

Take an informative readout at that distribution. The first identity requires every posterior $p_y$ to attain the same maximum. The posteriors differ. Consequently

$$
\sum_y q_y\|p_y\|^2-\|p\|^2
   =\sum_y q_y\|p_y-p\|^2>0.
$$

At least one posterior is therefore a maximiser with greater squared norm than the one chosen. This contradicts the choice. Apply the identical argument to $-R$ to rule out a negative minimum. Hence $R=0$. ∎

The proof needs neither repeated measurements of one specimen nor perfect fidelity. It does need the same counting rule for conditional distributions. For one observed correlation alone, nonnegativity gives only $F(p)\ge I(X;Y)$ without the scale model or further tests.

### A local physical example

For a binary $X$ and a probe bit initially zero, leave $X$ unchanged and flip the probe with probability 0.49 at $X=0$ and 0.51 at $X=1$. The transition kernel has two symmetric two-state blocks. Forward and reverse probabilities on each edge agree. The same kernel distinguishes the two inputs at every nondegenerate prior. The experiment supplies the 51–49 example and meets the test condition for the whole binary simplex. This is a classical stochastic description with a prepared probe. It assumes no attribution of experience to either bit.

Once a record is calibrated it can in turn serve as a readout, provided the tests needed at the next step are available. The calculation extends to a finite readout with ordinary Shannon breadth by replacing the binary sums with finite sums. Pairwise correlation alone need not distinguish every alternative of a multivalued record. Joint tests may matter, as when two shares encode a bit by their parity.

## 4. Exactly what can still be excluded?

Suppose all available calibrated tests depend on the input only through a class label $J=f(X)$, and separate every pair of different classes. On the full simplex with fixed test kernels, the preceding argument gives the sharper identity

$$
F(p)=H(J)+\sum_j\Pr(J=j)\,F(p_{X\mid J=j}).
$$

To prove it, call the right side $G(p)$. Within each class the posterior on $X$ is unchanged by a test. The class weights update by Bayes' rule. Thus $G(p)-\sum_y q_yG(p_y)=I(J;Y)=I(X;Y)$. The function $F-G$ obeys the averaging identity in §3 and vanishes on distributions supported in a single class. It is continuous, including at zero class weights because $F$ is bounded. The maximum argument rules out nonzero values elsewhere.

Counting only $H(J)$ is therefore consistent with these tests. They cannot force any particular treatment of differences entirely inside an indistinguishable class. Additional physical interactions could make a finer distinction accessible. A test unavailable to a particular observer and one impossible in principle are different restrictions.

## 5. Does the proof assume admission?

There is a real choice about the domain of the grouping rule. Book I §5.1 first specifies a record. The counting theorem in §5.2 applies inside that description. A reader who counts only the switch can use $H(Y)$ throughout and never apply the two-order rule to the finer physical pair. The first two foundations, read as a requirement for a bearer and concern for the persistence of caring, do not on their own exclude this position.

There is also an exact way for that reader to use the fluctuation as a predictor while still valuing only the switch. Decompose the target as

$$
H(Y)=I(X;Y)+H(Y\mid X).
$$

Now the first division receives $I(X;Y)$. For exactly the same physical marginal $p_X$ this could be zero, $0.000288558$ bits or one bit as the coupling changes. This is consistent accounting for a specified beneficiary. It abandons the context-independent breadth of the first division in assumption 2 of §3. It exemplifies the distinction in Book I §§2.2 and 3.3 between including a cause and admitting its own continuations.

The substantive proposal for the unrestricted comparison is therefore precise. **Allow any physically distinguishable division of a joint history to be made first, using the same marginal rule it would receive on its own.** This permits a zero rule provisionally. The theorem determines when such a rule is inconsistent. Whether every physical distinction is connected to a calibrated test is a separate physical question. A genuinely disconnected sector is not covered by calibration elsewhere.

## 6. Implications for the manuscript

- **Admission.** No connected, distinguishable physical record can be given a special zero or discounted scale solely because of the material carrying it. Under the stronger hypotheses of §3 even a nonlinear alternative is excluded. A fixed marginal distribution retains its breadth when the probe is removed. This is the step beyond instrumental usefulness.
- **Joint counting.** A physical participant can add zero conditional breadth because its history is already determined by other records. A deterministic history may also affect subsequent probabilities. Neither result licenses a prior exclusion by kind.
- **Thermal baseline.** Once admitted, a thermal distinction must be counted on both sides. If another recorded variable already fixes it, its conditional contribution is zero. The complete random-input controls in research notes 1 and 3 remain valid. Admitting thermal motion does not establish that it maximises breadth.
- **Ethics.** A proof about the scope of a consistent breadth measure cannot turn breadth into an obligation. It grants no equal claim, right or extra vote to each physical system. The ethical direction in Chapter 11 remains a separate claim.

Chapter 2 can state the precise question of scope. Chapter 5 can give the two-order argument. Appendix A can carry the general theorem and the counterexample for a specified beneficiary. The cross-context requirement should be identified explicitly wherever the result is used.

## 7. Numerical checks

The [verification script](verify.py) checks the binary example, the identity for different weights, the posterior variance calculation, and an explicit family of alternatives inside indistinguishable classes. It also checks the switch-only counterexample. Run `python -I verify.py` using standard Python 3.10 or later. These checks illustrate the identities. The proof of uniqueness is the maximum argument in §3.
