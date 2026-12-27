# Appendix A: Which histories count?

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/argument-v52/a-records.html)

> Formal walkthrough of Book I v5.2 Appendix A (Which histories count?): minimum sufficient consequence record, quantum path interference and cross terms, the finest undisturbed partition, Holevo carried information, and Uhlmann alignment with minimal revealing sets.

This page walks through [Book I v5.2, Appendix A](../book-one-v52/13-which-histories-count.md) (Appendix A of Book I v5.2, drafted by Astra 6.3, an AI system, 15 December 2026). Appendix A asks which differences between histories a comparison must keep, first for ordinary records and then for quantum ones. It draws on research notes 19 to 21 (Astra 6.3, an AI system; [Book I v5.2, References and research notes](../book-one-v52/20-references-and-research-notes.md), reference [6]). Each result holds for the histories, reports and tests that have been specified.

## A.1 The minimum record

**In words.** For a fixed present, course implementation, physical resolution, and horizon, any family of consequence reports determines a unique coarsest sufficient description of histories up to relabelling. Every sufficient description lets us recover the report tuple. Only a coarsest one can also be recovered from it, on the realised range ([Book I v5.2, Appendix A §A.1](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a1-the-minimum-record)).

**Formally.** Let $X(t)$ be the history up to horizon $t$ under course $a$ with normalised probability law $P$ on a finite set of jointly distinguishable histories, where later histories determine earlier prefixes. Given a family of consequence reports producing the answer tuple $C(X(t))$, define the equivalence relation:

$$x \sim y \iff C(x) = C(y).$$

Any description $D(X(t))$ from which $C$ can be recovered satisfies $D(x) = D(y) \implies C(x) = C(y)$, and any two coarsest sufficient descriptions $D_1, D_2$ stand in bijection on their realised ranges: $D_1(x) = D_1(y) \iff C(x) = C(y) \iff D_2(x) = D_2(y)$.

**Proof idea.** Equivalence classes of $C$ form the minimal quotient determining every report. Because any sufficient description refines this partition, two coarsest sufficient descriptions induce the same partition on realised histories and determine each other up to names. As a boundary check, two fair bits $X$ and $Z$ have identical marginals whether $Z$ copies $X$ or is independent, yet the joint report "Did they agree?" flips from $1$ to $1/2$, ruling out any description that drops correlations.

**Conditions.** Requires a finite set of jointly distinguishable histories with normalised law $P$, explicit absent-participant outcomes, reports that include joint tests and the responses of interest under admissible continuations, a common distinction criterion across options (including apparatus), and no prior over courses—any selector's actual law and record must be included. Uniqueness holds *for the specified report family*; whether that family captures every difference that matters is a physical and philosophical question.

**Chapter that uses it.** [Chapter 3: The whole field](03-the-whole-field.md), [Chapter 4: Omega](04-omega.md), and [Chapter 5: Access](05-access.md).

## A.2 Paths and records

**In words.** In quantum mechanics, coherent histories cannot simply be assigned ordinary additive probabilities: summing branch amplitudes and squaring differs from adding squared norms by interference cross terms. Pairwise orthogonality of branch vectors makes probabilities additive at one date, while additivity under all later accessible tests requires the cross-term matrix elements to vanish for every allowed effect ([Book I v5.2, Appendix A §A.2](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a2-paths-and-records)).

**Formally.** Starting from a pure state $|\psi_0\rangle$ and a finite sequence of projectors interleaved with unitaries, let $|v_i\rangle$ be the unnormalised branch vector for history $i$. For two branches $|v\rangle$ and $|w\rangle$, the probability of their coherent sum differs from the sum of individual weights by:

$$\bigl\Vert  |v\rangle + |w\rangle \bigr\Vert ^2 - \bigl(\Vert  |v\rangle \Vert ^2 + \Vert  |w\rangle \Vert ^2\bigr) = 2\,\operatorname{Re}\langle v \mid w \rangle, \qquad \bigl| 2\,\operatorname{Re}\langle v \mid w \rangle \bigr| \le 2\bigl|\langle v \mid w \rangle\bigr|.$$

For a later accessible effect $E$, additivity across arbitrary relative phase tests requires $\langle v \mid E \mid w \rangle = 0$ for every permitted $E$. In a two-path interferometer with equal amplitudes and normalised path marks $|u\rangle, |v\rangle$, a balanced recombiner yields exit port weights:

$$p_{\pm} = \frac{1 \pm \operatorname{Re}\langle u \mid v \rangle}{2}.$$

