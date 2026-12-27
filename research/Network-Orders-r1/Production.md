# When the next interaction settles the comparison

*Study 24 · [The common code](Composition.md) · [The cut theorem](Cuts.md) · [Code](verify.js) · [Checks](checks.txt)*

**If a receiver can act on a record, follow the action to the further distinctions it creates.** The beneficiaries need no voting weights. The same amount of transmission favours concentration when either site can start a process and distribution when starting it requires both. In the example below, every positive finite Hill order gives the same reversal.

## 1. A common present with four bits of transmission

A source writes one of sixteen equally likely labels and retains it. Two distant workshops each try to set a machine to that label before a deadline. Four noiseless bit slots are available. Two routings from the same present send either three bits and one, or two and two. The source can encode for each line. A line with $k$ bits permits at most $2^k$ correct labels, and any set of that size can be served by indexing it and reusing indices elsewhere.

After the deadline a comparator uses the retained source and the two committed settings. For the first mechanism, either matching setting can start the generator. For the second, two matching settings are needed to activate separate interlocks. Starting the generator writes $b>0$ fresh fair bits. Otherwise it stays idle. The comparison between routings holds the mechanism fixed. Changing the mechanism is a second experiment.

| Routing | Correct label capacities | Either workshop suffices | Both workshops required |
|---|---|---:|---:|
| Three and one | 8 and 2 | 10/16 | 2/16 |
| Two and two | 4 and 4 | 8/16 | 4/16 |

The first column of success rates uses disjoint successful sets. The second uses nested sets. The encoders adapt to the mechanism. Even with the *same nested sets* in both experiments, the either-site probabilities are $8/16$ and $4/16$, so the reversal survives without redesign. A late comparator does not supply early information.

Keep the source, messages, settings, comparator result, output and every other record through the endpoint. Assume all operations except the source and fresh generator are deterministic given their inputs, with the same available slots, generator bank, registers and time. Finite logic of this kind can be embedded reversibly by retaining its inputs and writing results into blank registers. One common circuit can contain both routing options. Use controlled Hadamards and orthogonal pointer copies for the extra fair records. Spare registers remain definite. This is an ideal circuit with the indicated record tests. Real resource and waste differences outside the model would enter a physical comparison.

With activation probability $f$, the full joint law splits each successful atom of weight $1/16$ into $2^b$ equal descendants and keeps all failed atoms. In bits its breadth is

$$
H_q=4+\frac{\log_2(1-f+f\,2^{(1-q)b})}{1-q},\qquad
H_1=4+fb.
$$

Every stated order increases strictly in $f$. With eight fresh bits, three and one gives nine Shannon bits against eight when either works. Two and two gives six against five when both are needed. Before the generator acts, every deterministic routing has the same four bits of whole recorded breadth. A double reading by itself did not create another possible source. It changed what could happen next.

The comparison also survives forcing the two receiving sites to be interchangeable in the rule of production. No preference for one workshop or for equality is in the score. Which interactions are physically productive is essential information.

## 2. The general composition identity

Suppose the root record $x$ stays orthogonal and the subsequent state of the recorded consequences is $\sigma_{x,S}$ when the set of correct receivers is $S$. Fix the downstream mechanism and all other resources. Allow a quantum output register inside each sector. Assume its spectrum is determined by $x,S$ alone. Other deterministic redundant labels can differ between codes. If private side effects of a code matter, introduce those consequences explicitly before using this model.

$$
\rho_c=\bigoplus_x p(x)\sigma_{x,S_c(x)} .
$$

Write $H_q$ for log Hill breadth, spectral on a density matrix, and $S_{\rm vN}$ for von Neumann entropy in bits. Powers of a direct sum act blockwise, so

$$
H_q(\rho_c)-H_q(p)=
\frac{1}{1-q}\log_2\sum_x
\frac{p(x)^q}{\sum_z p(z)^q}\,\operatorname{tr}\sigma_{x,S_c(x)}^q,\qquad
H_1(\rho_c)-H_1(p)=\sum_x p(x) S_{\rm vN}(\sigma_{x,S_c(x)}).
$$

This uses [the recorded-sector rule](../Block-Orders-r1/Block.md). It counts the entire specified consequence record. The density matrix of an isolated pure universe has entropy zero. Changing the subsystem or permitting later interference can change which records the formula describes.

At one, if each conditional entropy increases weakly with successful receivers and its range over $S$ is at most $B$ bits, [the common code](Composition.md) comes within $B\epsilon$ bits of optimal production. The same code does this for all such mechanisms. Restricted access may instead be productive, for instance when two successful stations interfere destructively. The direct formula still applies if its sector assumption holds. The monotone comparison then no longer follows.

### A common calculation for the whole family of orders

For a fixed $q>0$ define the improvement over $S=\emptyset$ on input $x$ as follows. Let $A_q(x,S)=\operatorname{tr}\sigma_{x,S}^q$.

