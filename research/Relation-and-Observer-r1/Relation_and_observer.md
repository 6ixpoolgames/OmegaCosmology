# Does a relation have a preferred observer?

*Omega Cosmology · Working theorem · With Sol*

**We can derive reciprocity for the informational part of a relation without making a causal influence reversible.** The decisive restriction is what counts as a consequence of that relation. If a distinction affects the source but makes no difference through the report, should it reprice the report? The geometry of the possible responses gives this question a precise test.

[Ordinal theorem](../Ordinal-Exchange-r1/Ordinal_exchange.md) · [Earlier distinction between observer principles](../Ordinal-Exchange-r1/Limits.md) · [Alternative proof and limits](Boundaries.md) · [Checks](checks.txt) · [Code](verify.py)

## 1. Where the primitive applies

The original formal seed concerns distinctions whose identification would lose a consequence. [The substrate argument](../Substrate-r1/Substrate.md) asks which distinctions suffice to preserve every admitted consequence. We apply that question to one relation.

Let $X$ be a finite source record and $S$ a report. Write $P_{xs}$ for their joint law, $p_x,q_s$ for their marginals. Discard null labels. Fix the channel and all conditions under which it is used. If two possible states of the source induce exactly the same distribution of reports, any further response based only on the report has the same distribution in those states. This follows by summing against the same response probabilities. Conversely, if the distributions differ, the test of whether a particular report occurred distinguishes them in probability.

Thus the coarsest partition preserving every such consequence groups source states by

$$
x\sim x'\quad\Longleftrightarrow\quad P(S=\cdot\mid x)=P(S=\cdot\mid x').
$$

The partition is relative to the stated question. It does not erase a physical difference from Omega. For example, a private coin can run an entire laboratory that matters to the world, while the original report says nothing about its result once the earlier state is known. Count the laboratory in the full history. The question here is how much of the relation to the report changes.

This conditional result requires no intervention on the past. Reading the conditional distribution as a causal channel additionally requires a physical account of how the state is set and of any side paths. If a controller can probe the device repeatedly under different settings, use the full relevant transcript and controls. Equality for a passive reading need not survive intervention.

## 2. What the two ends actually share

Group rows by the preceding rule, with class $A=a(X)$. Group columns by the reverse conditional law, with class $B=b(S)$. The table can be factored into

$$
\boxed{P(x,s)=M(a,b)\,P(x\mid a)\,P(s\mid b)},\qquad M(a,b)=P(A=a,B=b).
$$

**Proof.** In the array $P(x,s)/(p_xq_s)$, two rows agree exactly when their forward conditional laws agree, and two columns agree exactly when their reverse conditional laws agree. Therefore the ratio is constant on every block $(a,b)$. Sum over that block to obtain the constant $M(a,b)/(P(a)P(b))$. Substitute to get the formula. All-zero blocks cause no problem.

Retaining the two classes is enough to recover the joint law by supplying the remaining labels from their own class on each side independently. This recovers the statistics of the relation. It would not recover an erased physical history. Distinct rows of the reduced table still differ in the conditional law of $B$, since otherwise sampling $S$ from $B$ would make their original report laws identical. The same holds for columns. The reduction is therefore complete in one pass. Exchange of observers transposes the reduced table.

### The geometric version

Let $v_x=(P(x,s))_s$. A binary question on $X$ selects the sum of the rows on which the answer is yes. Form the convex hull of the resulting vectors,

$$
\mathcal Z(P)=\left\{\sum_x f(x)v_x:0\le f(x)\le1\right\}.
$$

Its coordinates are joint chances of a yes answer and each report. Every linear directional maximum is already attained by an ordinary subset, because one can include precisely the rows with positive projection. The hull is a description, with no physical randomiser assumed.

