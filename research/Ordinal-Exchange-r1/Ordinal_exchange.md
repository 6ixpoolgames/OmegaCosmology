# A common exchange rate from ordinal comparisons

*Omega Cosmology · Working theorem · Developed with Sol*

**On a domain of finite experiments, strict conditional consistency, calibration by an occasional perfect reading and a specified observer symmetry force the Shannon ranking. No numerical exchange rate, expectation formula for significance, logarithm, independent additivity or verdict on ethical ties is assumed. The question that matters most is how far observer symmetry extends.**

- **Same question.** Even a restricted symmetry, exchanging the roles of two records only when both marginal laws match across the compared experiments, forces the mutual-information ranking for signals about a fixed target.
- **Different questions.** A further symmetry across different receivers fixes the exchange rate. In particular, perfect readings of different complete fields then rank by Shannon entropy. A counterexample shows why the further symmetry matters.
- **Ethical application.** To inherit this order, an ethical judgment must treat the significance of a complete distinction as the relevant object of comparison. Ranking information is not yet a claim that greater uncertainty improves a recipient's life.

[Earlier cardinal proof](../Relative-Betterments-r1/All_relative_betterments.md) · [Rivals and the initial consistency test](../Non-Arbitrariness-r1/Non_arbitrariness.md) · [Auxiliary constructions](../Physical-Adjustability-r1/Geometry.md) · [Boundary cases and rival rules](Limits.md) · [Verification](checks.txt) · [Code](verify.py)

## 1. What is being compared?

Write $(X;S)$ for a record $S$ about a finite target $X$. The target may be a complete history. A test is given by the joint probability table. A signal value $s$ occurs with weight $w_s$ and leaves a conditional distribution $p_s$ of $X$. The prior distribution is $p=\sum_s w_s p_s$. Use every finite table, including auxiliary descriptions. A flagged choice of tests records which test ran and what it said.

This is an analytical domain. No policy gets a free signal, random selector, ability to intervene in the past, or second physical universe. Sufficiently many hypothetical descriptions are required for a general representation theorem. When computing the lushness of a policy, count every real cost and record at the same physical resolution and end.

### Premises

1. **Ordinal comparisons.** Strict judgments are transitive. Relabellings, impossible cases and replacing a signal by one that can be simulated from it and conversely, about the same target, preserve standing. In particular splitting a report randomly into sublabels with identical conditional distributions changes nothing about the reading. This is neutrality toward names and equivalent uses. It applies to information about the target. The joint physical record can change when a new label is actually produced.
2. **Calibration.** For each nonconstant target let $C_p(t)$ give a perfect answer with chance $t$ and otherwise a blank, with the decision to answer independent of the target. Larger $t$ strictly wins. Each test $E$ has a boundary $c_p(E)$ in this comparison. It beats every benchmark below the boundary and loses to every one above. Only blind tests have boundary zero and only perfect tests have boundary one. No decision at the boundary is required. [Limits](Limits.md) explains a familiar sufficient condition and the cost of this premise.
3. **Recursive consistency.** Two plans share a first reading, retain it, and differ only in a single positive-probability case. A strict preference between the tests in that case must survive before the reading. Use the actual conditional law there. Both plans leave the rest unchanged, with no displaced resource or advance effect. This includes a test selected by a flagged independent draw. No numerical value for the gain is specified.
4. **Observer symmetry.** In its restricted form, suppose two experiments have the same target law and the same signal law, but different joint tables. A strict ranking survives transposing both tables. In the stronger form only the target law has to match. This concerns the amount of distinction shared by two records. It is a substantive symmetry, stronger than changing labels. A causal power to change the target need not be reversible.

An alternative to restricted symmetry is the following direct requirement. If extra target detail is generated conditionally on $X$ alone, and the original $X$ is retained, it cannot strictly reverse a comparison of two readings about $X$. Only this requirement is needed through §5.


## 2. Why the benchmark chance is linear

For fixed $p$ denote the benchmark boundary by $c$. If $c(E)>c(F)$ a benchmark strictly between them gives $E\succ F$ by transitivity. If $E\succ F$ then $c(E)\ge c(F)$, since the reverse strict inequality of chances would give the opposite verdict.

Choose tests $E_j$ independently of the target with weights $\lambda_j$ and report both the choice and its result. Then

$$
\boxed{c(\text{flagged choice of }E_j)=\sum_j\lambda_j c(E_j).}
$$

Replace each non-extreme test by a slightly inferior benchmark. Each replacement strictly lowers the plan by recursive consistency. Extreme tests are already equivalent to their benchmarks. The flagged choice among benchmarks is itself equivalent to one benchmark whose success probability is the ordinary probability of receiving a perfect answer. The extra flags can be reconstructed conditionally on success or failure without knowing the target. This gives a lower bound on the original boundary. Replacing by slightly superior benchmarks gives an upper bound. Send both errors to zero. This squeezes a number, with no continuity assumption about ethical preferences on ties.

