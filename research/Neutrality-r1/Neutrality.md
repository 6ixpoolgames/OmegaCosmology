# Which futures get the extra possibility?

*Omega Cosmology · research note 7 · 13 December 2026*

**Question.** Is lushness the only property of Omega we can maximise without privileging anything within it?

**Answer.** Neutrality about the names of bearers and goods leaves many rival rankings. A stronger, testable neutrality about who receives an additional opportunity singles out the lushness ordering on finite histories, given the consistency conditions below. The test asks only for an indifference. It assumes no numerical measure, logarithm, weighted sum, grouping formula or preference for statistical independence.

## 1. The test

There are three possible histories with probabilities $1/2,1/4,1/4$. A machine can be installed on either side of the original half-and-half fork. Wherever installed, it produces one fresh fair binary distinction. Its cost is the same, its previous inputs remain recorded, and its outputs have no additional downstream effects. All other differences have been accounted for.

| Where the machine operates | Complete probabilities | Effective count under lushness | Inverse collision probability |
|---|---|---:|---:|
| The single history of probability $1/2$ | $1/4,1/4,1/4,1/4$ | 4 | 4 |
| The two histories of probability $1/4$ each | $1/2,1/8,1/8,1/8,1/8$ | 4 | 3.2 |

The two installations have exactly the same chance of operating. One spreads access more evenly. The other leaves more distinct terminal histories. There is no difference in how much new opportunity is delivered conditional on operation.

**Proposed test.** When a fresh uniform opportunity can be placed on either of two events of the same total physical probability, with every other consequence held fixed, the placements tie. The number, identity, internal distribution and previous fortunes of the histories making up the event supply no further claim on the opportunity.

This is stronger than giving no premium to any identified good. A preference for the more dependable allocation can favour the first arrangement. A preference for the largest raw number of outcomes favours the second. Both can be anonymous. The test asks whether there is an additional reason to prefer either allocation once the costs, deliverable, chances and subsequent effects have been matched.

### The dependability objection is a placement test

Start with two successive fair choices. Four paths now have probability $1/4$ each. A third fresh binary choice can be made available on exactly two paths.

- Give it to one path under each first branch. After the first choice the remaining breadth is 1.5 bits either way.
- Give it to both paths under the same first branch. After the first choice the remaining breadth is two bits on that side and one bit on the other.

The chance of the third choice is $1/2$ either way. The final probabilities in both cases are two copies of $1/4$ and four of $1/8$. The whole profiles agree. In the second arrangement the first result tells us more about our remaining prospects. If anybody can use that information, or needs guaranteed access to do further work, we must include what follows from it. With those effects exhausted, preferring one arrangement amounts to preferring a particular placement of the third choice.

## 2. Statement

Take finite trees of complete physical histories at a declared grain and horizon, with impossible branches removed. For a tree $T$, let $p$ be the probabilities of its complete histories. Trees can retain information about earlier forks. We do not assume in advance that their rankings are functions of the leaf probabilities alone.

Use a complete, transitive order $\succeq$ on a domain containing the finite products and refinements below, including the finite lotteries used in the proof. Indifference is written $\sim$. An independent product $T\otimes B$ keeps both records. Deterministic padding and a change of labels carry no additional distinction.

1. **Uniform histories.** Among trees in which every complete history is equally probable, equal numbers tie and larger numbers rank higher. The tie declines to favour a particular arrangement of the forks. The strict direction supplies the preference for more.
2. **Common independent background.** $T\succeq S$ if and only if $T\otimes B\succeq S\otimes B$ for the same independent $B$. This concerns a background independent of the entire history under either option.
3. **Equal chances.** In a single base tree, let $E,F$ be events of the same probability. Attaching a fresh independent uniform $m$-way distinction on $E$ ties attaching it on $F$, for every integer $m\ge2$. All old records remain. Other independent terminal draws conditional on the old records can be present on both sides. Their results are unchanged. The trigger can be a union of histories.
4. **Continuity.** Weak comparisons survive limits of probabilities on fixed finite trees. Branches whose probabilities go to zero disappear at the limit.

**Theorem.** These conditions are necessary and sufficient for the ranking

$$
T\succeq S\quad\Longleftrightarrow\quad
H(p_T)\ge H(p_S),\qquad H(p)=-\sum_i p_i\log_2 p_i.
$$

In particular, any rival satisfying 1, 2 and 4 that changes a single comparison, including breaking a tie, must prefer one placement in some equal-chance test. The test can occur in a larger product experiment than the original comparison.

## 3. The arithmetic in one example

Let $T$ have probabilities $2/3,1/3$. Make three independent copies and add an independent, uniformly chosen index $J$ in $\{1,2,3\}$. Keep all four records. There are three independent fair coins available, one for each position.

**Placement A.** At position $t$ toss its coin if copy $t$ took the more probable branch. A copy then has three equally probable outcomes. Including the index, the whole record has $3^3\cdot3=81$ equally probable possibilities.

