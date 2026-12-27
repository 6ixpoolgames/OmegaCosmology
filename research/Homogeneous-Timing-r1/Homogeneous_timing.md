# Can physics rule out the reversal?

*Omega Cosmology · research note 25 · 14 December 2026*

**A finite machine under one spatially uniform law can generate the reversal.** The machine needs an indefinitely usable, initially empty line. A fixed number of particles, a bound on local propagation and a time-independent quantum Hamiltonian are compatible with the effect, in the precise senses below. Whether our universe supplies the relevant indefinitely growing record space remains open.

The question for Book I is whether the asymptotic comparison of two available policies from a common present can disagree with the comparison at **every reached decision**, using the same physical distinctions and probabilities throughout. The comparison counts one joint record once. Write $H$ for its Shannon entropy in bits and $L=2^H$ for effective breadth. A diverging positive lead in $H$ gives a diverging ratio in $L$.

| Physical question | Result here |
|---|---|
| Can the example dispense with the infinite pattern of gates in [note 23](../Repair-and-Timing-r1/Spatial.md)? | Yes. A rotor, a finite control and a fixed number of movable markers suffice. |
| Must the trigger be an exactly unbiased random walk? | No. A family with an open interval of continuation probabilities works. |
| What if the opportunity can expire? | For tests at successive powers of two, the product of continuation and switch survival must exceed one half in the sparse model. |
| Can a quantum clock run the machine? | Yes. Both signs survive for the joint occupation distribution at a common date and for a nested, increasingly reliable record. |
| Are there exact decoherent histories at all intermediate clock times? | The discrete circuit has exact histories. The autonomous proof uses a different, explicitly stated quantum criterion. |
| Would an absolute finite bound on all relevant records allow the reversal? | No, under the joint-record rule and common stopping history specified here. |
| Does cosmology establish that bound for the whole future? | The causal-diamond argument alone leaves the question open. |

[Uniform control and pulse](Machine.md) · [Autonomous evolution](Clock.md) · [Finite checks](checks.txt) · [Source](verify.py)

## 1. What reverses

The first event happens at a finite round $N$ with probability one. The two programmes have identical trigger laws and identical outputs up to and including that round. One apparatus allows either programme. All randomness entering the trigger is part of the record.

Each round emits a pair of fair bits. Ordinarily the two bits agree with probability $3/4$. In a released round the bits are independent. The ordinary pair has probabilities $(3,1,1,3)/8$. All four alternatives exist in both modes. The entropy increase per release is

$$
c=1-h_2(1/4)=0.1887218755\ldots\ \text{bits}.
$$

The gates produce these amplitudes directly. There is no extra random ticket whose omission manufactures this difference. The same signal source runs at all other dates.

Given $N=n$, Early releases the next $n$ pairs. Build releases the following $n$ pairs instead, then releases one more at each round $3n+1,3n+2,3n+4,\ldots$. Early returns to ordinary operation after its burst. The controller in this note implements the schedules. No productive value is assigned to building anything.

At deadline $k$ write $x_+=\max(x,0)$ and $b(x)=0$ for integers $x\le0$, $b(x)=1+\lfloor\log_2 x\rfloor$ otherwise. Define

$$
B_k(n)=(k-n)_+-2(k-2n)_++(k-3n)_+.
$$

This is the number of Early releases yet to be matched by the delayed burst. It vanishes outside $k/3<n<k$. From the initial present,

$$
H_E(k)-H_B(k)=c\,\mathbb E\,[B_k(N)-b(k-3N)].
$$

This is the chain rule for the entire record. Through $k$ it suffices to condition on the observed trigger history, including its unresolved case. No future information is supplied to the machine. Given any particular completed trigger history ending at $n$, the same formula drops the expectation and fixes $N=n$. After $3n$ the burst difference is zero. **Build wins eventually and without bound on each such history.**

### Original walk

A symmetric unit walk starts one step from zero and stops on first contact. The reflection count gives $\Pr(N>j)=2^{-j}\binom{j}{\lfloor j/2\rfloor}$. Thus $\Pr(N>j)=\sqrt{2/(\pi j)}+O(j^{-3/2})$ for $j\ge1$. Summing $1-\Pr(aN>j)$ for $0\le j<k$ gives, for each fixed positive integer $a$,

$$
\mathbb E (k-aN)_+=k-2\sqrt{2ak/\pi}+O(1).
$$

The three terms yield

