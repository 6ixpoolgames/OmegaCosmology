# One field, three questions

*Omega Cosmology · Working derivations · 21 December 2026*

**There is an exact geometry behind the projection intuition. A recorded part of the field inherits a direction from the complete field by conditional averaging. The crucial term is how much further history each local result makes possible. A process can favour its own continuation while moving against that direction.**

Two other results specify when the quantity being projected has a physical and an ethical interpretation. A finite quantum system supplies a unique finest sharp record relative to specified tests under a strong disturbance condition. A comparison of finite records forces every strict Shannon verdict under the ordinal principles below. Extending those principles from interchangeable signals to all consequences is the ethical commitment at issue.

[Checks](checks.txt) · [Code](verify.py) · Framework audit

All logarithms use base two unless labelled ln. Compare feasible policies from one present through a common horizon. Include selectors, elapsed time, implementation and all changed joint records. Auxiliary comparisons in a representation proof are tests of a proposed rule on an extended domain. They supply no free equipment to an actual decision maker.

## I. When do strict differences in breadth suffice?

### 1. An ordinal theorem

Let A and B stand for finite complete records with their laws. Work first at one common end. Let $U^r$ denote r independent fair answers, $U^0$ a constant, and juxtaposition an independent product. The comparison can leave pairs undecided. It must have a transitive strict part. Lossless re-encoding of the same record preserves its status. No score for value, numerical utility, weighting of branches, ethical verdict at equal entropy or assumption of an optimal policy is used.

Require the following.

1. **Consistency across copies.** Appending or cancelling a common independent record preserves strict comparisons in both directions. If n independent copies of A strictly outrank n independent copies of B, A strictly outranks B. This last reflection is substantive for an incomplete order.
2. **Strict improvement within every class.** Suppose two alternatives have a common classification with the same law. In each class the remaining complete records under either alternative are equiprobable. If one side has at least twice as many such records in every positive class, prefer it. No verdict for a 101-to-100 improvement or for equal class sizes is required. A classification is a function of the retained record. It need not occur first in physical time.
3. **A disappearing opportunity.** Fix any integer $k\ge1$. On arbitrary sequences of common backgrounds, compare one extra fresh fair bit on an event of probability $1/k$ with one on an event whose probability tends to zero. Eventually prefer the former. The trigger facts are retained, the opportunities cost the same, and nothing further depends on which extra answer was given. The fixed-chance trigger may be correlated with other details of the background. This is stronger in that respect than the independent-selector test of [note 11](../One-Draw-r1/One_draw.md).
4. **A bound for small auxiliary records.** An independent record with at least twice as many equiprobable answers as the entire support of another record strictly outranks that other record. Adding independent extra detail without cost preserves this strict win. Only auxiliary records with polynomially many possibilities compared against exponentially many are needed. The rational-law proof below dispenses with this condition.

The domain must admit the indicated products, classifications and conditional additions. If evaluating physical processes with different causal roles, extending the second condition to those roles requires a defence. The most favourable interpretation is an end-of-process comparison of interchangeable signals. Even there, condition 2 is a judgement of better provision. Seven equally likely signals need not reproduce three equally likely answers by deterministic processing in a single trial.

**Result.** On this domain,
$$
H(A)>H(B)\quad\Longrightarrow\quad A\succ B .
$$
Conversely, ordering every strict entropy difference this way satisfies all the strict tests when the order is the strict entropy order. This is a characterisation of its strict implications. The proof makes no inference about whether equal numbers deserve equal ethical standing.

### 2. From a single extra bit to a rate

Fix $s=\lfloor\epsilon n\rfloor$ for $\epsilon>0$. Consider a background $W_n$ and an event $E_n$ of probability tending to zero. Let R be that background with $ks$ extra bits only on $E_n$, k fixed. Then $W_n U^s\succ R$ for large n.

Add a common independent uniform selector J on k values. Arrange the $ks$ slots in s groups of k. Replace the rare trigger in slot j of each group by $J=j$, one slot at a time. Other slots retain their inputs and outputs. At each comparison the rest of the record provides a common background. The new event has probability $1/k$ and the old event still has probability $P(E_n)$. If even one replacement failed for infinitely many n, selecting one offending slot for each such n would contradict condition 3. The final record has one independent fair answer per group and the common selector determines its placement. Cancel J. Taking k sufficiently large covers any fixed linear number of slots. There is no assumption about the expected ethical price of a bit.