**Placement B.** At position $t$ toss its coin if $J\ne t$. Exactly two coins are tossed. The three copies are untouched, accompanied by an independent background of $3\cdot4=12$ equally probable possibilities.

Change one coin's trigger at a time. Each change moves the same fresh binary distinction from an event of probability $2/3$ to another of probability $2/3$. Other coins already assigned to either trigger do not change those probabilities. The placements therefore tie.

Writing $U_k$ for $k$ equally probable outcomes, this gives

$$
T^{\otimes3}\otimes U_{12}\sim U_{81}.
$$

Cancel the common independent three-way choice. The result is $T^{\otimes3}\otimes U_4\sim U_{27}$. With a multiplicative count this means $L(T)^3=27/4$. The ordering proof below needs no multiplicative count.

## 4. Proof for all finite trees

### Rational probabilities

Let $p_i=n_i/N$, where the $n_i$ are positive integers summing to $N$. Prepare $N$ independent copies of $T$ and an independent uniform index $J$ with $N$ possible values. Write $X_t$ for the complete history of copy $t$. For each pair $(t,i)$ there is an independent terminal draw with $n_i$ equally probable outcomes. A one-way draw does nothing.

In the first placement the draw runs when $X_t=i$. This makes every copy uniform on $N$ complete outcomes. The joint record including $J$ is uniform on $N^{N+1}$ histories.

In the second placement the same draw runs when

$$
(J-t)\bmod N\in\{0,\ldots,n_i-1\},
$$

with indices numbered from 0. Each trigger has probability $n_i/N$ in either placement. Replacing one trigger at a time therefore preserves the ranking. All auxiliary results can be recorded at the same terminal stage. No reassignment needs to change an earlier event or use the result of a future draw. If two triggers overlap, keep the draw on their common part and exchange only their disjoint remainders.

For each fixed $J$ precisely $n_i$ of the $N$ positions receive draw type $i$. Hence the second placement leaves the original copies accompanied by an independent background with

$$
N M_p\ \text{equally probable histories},\qquad M_p=\prod_i n_i^{n_i}.
$$

The auxiliary index is counted on both sides. All unused draws have a single null record. Placement B depends only on $J$ and the fresh draws, so this background is independent of every $X_t$. Rule 1 and transitivity give the exact equivalence

$$
T^{\otimes N}\otimes U_{N M_p}\sim U_{N^{N+1}}.
$$

Take another tree $S$ with rational law $q$ and use a common denominator $N$. Its experiment ties the same uniform record. If $M_p<M_q$, then

$$
T^{\otimes N}\otimes U_{N M_p}
\sim S^{\otimes N}\otimes U_{N M_q}
\succ S^{\otimes N}\otimes U_{N M_p}.
$$

Cancel the common background. This forces $T\succ S$, since otherwise replacing one copy at a time would give $S^{\otimes N}\succeq T^{\otimes N}$. Equal products force a tie by the same reasoning. Finally,

$$
\log_2 M_p=N\log_2N-NH(p).
$$

Thus the ranking is fixed before introducing logarithms. The logarithm simply identifies it. No continuity was needed for rational probabilities.

### Real probabilities and ties

If $H(p)>H(q)$, approximate both laws on their existing trees by rational laws. The entropy gap remains positive for sufficiently close approximations. Rule 4 gives $T\succeq S$. To establish strictness choose a finite $k$ with $k[H(p)-H(q)]>1$. The identity for independent Shannon entropies follows directly by expanding the logarithm of the product probabilities. Applying the weak result yields

$$
T^{\otimes k}\succeq S^{\otimes k}\otimes U_2\succ S^{\otimes k}.
$$

It follows that $T\succ S$. If the entropies agree, append an independent binary draw of probabilities $(1-\epsilon,\epsilon)$ to $T$. It now ranks strictly above $S$. Let $\epsilon$ go to zero. Rule 4 gives $T\succeq S$. Reverse the roles to obtain the tie.

Conversely the Shannon ordering satisfies all four rules. In the equal-chance test expanding the logarithms gives an increment $P(E)\log_2m$ in bits. This is a verification of the answer, not a premise in its derivation. ∎

### The scale

Any strictly increasing transformation of this order has the same maximisers. For an effective number, take $L(U_k)=k$ and require multiplication for independent products. The rational equivalence above gives $L(T)^N=N^N/M_p$. For general probabilities, place $T^{\otimes k}$ in order between uniform experiments of sizes $\lfloor2^{kH(p)}\rfloor$ and $\lfloor2^{kH(p)}\rfloor+1$. Taking $k$th roots fixes $L(T)=2^{H(p)}$.

## 5. Whole profiles

At a finite physical end use the completed histories. If duration is random, termination and survival belong in those histories. For indefinitely continuing processes compare at matched physical horizons using the same grain and cadence. Put $D_n=H_A(n)-H_B(n)$.

The finite theorem fixes every finite comparison. Extending those comparisons to an indefinite future requires a further argument. Take a transitive order on the comparison domain, possibly incomplete, extending the finite verdicts when no further distinctions occur. Retain cancellation of common independent backgrounds, including ongoing ones, and assume two conditions.

