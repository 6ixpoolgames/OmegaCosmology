# Can observer relativity explain the grouping rule?

*Omega Cosmology · research note 12 · 14 December 2026*

**The weights can be derived. The premise that does the work concerns what an observer still has to resolve.** A machine is either off or about to supply one fresh, uniform draw. Every observer already knows whether it is on. If learning further details that tell the observer nothing about the result cannot increase the breadth still missing from their record, the grouping rule follows.

This claim needs a bridge between two meanings of breadth. One concerns the difference between the sizes of two records. The other concerns the uncertainty remaining about a specified question. Invariance under a change of presentation alone leaves the bridge open.

## 1. Three observers and one machine

A fair switch turns a machine on or off. When on, it makes a fresh fair binary draw. When off, it has the unique result “inactive”. A separate, independent fair ticket is drawn either way. The question is what result the machine produces, including inactivity.

1. The first observer sees the switch.
2. The second also sees the ticket **when the machine is off**.
3. The third sees the ticket in both cases.

All three give exactly the same conditional probabilities for every answer. The second learns more precisely when the answer is already certain. These are nested descriptions of one physical experiment. No machine has been removed, no trigger has been changed, and no history has been rejected.

Let $F(X)$ measure the breadth of a record $X$ in log units. Define the extra breadth of recording the answer $Y$ after recording $X$ by

$$
R(Y\mid X)=F(X,Y)-F(X).
$$

Subtraction here compares two numbers on the same scale. We have assumed no formula for combining contributions from different branches. Two candidate counts give the following differences.

| Observer | Probabilities of the observer's records | Shannon $R$ | $R$ for the log inverse collision count |
|---|---|---:|---:|
| Switch alone | $1/2,1/2$ | 0.5 | 0.4150375 |
| Ticket visible only when off | $1/2,1/4,1/4$ | 0.5 | 0.5849625 |
| Ticket always visible | $1/4,1/4,1/4,1/4$ | 0.5 | 0.4150375 |

For the rival, $F(X)=-\log_2\sum_x P(x)^2$. At the three stages resolving the machine multiplies its effective count by $4/3$, $3/2$ and $4/3$. Splitting up the inactive cases changes how concentrated the active cases are relative to the rest.

The rival is consistent as a rule for concentration. It gives a unique answer for every complete joint law. Its increments telescope along every chain of descriptions. The disputed point is whether its increments measure how much of **this question** remains unresolved.

## 2. The proposed observer principle

Work with finite records of a fixed experiment at a common physical horizon. A record can be a projection of a complete history. All probabilities are induced by the physical law at the common present. An observer here means the information available in a record. No consciousness, intervention or change of physical present is required.

Let $X'$ refine $X$, so that $X$ can be recovered from $X'$. Both reveal a flag $G$. The answer $Y$ is fixed when the flag is off and uniformly distributed over $m\ge2$ answers when it is on. Even given the finer record, the draw on the active cases is fresh.

> **If an observer already knows when the question is live, learning more without gaining any further information about its answer cannot increase the breadth still required to resolve it.**