$$
a_q(x,S)=
\begin{cases}
p(x)^q[A_q(x,S)-A_q(x,\emptyset)], &q<1,\\
p(x)[S_{\rm vN}(\sigma_{x,S})-S_{\rm vN}(\sigma_{x,\emptyset})], &q=1,\\
p(x)^q[A_q(x,\emptyset)-A_q(x,S)], &q>1 .
\end{cases}
$$

Maximising the sum of these improvements gives the same ranking as maximising the full log breadth for the specified source and mechanism. If the improvements are nonnegative and increasing with inclusion, use the [finite linear programme](Cuts.md) on each group $T$ with weights $a_q(\cdot,T)$. Write $J_q=\max_c\sum_x a_q(x,S_c(x))$. Then

$$
\max_T\frac{L_T(a_q(\cdot,T))}{1+K_T}
\ \le J_q\le\
\sum_T L_T(a_q(\cdot,T)).
$$

For the lower bound optimise for any one group. Other successes cannot shrink its output. For the upper bound sort histories by the actual successful set and bound each contribution by what serving that set alone permits. There is no weighted averaging over observers. The largest term determines the exponential scale of this **improvement** for a fixed graph. Above one, subtracting the improvement from a baseline can produce near cancellation. A constant-factor estimate on the improvement does not then determine log breadth.

## 3. How much generation can repay a rare opening?

Let $n$ independent source tuples be retained. After the guesses, a monotone machine produces $\lfloor n b(S)\rfloor$ fresh fair bits, with $b(\emptyset)=0$. Use a fixed graph and the asymptotic edge rates from [the cut theorem](Cuts.md). Set $p^{[q]}(x)=p(x)^q/\sum_z p(z)^q$ on one tuple. For $0<q<1$,

$$
\boxed{
\lim_{n\to\infty}\frac{\max_c H_q(\rho_c)-nH_q(p)}{n}
=\max_{T\subseteq\mathcal T}
\left[b(T)-\frac{E_T(p^{[q]})}{1-q}\right].}
$$

Here $E_T$ is the simultaneous-success exponent, with $E_\emptyset=0$. To prove the identity, evaluate the direct sum under the product of $p^{[q]}$. The expected factor $2^{(1-q)\lfloor n b(S)\rfloor}$ is at least the contribution for any one successfully served group using its optimal code. It is at most the sum of all the corresponding bounds, by grouping histories by successful set. The number of groups is fixed. Logarithms, division by $n$ and the cut theorem give the result. This is an optimisation over fixed legal codes for each block length. It never grants a free choice after learning the realised input.

For a single required group and a uniform source the tilted law is unchanged. If success costs $E>0$ bits per repetition and activation generates $b$ bits per repetition, a positive rate gain occurs precisely for

$$
(1-q)b>E .
$$

For $b>E$ this gives a crossover $q_{\rm c}=1-E/b$ in the unit interval. The crossover describes which orders register a leading gain. It does not select a compulsory ethical order. At Shannon, the gain in bits per repetition is $b$ times the actual success probability up to rounding, and vanishes for an exponentially rare opening. For fixed $q>1$ in the same uniform example the gain also vanishes, by direct substitution. No exponentially rare history is removed from the calculation.

As a concrete test take $4n$ uniform source bits, channels of $3n$ and $n$ bits versus $2n$ and $2n$, and an $8n$-bit generator. Each workshop must solve the complete block to count as correct. When both are needed the two success exponents are 3 and 2. At order $2/3$ the corresponding extra rates are zero and two bits per repetition. When either suffices the exponents are 1 and 2, reversing the decision with extra rates five and two. The physical scaling assumes the indicated growing resources. Requiring a whole block at once is different from checking and activating independently every round.

## 4. What even all local quantum observers can miss

For $k\ge2$ prepare a common control capable of selecting a phase $\phi$ before separation, and compare the resulting states

$$
|\psi_\phi\rangle=(|0^k\rangle+e^{i\phi}|1^k\rangle)/\sqrt2 .
$$

The alternative settings are compared as fixed interventions. No correlated label announcing the setting is sent to the stations. Trace away even one full station and the cross term vanishes. Every proper coalition of stations has the same density matrix for every phase, including after any fixed local isometries. Now coherently copy each station's $X$-basis answer into local orthogonal records. The joint pointer probabilities are

$$
p_\phi(x)=2^{-k}\big[1+(-1)^{\oplus_i x_i}\cos\phi\big].
$$

At $\phi=0$ there are $k-1$ bits on even parity. At $\phi=\pi/2$ there are $k$ bits on all strings. These counts hold at **every** positive Hill order. Even complete quantum access to every proper coalition taken separately misses the difference. For Shannon the one-bit gap is sharp for binary station answers with identical proper marginals, since conditioning on the same $k-1$ answers leaves between zero and one bit. Compare the [classical hollow triangle](../Deception-r1/TriangleLaw.md) and [the joint-history obstruction](../Causal-Records-r1/Histories.md).

The model presumes the full input law and actual joint dynamics. Giving it only a list of local perspectives loses precisely this kind of consequence. The joint record need never be collected by a single conscious observer for its correlations to enter the specification. If later physics makes use of parity, include that use too. This result does not single out a universal record basis or a unique scalar ranking across all orders.
