# Is lushness unique?

*Omega Cosmology · research note 5 · 13 December 2026*

**Two independent arguments select the same effective count of finite histories.** The first derives the probability weighting of a continuation from the effect of a change confined to one branch. The second fixes the ordering of distributions before any numbers are assigned to breadth. It uses the restriction that, at fixed marginal distributions, dependence cannot increase joint breadth above independence.

Both arguments concern a specified set of physical distinctions at a common horizon. Neither establishes the ethical priority of breadth. The distinction between the scope of a record and the rule for measuring it is essential.

## 1. What the primitives supply

Distinction gives at least two alternatives that physically differ. Consequence gives a dependence of later alternatives on an earlier condition. Causal asymmetry allows an intervention downstream of a fork to leave the probabilities of the earlier branches fixed. In the probabilistic Book I model this gives a tree of complete histories. Two paths can remain different histories after returning to the same state.

These observations constrain the object measured. They do not determine the arithmetic. For a distribution $p$ on its histories, consider

$$
L_1(p)=2^{-\sum_i p_i\log_2p_i},\qquad
L_2(p)=\frac{1}{\sum_i p_i^2}.
$$

Both respect the identities of physical alternatives up to a change of labels. Both give $m$ on $m$ equally likely histories, multiply on independent products, ignore impossible outcomes, and increase under a genuine split. Neither counts a deterministic duplicate twice. They can order two physical options in opposite directions. To obtain uniqueness we have to say which additional consequence of a split or dependence a measure of breadth must respect.

## 2. The short proof for Chapter 5

Consider a machine arranged to run only if the left branch occurs. When it runs it supplies $m$ equally likely new continuations in place of one. Everything outside the left branch remains as before. Work and other consequences of establishing this arrangement must be held fixed for this particular comparison.

**Should the factor by which this change increases the count depend on how finely the right branch has been divided?**

Take a positive count $L$ on finite distributions. It is continuous, insensitive to relabelling and zero-probability alternatives, and counts $m$ equiprobable outcomes as $m$. Impose two conditions.

1. **Independent replication.** Appending an independent, uniform $m$-way choice to every history multiplies the count by $m$.
2. **A change confined to one branch.** If a single history of probability $x$ is split into $m$ equally probable descendants, the ratio of the new count to the old depends only on $x$ and $m$. It is the same no matter how the remaining probability is distributed.

The second condition is about a ratio. This matters because attaching the same independent background to both options multiplies both counts. Ratios survive that operation.

### Deriving the weight

Write $g_m(x)$ for the base-two logarithm of the ratio in condition 2. No formula for $g_m$ has been assumed.

Take any distribution $(p_1,\ldots,p_k)$. Split each history into $m$ equal descendants, one history at a time. The successive ratios telescope. At the end the result is precisely the independent replication in condition 1. Therefore

$$
\sum_i g_m(p_i)=\log_2 m.
$$

Compare this identity for $(x,y,1-x-y)$ with the same identity for $(x+y,1-x-y)$. Subtracting gives

$$
g_m(x+y)=g_m(x)+g_m(y).
$$

Also $g_m(1)=\log_2 m$ and $g_m(0)=0$. Subdividing 1 into equal parts gives the answer at every rational probability. Continuity, inherited by taking the ratio on $(x,1-x)$, gives it everywhere.

$$
\boxed{g_m(x)=x\log_2 m.}
$$

In particular, an extra fair binary distinction available on a branch of probability $x$ adds exactly $x$ bits to the entire history. The probability weighting in the grouping rule has now been derived for uniform refinements.

### Deriving the count

For positive rational probabilities $p_i=n_i/N$, split history $i$ into $n_i$ equal continuations. The resulting $N$ histories are equiprobable. Put $F=\log_2 L$. By the result just obtained,

$$
\log_2 N=F(p)+\sum_i p_i\log_2 n_i.
$$

Rearranging and extending by continuity gives