In symbols, $R(Y\mid X')\le R(Y\mid X)$ in these experiments. This is a one-sided restriction. It specifies no probability weights and demands no general rule about the effect of dependence.

There is an operational reason to consider it. Given $X$, sample a possible $X'$ from its conditional distribution given $X$. As $Y$ has the same law given either record, this produces exactly the joint law of $X'$ and $Y$. Any procedure using the finer record to predict the answer can be reproduced in distribution from the coarser one with independent randomisation. The reverse procedure merely discards the additional detail.

That argument is confined to questions about $Y$. The sample cannot restore the actual hidden ticket or its relations to other physical events. A prediction problem with rewards depending on the ticket itself is a different problem. **Treating the increment of whole-record breadth as a measure of the unresolved question is the substantive step.**

## 3. Derivation

Assume $F$ is a continuous function of a finite probability law, invariant under renaming and insertion of impossible cases. Give $n$ equally likely histories breadth $\log_2 n$, with certainty worth zero. Allow the finite experiments and projections below. In particular, two records with identical probability lists have the same breadth even if their causal implementations differ. This concerns the count at the declared resolution. The physical account must still include any actual differences of implementation.

### Step 1. Derive the contribution of an independent uniform draw

Take a record $X$ of rational law $P(X=i)=n_i/N$. It can be represented by a uniform ticket $U_N$ whose $N$ faces are grouped into sets of sizes $n_i$. Let $Y$ be an independent, always active, uniform $m$-way draw.

Compare the observer who sees nothing, the one who sees $X$, and the one who sees the full ticket. The first faces $\log_2 m$ unresolved bits. The last faces $\log_2(Nm)-\log_2 N=\log_2 m$. The proposed principle gives

$$
\log_2 m\ \ge R(Y\mid X)\ \ge \log_2 m.
$$

Consequently $F(X,U_m)=F(X)+\log_2 m$. Continuity extends this to every finite law. Even this independent replication rule has been derived.

### Step 2. Reduce the background to the flag

Suppose $X$ determines the flag $G$. Let $Y$ be the fresh uniform draw on $G=1$ and inactive otherwise. For rational laws choose a common denominator $N$ for the two conditional laws of $X$ given the flag. An independent uniform ticket $U_N$, interpreted according to the flag, can reproduce $X$ exactly. For example, conditional probabilities of thirds in one case and halves in the other can both be generated by six faces. Cases of zero probability may be omitted.

In this representation $G$ can be recovered from $X$, and $X$ from $(G,U_N)$. Generate $Y$ independently of the ticket given the flag. The original joint law of $(X,Y)$ is preserved. Compare the three observers.

$$
R(Y\mid G)\ \ge R(Y\mid X)\ \ge R(Y\mid G,U_N).
$$

By step 1, the ticket adds $\log_2 N$ to both $F(G,Y)$ and $F(G)$. The endpoints agree again. The middle quantity therefore depends only on $m$ and $p=P(G=1)$. Call it $g_m(p)$. Continuity again removes the restriction to rational probabilities.

The brackets in steps 1 and 2 use even less than the proposed inequality. It suffices that, in nested descriptions with identical predictive information about the question, **when the two outer increments agree, the intermediate one agrees with them**. The three-observer example shows the force of that restriction.

### Step 3. Recover the weight

Take disjoint events $E$ and $D$ of probabilities $x$ and $y$ in the same base record. Resolve the draw on their union at once, or record it first on $E$ and then on $D$. The final records determine one another because the base already identifies the event. On $D$ the first report is always inactive. It supplies no information about the second draw there.

Subtracting the successive values of $F$ telescopes. Step 2 identifies what each difference is.

$$
g_m(x+y)=g_m(x)+g_m(y),\qquad g_m(1)=\log_2 m.
$$

Dividing certainty into $N$ equal cases and reuniting any $k$ of them gives $g_m(k/N)=(k/N)\log_2 m$. Continuity yields

$$
\boxed{g_m(p)=p\log_2 m.}
$$

The addition of physical probabilities for disjoint events is part of the probability model. The addition of **breadth contributions** for those events has just been established separately.

### Step 4. Full grouping

For rational $p_i=n_i/N$, split each nonzero case into $n_i$ equal parts. The final law is uniform on $N$ histories. Using step 3 one case at a time gives

$$
\log_2 N=F(p)+\sum_i p_i\log_2 n_i,\qquad
F(p)=-\sum_i p_i\log_2 p_i.
$$

Continuity covers arbitrary finite laws. For first-stage probabilities $p_i$ and conditional laws $q^{(i)}$, expand the logarithm of each joint probability $p_iq^{(i)}_j$.

$$
\boxed{F(X,Y)=F(X)+\sum_i p_i F(Y\mid X=i).}
$$

Here $F(Y\mid X=i)$ means applying $F$ to that particular conditional law. Conversely the resulting rule gives the same residual under every refinement in §2. This establishes necessity and sufficiency under the stated calibration, regularity and domain assumptions.

## 4. What can a part judge?

The v3.2 discussion of complete consequence and bounded judgment gives “Only God can judge” a precise role. No limited account can generally claim to have included every consequence. The earlier Alpha–Omega treatment of presentations (§6) also asks which particular claims a restricted account preserves. Both ideas are useful here.

The observer with the switch cannot reconstruct the ticket. That observer can nevertheless give the exact law of every answer the machine might produce. The relevant question is whether the omitted detail can alter the claim being made.

For a whole verdict, a bounded account can certify a comparison if every admissible completion of the missing information gives that comparison. For the residual in §2, the added principle specifies which omissions are harmless. Requiring agreement only for invertible redescriptions would leave the collision count intact.

Research note 5 assumed locality of a split and independent replication. Steps 1 and 2 derive both from a restriction on how the same unresolved question behaves across nested observers. The new route avoids assuming those rules at the outset. Under the other assumptions the restriction has their combined force. The merit of this route is the independent reason one can give for the restriction and the concrete experiment in which a rival violates it.

The proof leaves open whether prospective ethical value is exhausted by such a measure of breadth, whether the count should retain further causal structure, and which rule extends finite comparisons to an indefinite future.

## 5. Verification

The [script](verify.py) checks 2,850 partitions of finite rational records with draws of two, three and five outcomes. It reconstructs the middle record from the common uniform ticket and checks the identities using integer powers and fractions. It also reproduces the rise and fall of the rival's increment. See the [results](checks.txt). These checks illustrate the argument. The general proof is in §3.
