# Composing access across a causal network

*Study 24 · [Programme](../Withdrawal-r1/Programme.md) · [Rare successes and their cost](Cuts.md) · [The resulting lushness](Production.md) · [Calculations](checks.txt) · [Code](verify.js)*

**A single way of transmitting a distributed record can approach the optimum simultaneously for every bounded use that benefits from more receivers getting it right.** The condition is that little probability lies close to the capacity boundaries of the network, in the sense made precise below. The result compares actual sets of successful receivers on the same history. It requires no weighting over them.

A second result handles outcomes that are rare enough to evade that comparison. [The cut calculation](Cuts.md) determines how quickly the probability of a given group succeeding together decays. [The continuation calculation](Production.md) determines when an expansion on those histories can change the rate of whole-field breadth.

## 1. What is given

Fix a present, a finite directed acyclic network of noiseless classical channels and a deadline. A vertex can receive, compute, store or retransmit. Unroll memory and repeated uses into the network. The full source record $X=(X_v)_v$ has finite joint law $p$. Each input is initially local to its vertex. A constant denotes no new source there. Records present at several sites can be included as correlated variables. The same source can underlie a comparison of two wirings.

Edge $e$ carries one of $M_e$ labels. A cut $W$ is a set of vertices. Define

$$
C_W=\sum_{e:W\to W^c}\log_2 M_e,\qquad
j_W(x)=-\log_2 p(x_W\mid x_{W^c}).
$$

$C_W$ is the number of bits that can get out. $j_W(x)$ measures the surprise of the record inside the cut if everything outside it is given. Both are evaluated only where $p(x)>0$. Keep cuts containing a source vertex and excluding at least one receiver. Write $K$ for their number, $\mathcal T$ for the finite receiver set and $m$ for its size. A receiver is a location that attempts to reconstruct the full tuple using its own input and incoming signals. A code specifies all local functions, including the guesses. Write $S_c(x)$ for the receivers correct under code $c$.

This model permits arbitrary finite local tables, known to the decoders, and joint processing over a block. There is no unpriced side channel, feedback outside the graph, shared quantum assistance or additional source of information about $x$. Code design uses the law. The tables can be fixed in advance. Transmission capacities alone need not suffice to build or run such tables in a real machine. An actual cost comparison must account for computing, memory, energy and time as well.

For Quantum Omega, take an orthogonal record for which the [joint history test](../Causal-Records-r1/Histories.md) or an equivalent physical argument justifies using a probability law. A superseding coherent experiment can invalidate that record choice. The network does not clone arbitrary quantum states.

## 2. Which receivers can get a particular history right?

Choose a margin $\gamma>0$ in bits. Define two sets entirely from the source law and the graph.

$$
G_\pm(x)=\{t\in\mathcal T: j_W(x)\le C_W\pm\gamma
\text{ for every retained }W\text{ excluding }t\}.
$$

The minus set has spare capacity. The plus set tolerates a deficit. They bracket a useful answer even for correlated inputs in a single finite experiment.

**Theorem.** There exists a single deterministic code $c_*$ with

$$
\Pr[G_-(X)\not\subseteq S_{c_*}(X)]\le K2^{-\gamma}.
$$

Every code $c$ satisfies

$$
\Pr[S_c(X)\not\subseteq G_+(X)]\le mK2^{-\gamma}.
$$

Consequently, for that same $c_*$ and each fixed rival $c$,

$$
\boxed{\Pr[S_c(X)\not\subseteq S_{c_*}(X)]
\le \Pr[G_-(X)\ne G_+(X)]+(1+m)K2^{-\gamma}=\epsilon.}
$$

The exceptional histories can depend on the rival. The probability bound is uniform. One cannot swap the order of these quantifiers and arrange to defeat a rival who already knows the realised source.

### Proof of the upper bound

Fix $W$, an exterior tuple $y$ and a receiver outside $W$. Given $y$, all activity outside is fixed by the list of messages leaving $W$, by processing in causal order. This holds even if information also flows into $W$ at other vertices. Thus at most $2^{C_W}$ internal tuples in this fibre can be correctly guessed at that receiver. Those with $j_W>C_W+\gamma$ have conditional mass less than $2^{-C_W-\gamma}$ each. Sum, average over $y$, then take the union over cuts and receivers. Independent randomisation may be conditioned on.

### Proof of simultaneous attainment

For each edge choose a table independently. Each distinct local input tuple, including all incoming messages, gets an independent uniform label in the edge alphabet. Each receiver guesses a most probable full input consistent with its observations.

For a pair $x,x'$ let the random set $W$ consist of the vertices whose local input tuples differ. If some receiver confuses them, that receiver is outside $W$. The sources agree outside $W$. Every outgoing edge of $W$ must give equal labels to two different local tuples. For a **fixed candidate** $W$ the probability of this pattern is at most $2^{-C_W}$. Expose the tables in causal order. Check the required equality or difference of the two local tuples before exposing that vertex's outgoing tables. Each required boundary collision then costs a factor $1/M_e$. This argument does not condition on the eventual random set.