$$
\boxed{F(p)=-\sum_i p_i\log_2 p_i,\qquad L(p)=2^{F(p)}.}
$$

Conversely this count satisfies both conditions by substitution. For arbitrary conditional distributions $q^{(i)}$, expanding $\log(p_iq^{(i)}_j)$ now gives the full rule for stages. The proof never assumes that rule for arbitrary divisions.

### What remains substantive

Causal isolation means that changing the right branch cannot physically change the machine on the left, given the stated controls. A statistic of the whole distribution can still assess the machine differently. This is the gap between a fact about physics and condition 2.

For example, take two worlds where the machine runs with probability $1/2$. In one the other half goes to a single destination. In the other it goes to two equally likely destinations. Add a fair split only where the machine runs.

| Before | After | Factor in $L_1$ | Factor in $L_2$ |
|---|---|---:|---:|
| $(1/2,1/2)$ | $(1/4,1/4,1/2)$ | $\sqrt 2$ | $4/3$ |
| $(1/2,1/4,1/4)$ | $(1/4,1/4,1/4,1/4)$ | $\sqrt 2$ | $3/2$ |

The alternative $L_2$ has a coherent interpretation. It measures the inverse chance that two independent draws yield the same history. It answers a question involving a second draw. This explains why changes outside the machine's branch affect the ratio. The manuscript can defend condition 2 by specifying what the comparison of a single unfolding is intended to measure.

## 3. A second proof that begins with order alone

The next result has a different premise. It requires no multiplication of counts, logarithmic unit, probability-weighted sum, or rule for evaluating a local split. We use logarithms in a counting argument in the proof. No agent has to prefer a logarithm in advance.

Write $p\succeq q$ for “at least as broad as”. Consider a complete transitive comparison on all finite probability distributions. Use $p\otimes r$ for independent pairing. Assume the following.

1. **Literal distinctions.** Bijections between histories that preserve their probabilities leave breadth unchanged. Adjoining impossible histories does too. One fair choice is strictly broader than certainty.
2. **Continuity.** Weak comparisons survive limits of distributions on a fixed finite alphabet, including at zero probabilities.
3. **Common independent background.** For every $r$, $p\succeq q$ if and only if $p\otimes r\succeq q\otimes r$.
4. **Independence at fixed marginals.** Given any joint record $(X,Y)$, an independent pairing with the same two marginal laws is at least as broad as the actual pairing.

Assumption 4 concerns two descriptions of a fixed completed interval. A dependence can enable later achievements. In that case the later histories must enter the enlarged comparison with their actual distributions. A comparison that changes the marginals has not held them fixed.

**Theorem.** These conditions force $q\succeq p$ exactly when $H(q)\ge H(p)$, where $H$ is Shannon entropy. Every tie and every strict ordering is fixed.

### Step 1. Counting strings

Pad both distributions to the same alphabet of size $d$. Suppose $H(p)<H(q)$. Among strings of length $n$ drawn independently from $p$, a set $A_n$ of total probability tending to one has size at most $2^{n(H(p)+\varepsilon)}$. To see this, average the independent variables $-\log_2 p(X_i)$ on the positive support. Their mean is $H(p)$ and their variance is finite. With probability tending to one the average is at most $H(p)+\varepsilon$. Each string in that set has probability at least $2^{-n(H(p)+\varepsilon)}$.

Choose integer counts $k_1,\ldots,k_d$ summing to $n$ with $k_i/n\to q_i$. The number of strings with those counts is

$$
\frac{n!}{\prod_i k_i!}=2^{n(H(q)+o(1))}.
$$

This follows from $\ln m!=m\ln m-m+O(\ln(m+1))$ for positive $m$, with $0!=1$. Choose $0<\varepsilon<H(q)-H(p)$. For sufficiently large $n$ there are enough strings of the specified composition to give every member of $A_n$ a different one.

### Step 2. A reversible relabelling

