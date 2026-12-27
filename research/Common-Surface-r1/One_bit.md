# A common fair bit tests the entire finite order

*Companion proof to [What the derivations have in common](Common_surface.md) · 22 December 2026*

**A disagreement about two complicated distributions can always be exposed by a very small conditional addition, under the assumptions below.** The added uncertainty is one fair bit on an event of probability at most $\epsilon$ for any fixed $\epsilon>0$. The apparatus or mathematical description in which we find the test can be large. The result does not promise that attaching a bit directly to the original pair will reverse its order.

## 1. Exact statement

Take a continuous complete transitive ranking on finite laws. Continuity here means that weak comparisons survive limits on fixed finite alphabets, including zeroes. Assume the following.

* A relabelling or null outcome makes no difference.
* Appending the same independent record to both alternatives preserves strict comparisons.
* Splitting any positive atom into two positive parts, retaining the original outcome and everything else, is strictly favourable.

Define a **test** as follows. A retained binary flag has the same probability $r$ of being active under both alternatives, $0<r\le\epsilon$. Conditional on the flag, the alternatives can have arbitrary different continuation laws. When active, a separate process generates a fresh fair bit kept in the complete history. When inactive it does nothing. There is no further interaction, use or change of cost. Compare the two alternatives before and after the common addition.

The ranking applies to the mathematical space of probability descriptions. The flag may be *any* recorded event of matching mass. In each comparison draw a common flag first and then the stipulated conditional laws. This realises both descriptions from the same starting distribution. It does not claim that the flag is a common physical cause in every other realisation of these laws. A rule on causal histories may reject the generality of this test.

**Theorem.** For any fixed $\epsilon>0$ the following are equivalent under these assumptions.

1. No test turns a strict preference into the opposite strict preference.
2. Every higher finite Shannon entropy is strictly preferred.

There is no assumption about which side wins at independence or how much probability a branch should contribute. The mathematical model with a complete continuous ranking also implies indifference on equal entropies. Section 6 distinguishes a result for strict partial comparisons.

For the easy direction, a test adds exactly $r$ bits to both entropies. At an entropy tie a strict preference is impossible in this model under condition 2. Otherwise a sufficiently small split of the disfavoured law would leave the original strict comparison intact by continuity but give the disfavoured side a strict entropy lead. Thus 2 implies 1.

### A strict verdict cannot be lost along the way

Use $r<1$ throughout the construction. If $X\succ Y$, split an atom of $Y$ outside the active event into a large and a sufficiently small piece, giving $X\succ Y^+$. This is possible by continuity at a padded zero. The same flag is available. After adding the bit the test gives $X'\succeq (Y^+)'$. The tiny split still strictly improves on $Y'$. Therefore $X'\succ Y'$. This argument needs a complete comparison and a test that allows nonuniform conditional backgrounds.

## 2. Reduce any rational pair to a single residual difference

Let $p,q$ be finite rational laws after deleting zeroes. Suppose $\Delta=H(p)-H(q)>0$. Choose a common denominator $M$ of their entries and an integer $K$ such that $K/p_x,K/q_y$ are integers for every entry. Arbitrarily large common multiples are available.

Use a uniform recorded selector with $M$ cases. The first policy supplies a uniform conditional record of size $a_i$ in case $i$. For each $x$ put $K/p_x$ on exactly $M p_x$ of the cases. Choose the second list $b$ from $q$ in the same way. Every leaf in the group for $x$ has probability $p_x/(MK)$ and there are exactly $MK$ such leaves. The two laws are therefore $p$ and $q$ each paired with the **same** independent uniform record of size $MK$, up to a bijection. Moreover

$$
\frac{1}{M}\log_2\frac{\prod_i a_i}{\prod_i b_i}=\Delta.
$$

Here is a direct construction without copies. Give both policies a common, independent conditional draw of size

$$
k_i=\prod_{j<i}a_j\prod_{j>i}b_j
$$

