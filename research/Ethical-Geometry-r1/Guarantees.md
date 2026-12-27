# What can one plan guarantee?

*Companion to [The geometry of ethics](Geometry.md) · [All continuations](Continuations.md) · [Refusal](../Withdrawal-r1/Fallback.md)*

**The authority to choose a response in each circumstance is different from the ability to commit one plan that handles them all.** The order of the choices matters even if nothing about the physical outcomes changes.

## 1. Opposition and uncertain selection

Let $a$ be a complete feasible choice in A. Let $i$ range over the responses it might face. These can represent opponents, independently chosen interventions or a set of possible equilibrium outcomes when no selection mechanism is secured. Include all real randomness inside each law. The result of the pair is a visible law and a whole-prefix entropy $(p_{ai},h_{ai})$. Use $d,j$ in B, with pairs $(q_{dj},g_{dj})$. All lists are nonempty and finite.

For a common continuation table $0\le k_z\le b$ define

$$
f_{ai}=h_{ai}+p_{ai}\cdot k,\quad
e_{dj}=g_{dj}+q_{dj}\cdot k,\qquad
G_A=\max_a\min_i f_{ai},\quad G_B=\max_d\min_j e_{dj}.
$$

This is a guarantee. It is appropriate when that is the question being asked. For a known chance process the account uses the actual joint law instead. A guarantee of a right, the probable exercise of that right, and the whole-field consequences are distinct.

## 2. An exact test when the replies themselves can be hidden

For a fixed A choice $a$, let $R_a$ contain its pairs over all replies. For each function $s$ choosing one admissible reply $s(d)$ to **each** B choice, let $T_s$ contain those selected pairs, one per B choice. The function is a way to exhibit a weak point in each proposed guarantee. It never appears as a new physical signal. Then

$$
\boxed{\max_{0\le k\le b}(G_A-G_B)
=\max_{a,s}
\min_{\substack{(p,h)\in\operatorname{conv}R_a\\
(q,g)\in\operatorname{conv}T_s}}
\big[h-g+b\,\mathrm{TV}(p,q)\big].}
$$

**Proof.** At any fixed table write

$$
G_A-G_B=\max_{a,s}\min_{i,d}\{f_{ai}-e_{d,s(d)}\}.
$$

For each B choice the selector can pick its weakest reply independently. A's choice must withstand all its replies. Exchange the maxima over the table and $(a,s)$. For fixed $(a,s)$ use the finite separation argument in [the continuation proof](Continuations.md) on the list indexed by $(i,d)$. A mixture over pairs enters only through its two marginals. All pairs of marginals can be obtained by independent mixing. Maximising the resulting linear difference over the table gives $b\,\mathrm{TV}$. The mixtures certify inequalities, and do not grant either party new equipment.

Thus B guarantees at least as much as A under **every finite table** precisely when for each $a,s$ the two indicated hulls have a pair with $p=q$ and $h\le g$. To see necessity let $b$ grow and use compactness. For sufficiency use the pair at every bound. A finite model of guaranteed access can therefore be tested without pretending that the device can see an opponent's private strategy.

For example, A faces an adversary who sets a visible binary record to either value. B supplies a fair binary record with no adversary. Their guarantees are $\min(k_0,k_1)$ and $1+(k_0+k_1)/2$. B always guarantees more although it cannot reproduce either deterministic law. Applying the single-controller inclusion theorem to these two lists would answer the wrong question.

## 3. When a common intervention can be read

Suppose instead that there is a common list of challenges $i$, the challenge is externally fixed for each test, and the later instrument can use both the challenge and the complete physical record of the run. A row is now the tuple of laws $(P_i)_i$ achieved by one plan responding under the stipulated deadlines. Allow one continuation table per challenge. Then B weakly dominates A in worst-case score on all such tests **exactly when every A row is achievable by one B plan**.

For a positive A row use $k_i(x)=C+\log_2 P_i(x)$ with the same $C$ throughout, chosen to keep every entry nonnegative. This A plan achieves $C$ on every challenge. A B plan differing on even one challenge falls below $C$ there by the corresponding relative entropy. Finite lists make the gap strict. For zeros replace each target with a small uniform smoothing as in the [single-law proof](Continuations.md). The loss of the target tends to zero uniformly over the finite challenges. A mismatched B row retains a strictly positive loss somewhere. The converse follows by copying a best A row.

Consider two challenges, left and right. A can wait for the call and answer accordingly. B must preselect either left or right. Both can answer either particular call if told which one before they choose a plan. Only A can guarantee a correct answer across both. A device rewarding a match by one fresh bit exposes the difference. Removing the challenge from the reading removes this particular test.

## 4. When the new work changes the replies

The previous formulas require fixed response lists across continuation tables. That is a genuine restriction in ethics. A more valuable deposit can invite theft. A promised restoration can bring in new participants. An available override can deter investment before the dispute.

One finite extension is exact. List the complete strategy profiles first. If every condition for a response to be admissible is a comparison of affine functions of $k$, divide the box along their equality planes. Expected utilities on fixed finite profiles that are affine in the new outputs have this property. Include the faces separately, with the specified treatment of indifference. On each nonempty region the admissible lists are constant. For each $a,s$ there, maximise $v$ subject to the region and

$$
v\le f_{ai}(k)-e_{d,s(d)}(k)\quad\text{for every }i,d.
$$

For a relatively open region use its closure to calculate the supremum by continuity of these fixed functions. Test actual boundary values with their own lists. Take the greatest regional supremum. A positive value gives a strict reversal somewhere. Equality of the supremum does not ensure attainment. Arbitrary continuous mixtures, changing physical laws and nonlinear incentives require their own response analysis. There is no presumption that a comparison among all fixed tables remains valid after changing the game.