Extend that assignment to a permutation of all $d^n$ strings. No rare outcome is deleted. Append an independent uniform index $J$ from 0 to $n-1$. Rotate the relabelled string cyclically by $J$ positions and retain $J$. This transformation of the entire joint record is bijective. By rule 1 its breadth equals that of $p^{\otimes n}\otimes U_n$, where $U_n$ is the uniform law on the index.

All rotated positions now have the same marginal $q_n$. On the high-probability set their marginal is exactly $(k_1/n,\ldots,k_d/n)$. The complement has vanishing mass, hence $q_n\to q$ on the original fixed alphabet.

### Step 3. Remove dependence

Repeated use of rules 3 and 4 allows replacing the joint record by independent records with those same marginals. First separate the index from the whole string, then separate the first position from the rest, and continue. Thus

$$
q_n^{\otimes n}\otimes U_n\succeq p^{\otimes n}\otimes U_n.
$$

Cancel the independent index. If $q_n$ were strictly narrower than $p$, replacing one independent factor at a time would give the opposite strict inequality. Completeness therefore gives $q_n\succeq p$. Continuity on the fixed alphabet gives $q\succeq p$. No continuity across increasing dimensions has been assumed.

### Step 4. Strictness and ties

Choose a finite $k$ with $k[H(q)-H(p)]>1$. Apply the weak result just proved to $q^{\otimes k}$ and $p^{\otimes k}\otimes U_2$. The entropy of independent strings is the sum of the entropies by direct expansion of their probabilities. Thus

$$
q^{\otimes k}\succeq p^{\otimes k}\otimes U_2\succ p^{\otimes k}.
$$

Cancellation and transitivity imply $q\succ p$.

If the entropies agree, append to $q$ an independent binary choice with probabilities $(1-\epsilon,\epsilon)$. Its entropy is strictly positive. The resulting law strictly exceeds $p$ for every $0<\epsilon<1$. Let $\epsilon$ tend to zero and drop impossible entries to obtain $q\succeq p$. Interchange the roles to get the tie.

Finally the Shannon ordering satisfies the assumptions. Independence maximises joint Shannon entropy for fixed marginals because the gap is the nonnegative relative entropy of the joint law from the product law. This proves existence as well as uniqueness of the ordering. ∎

### Recovering the numerical scale

Any strictly increasing transform of $H$ represents the same order. To specify an effective number, count $m$ equiprobable histories as $m$ and require $L(p^{\otimes n})=L(p)^n$ for independent repetitions. Let $m_n=\lfloor2^{nH(p)}\rfloor$. The ordering just proved places the repeated experiment between the uniform experiments on $m_n$ and $m_n+1$ outcomes. Thus

$$
m_n\le L(p)^n\le m_n+1.
$$

Taking $n$th roots and passing to the limit fixes $L(p)=2^{H(p)}$. Even here multiplication for arbitrary unrelated experiments need not be assumed.

## 4. The cost of choosing a rival

Give two binary records the same individual probabilities $(3/4,1/4)$. Compare the independent pairing P with the dependent pairing Q.

$$
P=\frac1{16}\begin{pmatrix}9&3\\3&1\end{pmatrix},
\qquad
Q=\frac1{16}\begin{pmatrix}8&4\\4&0\end{pmatrix}.
$$

Each row sum and each column sum is unchanged. One joint outcome disappears. The most probable outcome also becomes less probable. These two effects pull in different directions for different measures.

| Joint record | Shannon bits | Shannon effective count | Inverse collision probability |
|---|---:|---:|---:|
| Independent P | 1.62256 | 3.07920 | 2.56000 |
| Dependent Q | 1.50000 | 2.82843 | 2.66667 |

The reversal survives when all outcomes are possible. Replace Q by $(17,7,7,1)/32$ in row order. The marginals stay fixed, Shannon entropy is about 1.60032 bits and the inverse collision probability is about 2.63918.