## 3. The cost of leaving several possibilities unresolved

Fix a uniform reference question with $n\ge2$ outcomes. Put $u=(1/n,\ldots,1/n)$. A column $z$ with $0\le z_i\le u_i$ specifies the joint probabilities of each target state and one special report. The test $E_z$ gives this report on that column and identifies the state perfectly otherwise. Write
$$
\ell_n(z)=1-c_u(E_z).
$$

Flagging a choice of $E_z$ with probability $a$ and a perfect reading otherwise gives the same information as $E_{az}$. Thus $\ell_n(az)=a\ell_n(z)$ for $0\le a\le1$.

Now take an arbitrary test $E$ with $k$ report columns $z_1,\ldots,z_k$ summing to $u$. Compare two descriptions.

- Run $E$ with chance $1/k$ and give a perfect reading otherwise.
- Pick $j$ uniformly and run $E_{z_j}$ with the index retained.

Each description gives the same weighted list of unresolved columns $z_j/k$ and discloses the state perfectly on the same remaining mass per state. Differences in redundant labels do not matter. Applying §2 to the two descriptions gives
$$
1-c_u(E)=\sum_j\ell_n(z_j).
$$

Define $B_n(q)=n\ell_n(q/n)$ for every distribution $q$ on these $n$ labels. Homogeneity in either direction, by scaling the larger column down, gives $\ell_n(wq)=wB_n(q)$ whenever $wq\le u$. The function $B_n$ is symmetric under permutations, vanishes on point masses, is positive elsewhere and has $B_n(u)=1$.

### Any prior can be the live case

Take any nonconstant target law $p$ on these labels. Inside the uniform question use a special report of mass $1/n$ with conditional law $p$. Reveal the state exactly otherwise. This is feasible as a probability table since $p_i/n\le1/n$.

After the special report, run $E$ with posterior laws $p_s$ and chances $w_s$. By the column calculation the loss relative to full disclosure is $\sum_s w_sB_n(p_s)/n$. Running the benchmark $C_p(t)$ there would instead leave $(1-t)B_n(p)/n$ unresolved. Strict conditional comparisons with the benchmarks immediately above and below $c_p(E)$ squeeze these expressions together. For a perfect or blind test use equivalence directly. Hence

$$
\boxed{c_p(E)=1-\frac{\sum_s w_sB_n(p_s)}{B_n(p)}.}
$$

This is the stage formula previously supplied as a cardinal assumption. It has been recovered up to a choice of units from strict comparisons. Since $c_p(E)\ge0$, and every finite decomposition of $p$ is such a table, $B_n$ is concave. In particular it is continuous in the relative interior. One can see this directly by bounding the slopes of a chord through an interior point with the slopes to two points a fixed distance away, using $0\le B_n\le n$.


## 4. Why the exchange rate survives a change of resolution

First derive the direct requirement at the end of §1. Consider readings $S,T$ of the same target $X$. Equalise their output laws if necessary. Choose any joint table of their two output marginals. Append to $S$ a simulated $T$ from that table conditional on $S$, and to $T$ a simulated $S$ conditional on $T$. Both report the pair in the same order. The old answers remain recoverable, and the extra labels are generated by the old answers alone. These are two separate descriptions, with the same output law.

Suppose the first reading wins. Transpose both tables. The targets now have the same distribution, as do the signals. Refine their output $X$ to $X'=(X,Y)$ by any common conditional law $r_i$ for $Y$ given $X=i$. This is an equivalent reading of the pair, since $X$ can be recovered and $Y$ can be generated from $X$. The new output marginal is again the same on both sides. Transpose back and drop the redundant simulated labels. The strict ranking has survived the common target refinement. Both swaps used only the restricted symmetry.

### A proportionality forced by rankings

Write $Kp$ for the refined law, with cells $p_i r_i(j)$, on $m$ labels. For this refinement define
$$
G(p)=B_m(Kp)-\sum_i p_i B_m(Ke_i),
$$
where $e_i$ means certainty of the old outcome $i$. This is the numerator of the §3 boundary for reading the old label exactly when the target is the refined record. It is positive for a nonconstant old law.

Suppose $p$ has full support. Compare the old test $E$ with its benchmarks before and after refinement. A benchmark about the old label gets fraction $t$ of the credit of perfectly reading that label by §2, even though the new detail stays unresolved. The original strict comparisons cannot reverse after refinement. By squeezing between the two benchmarks as in §3,

$$
G(p)-\sum_s w_sG(p_s)=G(p)c_p(E).
$$

Indeed the subtracted linear part of $G$ cancels because $\sum_s w_s p_s=p$. For any law $q$, choose a test with one report of small positive mass and posterior $q$, disclosing the truth elsewhere. Comparing with §3 leaves only that one report, since both functions vanish at point masses. Thus

