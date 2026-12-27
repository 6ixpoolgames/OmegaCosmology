# Can the local relations determine the whole?

*Omega Cosmology · Working theorem · 21 December 2026 · Developed with Sol*

**A local test on two nearly fair binary records determines the strict order of finite fields, under the regularity and composition assumptions below.** The test lets either direction win. The orientation comes from one separate judgment about a fair distinction and certainty.

The test has ethical content. Two patterns of dependence can carry the same amount of information and favour different outcomes. May that difference alone turn a gain for the whole field into a loss? This is a sharper question than whether the field ought to maximise lushness.

[Proof without a differentiable score](Ordinal.md) · [Local readings](Readings.md) · [Prior relation result](../Relation-and-Observer-r1/Relation_and_observer.md) · [Checks](checks.txt) · [Code](verify.py)

## 1. The sign changes with the question

Hold the individual laws of two records $X,Y$ fixed. Then

$$
H(X,Y)=H(X)+H(Y)-I(X;Y).
$$

Every extra bit that one record tells us about the other removes exactly one bit from what both together leave to be resolved. A perfect copy of a fair bit is an excellent report and supplies zero additional bits once the first bit is known. If the copy later enables a response, include the response and its consequences before comparing policies.

So the instruction to improve every predictive relationship cannot simply be carried over to the field. Here is a weaker way to use a local relationship.

## 2. One local test

Take four complete histories. Hold their total chance and everything outside them fixed. Conditional on being in the four, write their probabilities as

$$
P(t)=
\begin{pmatrix}
a^2+t & ab-t\\
ab-t & b^2+t
\end{pmatrix},\qquad a+b=1.
$$

Both binary records have the same bias. At zero they are independent. Positive $t$ puts more mass on agreement, negative $t$ on disagreement. No individual frequency changes. Use only biases arbitrarily close to fair, within some fixed open neighbourhood.

There are two ways to introduce a weak relationship of a given size. Indeed, writing $I(t)$ for the information shared by the records,

$$
I'(t)=\log_2\frac{(a^2+t)(b^2+t)}{(ab-t)^2}.
$$

Subtracting the denominator from the numerator gives $t$. Thus the two sides each reach every sufficiently small positive information level exactly once.

> **Local question.** Starting from independence, can one of these departures be strictly better for the whole field and the other strictly worse, solely because of which outcomes now tend to occur together?

The proposed restriction rules out that split verdict for sufficiently weak matched departures in every such four-history context. Both could win, both could lose, or the comparison could remain undecided. It prescribes no size for the change. It needs no verdict between the two departures.

The proof only needs arbitrarily small opposite departures without a split verdict, even at unmatched strengths. The use of equal information in the question connects it to [the local observer argument](../Ordinal-Exchange-r1/Ordinal_exchange.md). No formula for the size of a relation is required to apply the weaker version.

## 3. What else is required

Compare two available policies from the same present, with the same criteria for admitting consequences and the same finite end. Include the physical costs, downstream effects and any relevant differences in how the policies were selected. Ask whether an ethical **order on these resulting probability laws** can meet the following conditions.

1. **Domain and symmetry.** The order extends to finite probability descriptions. Permutations and impossible outcomes make no difference. A ranking sensitive to extra causal structure beyond the law of the admitted histories would need a separate argument for this reduction.
2. **Common independent background.** Pairing both laws with the same independent law preserves strict comparisons. We need this on mathematical descriptions, including ancillary records with very unequal probabilities. A pair of real policies need never generate such an auxiliary record.
3. **Smooth comparison.** On each finite simplex a continuous scalar represents the comparison, including at its boundary. At positive nonuniform laws it is continuously differentiable, with a nonzero derivative in some probability-preserving direction. This last condition concerns the existence of a regular representation. No derivative at uniformity or at a zero probability is needed.
4. **Direction.** A fair binary distinction ranks above certainty with everything else fixed.

No rule for adding ethical utilities, multiplying counts or trading one history against another appears here. Smooth representation is a substantive restriction. [The second proof](Ordinal.md) avoids it by using stronger ordinal local judgments.

**Theorem.** Under these four conditions and the test in §2, every strict finite Shannon comparison holds for the whole field. In particular, with $H$ in bits and lushness $L=2^H$,

$$
H(q)>H(p)\quad\Longrightarrow\quad q\succ p.
$$

Reversing the single direction judgment reverses the order. We use the result for strict comparisons. A continuous scalar on laws also takes equal values at equal entropy under these assumptions. At the boundary this follows by approximating an equal pair by strict comparisons of either sign, except at certainty and uniformity where symmetry suffices. Adopting this entire representation as an exhaustive ethical order would therefore settle ties by assumption and implication together. The manuscript's treatment of ties remains open.

## 4. Proof

### Step 1. At independence the first derivative must vanish