The issue is whether dependence alone can increase the joint breadth when the laws of both records are fixed. For completed histories, one reason to favour independence is that learning the first result then imposes no statistical restriction at all on the second. A critic can still defend a measure that particularly rewards the suppression of a dominant outcome. The theorem identifies the exact cost of that choice. Any different continuous ordering that respects the other rules in §3 must, somewhere, rank a dependent joint record above the independent pairing of its marginals.

The same question applied only to perfect copies would be too weak. Both measures treat an exact copy as redundant.

## 5. Relation to existing results

The numerical characterisation by independence is established mathematics. [Aczél, Forte and Ng (1974)](https://doi.org/10.2307/1426210) characterise linear combinations of Shannon and Hartley entropies using symmetry, invariance to impossible outcomes, additivity and subadditivity. The Hartley term is the log of the number of positive entries. Continuity at zero removes it. [Müller and Pastena](https://arxiv.org/abs/1507.06900) give a related characterisation via majorisation and correlations.

The proof in §3 uses only ordinal comparisons as premises. Its relabelling argument is related to [Wilming's result on typicality and correlations](https://arxiv.org/abs/2205.08915), which gives a stronger exact marginal construction with a rank condition. Here convergence of the individual marginals is sufficient. This note makes no priority claim.

## 6. What this changes for Omega

**The grouping rule becomes a conclusion in either proof.** Section 2 asks about the contribution of an opportunity conditional on a route. Section 3 asks about the restrictions shared by two records. The proofs can stand separately. Using both is a check that the time and joint-system arguments select the same quantity.

The domain matters. These are results for a measure on all finite distributions of genuinely distinct histories. A permutation in §3 is a way of naming an existing record, with the entire mapping reversible. It is not a claim that an agent can physically transform one world into another for free. Comparing the independent product with a correlated version requires the rule to be defined on the mathematical product even when a particular local apparatus cannot create it. A ranking defined only on a restricted list of physically offered options may have many extensions.

The order proof assumes that breadth is insensitive to the content of a history after the physical distinctions and probabilities have been specified. A criterion that additionally values control, the location of a loss, or the topology of the continuation tree is outside that class. Literal distinction alone does not exclude such a criterion.

**Admission and counting.** The present argument calibrates a count on a declared record. Research note 4 asks how far a consistent calibration must extend to other carriers. To avoid a circle, calibrate on one class with the required closure, derive the grouping rule there, and state separately the requirement that counting in either order extends across physical carriers. A proof about the numerical count inside an already chosen grain cannot choose that grain.

**Comparisons across time.** Applying the result separately to each finite horizon fixes the profile at a chosen resolution and cadence. It does not by itself rank profiles which cross or whose difference fails to converge. Even the choice of how to take a limit matters. Let $H_A(n)=1$ and $H_B(n)=1-1/n$ for $n\ge1$. The difference of effective counts tends to zero. Append an independent fair bit at each step to both processes. The effective-count difference is multiplied by $2^n$ and now diverges. The ratio of the counts and the difference in their logarithms are unchanged. This gives a reason, internal to common-background cancellation, for comparing log gaps in Book I §6.5. A rule for which limiting gaps settle an ethical verdict is still required.

**Value.** The direction of ethical preference remains an additional claim. The strongest conclusion of the proofs is uniqueness of the measure of effective breadth, and hence of the ordering if that breadth is adopted as the criterion. They cannot decide whether it should be adopted.

## 7. Suggested manuscript placement

Use the two machines in §2 before the current probability weighting in Chapter 5. Ask which property of the machine has changed when the other half of the tree is divided. Give the derivation of $g_m(x)$ and retain Appendix A.2's rational refinement. The four-outcome example in §4 belongs with the objection about copies. The ordinal argument can stand in the formal appendix as a genuinely independent route.

[Numerical checks](verify.py) verify the two examples and the relabelling construction on small finite products. The proofs supply the general results.