$$
G(q)=a_K B_n(q),\qquad a_K=G(p)/B_n(p)>0 .
$$

The scale factor for an entire refinement is independent of which posterior we test. Only ordinal comparisons entered.

### Two untouched outcomes fix the unit

Rescale $B_n$ to $F_n$ by making a fair pair on any two labels worth one. This choice of reporting unit leaves every benchmark chance unchanged. For an embedding that merely adds impossible labels, the proportionality just proved has factor one in these units, by testing the fair pair. Thus the normalised functions agree on common faces.

Split one label into any number of sublabels, leaving two other labels intact. On a fair pair of those untouched labels the cost of the extra detail is zero, and the unit before and after is one. Hence the proportionality factor for this whole split is one. For a binary starting alphabet first pad by an impossible label. Successive single-label splits now give the full formula, writing $F$ without a dimension index:

$$
\boxed{F(Kp)=F(p)+\sum_i p_i F(r_i).}
$$

The two untouched labels fix the exchange rate without any previous assumption about the size of a branch's contribution.


## 5. Identification

Concavity and symmetry put a uniform law at the maximum on each alphabet, by averaging permutations. Padding by impossible labels shows $a_n=F(u_n)$ is nondecreasing. Grouping gives $a_{mn}=a_m+a_n$. If $2^k\le n^j<2^{k+1}$, then $k\le ja_n\le k+1$. Increasing $j$ gives $a_n=\log_2 n$. For $p_i=n_i/N$ on its positive support, split each outcome into $n_i$ equal cells. Then

$$
F(p)=\log_2 N-\sum_i p_i\log_2 n_i=-\sum_i p_i\log_2 p_i=H(p).
$$

Continuity on each face extends the result. In particular, for $H(X)>0$,

$$
\boxed{c_p(X;S)=\frac{H(X)-H(X\mid S)}{H(X)}
=\frac{I(X;S)}{H(X)}.}
$$

Here $I$ is mutual information. At a fixed target any strict difference in $I$ forces the same strict judgment. The benchmark chances themselves are fractions of different totals when the target changes.

## 6. Crossing between different questions

Assume now the stronger symmetry from §1. Let $X$ and $Y$ be two full records, and choose any coupling $Z=(X,Y)$ of their laws. It serves as a mathematical construction, with no assumption that two incompatible physical histories occur together. Since $X,Y$ are determined by $Z$,
$$
I(Z;X)=H(X),\qquad I(Z;Y)=H(Y).
$$
If $H(X)>H(Y)$, the reading $X$ outranks $Y$ about the same target $Z$. Transpose. Reading $Z$ about $X$ outranks reading $Z$ about $Y$. Each is equivalent to a perfect reading of its own target, since any extra label can be generated conditionally from the target. Thus
$$
\boxed{H(X)>H(Y)\quad\Longrightarrow\quad (X;X)\succ(Y;Y).}
$$

A strict comparison suffices at every step. There is no verdict here on ethical ties. The comparison after the swap changes which question the observer is trying to answer. [A concrete reversal](Limits.md) shows why allowing that step matters.

In fact the same conclusion holds for arbitrary signals with unequal mutual information. For $(X;S)$ and $(Y;T)$ couple the two **signal** laws as $Z=(S,T)$. Test $Z$ by generating $X$ conditionally on $S$ alone or $Y$ conditionally on $T$ alone. The mutual informations are $I(X;S)$ and $I(Y;T)$ respectively, since the other label adds no information to the selected one. Transpose the forced strict comparison. Dropping the simulated extra label on each side recovers the requested experiments.

Conversely the ordinary mutual-information order has the stipulated properties. A flagged perfect reading resolves a fraction $t$ of the entropy. A contingent substitution changes the mutual information by the branch probability times the conditional change. An equivalent signal leaves the posterior information unchanged. Finally $I(X;S)=H(X)+H(S)-H(X,S)$ is symmetric.

## 7. The application to Omega

For feasible policies from one physical present use complete, jointly defined, consequential records through a common horizon. If the significance of opening a field of futures is ordered by the distinctions a perfect reading of that field could resolve, the theorem forces every strict finite lushness verdict, since $L=2^H$. On this interpretation gains and losses in log lushness have one exchange rate across the field. Neither the price of a new distinction nor an independent ethical weight for its position has been put into the calculation.

This interpretation is the ethical step. A theory may accept the ranking of every reading and still attach further importance to which causal capacities the field contains or how risks are distributed. The theorem shows what consistency requires of **one common ordering** of present and conditional readings. It does not force an ethical theory to use that ordering for worlds in the first place. Also, a legitimate change of analytical perspective is distinct from reversing a physical causal influence. Neither an equilibrium hypothesis, a preferred quantum record, a rule at infinite duration nor an optimiser follows here.