### 3. Proof for arbitrary finite probabilities

Take n independent complete histories from A. Let $T_A$ record how many of each history occurred, without their order. Conditional on counts $t$, the number of equiprobable ordered records is
$$
C_A(t)=\frac{n!}{\prod_i t_i!}.
$$
The log size per copy converges in probability to $H(A)$. Indeed,
$$
\log C_A(T_A)=-\log P(A^n)+\log P(T_A).
$$
The first term divided by n is the average of n bounded independent surprises on positive support. Its variance goes to zero. There are at most $(n+1)^{|\mathrm{supp}\,A|}$ count vectors, so the probability that the second term is below $-\delta n$ is at most $(n+1)^{|\mathrm{supp}\,A|}2^{-\delta n}$. This is where the Shannon expression enters the proof. It is a fact about multiplicities.

Choose $0<4\epsilon<H(A)-H(B)$ and $s=\lfloor\epsilon n\rfloor$. Compare $X=A^n T_B$ and $Y=B^n T_A$ using independent auxiliary count records. Both determine a pair of counts with the identical product law. Within each class the respective numbers are $C_A$ and $C_B$. Except on an event E of probability tending to zero, $C_A\ge2^{3s+1}C_B$.

Give X an extra $ks$ fair bits only on E, with k fixed large enough that $ks>n\log|\mathrm{supp}\,B|+3s+1$ for large n. Call this R. Every class now has at least twice the size of the corresponding class of $YU^{3s}$. Section 2 gives
$$
A^n T_B U^s \succ R \succ B^n T_A U^{3s}.
$$
Since $2^s$ exceeds twice the support size of $T_B$ eventually, condition 4 gives $T_A U^s\succ T_B$. Hence the right side strictly outranks $B^n T_B U^{2s}$, which strictly outranks $B^n T_B U^s$ by condition 2. Cancel the common independent record and reflect the strict comparison back to one copy.

### 4. A shorter proof for rational laws without condition 4

Write the positive probabilities as $a_i/d$ and $b_j/d$ with common denominator d. A uniform record of $d^n$ outcomes, denoted D, can be classified by a string x of A outcomes with exactly $\prod_t a_{x_t}$ equally likely members in its class. The class law is $A^n$. It can separately be classified according to $B^n$ in the analogous way.

The log multiplicities per copy concentrate at $u_A=\log d-H(A)$ and $u_B=\log d-H(B)$ by averaging independent variables. Choose $u_A<u<v<u_B$ and $0<2\epsilon<v-u$. Put $l=\lceil nu\rceil$, $m=\lfloor nv\rfloor$, $s=\lfloor n\epsilon\rfloor$. In all but a vanishing fraction of A classes, $A^nU^l$ has at least twice the class size of D. Add $ks$ bits to those exceptional classes alone, k large and fixed, to make the win universal. By §2 and condition 2, $A^nU^{l+s}\succ D$. On the B classification, D has at least twice the class size of $B^nU^m$ except in a vanishing set of classes. The same repair gives $DU^s\succ B^nU^m$. Combining the two gives $A^nU^{l+2s}\succ B^nU^m$. Since $m>l+2s$ eventually, condition 2 and cancellation give the desired comparison.

### 5. What the foundations leave open

The count $1/\sum p_i^2$ favours four equal records over a record with mass $1/2$ and eight with mass $1/16$. Shannon gives the latter 2.5 bits against 2. The rival ignores names, admits every positive outcome, multiplies on independent products and prefers strictly larger uniform classes on the same background. It fails condition 3. Put mass $1/n$ on one record and spread the remainder equally over $n^4$ records. Include an independent fair selector. The rare record accounts for a fraction tending to one of the squared probability mass. Splitting that record on both selector values nearly halves the sum of squares. Splitting every record on just one selector value reduces the sum by only a quarter. A single rare opportunity therefore outranks the fixed half-chance.

