# What either side of the boundary can tell

*Omega Cosmology · research note 19 · 14 December 2026*

**The returning pulse retains its leading growth when the only distinctions admitted are the locations of conserved particles.** The relay and its bypass give the same answer. In the autonomous machine a single observation of positions suffices, even with the reversible thermal fault of note 18. The position of the pulse carries asymptotically half a logarithm of elapsed time in bits after conditioning on the positions of the clock particles.

Why count position? In this lattice gas it can be derived from a test of agreement. Specify the local physical systems, the conserved totals and the space of possible inputs. For each spatial division ask which questions either side can answer on its own, for every input. The finest joint answer over all divisions is the distribution of conserved quantities over sites.

This gives a candidate part of [quantum Omega](../Quantum-Omega-r1/Quantum_Omega.md) on which classical grouping has a physical justification. A phase which fails this test can still determine what happens next. The full process retains it.

## 1. Which questions survive on both sides?

Let an isometry $V$ take an input to systems $A,B$ and possibly a remainder. A sharp yes/no question is a projection $P$ on the input. Either system can answer it if there are local effects $0\le E_A,E_B\le I$ with

$$
V^\dagger E_A V=P=V^\dagger E_B V .
$$

Identities on untouched systems are implicit. The equalities must hold across the stated input space. Agreement on a single prepared Bell pair would allow both matched $X$ and matched $Z$ tests and would establish very little about which earlier question was transmitted.