$$
H_E(k)-H_B(k)=A\sqrt k+O(\log k),\qquad
A=2c\sqrt{2/\pi}(2\sqrt2-1-\sqrt3)=0.0290243584\ldots
$$

The bonus is at most logarithmic. Early therefore wins from the initial present. The effect takes time to appear.

| Logical rounds | Early minus Build at launch, bits | Build minus Early given first arrival at 1, bits |
|---:|---:|---:|
| 4,096 | −0.356 | 2.265 |
| 16,384 | 1.103 | 2.642 |
| 4,194,304 | 55.293 | 4.152 |

These are finite sums over the first-hit law. The logical round count is extremely expensive in physical time in the implementation below.

## 2. A simpler trigger with a threshold

Test only on rounds $1,2,4,8,\ldots$ until the trigger fires. At a test continue waiting with probability $p$ and fire with probability $1-p$, with $0<p<1$. The first firing is the event. Its law is

$$
\Pr(N=2^j)=(1-p)p^j,\qquad j=0,1,\ldots
$$

There is one new bit per actual test, alongside the usual pair. No hidden choice is made at other rounds. This amounts to doubling the interval after each continuation, using a finite rule. The parameter controls the tail. Put $\alpha=-\log_2 p$.

For each integer $k\ge2$, take the largest power of two $n\le 3k/4$. Then $3k/8<n\le3k/4$. On that event Early is ahead by at least $k/8$ releases and Build has earned no bonus. Its probability is $(1-p)n^{-\alpha}$. Conversely the possible burst cost is at most $k$ times the probability of $N>k/3$. Consequently

$$
\mathbb E B_k(N)=\Theta(k^{1-\alpha}).
$$

The expected recurring bonus is $\Theta(\log k)$ since even $N=1$ has fixed positive mass. Hence

- For $1/2<p<1$, Early wins from the initial present and Build wins on every completed trigger history.
- For $0<p\le1/2$, Build wins from the initial present as well. The boundary has infinite mean waiting time, yet the expected outstanding burst stays bounded.

The first conclusion survives variation of the continuation probabilities, even conditional on earlier records, provided $1/2<p_{\min}\le p_j\le p_{\max}<1$ uniformly before firing. The mass at the selected $n=2^j$ is at least $(1-p_{\max})p_{\min}^j$. The same lower bound on missed releases beats the logarithmic bonus. The physical implementation here needs only the constant-$p$ case. Robustness to this perturbation leaves open the effect of accumulated damage between tests.

**Illustration.** With $p=3/4$, at $k=4,096$ the largest selected opportunity is $n=2,048$. It has probability $(1/4)(3/4)^{11}$, about 1.06%. On just those histories Early leads by 2,048 releases, contributing about 4.08 bits before other cases. Counting every history gives Early a net lead of 1.91 bits. On each fixed history Build eventually overtakes. As the deadline moves the late cohort changes.

## 3. What if the switch can fail?

Allow a shared failure process to close the switch permanently before the response. Both programmes keep tracking the original trigger and emitting ordinary pairs on failed paths. They lose the same opportunity. On live paths the selected schedule runs as above. Include every failure record. Assume failure does not alter the trigger law or the pair rotations. Let $W_n$ be the probability of a working switch conditional on $N=n$. The chain rule now gives

$$
H_E(k)-H_B(k)=c\,\mathbb E\left[W_N\big(B_k(N)-b(k-3N)\big)\right].
$$

This is loss of the opportunity before the decision. A selector that automatically commits to Early on failure, as in a variant of [note 24](../Policy-Access-r1/Policy_access.md), poses another policy question.

Suppose $W_n=\Theta(n^{-\beta})$ on the trigger support, $\beta\ge0$. For the walk put $\alpha=1/2$. For the sparse test keep $\alpha=-\log_2 p$. In both cases

$$
\mathbb E[W_N B_k(N)]=\Theta(k^{1-\alpha-\beta}).
$$

For the walk use $k/2<N\le3k/4$, of mass $\Theta(k^{-1/2})$, for the lower bound. For the sparse trigger use the single selected power of two from §2. For the upper bound the outstanding burst is confined to $k/3<N<k$. Across that interval $W_N$ is of order $k^{-\beta}$. The expected bonus is still of order $\log k$ because a positive probability of at least one fixed live arrival suffices.

