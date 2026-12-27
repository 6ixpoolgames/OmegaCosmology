# How much command can the institution keep?

*Companion to [How many people must be able to choose the ends?](Plurality.md)*

**The institution can keep the power to override anyone. It cannot keep the power to override everyone.** In the eight-workshop experiment it can attain the whole optimum with no individually secure choice. The restriction on its joint control is exact.

## 1. A budget implied by participation

Take all $n$ operators to be committed before the independent fair endorsements $L$ arrive. Allow enough time and common machinery for genuinely joint control. After nominations and any preliminary decisions there is some nonempty set $S$ of assignments still available. It can depend arbitrarily on the nominations and earlier records. The productivity vector $C$ is uniform conditional on this preparation. Every remaining choice of the final authority is included in $S$. That authority maximises the number of matches with $C$.

Let $d(x,y)$ count the positions at which two binary vectors differ. Define

$$
R(S)=\mathbb E_C\max_{g\in S}[n-d(g,C)]-n/2.
$$

This is the extra number of productive projects the authority can expect by retaining the choice until the news arrives. A single fixed assignment gives $R=0$. All $2^n$ assignments give $R=n/2$.

Suppose participants require their projects to prevail on average with probability at least $1-e$, with $0\le e\le1/2$. The experiment has $e=1/8$. The triangle inequality gives

$$
d(L,C)\le d(L,G)+d(G,C).
$$

The expected left side is $n/2$. The first term on the right averages at most $ne$. The last averages $n/2-\mathbb E R(S)$. Thus

$$
\boxed{\mathbb E R(S)\le ne.}
$$

The budget is an expectation at entry. Some realisations can exceed it. At equality with the full budget used, nobody's project can be changed where the two sides agree. All the expenditure of control must be on genuine conflicts.

## 2. A power to intervene anywhere

Suppose that before seeing $C$ the authority has some available assignment $z$ and can still change **any** selection of up to $b$ positions in it, leaving the rest alone. This can be any reference assignment chosen before the news. The number $D$ of disagreements with $C$ has the binomial distribution with $n$ trials and probability $1/2$. The authority can correct at least $\min(D,b)$ of them. Necessarily

$$
\boxed{\mathbb E_b M_n(b)\le ne,\qquad
M_n(b)=2^{-n}\sum_{j=0}^n {n\choose j}\min(j,b).}
$$

The bound holds even if other, more complicated moves are also possible. The radius $b$ must be settled before $C$.

It is sharp. Have each operator nominate a project. The last authority may change up to $b$ nominations and corrects as many disagreements as possible. Break ties with a uniform priority order, independent of the nominations. Resolve the committed lottery and ordering after nominations, before $C$. Against any fixed nomination vector the disagreement pattern is uniform. Each nomination is therefore changed with the same probability $\mathbb E_b M_n(b)/n$, independent of which project was nominated. If this probability is below one half, truthful nomination is strictly optimal. Each participant then receives exactly the probability required by the bound or better. No preference for truthful communication enters the whole score.

### Eight operators

One override is used unless all eight already agree. A second is used if at least two disagree. Thus

$$
M_8(1)=255/256,\qquad
M_8(2)=255/256+247/256=502/256.
$$

The budget is one. Always retaining one override gives **strict** entry. It earns $104+2(255/256)=105.9921875$ bits. Retaining two unconditionally prevents full voluntary entry. Retain two with probability $1/247$ and one otherwise. This uses exactly one override on average, earns **106 bits** and attains the whole optimum with entry at indifference.

Every nomination can be reversed by an available final action in every realisation. No individual can guarantee their end against the strongest countermand. At least six of the eight nominations stand even under that countermand, and usually at least seven do. The comparison to separate hardware concerns the authority each arrangement requires. It does not establish that the two installations can be built at the same cost or within the same deadline.

## 3. Arbitrary sets of assignments

Could a clever choice of nonlocal interventions leave the authority much more freedom? There are two useful ways to answer this. One gives an exact finite guarantee. The other gives the growth rate of that guarantee.

### At eight sites it can guarantee itself exactly nine options

One permitted reversal gives nine assignments including the unchanged one. We prove that **every** set of ten or more assignments gives $R(S)\ge319/256>1$. Therefore no design with full participation can guarantee ten after every preparation.

Identify a vector with the set of its 1 positions. Compress a coordinate by moving each unpaired 1 to 0, preserving pairs. If the sections without and with that coordinate were $A,B$, they become $A\cup B,A\cap B$. Size is unchanged. Compression cannot increase $R$.

To see this, fix the other productivity bits. Let $a\le b$ be the distances from them to the two old sections, put in increasing order. Use infinite distance to an empty section. Summing over the two settings of the final bit, the old nearest distances sum to $a+\min(b,a+1)$. The union has distance $a$ and the intersection distance at least $b$. The new sum is at least the old one. Greater nearest distance means fewer achievable matches. Repeat until no move is possible. Each change decreases the total number of ones.