Given $x$ and a candidate $W$, at most $2^{j_W(x)}$ rival tuples with the same exterior have probability at least $p(x)$. Their conditional probabilities must sum to at most one. If a receiver in $G_-(x)$ guesses wrongly, some such rival collided across a cut with $j_W(x)\le C_W-\gamma$. Sum the collision bounds over rivals and then over cuts. The probability over tables that **any** such receiver fails is at most $K2^{-\gamma}$. Averaging over $x$ fixes one set of tables. This proves the two bounds. The boxed statement follows by inclusion.

## 3. What this determines without a preferred recipient

For any functions $0\le b_x(S)\le1$ increasing weakly under inclusion,

$$
\mathbb E\, b_X(S_{c_*})\ \ge\ \sup_c\mathbb E\,b_X(S_c)-\epsilon .
$$

On histories where the rival's successful set is contained in the selected code's, the inequality holds pointwise without the error. The same code works for all these functions, even if chosen after the code. Equivalently it nearly maximises the probability of every upward-closed event in the successful sets, including any prescribed conjunction or threshold. Multiplying the range by $L$ multiplies the error by $L$. For a specified network, no averaging of agents' preferences, or choice of which beneficiary counts more, enters the construction.

This requires the same task of reconstructing the full source. Partial answers, different target functions, resources consumed by the act of receiving, identity of the wrong guess and strategic uses of misinformation can matter. The theorem prices none of these unless the model is extended. It is a result about access. Its use for Shannon log breadth follows when the physical continuation has an increasing conditional entropy. [The next calculation](Production.md) shows how to check that condition.

## 4. Sustained production and the boundary

For $n$ independent repetitions of a fixed joint source, take $C_W(n)=n c_W+o(n)$ on a fixed graph. Then $j_W$ is a sum of $n$ independent terms with mean per record $h_W=H(X_W\mid X_{W^c})$. Take $\gamma_n\to\infty$, $\gamma_n=o(n)$. Away from equality on the relevant cuts, both sets converge in probability to

$$
G=\{t:h_W<c_W\text{ for every retained cut excluding }t\}.
$$

Thus every individually feasible receiver with strict slack can succeed **together** with the others. No rival can recover even one strictly infeasible receiver with nonvanishing probability. The reliable multicast threshold is established network information theory. See [Han on correlated sources and multiple sinks](https://arxiv.org/abs/0901.0608). One application is that when separate source stations have individual lines to one common receiver, the infimum total rate is the joint Shannon entropy. The cut containing all sources gives the lower bound. Assign each station its conditional entropy given earlier stations in any order, plus arbitrarily small slack. For every subset the chain rule and reduction by conditioning give its required lower bound. Duplicating an existing label adds no new joint source entropy.

Even at a boundary there is a useful case. Suppose $C_W(n)=n c_W+\sqrt n\,d_W+o(\sqrt n)$ and choose $\gamma_n\to\infty$ with $\gamma_n=o(\sqrt n)$. For the equalities $h_W=c_W$, let $Z$ be the centred normal vector with covariance of the single-trial conditional surprises on those cuts. Assume its law gives no mass to the relevant boundaries $Z_W=d_W$ (positive variance on each of these coordinates suffices). The multivariate central limit theorem gives the limiting successful set in distribution for $c_*$ by imposing

- no strictly overloaded cut excluding the receiver,
- $Z_W\le d_W$ on each of its boundary cuts.

The sandwich has vanishing width in probability, even though the successful set can fluctuate. The correlations of these fluctuations come from the same source. Multiplying separate success probabilities would generally fail. See [Tan and Kosut](https://arxiv.org/abs/1201.3901) for the related dispersion analysis of distributed source coding. A uniform source with exactly enough labels can have zero variance at equality. The margin argument can be inconclusive there.

The proof also applies to nonstationary sources whenever the displayed finite error tends to zero. For growing networks the number of cuts must be charged. A small *absolute* error says little about the relative size of an exponentially rare success. [The packing bound](Cuts.md) treats that case.

## 5. Where there really is a choice

Take four equally likely records and two separate one-bit lines from their source. Either receiver can guess at most two records correctly. Achieving probability $1/2$ that both are correct requires the same two successful records. Achieving probability one that at least one is correct requires disjoint successful pairs. No single deterministic code is optimal for both purposes. Independent mixing cannot attain both maxima either. Each objective treats the two receivers symmetrically.

Thus symmetry of recipients alone leaves a real ambiguity at finite resolution. The next step is to trace [what physically happens after success](Production.md). This is also why an optimisation result for codes on a fixed graph cannot by itself rank two different graphs.
