# Appendix B: Why this count?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/argument-v52/b-counting.html)

> Formal walkthrough of Book I v5.2 Appendix B (Why this count?): collision count vs Shannon entropy, the observer condition on refinements (one of several roads to the same count), deriving linear probability pricing and the grouping rule, the two-stage check on [universal admission](../web/claim/universal-admission.md), and profile comparisons with exact ties.

This page walks through [Book I v5.2, Appendix B](../book-one-v52/14-why-this-count.md) (Appendix B of Book I v5.2, drafted by Astra 6.3, an AI system, 15 December 2026). Appendix B adopts the observer condition of Chapter 6 as a premise. With continuity, symmetry and calibration on equal chances, the condition forces Shannon entropy $H$, and so the effective count ([lushness](../web/concept/lushness.md)) $L = 2^H$. Later results reach the same count [by other roads](https://omegacosmology.fyi/web/concept/lushness.html#why-this-count-and-not-another), without this condition. The appendix also specifies how history profiles are compared across time, drawing on research note 12 (Astra 6.3, an AI system; [Observer and grouping](../web/result/2026-12-14-observer-and-grouping.md)) and standard characterisations of entropy.

## B.1 Two candidates

**In words.** Both the collision count and the average-surprise count (two raised to Shannon entropy) satisfy all basic symmetry and calibration axioms—continuity, relabelling invariance, dropping zero-probability entries, calibration to $m$ on $m$ equal possibilities, and invariance under perfect copying. Symmetry alone therefore cannot select a unique measure ([Book I v5.2, Appendix B §B.1](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b1-two-candidates)).

**Formally.** For a finite probability vector $p = (p_1, \dots, p_n)$ with $\sum_i p_i = 1$, the two candidate effective counts are:

$$L_{\text{coll}}(p) = \frac{1}{\sum_{i=1}^n p_i^2}, \qquad L_H(p) = 2^{H(p)} = 2^{-\sum_{i=1}^n p_i \log_2 p_i}.$$

Both satisfy $L(p) = m$ when $p = (1/m, \dots, 1/m)$, remain unchanged under permutations and appending $0$ entries, and are invariant under deterministic copying $(x \mapsto (x, x))$ because each realised entry retains the exact same probability $p_i$.

**Proof idea.** Direct inspection of the formulas verifies continuity, permutation symmetry, zero-entry invariance, and uniform calibration ($1/(m \cdot m^{-2}) = m$ and $2^{\log_2 m} = m$). Taking base-$2$ logarithms converts the selection problem into finding which additive-scale function $F = \log_2 L$ also satisfies the observer condition ([Book I v5.2, Appendix B §B.1](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b1-two-candidates)).

**Conditions.** Applies to finite discrete probability lists $p$ with nonnegative entries summing to $1$.

**Chapter that uses it.** [Chapter 6: How to measure lushness](06-lushness.md) ([Book I v5.2, ch. 6 §6.2](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#62-two-plausible-answers)) and worked example [The model railway](../examples/the-model-railway.md).

## B.2 An observer condition

**In words.** Define the residual breadth of a fresh record $Y$ given an existing record $X$ by simple subtraction. The observer condition requires that refining $X$ to a more detailed record $Z$ cannot *increase* the residual breadth of an active equiprobable $m$-way question $Y$ that remains uniform even given $Z$ ([Book I v5.2, Appendix B §B.2](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b2-an-observer-condition)).

**Formally.** Let $F$ be a continuous function on every finite probability simplex, symmetric under permutations, invariant under inserting zeros, and calibrated by $F(1/m, \dots, 1/m) = \log_2 m$. Define:

$$R(Y \mid X) = F(X, Y) - F(X).$$

Suppose $X$ determines an activity flag $G \in \{0, 1\}$, $Z$ refines $X$ (determines $X$), $Y$ is fixed when $G = 0$, and $Y$ is uniform on $m$ outcomes conditional on $Z$ whenever $G = 1$. The observer condition requires:

$$R(Y \mid Z) \le R(Y \mid X).$$

**Proof idea.** This section is a definition and premise rather than a theorem. Defining $R$ by subtraction automatically yields telescoping along any refinement chain $F(X_k) - F(X_0) = \sum_{j=1}^k R(X_j \mid X_{j-1})$, without assuming probability weights in advance.

**Conditions.** Allows finite uniform auxiliary experiments, their groupings, and refinements, and assumes $F$ depends only on the multiset of probabilities. Identifying the algebraic difference $F(X, Y) - F(X)$ with what an observer has left to learn is a premise, not a theorem ([Book I v5.2, ch. 6 §6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight)); an independent review of v5.2 (Claude, 15 December 2026) asks for this to be said in the chapter summary too. Later than the book, [one shared test](../web/result/2026-12-22-one-shared-test.md) reaches the same order without this premise.

**Chapter that uses it.** [Chapter 6: How to measure lushness](06-lushness.md) ([Book I v5.2, ch. 6 §6.3](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#63-what-the-observer-has-left-to-learn)).

## B.3 From refinement to a price for a draw

**In words.** Under the observer condition, adjoining an independent uniform $m$-way answer always adds $\log_2 m$ bits, and adjoining a uniform $m$-way answer that is active with probability $p$ adds exactly $p \log_2 m$ bits. Once $p$ is fixed, the other details of the starting record make no difference, provided the answer stays uniform given that record ([Book I v5.2, Appendix B §B.3](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b3-from-refinement-to-a-price-for-a-draw)).

**Formally.** First, for any finite record $X$ and independent uniform $m$-way answer $Y$, $R(Y \mid X) = \log_2 m$. Second, if $G$ triggers a uniform $m$-way answer $Y$ with probability $p = \Pr(G = 1)$, and $X$ refines $G$ while leaving $Y$ uniform on the active cases, then $R(Y \mid X) = g(p)$ depends only on $p$ and $m$, satisfies Cauchy additivity on disjoint events $A, B$ of probabilities $x, y$:

$$g(x + y) = g(x) + g(y), \qquad g(1) = \log_2 m,$$

and therefore equals $g(p) = p \log_2 m$ for every $p \in [0, 1]$.

**Proof idea.** For rational $p_i = n_i/N$, realise $X$ by grouping a uniform $N$-face ticket $U$. Along the refinement chain $\text{const} \to X \to U$, the observer condition sandwiches $R(Y \mid X)$ between $R(Y \mid \text{const}) = \log_2 m$ and $R(Y \mid U) = \log_2(Nm) - \log_2 N = \log_2 m$, forcing equality; continuity extends this to all finite laws. Next, for conditional rational laws given $G$, generate $X$ by grouping an independent uniform ticket $U$ (independent of $Y$ given $G$), yielding:

$$R(Y \mid G) \ge R(Y \mid X) \ge R(Y \mid G, U).$$

Because adjoining $U$ adds $\log_2 |U|$ to both $G$ and $(G, Y)$, the $\log_2 |U|$ terms cancel in $R(Y \mid G, U) = R(Y \mid G)$, collapsing both inequalities to equality and showing $R(Y \mid X) = g(p)$. Finally, for disjoint events $A, B$ with probabilities $x, y$, revealing the draw on $A$ first (blank elsewhere) and then on $B$ (blank elsewhere) telescopes to the draw on $A \cup B$, giving $g(x + y) = g(x) + g(y)$. Repeated addition gives $g(k/N) = (k/N)\log_2 m$, and continuity extends this to $g(p) = p\log_2 m$ ([Book I v5.2, Appendix B §B.3](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b3-from-refinement-to-a-price-for-a-draw)).

**Conditions.** Requires continuity of $F$, invariance under relabelling and zero entries, uniform calibration, the observer condition on refinements, and finite uniform auxiliary experiments. Probability additivity on disjoint unions is supplied by the probability model; the additivity of breadth increments is derived.

**Chapter that uses it.** [Chapter 6: How to measure lushness](06-lushness.md) ([Book I v5.2, ch. 6 §6.3](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#63-what-the-observer-has-left-to-learn) to 6.4).

## B.4 Grouping and composition

**In words.** Splitting each outcome of a rational distribution into equal pieces until the law is uniform uniquely fixes $F$ as Shannon entropy $H$, which satisfies the general chain (grouping) rule. A two-stage check shows that exempting one bit on the basis of its thermal origin breaks order-invariance of composition whenever any correlation exists ([Book I v5.2, Appendix B §B.4](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b4-grouping-and-composition)).

**Formally.** For a rational law $p_i = n_i/N$, splitting each positive outcome $i$ into $n_i$ equiprobable sub-outcomes produces a uniform $N$-outcome law at total price $\sum_i p_i \log_2 n_i$, hence:

$$F(p) = \log_2 N - \sum_i p_i \log_2 n_i = -\sum_i p_i \log_2 p_i = H(p).$$

By density of rationals and continuity (with $0\log_2 0 = 0$), $F = H$ on every finite simplex, yielding the chain rule and effective count $L = 2^H$:

$$H(X, Y) = H(X) + \sum_i p_i\, H(Y \mid X = i).$$

In the two-stage check, let bit $X$ be fair and let bit $Y$ agree with $X$ symmetrically with probability $0.51$. Both marginals are fair ($1$ bit). If $X$ is declared exempt as thermal, revealing $X$ first leaves $h(0.51) &lt; 1$ bit for $Y$, whereas revealing $Y$ first credits $1$ bit and deletes $X$'s contribution—a discrepancy $1 - h(0.51) &gt; 0$ that persists for any nonzero dependence ([Book I v5.2, Appendix B §B.4](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b4-grouping-and-composition)).

**Proof idea.** Telescoping the single-case splitting steps from $p$ to the uniform $N$-law subtracts $\sum_i p_i \log_2 n_i$ from $\log_2 N$, algebraically simplifying to $-\sum_i p_i \log_2 p_i$. Expanding $\log_2(p_i q_{j|i}) = \log_2 p_i + \log_2 q_{j|i}$ proves the chain rule and confirms that $H$ satisfies the original observer condition, with equality in the specified fresh experiments (establishing existence as well as uniqueness).

**Conditions.** Requires all assumptions of sections B.2 and B.3. A fixed order other than one also stays consistent when histories are grouped. What selects order one is that stages combine by the plain chances of the branches. Order one is also the only order whose branch shares stay fixed whatever is recorded later ([the present surface and the count](../web/result/2026-12-26-the-present-surface-and-the-count.md)). An independent deadline selects another order for a cost ([which order measures lushness?](../web/result/2026-12-26-which-order-measures-lushness.md)). **Drafting note (from the review):** [Book I v5.2, Appendix B §B.4](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b4-grouping-and-composition) calls the two-stage calculation "A two-stage check on [universal admission](../web/claim/universal-admission.md)", but v5.2 never defines *universal admission* anywhere in the draft; see [Universal admission](../web/claim/universal-admission.md) and what the author says the term means, in a reply about Moore's unseen worlds (`chat, 2026-12-15`, G1).

**Chapter that uses it.** [Chapter 6: How to measure lushness](06-lushness.md) ([Book I v5.2, ch. 6 §6.4](https://omegacosmology.fyi/book-one-v52/06-how-to-measure-lushness.html#64-why-probability-sets-the-weight)) and [Chapter 3: The whole field](03-the-whole-field.md) ([Book I v5.2, ch. 3 §3.3](https://omegacosmology.fyi/book-one-v52/03-the-whole-field.html#33-a-shared-event)).

## B.5 One number at each date

**In words.** A complete record's lead decomposes into the observed lead plus the difference in conditional breadths of the omitted part. Across dates, histories are compared at a physical end or by the limiting difference of accumulated bits (rate first, then constant offset for linear profiles). Some pairs oscillate without a limit, and others tie exactly ([Book I v5.2, Appendix B §B.5](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b5-one-number-at-each-date)).

**Formally.** For a complete record $(X, Z)$, the difference between courses $1$ and $2$ is:

$$\Delta H(X, Z) = \bigl[H_1(X) - H_2(X)\bigr] + \bigl[H_1(Z \mid X) - H_2(Z \mid X)\bigr].$$

Along successive prefixes $X_{\le t}$, the cumulative difference is $D(t) = \sum_{j=1}^t \Delta H(X_j \mid X_{&lt;j})$. Compare $D(t_{\text{end}})$ at a physical end, or $\lim_{t \to \infty} D(t) \in [-\infty, +\infty]$ when the limit exists. For profiles of the form $r t + b + o(1)$, the limit compares rate $r$ first and offset $b$ second.

**Proof idea.** The decomposition follows directly from the chain rule of section B.4. An observed lead $d$ is secure whenever an independent upper bound on the omitted disadvantage $H_2(Z \mid X) - H_1(Z \mid X)$ is strictly smaller than $d$. To show that limiting comparisons can fail to settle, alternate fresh bits: source 1 gets $1$ bit at round 1, source 2 gets $2$ bits at round 2, source 1 gets $2$ bits at round 3, and so on, so $D(t)$ alternates between $+1$ and $-1$ forever ([Book I v5.2, Appendix B §B.5](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b5-one-number-at-each-date)).

**Conditions.** Large equal marginal entropies of $Z$ do not bound conditional differences. A claim about a positive lead in the limit needs a bound that keeps a positive margin in the limit. If both courses retain a common stopping record and differ by $d(j)$ whenever step $j$ is reached, the average difference there is $d(j)$ times the chance of reaching $j$; a change in the stopping law requires a new joint calculation. **Notes from the review:** (1) [Book I v5.2, Appendix B §B.5](https://omegacosmology.fyi/book-one-v52/14-why-this-count.html#b5-one-number-at-each-date) writes "The ethical treatment of an exact tie is left open." Asked on 15 December 2026 whether an exact tie means equal value or no verdict, the author was firmer: "No verdict, as I've said just a couple turns ago" (`chat, 2026-12-15`, J1). (2) v5.2's Glossary points the term *Volume* to Appendix B, even though the word "volume" does not appear in the body of Appendix B.

**Chapter that uses it.** [Chapter 10: Is greater lushness enough?](10-the-ethical-step.md) ([Book I v5.2, ch. 10 §10.5](https://omegacosmology.fyi/book-one-v52/10-is-greater-lushness-enough.html#105-the-step-the-book-defends)), [Chapter 11: Could more be worse?](11-reversal.md) ([Book I v5.2, ch. 11 §11.3](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#113-when-spreading-wins)), and [Chapter 12: Who gets the last word?](12-the-last-word.md) ([Book I v5.2, ch. 12 §12.3](https://omegacosmology.fyi/book-one-v52/12-who-gets-the-last-word.html#123-a-limit-on-authority)).

## Read more

- **Chapter walkthroughs:** [Chapter 6: How to measure lushness](06-lushness.md) · [Chapter 10: Is greater lushness enough?](10-the-ethical-step.md)
- **Worked example:** [The model railway](../examples/the-model-railway.md)
- **Research note entries:** [Observer and grouping](../web/result/2026-12-14-observer-and-grouping.md) (note 12) · [Lushness profile](../web/concept/lushness-profile.md) · [Universal admission](../web/claim/universal-admission.md)