Write $W$ for a representing score on the current simplex. At an interior nonuniform law represent its derivative by numbers $g_i$ so that a small change $v$ with $\sum_i v_i=0$ has derivative $\sum_i g_i v_i$. A common constant in all $g_i$ is irrelevant. Equal probabilities have equal $g_i$ by permutation symmetry.

In §2 the direction is $(1,-1,-1,1)$ times the mass of the four histories. If the derivative in that direction were nonzero, every sufficiently small step to one side would be a strict gain and every sufficiently small step to the other a strict loss. This contradicts the local test. Hence

$$
g_{00}+g_{11}=g_{01}+g_{10}.
$$

This argument says nothing about the sign of the second derivative. Even a local minimum at independence was allowed.

### Step 2. The logarithm emerges

First take a positive nonuniform law whose probabilities are proportional to $e^{-hk_i}$, with integers $0\le k_i\le K$, minimum zero and maximum $K$. Choose $h>0$ sufficiently small. Pair the law with an independent record having two labels of weight proportional to $e^{-ht}$ at each integer $t=0,\ldots,K+2$.

Every product cell at level $j=k_i+t$ has the same probability. The levels run without gaps from zero to $2K+2$, with at least two cells at each. Write $g_j$ for their common derivative coefficient. Choose four cells at levels

$$
j,\quad j+1,\quad j+1,\quad j+2.
$$

Their relative probabilities are $1,r,r,r^2$ with $r=e^{-h}$. This is precisely the independent table of §2 with $a=1/(1+r)$. We can make it as close to fair as required. Step 1 gives

$$
g_j-2g_{j+1}+g_{j+2}=0.
$$

Thus $g_j=A+Bj$ at every level. Regularity implies $B\ne0$. Equal ratios of probability now give equal differences of marginal standing. This is where the logarithm enters.

### Step 3. Remove the auxiliary record

Let $R$ denote the background with masses $R_{tc}$. Vary the original law by $v$ while holding $R$ fixed. The derivative in the enlarged simplex is

$$
\sum_{i,t,c}v_i R_{tc}[A+B(k_i+t)]=B\sum_i k_i v_i.
$$

The entropy derivative on the original simplex is $(h/\ln 2)\sum_i k_i v_i$. The enlarged derivative is therefore a nonzero multiple of the entropy derivative.

The original ethical derivative and the enlarged derivative must be positive multiples of one another. Otherwise two nonzero linear forms would have opposite strict signs on some direction. Taking a sufficiently small step there would contradict preservation of strict comparisons. This uses no common numerical units across different simplexes.

Laws of the displayed exponential form are dense. For any positive law round $\ln(p_{\max}/p_i)/h$ to an integer and renormalise as $h$ tends to zero. Continuity of the derivatives gives parallelism throughout the positive nonuniform region. Both derivatives remain nonzero there.

### Step 4. From a direction to every strict comparison

Sort the laws in decreasing probability. The sorted positive nonuniform region is convex, and the factor relating the two derivatives is continuous and nonzero there. It has one sign in each dimension.

Here is a path showing why local agreement suffices. For sorted positive $p,q$ with $H(p)\le H(q)$ and $q$ nonuniform, put

$$
z(t)=(1-t)p+tq,\qquad m(t)=(1-t)H(p)+tH(q).
$$

By concavity, $H(z(t))\ge m(t)$. Move $z(t)$ toward certainty on its first coordinate just far enough to reach $m(t)$. Entropy decreases strictly with negative derivative along that line, since mass moves to a largest entry and at least one donor is smaller. Thus the required fraction is unique and smooth in $t$, with value zero at both ends. The resulting positive path has entropy exactly $m(t)$. Along it the score derivative is the factor from Step 3 times $H(q)-H(p)$. This proves the strict comparison in the direction of that factor. For equal entropies it proves equality of scores.

A negative sign in any dimension would contradict the direction judgment in §3. Approximate a padded fair coin and padded certainty by positive laws with the same small uniform admixture. In dimension two take a slightly biased coin approaching fairness to avoid a uniform endpoint. A negative sign would put the near-certain law above the near-fair one. Continuity forbids the resulting weak reversal in the limit.

Finally approximate arbitrary boundary or uniform endpoints by positive nonuniform ones. To retain strictness choose **two** positive nonuniform intermediate laws with entropies strictly inside the gap and strictly ordered. Continuity gives the two outer weak inequalities and the interior comparison is strict. This completes the proof.

### A variant allowing flat derivatives

Drop the nonzero-derivative requirement if adding a common independent background also preserves equality of scores. This additional assumption applies to a scalar model. It need not be made for an ethical comparison that leaves ties open.