Every such question commutes with every other for a fixed pair of outputs. On the zero and one eigenspaces of $P$, positivity of $E_A$ and $I-E_A$ gives $E_A V=VP$. Take one question on $A$ and another on $B$. Their output operators commute, so $VPQ=VQP$. In finite dimension the joint eigenspaces supply a finest common partition. Each side can distinguish different eigenvalue patterns because the corresponding local supports are orthogonal wherever an answer differs. This uses unrestricted local measurements within each side. The commutativity result is standard in [Bény's treatment of broadcast observables](https://arxiv.org/pdf/0901.3629#page=64).

An idle qubit sent down one wire with a blank on the other has no shared nonconstant question. For $V|b\rangle=|b,b\rangle$ either output sees precisely the diagonal of an input state. The interaction picks the bit $b$ up to relabelling. An equal superposition supplies one bit in that partition. The two copies count once.

There is a quantitative obstruction even with errors. Suppose one side answers $Z$ and the other $X$ on a qubit to worst-case yes-probability error $\epsilon$. Their joint measurement induces input effects $G_{ab}$ with $a,b=\pm1$. Its signed marginals $A',B'$ differ from $Z,X$ by at most $2\epsilon$ in operator norm. Thus

$$
4-8\epsilon\ \le\ \operatorname{tr}(ZA'+XB')
=\sum_{a,b}\operatorname{tr}[(aZ+bX)G_{ab}]
\ \le\ 2\sqrt2 .
$$

The error is at least $(1-1/\sqrt2)/2$, about 14.6%. The joint effects $(I+(aZ+bX)/\sqrt2)/4$ attain it. See [Busch and Heinosaari](https://arxiv.org/abs/0706.1415). This example gives no general rule for choosing an error threshold.

## 2. A partition selected by conservation

Different divisions can in general give incompatible answers. Here is a case in which they all agree. Take a lattice with a fixed vector $N$ of additive particle numbers. Require the test on the entire sector with those totals, including all internal states. For any region $A$ and complement $B$ suppose the sector has the full decomposition

$$
\mathcal H_N=\bigoplus_q \mathcal H_A(q)\otimes\mathcal H_B(N-q).
$$

The sum runs over allowed local number vectors. This is the familiar [decomposition by conserved charges](https://arxiv.org/abs/1711.09418). Here $V$ is inclusion of the sector into the two regions' state space.

**Claim.** The finest shared question for this division is the value of $q$.

**Proof.** Either side can determine $q$, since the other contains $N-q$. The compression of any one-sided effect has no off-diagonal blocks between different $q$ because the untouched side has orthogonal number sectors. Within a block a shared effect must satisfy $D_A\otimes I=I\otimes D_B$. Taking expectations in arbitrary product vectors forces both factors to be the same scalar times the identity. For a projection this scalar is zero or one. Every shared sharp question is therefore a grouping of local number values. $\square$

All the number questions for all spatial cuts commute. Single-site cuts recover each site's occupations, and summing these answers recovers every other cut. With one particle per species this is precisely the list of their positions. The one-dimensional example needs only successive cuts along the line. Positions can be specified relative to the fixed relay. Adding the pulse's transferable excitation as a conserved total gives its location too. On the successful trajectories this follows the pulse, including while the charge sits in the relay at the same site.

There are real assumptions here. The local factors and conserved species are supplied by the physical model. A smaller input space with extra correlations can admit more shared questions. An uncertain total can defeat the inference from absence. Reading the entire complement may be costly. This is exact recoverability from either side, a weaker requirement than many independently accessible small records. The distinction matters when comparing with [Riedel's spatial redundancy criterion](https://arxiv.org/abs/1608.05377).

## 3. When can successive answers be counted together?

Commutation at one date leaves interference between dates open. For a proposed history family let $C_h$ interleave the specified projectors with the actual propagators. A sufficient test is orthogonality of $C_h|\psi\rangle$ for distinct histories at every finite horizon. Grouping then adds probabilities. The entropy is that of the joint law, so a deterministic repetition adds zero. See [Riedel, Zurek and Zwolak on records of histories](https://arxiv.org/abs/1312.0331).

For example copy a $|+\rangle$ qubit into a blank with a controlled flip, undo the flip and test the original in the $X$ basis. The final plus probability is one. Classically summing over the two intermediate labels predicts one half. Their contributions to the final plus vector have inner product $1/4$. The intermediate bit really was recoverable on both sides. Treating it as part of a classical history with the final test changes the prediction.

## 4. The returning pulse

In [note 17](../Returning-Pulse-r1/Returning_pulse.md) distinct occupied prefixes have orthogonal physical configurations at each completed logical tick. Position histories group these prefixes, so they pass the temporal test. The same holds for the bypass, which keeps the charge on the pulse and leaves the relay discharged.

Encounter $s$ starts at $t=4(s-1)$. Its bit $b$ sends the next encounter to $2s+b$. The binary digits following the leading one in $s$ are the previous answers. For a balanced reflector the probability of visiting node $s$ is $2^{-\lfloor\log_2s\rfloor}$. At that node a fair split contributes this many bits to joint entropy. Define $F(0)=0$ and, for $m\ge1$,

$$
F(m)=\sum_{s=1}^m 2^{-\lfloor\log_2s\rfloor}
=k+\frac{m-2^k+1}{2^k},\qquad k=\lfloor\log_2m\rfloor .
$$

The first label is prepared at the start and counted on tick one. Subsequent labels arise at the reflector. The following times refer to completed logical updates.

| First distinction counted for node $s$ | Tick | Joint entropy through tick $n$ |
|---|---:|---:|
| Full label history of note 17 | $3s-2$ | $h(n)=F(\lceil n/3\rceil)$ |
| Label shared by the working relay and parked pulse | $4s-3$ | $H_R(n)=F(\lceil n/4\rceil)$ |
| Pulse at the origin or away, in either machine | $4s-1$ | $H_X(n)=F(\lfloor(n+1)/4\rfloor)$ |

**The spatial test.** At $t+3$ the short route puts the pulse at site 3. The long route leaves it at the origin. Until then its position was identical on both alternatives. On histories that never reached this node, earlier route choices already determine the absence of this encounter. Hence the binary history of occupancy at the origin alone recovers every split in the last row. All other positions through the same horizon are determined by these revealed choices.

Along a path no new label can be generated before the last one has become spatially distinguishable, since $3(2s+b)-2>4s-1$. At most one binary answer is missing from a given position history. Therefore

$$
\boxed{0\le h(n)-H_X(n)\le1,\qquad H_X(n)=\log_2 n+O(1).}
$$

The upper bound is attained on the first two ticks. The spatial histories of the working relay and the bypass tie exactly at every horizon. Both still beat every fixed almost surely terminating history process under the polynomial prefix bound of note 17.

**The earlier copy.** On the working machine the receipt map $|D,I_b\rangle\mapsto|F_b,P_b\rangle$ already shares the incoming bit between two internal systems. The bypass does not make that copy. For the working machine the sharper bound is

$$
0\le h(n)-H_R(n)\le\tfrac12 .
$$

For $n\ge1$ put $M=\lceil n/3\rceil$, $R=\lceil n/4\rceil$ and $a=2^{\lfloor\log_2(R+1)\rfloor}$. Then $M-R\le\lceil R/3\rceil$. If $R\le3a/2$, at most $a/2$ terms are missing and each costs at most $1/a$. Otherwise $M-R\le R-a$, and at most $2a-1-R$ terms cost $1/a$. The remainder cost at most $1/(2a)$ each, giving a bound of $(a-1)/(2a)$. Equality in the half-bit bound first occurs at tick four.

## 5. One observation of the autonomous machine

In [note 18](../Autonomous-Pulse-r1/Autonomous_pulse.md) the clock is a quantum walk. It can run backwards. Here we use one simultaneous position observation at physical time $t$. Let $X$ be the pulse position and $Y$ the pair of cursor and reflector positions. Write $M$ for the finer clock index including direction, $n(m)$ for completed ticks and $\tau=Jt/\hbar$.

**Claim.** For the working programme, including either thermal sector of note 18 and their specified mixture,

$$
\boxed{\lim_{\tau\to\infty}\frac{H(X\mid Y)}{\log_2\tau}=\frac12 .}
$$

**Proof.** Condition first on $M=m$. At a completed tick $n\ge1$ there are at most three full prefixes at any pulse position. Away from the origin, position and direction fix the departure time. There is at most one outgoing label and there are at most two incoming labels. At the origin, an arriving pair can coincide with one earlier route on its last waiting step. The other stages have at most two labels. At $n=0$ take the initial prefix to be empty.

During an unfinished cursor sweep each old prefix still determines a single pulse position. Its particle has moved by $-3,0$ or $3$, at most once. Even a reflector split sends both new labels to the same position. Bank swaps preserve position. Different old prefixes retain disjoint basis supports, since processed and unprocessed data occupy different banks on the outward pass and the return pass only permutes modes. Thus the position law is a grouping of old prefix weights. A position has at most three predecessor sites, each with at most three prefixes. Consequently

$$
h(n(m))-\log_2 9\ \le\ H(X\mid M=m)\ \le\ h(n(m)).
$$

This bound does not require reversing the unfinished sweep. The clock positions $Y$ leave at most two possible values of $M$, one per direction. The orthogonal direction states ensure that forgetting direction adds probabilities. Thus

$$
H(X\mid M)\le H(X\mid Y)\le H(X\mid M)+1.
$$

Note 18 proves $\mathbb E\,h(n(M))/\log_2\tau\to1/2$. Averaging the bounds proves the claim. $\square$

The conditional entropy is a property of the joint position law over preparations. It removes the information supplied by the observed position of the clock itself. No earlier measurement, measurement of the internal pulse label or decoding operation is needed. Actually collecting the data still has a physical cost.

## 6. A completeness test for access

A common spatial question can be selected by conservation on an entire sector. The pulse converts its internal alternatives into those questions quickly enough to preserve the leading growth. This handles one objection to the choice of basis in this example.

Can future shared questions distinguish every consequential difference? There is an exact finite test. At a fixed budget let $\mathcal S$ be the real linear span of the input effects for all permitted protocols ending in shared answers. Let $\mathcal T$ be the corresponding span for all permitted consequences, including those answers. Include the certain answer $I$ in both. On the full finite input state space the two families distinguish exactly the same pairs of states if and only if

$$
\mathcal S=\mathcal T .
$$

Equal spans give the same equalities of probabilities. If the inclusion is strict, choose nonzero Hermitian $D$ in $\mathcal T$ orthogonal to $\mathcal S$ in the trace inner product. Since $I\in\mathcal S$, $D$ is traceless. For small enough $\delta>0$, the states $I/d\pm\delta D$ agree on all shared answers and differ on at least one permitted consequence. This test compares distinguishability. Combining the results of different experiments by linear algebra does not implement a new physical operation or give incompatible settings a joint probability law.

**Apply it to the arriving qubit.** In the unchanged relay, the two initial labels have disjoint descendants after the routes separate, and occupy orthogonal internal modes before then. Every passive position effect is diagonal on the two-dimensional input. The position at tick three resolves both labels, so the span is exactly $\operatorname{span}_{\mathbb R}\{I,Z\}$. The states $|+\rangle$ and $|-\rangle$ have identical passive position histories forever.

Now allow an alternative static relay that mixes the two equal-charge incoming modes by a Hadamard before receipt. This is another local unitary within the same charge sector. The same position question at tick three separates the two preparations with certainty. A third setting, applying $\operatorname{diag}(1,-i)$ before the Hadamard, reveals $Y$. The three settings together span all input Hermitian matrices. They distinguish every qubit state using one kind of final spatial question. Admitting those settings requires physically available couplings and an accounting of their costs. The original relay does not choose them for free.

The useful question for a larger system is how far the span grows under the interactions it can actually afford. Even equality at every budget would settle only which differences can be revealed. It would leave the ranking of incompatible possibilities open.

The single-time result gives no joint classical law for the unmonitored autonomous clock at different dates. Nor does the sector argument select a universal spatial factorisation, settle general thermal stability, or establish ethical sufficiency.

[Verification script](verify.py) · [Checks](checks.txt). The script checks the qubit examples, the receipt gap through one million ticks, and the relay and bypass position laws by direct propagation through 512 ticks. The limiting argument uses the analytical clock estimate from note 18.
