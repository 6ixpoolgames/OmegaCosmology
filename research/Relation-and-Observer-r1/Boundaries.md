# How much neutrality is doing work?

[Main result](Relation_and_observer.md) · [Earlier counterexamples](../Ordinal-Exchange-r1/Limits.md) · [Verification](checks.txt)

## 1. A second way to cross between questions

The first route treats parallel subdivisions as immaterial when comparing any reading against any benchmark. Suppose instead we have only the fixed-target conclusion. This follows already if common conditional target subdivisions cannot reverse comparisons within a single question, with the other conditions in the ordinal proof.

Let $A$ be a test on $X$, $B$ one on $Y$, with $I(A)>I(B)$. The notation $\otimes$ means the independent product of two analytical experiments, retaining both targets and both reports. Consider two conditions.

- **Positive disclosure.** An independent positive chance of giving a perfect answer to a nonconstant question outranks a wholly blind report, even if the questions differ.
- **Independent composition.** A strict comparison survives adding a common independent experiment. A strict comparison after adding a common independent blank implies the original strict comparison.

Choose a benchmark $C$ on $X$ that answers perfectly with sufficiently small positive probability that $0<I(C)<I(A)-I(B)$. Let $D$ be blind about $Y$. The strict gap ensures the choice exists because $I(C)=tH(X)$. Then

$$
A\otimes D\succ C\otimes B\succ D\otimes B.
$$

The first comparison is entirely within the common target $(X,Y)$, by ordinary addition of mutual information under independent products. The second follows from positive disclosure with $B$ added to each side. Reorder the factors at the right and cancel $D$. This gives $A\succ B$.

This proof, developed by Sol, requires no numerical equality of scores across targets, no tie between two different blank reports and no symmetry of causal powers. Independent composition is substantive. It is used only to preserve the positive-versus-blank comparison after adding a common reading and to cancel one identical blank. A contradiction with the global strict ranking must break one of these requirements if the fixed-target ranking is accepted.

In a complete transitive order the composition premise can be weakened to forbidding strict reversals on common addition. First slightly dilute $A$ to $A'$ with $I(A)>I(A')>I(B)$. Use the chain with $A'$ and a correspondingly small $C$. The second sign need only be weak. The strict comparison after adding $D$ rules out $B\succ A'$ by no reversal. Completeness and $A\succ A'$ finish the proof. Without completeness the distinction between absence of reversal and a strict verdict matters.

## 2. What the primitive alone leaves open

Grading every consequence of the *world* containing the relationship permits more rules than grading the relationship for what it conveys. The [earlier rival](../Ordinal-Exchange-r1/Limits.md) illustrates the distinction. For nonconstant targets put

$$
R(X;S)=I(X;S)\frac{B(X)}{H(X)},\qquad
B(X)=2\log_2\sum_x\sqrt{p_x}.
$$

Take zero at certainty. Each target separately gives exactly the same strict signs as ordinary mutual information. Calibration, recursive consistency, report equivalence and strict exchange for matched marginals survive. Perfect readings receive $B$. No name or chosen content occurs. It can therefore take more than the bare existence of consequential differences to exclude this target premium.

### One private split

Start from a perfect fair yes/no report. On one of the two answers add a private fair binary label to the target. The report remains the original yes/no answer. The law of the new target is $(1/2,1/4,1/4)$. Its entropy rises to $1.5$ bits. The report still conveys exactly one bit, and the geometry of §2 of the main note is identical. Nevertheless the rival reprices the report from 1 to approximately 1.028738. If one instead reads the expanded record about the original binary answer, its rival score is 1. The underlying statistical dependence has two different prices.

### One common unread coin reverses the verdict

Take two perfect readings of laws $p=(.49,.49,.02)$ and $q=(.75,.125,.125)$. On both sides append an independent fair coin to the target, with no information about it given to the reader. The old question and response abilities are unchanged.

| Comparison | First | Second | Higher |
|---|---:|---:|---|
| Original $I$ | 1.121441 | 1.061278 | First |
| Original $R$ | 1.248523 | 1.307280 | Second |
| $I$ after the common blank | 1.121441 | 1.061278 | First |
| $R$ after the common blank | 1.188619 | 1.187936 | First |

The last row is $H(p)[B(p)+1]/[H(p)+1]$ and its counterpart for $q$. Only the blank has been added. The comparison is of the existing readings. A perfect reading of the expanded target that included the coin would be a different test.

## 3. The limitation common to both proofs

Conditioning and transposing are calculations on one table. They imply no backward transmission of a physical influence. A sensor may report temperature perfectly while being unable to change it. Sharing a bit of information and exercising a bit of control are different claims.

The primitive rule against losing consequential distinctions tells us which labels may be grouped once the consequence question is fixed. It does not by itself declare the appropriate question, impose ordinal calibration or determine that an ethical verdict must track the information across the relation alone. A theory can accept both informational proofs and still propose additional ethical priorities. What it can no longer claim under the stated assumptions is that the alternative is the same measure of shared distinction.