- **Eventual agreement.** If A ranks at least as high as B at every sufficiently late finite horizon, the whole comparison cannot reverse that order and gives $A\succeq B$. This condition is weak, even when each individual late comparison is strict.
- **Continuity at a vanishing addition.** If A with a single extra independent binary draw of probabilities $(1-\epsilon,\epsilon)$ ranks at least as high as B for arbitrarily small positive $\epsilon$, then $A\succeq B$. The extra result enters the history once and does nothing further.

If $\liminf D_n>0$, add a small independent binary draw to B whose positive entropy is less than that lower limit. A eventually beats even the augmented B. By eventual agreement A weakly outranks the augmented B. By independent cancellation the augmented B strictly outranks B. Hence $A\succ B$. The reverse holds when $\limsup D_n<0$.

If $D_n\to0$, adding any such draw to A gives an eventual lead over B. Taking the addition to zero gives $A\succeq B$. Reversing the roles gives a tie. Thus these premises force the verdict in Book I §6.5 wherever the signed gap converges, including infinite limits. They also handle a finite lead that persists forever at equal rates. No sum of the levels of the profile appears.

For consistency, the partial order $A\succeq B$ when $\liminf D_n\ge0$ satisfies the two conditions and common-background cancellation. It leaves some comparisons open. If the gap oscillates between $+1$ and $-1$, neither of these arguments decides a winner. Choosing all late even cutoffs or all late odd ones on a domain with convergent subsequences would give opposite verdicts. Each choice privileges a phase of the clock.

Time neutrality has limits. A fair bit at every tick and a fair bit at every tick after an initial pause can be put in bijection as completed infinite strings by deleting the pause. At each matched positive integer horizon the first process leads by one bit. Calling the processes equivalent under a shift of the entire time axis conflicts with the strict value of one extra bit over a common independent background. The framework needs the physical present as the common origin.

## 6. What the principle excludes

The weakest reading of no privilege is anonymity. It requires indifference to a change of names. The inverse collision count $1/\sum_i p_i^2$ is anonymous, continuous, respects independent backgrounds and agrees with ordinary counts on uniform trees. It fails the test in §1 because it favours adding the distinction to the more concentrated event. The effective count $(\sum_i\sqrt{p_i})^2$ satisfies those same conditions but favours the opposite placement, giving 4 and 4.5 respectively.

This yields a useful exact alternative. **Under the other finite rules, to disagree with lushness is to favour some recipient of an otherwise identical opportunity at equal physical probability.** The recipient can be a set of histories with some structural feature. A critic can defend such a preference. What the theorem rules out is a different ordering while passing every such test.

There are two other commitments worth keeping visible.

1. **Direction.** Reversing the entire order preserves every indifference. The preference for more equally accessible possibilities supplies direction. The second foundation is where the case for that preference has to be made.
2. **Time and structure.** Rule 1 treats uniform completed histories alike regardless of the timing of their forks. A preference for earlier resolution, even with all ensuing effects held fixed, can reject it. For example, a score that adds an extra premium for the entropy already accumulated by a designated earlier date can respect terminal placement ties while assigning different scores to two equally broad uniform final trees. The date has acquired independent importance.

The value uncertainty principle supplies a reason to question the authority of any particular beneficiary over the comparison. Whether an opportunity ought to receive an extra premium for landing in a portion of the field already rich or poor in alternatives is a more demanding question. The mathematics locates that decision without settling it by definition.

## 7. Physical scope and relation to the earlier notes

The tests compare abstract arrangements of genuine alternatives, including all costs, common sources and subsequent consequences. A branch that can use an extra bit to prevent a catastrophe and a branch that cannot use it are not the matched interventions in §1. Their different effects enter the histories. A fresh distinction already determined by other parts of the record is not an independent uniform addition. An analyst cannot create one by adding a name.

Research note 6 identifies the joint record of consequences when the admitted physical distinctions separate histories. The present argument ranks such records on a domain rich enough for the stated tests. It assumes neither an agent capable of physically manufacturing all the auxiliary product worlds nor that a ranking confined to a small set of real options has a unique extension. The auxiliary products express consistency across possible comparisons. A rule that refuses to make those comparisons is outside the theorem.

Research note 5 assumed a numerical effect for each local refinement, or alternatively a preference for independence at fixed marginals. Here a tie between placements within a single experiment replaces those assumptions. Once the scale is fixed, ordinary grouping and subadditivity follow from the answer. For comparison, [Baez, Fritz and Leinster, theorem 5](https://arxiv.org/pdf/1106.1791#page=7) discuss Faddeev's numerical grouping characterisation, and [Aczél, Forte and Ng](https://doi.org/10.2307/1426210) give a numerical characterisation by additivity and subadditivity. The placement proof is supplied directly here. No claim of historical priority is made.

[Verification code](verify.py) checks the three-copy example, the two rival measures, the earlier dependability example, and small rational experiments. The proof establishes the general result.