This rival is compatible with anonymity. It can be used as a proposed ethical ranking even while accepting Shannon as the measurement of breadth. The physical fact of consequence and uncertainty about who will value what leave more than one trade-off open.

For named physical outcomes the harder premise is condition 2. If every class offers at least twice as many equiprobable complete histories, is the package always ethically preferable, even when it lacks an ability found on the other side? The theorem reduces that issue to the uniform case. It cannot answer it by relabelling the missing ability. Compare [note 31](../Ethical-Sufficiency-r1/Ethical_sufficiency.md) and the limits of replacement. Reflection from independent copies to a single irreplaceable choice is also substantive. The copies can be mathematical tests of a general rule even where no real apparatus can pool them.

For indefinite comparisons with strictly positive limiting difference, the finite result gives strict preference at every sufficiently late finite horizon. Treating eventual strict agreement as decisive for the ongoing comparison is a further temporal principle. It does not by itself permit interchange of conditioning and limits at unbounded random times, as [note 23](../Repair-and-Timing-r1/Repair_and_timing.md) shows.

## II. Which quantum distinctions can be treated as classical facts?

### 6. A basis-independent construction at one cut

Work in finite dimension on the physically admitted input space. A later test is represented at the present by an effect E, an operator with $0\le E\le I$ giving probability $\mathrm{tr}(\rho E)$. Pull all permitted future experiments back to this cut, including joint outcomes, adaptive protocols and any reference systems the comparison needs. Require preservation for all input states on that space, or a set that separates operators there. A single prepared state in general cannot certify this property.

Specify a unital matrix algebra $\mathcal R$ of sharp labels that can be read now. Assume its permitted projective readings include the ideal block measurement described below and joint reading of compatible labels. Let $\mathcal A$ be the unital adjoint-closed algebra generated by the present reading algebra and the effects of all tests to be preserved. Taking this algebra is just a way of imposing simultaneous commutation. It grants no physical access to an arbitrary product of laboratory operations. The prime denotes the operators commuting with every element.

**Theorem.** The unique finest sharp record readable now that can leave every specified test unchanged when the label is ignored consists of the minimal nonzero projections of
$$
\mathcal Z=\mathcal R\cap\mathcal A'.
$$
Because $\mathcal R\subseteq\mathcal A$, this is a commutative algebra in the centre of $\mathcal A$. If $\mathcal R=\mathcal A$ it is precisely the centre.