The resulting family $F$ contains every subset of every member. If $X$ is the random set of 1 positions of $C$, a best assignment can be taken wholly inside $X$. Removing any 1 outside $X$ improves the match. Against the all-zero baseline,

$$
R(F)=\mathbb E_X\max\{|Y|:Y\in F,\ Y\subseteq X\}.
$$

Let $t$ be the number of coordinates used. With at least ten members we have $t\ge4$. All $t$ singletons are present. The probability of gaining at least one match is $1-2^{-t}$.

* If $t=8$, some pair must also be present. It gives at least a second match with probability $1/4$. The sum is at least $255/256+1/4=319/256$. All singletons, the empty set and one pair attain it.
* If $t<8$, at least two distinct pairs must be present, since a triple would itself entail three pairs. The probability of containing at least one of two pairs is at least $3/8$, with equality for a shared coordinate. The sum is at least $15/16+3/8>319/256$.

This proves the claim for all menus, including ones that couple distant choices. It bounds a guaranteed minimum size. [The largest possible average size](Average.md) is quite different.

### The exact exponential rate

Write $h(x)=-x\log_2 x-(1-x)\log_2(1-x)$ for binary entropy, with $h(0)=h(1)=0$. Then

$$
\boxed{\mathbb E\log_2|S|\le n h(e).}
$$

**Proof.** Fix a realised menu. Construct a uniform random member $Y$ of it one bit at a time. At step $i$, let $u_i$ be the conditional probability of a 1 given the prefix of $Y$, and put $v_i=\min(u_i,1-u_i)$. Draw a fresh uniform number $U_i$ in $[0,1]$. Set $Y_i=1$ when $U_i<u_i$ and $C_i=1$ when $U_i<1/2$. This construction gives the required marginals. The two bits match with conditional probability $1/2+v_i$.

For every realised $C$, the best member of $S$ matches at least as well as this member. Thus $R(S)\ge\sum_i\mathbb E v_i$. By the entropy chain rule and concavity,

$$
\log_2 |S|=H(Y)=\sum_i\mathbb E h(v_i)
\le n h\!\left(R(S)/n\right).
$$

Average over the preparation, apply concavity again and use the budget. The auxiliary draws are a proof device. The authority need only pick a best assignment.

For attainment in the limit, allow every reversal of at most $\lfloor ne\rfloor$ nominations. Participation holds by §2. The menu always has $\sum_{j\le\lfloor ne\rfloor}{n\choose j}$ members. Its base-two logarithm divided by $n$ tends to $h(e)$, already attained in the limit by the largest summand using Stirling's formula. Thus even the best guaranteed menu has this exact limiting rate. Mixing adjacent radii to use the entire budget can also attain the optimum in whole bits while retaining this rate.

For $e=1/8$, the rate is **0.543564 bits per operator**. An authority with separate final switches has only a fraction $2e=1/4$ of a bit per operator in expectation at most. Each freely adjustable final switch costs half a match in expectation and multiplies the menu size by two. Pooling can leave much more choice in the institution's hands.

## 4. What must remain responsive to the operators?

The other side can be studied without assuming any particular last controller. Fix all independent external inputs $W$, including productivity, routes and any random tapes. Keep the response rules intact. Vary only the endorsements $L$. Assume all $2^n$ changes of endorsement are admissible, with $L$ uniform independently of $W$. Write $K(W)$ for the number of different final assignments reachable in this test.

**Individual influence.** Hold all other endorsements fixed. If changing person $i$'s endorsement cannot change their installed project, one of the two endorsements must fail. More exactly, across backgrounds there are three behaviours for that project. It follows its operator, stays fixed, or reverses the operator's choice. The respective error probabilities are $0,1/2,1$. Hence

$$
\Pr(\text{the project follows either choice by }i)
\ \ge\ 1-2\Pr(G_i\ne L_i).
$$

Each entrant in the experiment therefore has this power in at least **three quarters** of backgrounds under the actual response rule. Nothing here lets the operator insist on the same result under arbitrary countercommands. In the optimal pooled construction, flipping one endorsement in a fixed background can change which site gets overruled.

**Joint influence.** Let $E=L\oplus G$ be the error vector. Given $G,E$ one can reconstruct $L$. The chain rule, subadditivity and concavity give

$$
n=H(L\mid W)\le H(G\mid W)+H(E\mid W)
\le\mathbb E\log_2 K(W)+n h(e).
$$

Consequently $\mathbb E\log_2 K(W)\ge n[1-h(e)]$. At $e=1/8$ this is **0.456436 bits per operator**. An accurate mechanism cannot replace the operators' ends by one yes-or-no decision about the entire field as the field grows.

The two bounds ask different questions. $S$ varies the authority's last move with the nominations fixed. $K$ varies the endorsements while keeping the response rule and external inputs fixed. Their bounds share the same binary entropy function. They are not an identity splitting a conserved quantity. Neither cardinality is added to lushness. The general influence bounds also apply when the exact menus of §1 are unavailable.

[Calculation checks](checks.txt) · [Reproduce the finite cases](verify.py)