**The reversal survives exactly when $\alpha+\beta<1$ in this family.** At equality the outstanding cost is bounded even though $\mathbb E[NW_N]$ diverges. If $W_n$ is only upper bounded by a constant times $n^{-(1-\alpha)}$, the same no-reversal conclusion holds provided some fixed live arrival has positive mass.

A simple mechanism derives the survival law. At each power-of-two round while waiting, including a test coincident with the trigger, a working switch independently survives with chance $q$. Stop testing after loss or arrival. Then

$$
W_n=q^{1+\lfloor\log_2 n\rfloor},\qquad \beta=-\log_2 q.
$$

The walk needs $q>1/\sqrt2$ for the reversal. The sparse trigger needs $pq>1/2$. At $p=3/4$ each test must leave the switch working with chance greater than $2/3$. At or below the threshold, with $q>0$, Build wins from launch and whenever the choice is actually available.

Count the failure bit in the same pulse by increasing its alphabet to 16. Prepare it with probability $1-q$ of loss on an eligible test and zero otherwise, independently of the other digits. Update the working flag by xor with this retained loss bit. This is reversible even on the first loss. The [timing construction](Machine.md) generalises to base $K=16$ with speeds $K-1,K+1$, rotor period $2K^2$, and delay $2Km+2K+2j$. It returns at $t'=Kd$ with the required residue $t'/(2K)\equiv j\pmod K$. The selector is consulted only after a live trigger. All test entropy is common through equal logical deadlines.

In the discrete machine the physical time to a trigger in round $n$ is of order $K^n$. Survival of order $n^{-\beta}$ therefore corresponds to order $(\ln t)^{-\beta}$ in physical ticks. **Even a power-law fall in survival with physical time is much faster** and suffices to suppress this reversal, assuming failure itself adds no differential consequences. This last comparison applies to the returning machine. Faster mechanisms can have different thresholds. No failure distribution for the universe is assumed, and damage after activation could alter the conditional advantage itself.

## 4. How much of this is physical?

[The machine](Machine.md) stores the previous digit in the pulse's arrival phase. A finite controller reads it reversibly. It calculates the next release with counters represented by the positions of a fixed number of particles. No gate is specified by distance from the origin. All nonvacuum initial data occupy a bounded region. Computation time is charged to the pulse. After $T$ discrete ticks the number of completed rounds is $\log_8 T+O(1)$ on **every** history. The circuit has disjoint occupied output supports and exact recorded histories. Its increments are the ones counted in §1.

[The quantum clock](Clock.md) converts the eight-symbol circuit into an autonomous finite-range Hamiltonian. For dimensionless time $s=Jt/\hbar$, the full occupation entropy difference equals the logical difference at $k=\lfloor\tfrac12\log_8(1+s)\rfloor$ up to a bounded error. A separately specified nested record becomes reliable with a slightly shorter prefix. The reversal holds under both tests. The clock alone creates a large common one-date entropy. The proof includes it and shows exactly where it cancels.

An occupation reading at one date does not by itself supply a classical joint law over arbitrary earlier measurements. The nested record supplies a compatible law of limiting answers. We can condition on those answers and also compare the two physical continuations from any fixed occupied trigger configuration. An intervention triggered by a detector at a classical stopping time would require modelling that detector and its effect on the evolution. The discrete circuit already admits the causal response at its trigger.

The mechanism consumes indefinitely usable spatial extent and accurate dynamics over indefinitely long times. Finite particle count leaves room for infinitely many possible relative positions. Even in the autonomous model, reaching $k$ reliable logical rounds costs time on the scale of $8^{2k}$ or more. This is an existence construction in a quantum lattice model.

## 5. A physical condition that would rule it out

Suppose the two plans share a stopping history $h$ with law $\mu$ and the complete joint record decomposes by that history. Let $D_h(T)$ be conditional Build minus Early entropy at a common physical deadline, zero before the trigger. Then $D(T)=\int D_h(T)\,d\mu(h)$. Suppose $D_h(T)\to+\infty$ almost surely.

If $\sup_T\int D_h(T)^-\,d\mu(h)<\infty$, Fatou's lemma on the positive parts forces $D(T)\to+\infty$. For finite positive limiting advantages, uniform integrability of the negative parts suffices for a positive lower limit by truncation. An integrable bound on the maximum deficit implies both conditions. These statements concern the rule for an admitted record family. They make no general assumption that every quantum question has a joint probability.