in case $i$. Compare case $i$ of the first augmented list with case $i+1$ of the second, wrapping around at the end. Equal-probability cases can be permuted. Then

$$
a_i k_i=b_{i+1}k_{i+1}\quad (i<M),\qquad
a_Mk_M=\prod_i a_i>\prod_i b_i=b_1k_1 .
$$

Thus every conditional count except one is exactly matched. The only residual comparison is between two uniform menus in one case. If a rule strictly prefers the larger menu and originally preferred $q$, this **single** common conditional addition forces a reversal. For the reverse entropy gap exchange the roles. The product obstruction also proves that a componentwise strict advantage after such a permutation cannot be constructed against the sign of $\Delta$.

This result concerns one common mechanism with possibly many outputs. For just fair binary additions we need one more construction.

## 3. Replace the general mechanism by rare fair bits

Suppose, to obtain a contradiction, that $q\succ p$. Then $q^n\succ p^n$ for independent products by replacing one factor at a time. Choose $n$ with $n\Delta>1$. Apply §2 to these products, taking $M$ large enough for $1/M<\min(1,\epsilon)$.

Put $b_{M+1}=b_1$. Choose integers

$$
d_i=\left\lfloor\log_2(a_i/b_{i+1})\right\rfloor.
$$

Their sum is positive because the mean of the unfloored terms is $n\Delta>1$. Set $e_1=0$, $e_{i+1}=e_i+d_i$ for $i<M$, and shift all $e_i$ by a common constant to make the minimum zero. At the wrap the required difference $e_1-e_M$ is strictly smaller than $d_M$. Therefore

$$
A_i=a_i2^{e_i}\ \ge\ B_{i+1}=b_{i+1}2^{e_{i+1}},
$$

with at least one strict inequality. Each doubling is a common fair bit on a single selector case. Every addition preserves the original strict preference by §1. But the final lists are ordered in the opposite direction if more equiprobable outcomes in any one otherwise identical case are strictly preferred.

This proves the rational step under that simple additional dominance premise. It would be a mistake to infer it directly from splitting. A uniform three-way record does not refine a uniform two-way record. Section 4 removes the extra premise. Readers already accepting uniform conditional dominance can skip to §5.

## 4. Using literal splitting alone

This part of the argument is due to Sol. The idea is to leave enough tiny atoms to fill the remainder when one uniform menu fails to divide the other.

Keep $q\succ p$. For sufficiently small $\eta>0$, $q\succ p\otimes F_\eta$ where $F_\eta$ is an independent binary flag of probability $\eta$, by continuity. Thus $q^n\succ p^n\otimes F_\eta$ for every $n$. Indeed the product comparison with $n$ such flags is strict, and dropping $n-1$ of the flags removes only genuine refinements. The allowed neighbourhood of zero for $\eta$ is independent of $n$.

Use arbitrarily large $n$. For the unflagged product counts in §3 take $K$ equal to the $n$th power of a valid one-copy integer. Every initial $a_i,b_i$ then divides $L^n$, where $L$ is a common multiple of the one-copy counts. Retain the extra flag separately on the $p$ side. Subtract $s=\lfloor n\Delta/2\rfloor$ from every $d_i$ before forming the exponents. Their sum is still positive for large $n$. We obtain

$$
A_i/B_{i+1}\ge 2^s,\qquad e_{i+1}-e_i\le n\log_2 L
$$

including at the wrap. Use a further common independent uniform record of size

$$
D=2^{1+\lceil n\log_2 L\rceil}L^n .
$$

Then $2B_{i+1}$ divides $D A_i$ in every paired case. The $L^n$ factor covers $b_{i+1}$ and the power of two covers the difference of exponents and the extra factor two.

Set $k=\lfloor\log_2(D/n^2)\rfloor$ and $\eta=2^k/D$. For large $n$ this is positive, $\eta\le 1/n^2$, $\eta>1/(2n^2)$, $k\eta<1$ and $2^{1-s}<\eta$. The initial strict comparison with the small flag therefore holds.