**Proof idea.** Expanding $\langle v + w \mid v + w \rangle$ gives $\Vert v\Vert ^2 + \Vert w\Vert ^2 + 2\operatorname{Re}\langle v \mid w \rangle$. Under a later test $E$ with relative phase $e^{i\theta}$, the cross term is $2\operatorname{Re}(e^{i\theta}\langle v \mid E \mid w \rangle)$, which vanishes for all $\theta$ iff $\langle v \mid E \mid w \rangle = 0$. Identical marks ($\langle u \mid v \rangle = 1$) give one certain exit, while orthogonal marks ($\langle u \mid v \rangle = 0$) give equal port chances. A quantum eraser can sort a sample into groups with opposite interference patterns, but the groups together return the original statistics. To report one group and leave out the cost and probability of selecting it misstates the access available.

**Conditions.** Requires specifying the physical question, unitary evolution, and accessible effects $E$. Orthogonality at one date tests only $E = I$; a vanishing real part alone fails under phase shifts; small cross terms can accumulate, so per-entry tolerances do not bound total error; and joint control of particle and mark enlarges the allowed family of $E$.

**Chapter that uses it.** [Chapter 5: Access](05-access.md) ([Book I v5.2, ch. 5 §5.4](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#54-which-histories-count)) and [Coherent histories](../web/result/2026-12-14-coherent-histories.md).

## A.3 The finest undisturbed partition

**In words.** Given a finite list of quantum paths and a family of permitted later tests, there is a unique finest partition of the paths (up to cell names) whose group labels can be recorded without disturbing any tested matrix element: namely, the connected components of the graph linking pairs with a nonzero cross term ([Book I v5.2, Appendix A §A.3](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a3-the-finest-undisturbed-partition)).

**Formally.** On a finite path list $\mathcal{P}$, draw an edge between paths $i$ and $j$ whenever there exists a permitted later test $E \in \mathcal{E}$ such that $\langle v_i \mid E \mid v_j \rangle \ne 0$ (checking both real and imaginary parts when phase controls are available, and including $I \in \mathcal{E}$). Let $\mathcal{C}_1, \dots, \mathcal{C}_k$ be the connected components of this graph. A partition $\Pi$ preserves every matrix element $\langle v_i \mid E \mid v_j \rangle$ for $E \in \mathcal{E}$ under recording the cell label if and only if $\Pi$ coarsens $\{\mathcal{C}_1, \dots, \mathcal{C}_k\}$.

**Proof idea.** Assigning distinct labels to two connected paths zeroes their cross term $\langle v_i \mid E \mid v_j \rangle$, so by induction every vertex in a connected component must share one label. Conversely, labelling each component zeroes only cross terms between distinct components, which already vanish for every $E \in \mathcal{E}$. Including $I \in \mathcal{E}$ guarantees orthogonal component vectors and additive group probabilities.

**Conditions.** Requires a finite path list and physically specified tests $\mathcal{E}$. Preserving each matrix element is stronger than preserving a single sum. Bringing a distant register back within reach enlarges $\mathcal{E}$ and can merge components. The construction supplies no preferred universal family of paths or unique cosmic present. A later theorem removes the choice of paths, but not the choice of tests ([the finest undisturbed record](../web/result/2026-12-21-finest-undisturbed-record.md)). A proposed test of reach uses no prior over observers: if every place that can detect the interference between two answers can also read the answer, and some place reads it alone, such questions commute and share one joint partition. Passing at every date still does not make a classical history ([which distinctions can observers agree on?](../web/result/2026-12-26-which-distinctions-observers-share.md)).

**Chapter that uses it.** [Chapter 5: Access](05-access.md) ([Book I v5.2, ch. 5 §5.4](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#54-which-histories-count)) and [Coherent histories](../web/result/2026-12-14-coherent-histories.md).

## A.4 What a receiver gets

**In words.** When a physical source prepares a label $x$ with probability $p(x)$ and sends a quantum state $R(x)$ to a receiver, the information the signal carries about the label is the Holevo quantity $\chi$. For two equally likely pure marks it drops smoothly from $1$ bit to $0$ as their overlap grows from zero to one. A particular measurement can recover less than $\chi$ ([Book I v5.2, Appendix A §A.4](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a4-what-a-receiver-gets)).

**Formally.** Writing $S(\rho) = -\operatorname{Tr}(\rho \log_2 \rho)$, the Holevo quantity is:

$$\chi = S\!\left(\sum_x p(x)\, R(x)\right) - \sum_x p(x)\, S\bigl(R(x)\bigr).$$

For two equiprobable pure marks with overlap $s = |\langle \psi_0 \mid \psi_1 \rangle|$, $S(R(x)) = 0$ and the average state has eigenvalues $(1 \pm s)/2$, giving $\chi = h((1 + s)/2)$ bits. In the three-state basis $\{|\text{blank}\rangle, |0\rangle, |1\rangle\}$ with states $\sqrt{s}\,|\text{blank}\rangle + \sqrt{1 - s}\,|x\rangle$, readout recovers $x$ with probability $1 - s$ ($1 - s$ bits for a fair source). At $s = 1/2$, the source holds $1$ bit, $\chi = h(3/4) \approx 0.811$ bits, and readout recovers $0.5$ bits ([Book I v5.2, Appendix A §A.4](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a4-what-a-receiver-gets)).

**Proof idea.** On the span of two unit vectors with overlap $s$, $\frac{1}{2}(|\psi_0\rangle\langle\psi_0| + |\psi_1\rangle\langle\psi_1|)$ has eigenvalues $(1 \pm s)/2$, giving $\chi = h((1+s)/2)$. In the three-state readout, projecting onto $|x\rangle$ succeeds with probability $1 - s$, while $|\text{blank}\rangle$ occurs with probability $s$ for both labels and conveys $0$ bits.

**Conditions.** Requires a real physical source holding label $x$; decomposing a mixed state into arbitrary pure terms supplies no record of which term was prepared. Once the original label is in the joint record, adding a signal determined by it adds no second copy of its information.

**Chapter that uses it.** [Chapter 5: Access](05-access.md) ([Book I v5.2, ch. 5 §5.5](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#55-what-reaches-the-receiver)), [Chapter 9: Generative generativity](09-generative-generativity.md), [Appendix D: Production](d-production.md) ([Book I v5.2, Appendix D §D.7](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d7-receiver-and-service-tests)), and worked example [Nine answers in ten](../examples/nine-answers-in-ten.md).

## A.5 Bringing two futures together

**In words.** Two pure consequence states can be aligned exactly by acting only on a controlled subsystem $S$ if and only if their reduced states on the untouched complement $B$ agree; more generally, the maximum attainable overlap is the fidelity of those two marginals (Uhlmann's theorem). Equivalently, a correcting set $S$ can erase the difference if and only if it intersects every minimal revealing set ([Book I v5.2, Appendix A §A.5](https://omegacosmology.fyi/book-one-v52/13-which-histories-count.html#a5-bringing-two-futures-together)).

**Formally.** Given pure states $|\Psi_0\rangle, |\Psi_1\rangle$ on $S \otimes B$ with reduced states $\rho_0^B = \operatorname{Tr}_S|\Psi_0\rangle\langle\Psi_0|$ and $\rho_1^B = \operatorname{Tr}_S|\Psi_1\rangle\langle\Psi_1|$:

$$\max_{U_S} \bigl| \langle \Psi_0 \mid (U_S \otimes I_B) \mid \Psi_1 \rangle \bigr| = F(\rho_0^B, \rho_1^B) = \operatorname{Tr}\!\sqrt{\sqrt{\rho_0^B}\,\rho_1^B\,\sqrt{\rho_0^B}},$$

so exact alignment ($|\langle \Psi_0 \mid (U_S \otimes I_B) \mid \Psi_1 \rangle| = 1$) is possible if and only if $\rho_0^B = \rho_1^B$. Calling a subset $R$ *revealing* when $\rho_0^R \ne \rho_1^R$, $S$ is a correcting set if and only if $S \cap R \ne \emptyset$ for every minimal revealing set $R$.

**Proof idea.** Necessity follows because $U_S \otimes I_B$ cannot alter $\rho^B$. For sufficiency, diagonalising $\rho_0^B = \rho_1^B$ gives Schmidt decompositions with identical coefficients and $B$-vectors; a unitary $U_S$ mapping the paired orthonormal $S$-vectors aligns the states, and the general maximum is Uhlmann's theorem. Since $B$ is non-revealing iff it contains no minimal revealing set, $S = B^c$ corrects iff it hits every minimal revealing set. For a copied classical bit, every singleton reveals it ($1$ register reads, all $n$ erase); for the relative sign of $(|0\cdots 0\rangle \pm |1\cdots 1\rangle)/\sqrt{2}$, only the full set reveals it (all $n$ read, $1$ local phase gate erases).

**Conditions.** Assumes pure consequence states, an external route label allowing a unitary on one arm, and joint control over $S$. Deadlines, locality, or gate limits raise cost. A common reversible operation preserves overlap; a common reset hides a distinction in a sink that a later comparison including the sink can still read.

**Chapter that uses it.** [Chapter 5: Access](05-access.md) ([Book I v5.2, ch. 5 §5.2](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#52-what-a-route-costs) and [Book I v5.2, ch. 5 §5.4](https://omegacosmology.fyi/book-one-v52/05-what-makes-a-future-accessible.html#54-which-histories-count)) and [Undoing a distinction](../web/result/2026-12-14-undoing-a-distinction.md).

## Read more

- **Chapter walkthroughs:** [Chapter 3: The whole field](03-the-whole-field.md) · [Chapter 4: Omega](04-omega.md) · [Chapter 5: Access](05-access.md)
- **Worked example:** [Nine answers in ten](../examples/nine-answers-in-ten.md)
- **Research note entries:** [Coherent histories](../web/result/2026-12-14-coherent-histories.md) · [Quantum resolution and carried bits](../web/result/2026-12-14-quantum-resolution-and-carried-bits.md) · [Undoing a distinction](../web/result/2026-12-14-undoing-a-distinction.md)