For example, suppose after conditioning on $h$ and any common background with the same law, the entire remaining Early record has at most $K_h$ distinguishable possibilities through **any** deadline. Then $D_h(T)^-\le\log_2 K_h$. A finite mean of $\log_2 K_h$ suffices. One can have infinite background entropy growth on an unbounded field and still meet this condition. The factoring must preserve all correlations that change the comparison. A bound just on the selector, local memory, or number of messages it sends is inadequate. A single bit can turn on a distant generator.

A closed $d$-dimensional quantum system gives a stronger obstruction for exactly decoherent histories. With density operator $\rho$ of rank $r$, the nonzero vectors $C_i\sqrt\rho$ of a medium-decoherent history family are orthogonal in a space of dimension $dr$, where $C_i$ is the class operator for history $i$. Thus there are at most $dr\le d^2$ histories and at most $\log_2(dr)$ bits. For a pure state the count is at most $d$. See [Diósi on the maximum number of decoherent histories](https://arxiv.org/abs/gr-qc/9409028). A finite-dimensional commuting algebra of lasting projections also has at most $d$ orthogonal nonzero outcomes. Counting a continuing external supply of measurement records would enlarge the system.

A genuinely closed finite-dimensional whole field would therefore obstruct this attack. It would **also** obstruct any argument in the same record class that needs an unbounded cumulative surplus to beat every finite offset. A remedy for one claim has consequences for the other. A bound only on the negative parts is more selective.

## 6. The cosmological distinction

In a spatially flat expanding metric the comoving radius traversed by light between $t_0$ and $t$ is $\int_{t_0}^t c_{\rm light}\,du/a(u)$. For an illustrative de Sitter expansion $a(t)=e^{\mathcal H t}$, the proper radius reached at cosmic time $t$ by an outgoing ray from the decision is

$$
R_{\rm out}(t)=\frac{c_{\rm light}}{\mathcal H}\left(e^{\mathcal H(t-t_0)}-1\right).
$$

The proper radius from which a signal sent at $t$ can ever reach the original comoving observer is instead $a(t)\int_t^\infty c_{\rm light}\,du/a(u)=c_{\rm light}/\mathcal H$. See [Davis and Lineweaver on cosmological horizons](https://arxiv.org/abs/astro-ph/0310808). An unbounded relay that has to send back a signal faces a serious obstruction here. Mere growth of proper volume supplies no proof of independent records or usable energy.

[Bousso's proposed N-bound](https://arxiv.org/abs/hep-th/0010252) concerns observable entropy in a causal diamond under positive cosmological constant assumptions. Applying a bound of that kind to the whole field would require showing why consequences outside the return horizon add no further independent distinctions, or establishing a separate global bound. The geometry alone gives neither result. [DESI's expansion measurements](https://arxiv.org/abs/2503.14738) and its [subsequent Lyman-alpha analysis](https://www.desi.lbl.gov/2026/07/30/new-desi-dr2-lyman-alpha-results-shed-light-on-dark-energy/) constrain expansion over observed redshifts. They do not fix the entire infinite future or its quantum record capacity.

## 7. What this costs the argument

The issue is an exchange of a limit and a probability-weighted sum. Every finite deadline uses the grouping rule correctly. In the limit an ever smaller late cohort can account for an ever larger outstanding difference. That can happen with identical starting conditions and no external objective.

There are two feasible responses in this comparison. Neither a global Early optimum nor access to arbitrary hybrid policies follows. If a controller can remember a finite cutoff and implement a hybrid, it can choose Build on some bounded set of early arrivals and Early later, improving on Early in the original model. [Note 24](../Policy-Access-r1/Policy_access.md) treats a different apparatus where the switch can expire. The physical menu is part of the problem.

**Book I can retain the whole-field ranking.** What needs an additional argument is that the ranking will recommend at launch the same response it recommends on every possible later occasion to act. The test for that extra claim is whether the field can sustain arbitrarily large expected outstanding deficits on increasingly rare histories. Requiring an integrable cap is one sufficient answer. The mere fact that each individual deficit is eventually paid off is insufficient.

## Reproduction

Run `python -I -B verify.py` with Python 3.10 or later and NumPy. The [output](checks.txt) covers local gates, timing residues, register inverses, both schedules, joint histories through six rounds, mixed-length deadlines, the walk sums, the sparse trigger, switch failure and numerical checks on the quantum clock. The code exercises a variable polynomial delay at the register interface. It does not compile the complete microscopic controller or simulate cosmology. The asymptotic claims use the proofs here and in the two supplements.