For a sharp partition $\{P_i\}$ the ideal unread measurement removes off-diagonal blocks. Its action on effects is $\mathcal D(E)=\sum_iP_iEP_i$. The condition $\mathcal D(E)=E$ is equivalent to $[P_i,E]=0$ for every i. To see necessity even for a general instrument that reports the sharp labels exactly, write its measurement operators as $K_{ia}$ with $\sum_a K_{ia}^\dagger K_{ia}=P_i$. Then $K_{ia}=K_{ia}P_i$, since each vanishes on the kernel of $P_i$. Every effect after the unread instrument is block diagonal. If the original effect is preserved it must already be block diagonal. Conversely the ideal unread measurement preserves any such effect. This uses the usual [Lüders nondisturbance condition](https://arxiv.org/abs/1304.0054).

Thus every allowed label projection is in $\mathcal Z$. Simultaneously diagonalise this commutative algebra and group indices that agree on all its operators. The projections onto these groups belong to the algebra, by spectral projection of a separating linear combination. They jointly refine every allowed record. Born weights $\mathrm{tr}(\rho P_i)$ give the classical probabilities. A common unitary change of coordinates conjugates all operators and leaves the weights unchanged.

There is even an exact obstruction. If the allowed tests generate the full matrix algebra, the only operators commuting with all matrix units are scalar multiples of the identity. The universal undisturbed record has one cell. This says that no nontrivial sharp question can be copied under this test without sacrificing some experiment. It says nothing about determinism of the universe. Actual measurements and their later records are physical processes of their own.

For example, allow every operation within each of two sectors but no coherent test relating them. If the sector label is readable, the block algebra $M_2\oplus M_2$ gives precisely two cells. One new effect with a nonzero off-block entry forces the two scalar coefficients of a commuting central operator to agree. The two cells collapse to one. The observer's coordinates were never used to choose a basis.

### 7. Histories and uncertainty in the test family

For one actual programme, use common unitary evolution on an enlarged space including controllers and records. Treat every later label as a permitted test at every earlier cut, with future choices fixed consistently throughout the comparison. Pull all projectors back to one time. Earlier record projectors then commute with later ones. Their products are joint projectors, and summing over any later slot gives the earlier marginal by $\sum_iP_i=I$. This produces ordinary prefix probabilities on any such finite grid.

This construction presupposes compatible controls and the same future test family as the horizon grows. If the tests only become available after modifying the universe, distinguish that modified programme. For nonunitary descriptions one must check the joint instruments or supply a common dilation with these properties. Merely pulling projectors through an arbitrary noisy channel may turn them into nonprojective effects. This construction addresses readable records, whereas [note 20](../Quantum-Omega-r2/Histories.md) addresses paths and interference through a specified history interface. Neither recovered labels nor their entropy determine the entire quantum process.

**A verdict without a unique resolution.** Keep the readable algebra and dynamics fixed for each course. Suppose every admissible set of protected tests lies between a smaller family and a larger family by inclusion. More tests to preserve mean a smaller commuting algebra. The larger family gives the coarsest endpoint record and entropy $H^-$. The smaller family gives the finest endpoint record and entropy $H^+$. For compatible joint grids, every intermediate record refines the first and is a coarsening of the second. Hence
$$
H_A^- - H_B^+ \ \le\ H_A-H_B\ \le\ H_A^+-H_B^- .
$$
A positive lower bound certifies A across every intermediate description. Similarly a negative upper bound certifies B. When the restrictions are linked between courses, overlapping intervals are inconclusive. An indefinite comparison needs a persistent margin and the stipulated limiting comparison. Changing which labels are readable at the same time as changing the tests may destroy nesting.

### 8. A finite tolerance certificate

Take fixed Hermitian generators $E_1,\ldots,E_m$ of $\mathcal A$, including generators for all present tests. Use the unnormalised Hilbert–Schmidt norm $\|X\|_2^2=\mathrm{tr}(X^\dagger X)$. On $\mathcal R$ set
$$
\gamma=\min_{X\perp\mathcal Z,\ \|X\|_2=1}
\sum_j\|[X,E_j]\|_2^2 .
$$
If the complementary space is nonempty this minimum is positive by finite dimensionality and the definition of the kernel. Otherwise every candidate already belongs to $\mathcal Z$.

For any projective partition in $\mathcal R$, use its ideal unread map and define $\epsilon^2=\sum_j\|E_j-\mathcal D(E_j)\|_2^2$. Then
$$
\boxed{2\epsilon^2<\gamma\quad\Longrightarrow\quad
\text{the partition can only group cells of the exact record.}}
$$
Indeed
$$
\gamma\sum_i\mathrm{dist}_2(P_i,\mathcal Z)^2
\le \sum_{ij}\|[P_i,E_j]\|_2^2=2\epsilon^2.
$$
Each off-block entry appears twice. All $P_i$ commute with the central cells. In a cell of dimension d let their ranks be $r_i$, with sum d. The closest central approximation on that cell is $(r_i/d)I$. The contribution of the cell to the sum of squared distances is $d-\sum_i r_i^2/d$. A genuine split costs at least $d-((d-1)^2+1)/d=2-2/d\ge1$. This proves the certificate.

The bound is tied to a specified set of generator tests and its normalisation. A uniform probability error bound $\eta_j$ for generator j over all states implies Hilbert–Schmidt error at most $\sqrt{\dim\mathcal H}\,\eta_j$. Small error on a few prepared states supplies no such bound. The gap can be arbitrarily small near a disappearing interference channel. No dimension-independent threshold or universal physical test family is asserted.

## III. One field and its projections

### 9. An exact local direction

Fix a complete finite classical record X and a positive law p on its support. A local description is $Z=f(X)$. It can be a lineage, a population, a surviving capacity or a local observer's record. A local result z has mass $p_z$. Define
$$
I(x)=-\log p_x,\qquad
G(z)=\mathbb E_p[I(X)\mid Z=z]=-\log p_z+H_p(X\mid Z=z).
$$
The last identity is the chain rule on one cell. The first term depends only on the frequency of the visible result. The second includes **all** conditional distinctions the projection discarded.

For any smooth variation of p on the same support let $u(x)=\dot p_x/p_x$. Its average is zero. Direct differentiation gives
$$
\dot H=\mathbb E_p[u(X)(I(X)-H)].
$$
Because $L=2^H$, its differential is the same expression multiplied by $(\ln 2)L>0$. In probability coordinates use the Fisher inner product $\langle v,w\rangle_p=\sum_x v_x w_x/p_x$. In relative coordinates u this is ordinary expectation of products under p. The gradient of H in relative coordinates is $I-H$. Its orthogonal projection onto the zero-mean variations that depend only on Z is
$$
\boxed{\mathbb E_p[I-H\mid Z]=G(Z)-H.}
$$
To prove this, multiply the residual $I-G(Z)$ by any function of Z and sum within each class. Every term vanishes after conditioning. A perturbation depending only on Z keeps the conditional laws within classes fixed to first order. More general changes include a residual contribution from those conditional laws.

If $W=g(Z)$, projecting directly onto W gives precisely the result of projecting through Z and then onto W. This follows by summing conditional averages over each W cell. For overlapping, nonnested local records this identity need not hold. Use their joint refinement and account for shared information once. An observer who sees only $p_z$ generally cannot calculate G.

**Why this metric?** Ask that permutations preserve lengths and that a mathematical refinement splitting an outcome in fixed proportions preserve lengths of the old tangent vectors. At a uniform distribution on N points, permutation symmetry gives the squared length $c_N\sum v_i^2$ on the zero-sum plane. Splitting each atom into k equal parts forces $c_{Nk}=kc_N$. Common multiples give $c_N=cN$. For rational $p_i=n_i/N$, split atom i equally into $n_i$ parts and each tangent entry into $v_i/n_i$. The resulting uniform squared length is $c\sum v_i^2/p_i$. Continuity gives the general formula. This is the finite argument behind [Čencov's characterisation](https://link.springer.com/article/10.1007/s41884-023-00106-z). The refinement preserves distances along old directions, not necessarily the entropy of a physically added record. The metric concerns probability changes. Real costs can restrict or reprice the accessible directions.

### 10. Selection and the exact finite change

Let the physical frequencies of classes change by reweighting $q_z=p_z w_z/\bar w$, where $w_z\ge0$ and $\bar w=\sum p_z w_z>0$. The distribution of the rest of the world conditional on z may change as well. For $q_z>0$ require $p_z>0$. Then
$$
\boxed{
H_q(X)-H_p(X)
=\frac{\operatorname{Cov}_p(w,G)}{\bar w}
-D_{\rm KL}(q_Z\Vert p_Z)
+\sum_z q_z[H_q(X\mid z)-H_p(X\mid z)].
}
$$
Only positive q terms need be evaluated. Expand the entropy of the q marginal as its cross entropy against p minus relative entropy. Add the q mean conditional entropy and subtract the p expression. The first term is the change in mean G by reweighting, using the same covariance identity as the [selection term in the Price equation](https://pmc.ncbi.nlm.nih.gov/articles/PMC3354028/). The last term includes changes to the source, population interactions, displaced production and transmission. The divergence measures the error in extrapolating the tangent of marginal entropy to the new law. It is no additional ethical penalty.

* For pure reweighting, the covariance must exceed $\bar w D_{\rm KL}$ for a strict gain. With smooth weak selection $w=1+\epsilon f$ the derivative at zero is $\operatorname{Cov}_p(f,G)$.
* Literal equality of the local selection direction and the projected gradient up to positive scale requires $f-\mathbb E f=c(G-H)$, $c>0$, on the available classes. More generally compare their projections onto the feasible tangent subspace. A positive covariance means uphill movement. It does not imply identical directions.
* Any reweighting that favours the higher G classes in the same order has nonnegative first variation, since the covariance is half the mean of $(f(Z)-f(Z'))(G(Z)-G(Z'))$ for independent Z and Z'. A finite step along an ascent direction can still overshoot.
* An actual census fraction is not automatically the probability of a complete physical outcome. Apply the formula to the law of a recorded population event or a physically specified sampling procedure. Selection within one history and a comparison between two policies can be different operations. On a real change of support use the chain rule directly before taking differences.

A stronger linkage to decisions comes from resolving X as successive outcomes. For any differentiable policy parameter on fixed support let $u_t=\partial_\theta\ln p_\theta(X_t\mid X_{<t})$. Each has conditional mean zero. Expanding the joint log likelihood and averaging the later surprises gives
$$
\partial_\theta H(X_{1:T})=
\sum_t\mathbb E\!\left[u_t
\left(-\log p_\theta(X_t\mid X_{<t})+
H_\theta(X_{t+1:T}\mid X_{\le t}=x_{\le t})\right)\right].
$$
In this expression the conditional entropy is evaluated at the realised prefix. Earlier surprise terms vanish by conditional centring. Every change of a transition law must enter, including the response of other processes. The equation supplies a direction for pairwise comparisons without requiring the existence of a globally best policy.

### 11. The exact role of persistence

Take an early recorded survival gate with probability p and conditional whole-field entropies $C_T$ on continuation and $D_T$ on loss. Assume both conditional laws remain fixed as the gate is adjusted, and charge everything elsewhere. Then
$$
H_T(p)=h_2(p)+pC_T+(1-p)D_T,\qquad
H_T'(p)=\log\frac{1-p}{p}+C_T-D_T .
$$
If all gate probabilities are available with these terms unchanged, the unique maximum is
$$
p^*=\frac{2^{C_T}}{2^{C_T}+2^{D_T}}.
$$
This is a conditional maximum on a particular gate, not a requirement that every comparison have a maximiser. At a finite horizon with both entropies finite, the last increment towards certainty can be costly in immediate breadth. For any fixed $q>p$, the full gain is $h_2(q)-h_2(p)+(q-p)(C_T-D_T)$. If $C_T-D_T\to+\infty$, every such fixed improvement eventually wins. This remains true if the net omitted changes are bounded below by a fixed constant. It need not hold when changing survival also changes the conditional work by an unbounded amount.

For example, increase p from 1/2 to 4/5. With no further distinctions in either case the entropy drops from 1 to about 0.722 bits. If survival instead enables four fresh bits and extinction none, the entropy rises from 3 to about 3.922 bits. The same two observed survival frequencies fit both comparisons. There is no function of those frequencies alone that always determines the direction. With four extra bits, the best freely selectable survival probability here is $16/17$. A fixed command, a source operating even on failure, or a cost of implementing those odds requires its own account.

This identifies a sufficient path from selection to persistence to lushness. The capacity must gain representation in a way that increases its chance of continuing. Its continued presence must generate a sufficient conditional advantage over the entire alternative, including other uses, a spare, rediscovery and effects on the host. In the cancer case a clone's score can rise while the omitted conditional term falls. [Note 59](../Source-and-Selection-r1/Source_and_selection.md) isolates such a change in the accounting of a productive mechanism. [Note 69](../Universal-Surplus-r1/Replacement_balance.md) can certify a surplus without inspecting every future policy under its stock assumptions. [Note 71](../Exploration-and-Criticality-r1/A_recurring_cycle.md) shows the importance of rediscovery.

## IV. The combined statement

At a finite horizon take the physical family of jointly readable records and the actual policies from one common present. If A has a positive lower margin in joint entropy against B across every admitted description, the direction is robust to that ambiguity. For any description with a common local question and the stated support condition, the finite identity in §10 locates exactly how much of the margin comes from reweighting and how much comes from a changed conditional world. Under §1's ethical comparisons that strict lead suffices. No global maximiser is needed.

The three open applications are now explicit. Justify the ethical comparison of complete classes carrying different causal roles. Establish which quantum questions are physically available and how stable the verdict is across them. Establish what the selected process actually does to the conditional remainder of its world. None can be inferred solely from success on the other two.

The ordinal proof was developed with Sol. These are finite derivations and a synthesis of existing work. The mathematical ingredients include established entropy, measurement, information geometry and selection identities. No claim of historical priority, empirical confirmation or universal choice of physical interface is made.