Within each paired case write $A=A_i$, $B=B_{i+1}$. The first side has $DA$ uniform labels plus the separate flag. The second has $DB$ uniform labels. On the first side add $k$ fair bits successively on the same flag event. On the second side match each addition on a different, disjoint set of $\eta DB=2^k B$ labels. There are enough because $k\eta<1$. Each individual addition is a test in §1 of unconditional probability $\eta/M$. The triggers differ as functions of the two records but are equal in probability, so they can be presented as one common root flag in each test. This is exactly where the domain of descriptions matters.

On the first side measure conditional probability in units $1/(D^2 A)$. There are $DA$ large atoms of size $D-2^k$ units and $DA\,2^k$ atoms of one unit. On the second side all target atoms have mass $1/(DB)$ or $1/(2DB)$, hence integral capacities in these units. There are at most $2DB$ target atoms.

Pack large atoms into the targets. If each target is filled as far as it can take large atoms, the unused capacity is less than $2DB/(DA)=2B/A\le 2^{1-s}<\eta$ in probability. So there is room for all large atoms of total probability $1-\eta$. The unit atoms fill the remaining spaces exactly. The first law now literally refines the second, strictly since $DA>2DB$ for large $n$. Apply this argument in every paired case. Splitting therefore prefers the first law, contradicting preservation of the initial strict preference for the second. All counts and all steps are finite.

## 5. Real laws and strictness

We have excluded $q\succ p$ for rational laws with $H(p)>H(q)$. Approximate any finite pair with a strict entropy gap by rational pairs retaining that gap. Completeness and continuity give $p\succeq q$. Split one atom of $q$ slightly to obtain $q^+$ with $H(q)<H(q^+)<H(p)$. Then $p\succeq q^+\succ q$. This proves the strict conclusion.

Consequently a continuous rival with the background, symmetry and splitting properties that disagrees on even one strict entropy comparison must give a strict reversal on some common fair-bit test, for **every** upper bound on the activation probability. The premise is not restricted to the addition of an unconditionally independent coin. A genuinely independent coin poses no such test.

## 6. What if ethical ties are open?

The constructions in §§2–3 are finite identities independent of an ethical score. The following version uses no completeness assumption.

* On rational laws, take a transitive strict order respecting relabelling and strict enlargement of a uniform conditional menu on an otherwise identical selector case.
* Permit strict comparison to be carried forward and back through common independent records. Let a strict order of independent like batches reflect back to one copy.
* Allow a strict comparison to be **reflected** from after a common rare fair-bit addition to before it.

The terminal dominance in §3 then travels backwards, giving $p\succ q$ for every strict rational gap. No comparison at equal entropy was used. Reflection is stronger than a ban on opposite strict verdicts. A rule declaring many pairs incomparable can avoid reversal by silence.

For instance take strict comparison to require both greater $H$ and greater $H_2$. Independent products preserve it and every genuine split improves it. A common fair-bit addition preserves the $H$ gap, so it cannot reverse the joint strict comparison. Yet the unaugmented pair in §3 of [the audit](Common_surface.md) is left undecided despite a strict Shannon lead. This distinguishes the absence of contrary verdicts from the generation of all positive verdicts.

## 7. How much physics did the proof use?

Each local test can be described by a common recorded flag, two conditional devices and a separate source. The proof also changes mathematical descriptions between tests, uses independent products and can require extremely large alphabets. It gives no physical agent those controls. In particular the proof of §4 can pair different events of equal probability as a shared flag at successive stages. If eligibility requires the very same physical flag throughout, or only a particular pair of available policies, the characterisation need not follow. The simpler construction in §3 keeps a common selector throughout the fair-bit additions, at the cost of the uniform-menu premise.

The theorem concerns the order on **finite probability laws at a common end**. It leaves open the physical choice of records, evaluation of causal roles beyond their probabilities, the treatment of an indefinite profile and the choice to adopt any complete ethical ranking. It isolates the effect of a proposed value judgment. It cannot justify that judgment by proving it equivalent to the answer.