Suppose the score derivative and entropy derivative are linearly independent somewhere. They remain so on an open set. There is an open interval of biased binary laws on which the binary score strictly increases toward fairness, by the mean-value theorem and the direction judgment. Choose a fine geometric law $p(h)$ in the first open set and a binary law $b(h)\propto(1,e^{-jh})$ in the second interval, using the same small $h$ and an integer $j>0$. Keep the integer indices fixed and vary $h$ in a short interval preserving these properties.

Use a ladder $R(h)$ as in Step 2, now ending at $K+j+2$. Both $p(h)\otimes R(h)$ and $p(h)\otimes R(h)\otimes b(h)$ have consecutive levels with repeated cells. At either product a nonzero derivative would, by Steps 2–3, force the original derivative to be parallel to the entropy derivative. Hence both product derivatives vanish throughout the interval and both product scores are constant there. Equality of the first product scores survives adjoining the same binary law. Strict variation of the binary score must then strictly change the second product score. This is a contradiction.

So every derivative is parallel, allowing a zero factor. The equal-entropy path in Step 4 makes all positive laws of equal entropy in a fixed dimension equal in score. For a small positive gap $H(q)-H(p)$, choose binary laws $b\succ b'$ inside the increasing interval with precisely that entropy gap. Then $p\otimes b$ and $q\otimes b'$ have equal entropy. Also $p\otimes b\succ p\otimes b'$. The scalar order on $p,q$ and preservation of both strictness and equality force $q\succ p$. Subdivide larger gaps and use Step 4 at the boundary. This variant was developed by Sol.

## 5. A rival and the price of refusing the test

Keep the previous mutual-information ranking for **every reading**. Rank whole fields by

$$
W_2(p)=-\log_2\sum_i p_i^2.
$$

This is the negative log chance that two independent draws coincide. It is smooth and anonymous, cancels independent backgrounds, favours every genuine split and prefers a fair bit to certainty. It accepts all the preliminary conditions of §3. It fails the new restriction.

In the table of §2 the change in collision probability is exactly

$$
\sum_i P_i(t)^2-\sum_i P_i(0)^2=2t(a-b)^2+4t^2.
$$

For any bias, however slight, a small positive $t$ lowers $W_2$ and a sufficiently small negative $t$ raises it. Both departures make one record informative about the other. Choose their strengths for equal information. This rule still changes its ethical verdict with the direction of association. It rewards reducing the concentration of the most likely histories even at a cost in joint breadth.

With margins $(0.55,0.45)$, moving from independence to $t=-0.0025$ changes the four probabilities from $(0.3025,0.2475,0.2475,0.2025)$ to $(0.30,0.25,0.25,0.20)$. The two criteria give opposite strict verdicts. [The numerical check](checks.txt) also finds the opposite departure of equal information.

### Can any actual decision tell the matched relations apart?

Yes. Read the row and decide whether to take a bet on the column. For the negative departure above and the matched positive departure $t\approx0.002500340178$, the best posterior chances are

| Bet pays one unit on | Negative departure | Positive departure | Sure alternative |
|---|---:|---:|---:|
| First column | 0.555556 | 0.554546 | 0.555 |
| Second column | 0.454545 | 0.455556 | 0.455 |

Only the negative departure lets the first bet beat its sure alternative on any observed row. Only the positive departure does so for the second bet. Each can be ignored. Neither has a unilateral advantage in every decision problem. These are tests of potential use. If a real policy runs a bet whose later consequences differ, include those consequences and compare the enlarged records anew.

This example matters for the inference. Someone can care about whether common occurrences reinforce one another. Even an anonymous rule can distinguish concentration from dispersion without identifying a favoured person or outcome. Observer symmetry and agreement about information do not prohibit that extra consideration.

## 6. What this establishes for Omega

The earlier [ordinal breadth theorem](../Uniqueness-of-Lushness-r1/Uniqueness_of_lushness.md) granted independence the greatest breadth at fixed marginals in every dimension. The [three-history theorem](../Futures-Within-Futures-r1/Three_outcomes.md) took the sign of local Shannon comparisons as input. Here the local restriction never names a winner. The only positive direction supplied explicitly is the fair fork over certainty. Any smooth rival satisfying the other assumptions and reversing a strict comparison must produce an opposite verdict on the two sides of independence somewhere, for arbitrarily small biases and weak relations.

The difficult point is whether the *kind* of association can matter independently of its strength when every further consequence has been counted. An ordering of the informational part of each relationship alone leaves this unanswered. A richer ordering of causal geometry could also dispute that terminal probability laws exhaust what matters. Those are substantive objections with identifiable targets.

The test ranges over arbitrary four-history groupings, including groups with no corresponding physical switch. This is a geometric extension of an order on descriptions, as in [the adjustability discussion](../Physical-Adjustability-r1/Geometry.md). It supplies no policy with a free control. The theorem can be reapplied at each common finite end. It supplies no horizon rule for crossing profiles, quantum choice of records or empirical verdict about a particular intervention.