Two rows are parallel precisely when the associated source states are equivalent under §1. Splitting a row into parallel pieces leaves the hull unchanged. Conversely, this shape determines the total row in each direction. It is the sum of the line segments from zero to $v_x$. For any row direction choose a normal perpendicular to it but not perpendicular to any of the finitely many other directions. The exposed face in that normal consists of a fixed sum plus the segments in the chosen direction. Its edge vector is their total, oriented toward nonnegative coordinates. Conversely each exposed edge arises this way, since two nonparallel free segments would give a face of dimension at least two. With a single direction the hull itself is that segment.

Thus the geometry of all binary questions recovers the reduced rows up to their names. It is insensitive to how many times an unchanged direction was subdivided. This is a statement about independent directions of consequence, before assigning them a scalar value.

## 3. Why the conditional subdivision test follows

Let a target label $i$ acquire subcases $j$ with probabilities $r_i(j)$, identically under every value of the report once $i$ is given. The refined rows are $r_i(j)v_i$. They are parallel pieces of the same original row.

There is also an operational proof covering joint consequences and response menus. Let $W(c\mid i,j,d)$ give the law of any later consequence record $c$ under each available response $d$. Set

$$
U(c\mid i,d)=\sum_j r_i(j)\,W(c\mid i,j,d).
$$

For every rule choosing $d$ after seeing $s$, these two descriptions give the same joint distribution of report, act and resulting record. This follows by substituting into the joint probability sum. The same $U$ works simultaneously for all response rules, including ignoring the signal. The converse uses $W=U$ independent of $j$. In the analytical class of finite response laws this preserves every possible use of that reading. A particular physical implementation of a new response can have costs or restrictions that the statistical description does not settle.

Here is the exact additional premise.

> **Judge a reading by the differences it can make through that relation.** If removing a source label preserves every report-conditioned response law in the comparison, the label alone supplies no further reason to reprice the reading.

This is a consequence criterion applied to a specified relation. It excludes an extra premium for what remains private to the source. It does not assume a common price per bit, or compare the value of two different informative readings. A weaker version sufficient for the fixed-target step just forbids a common, consequence-preserving subdivision from reversing two tests.

## 4. Reciprocity as a conclusion

Retain the finite domain, ordinal calibration, transitive strict judgments, neutrality under equivalent reports, and recursive consistency from the [ordinal proof](../Ordinal-Exchange-r1/Ordinal_exchange.md). Supply §3 instead of either role-exchange axiom.

1. Common conditional subdivision cannot reverse an ordering, by §3. The ordinal proof through §5 therefore gives the mutual-information ranking within any fixed target. The benchmark fraction is $I(X;S)/H(X)$ for nonconstant $X$.
2. To compare $(X;S)$ and $(Y;T)$, place the questions in one analytical target $Z=(X,Y)$ with an independent coupling. Read $S$ from $X$ alone or $T$ from $Y$ alone. The added coordinate merely divides each row into parallel pieces. Neither test has gained a new use, so each keeps its standing by §3. This is an auxiliary comparison of laws. It gives an agent no new choice and posits no joint physical realisation of incompatible futures.
3. The two information amounts about $Z$ are exactly $I(X;S)$ and $I(Y;T)$. Their strict order now follows from step 1. The product construction can also use any other coupling, provided each test is generated from its own target alone.

The result is a single strict ordering by

$$
I(X;S)=\sum_{x,s}P(x,s)\log_2\frac{P(x,s)}{p_xq_s}.
$$

Transposing the joint table leaves this expression unchanged. Thus strict comparisons of **unequal information amounts** survive exchange, even across different receivers. If the rule can break exact information ties separately, no statement about those extra verdicts follows. With continuous comparisons and strict respect for a loss of usable information, no additional strict ranking of equal positive amounts is possible. Otherwise a slight dilution of the preferred report would preserve its strict lead while making it strictly worse in information.

For perfect records $I(X;X)=H(X)$. This fixes every strict finite lushness comparison under the identification of whole-field standing with the significance of its complete distinctions. The identification remains a proposal about value. The theorem orders readings and relationships, and does not force a process to prefer uncertainty, forego a goal or increase total breadth.
