# Can the dying walk beat the persistent circuit in a finite physical system?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-physical-return.html)

> The walk's lead over the persistent circuit fails for a fixed finite memory, a closed ring, a bounded equilibrium preparation and every finite-resource quantum carrier the note models, while any finite stretch of it can be built as an ideal local circuit with prepared matter.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Needed by:** [What breaks the advantage of concentration?](2026-12-15-concentration-and-radiation.md)
- **Supports:** [The thermal baseline](../concept/thermal-baseline.md), [Persistence and the persistence filter](../concept/persistence.md), [The rate principle (conditional): a guaranteed rate beats every finite head start](../claim/rate-principle.md)

**In brief (paraphrase).** [Research note 15](2026-12-14-persistence-forces-breadth.md) built a comparison in which a circuit that answers a fresh difference at ticks $1,4,9,\dots$ (A, breadth $\lfloor\sqrt n\rfloor$ bits) is overtaken in mean breadth by a walk that is certain to stop (B, about $\sqrt{8n/\pi}$ bits). Note 16 asks whether that reversal can be run as one physical experiment. Its verdict: any fixed finite stretch can, with an ideal local circuit and finite prepared matter; one autonomous device with fixed finite memory cannot realise either law for all time; and in each finite-resource carrier the note models, the walk's lead disappears.

### What the experiment would have to reproduce

B's return time has infinite mean. At an even horizon $n=2m$ the walk is still moving with probability $\binom{2m}{m}/4^m$, and there are exactly $2^n s_n$ live histories, so $\log_2 N_{\rm live}=n-\tfrac12\log_2 n+O(1)$. At a million ticks the mean breadth is 1,595.77 bits, while conditional on still moving it is 999,989.71. The rare live histories contribute $n s_n$ bits, asymptotically half the total; completed excursions give the other half.

### Four ways the reversal fails

**A ring.** Put B on a ring of $L$ sites. Then $\mathbb E T_L=L$ and $H_{B,L}(n)\le L$, while A has made $L$ draws by tick $L^2$ and stays ahead if B never restarts. Checks output, A against B, at tick $L^2$: $L=10$, 10 against 9.94457; $L=32$, 32 against 31.81434; $L=100$, 100 against 99.41733 (ceiling 100). For fixed $n$, taking $L>n$ reproduces the line; for fixed $L$, waiting long enough reverses it. The note grants B a perfect stopping device here and examines that grant next.

**A bounded return time.** For a stationary process with invariant law $\pi$, launched from a set $E$, Kac's bound gives $\mathbb E[T_E\mid X_0\in E]\le1/\pi(E)$. A preparation with density at most $K$ against equilibrium is bounded by $K$. The free walk on the whole integer line has no uniform equilibrium, so the bound does not apply there.

**A finite controller.** If an autonomous device, with any hidden or quantum memory, has a linear active-state map $Q$ of finite dimension and $s_n=\operatorname{tr}(Q^n\rho)\to0$, then $s_n\le Ca^n$ with $a<1$ and the mean lifetime is finite. So it cannot both close almost surely and keep B's $\sqrt{2/(\pi n)}$ tail. A has its own obstruction: a linear recurrence of order at most the dimension cannot produce the square-tick schedule with ever longer gaps. An external timer with an unbounded count, or a bath with unbounded memory, would change the premise.

**The cost of stopping.** A true absorbing state violates detailed balance in a thermal model. The note's ring with a trap of depth $\Delta$ and $r=e^{-\beta\Delta}$ has stationary path entropy $(h_2(r)+Lr)/(1+(L-1)r)$ and the walker leaves again with probability one. Remaining at rest for a million ticks with 99% reliability needs $\beta\Delta\ge18.41566$. The note warns that counting random steps times $k_{\rm B}T\ln2$ would be unjustified, and that a bath still active after the visible walker stops may keep generating distinctions.

### The general bound

If B stops at $T$ with $\Pr(T>t)\le C/\sqrt{1+t}$ and the number of distinguishable histories through $t$ ticks is at most $2^{f(t)}$, then $H_B(n)\le H(U)+\mathbb E f(U)$ with $U=\min(T,n)$. If $f(t)=o(t)$ then $H_B(n)=o(\sqrt n)$. For $f(t)=O(t^\alpha)$ the bound is $O(1)$ for $\alpha<1/2$, $O(\log n)$ at $1/2$ and $O(n^{\alpha-1/2})$ above. So any sublinear history capacity destroys the reversal, if A can in fact sustain $\lfloor\sqrt n\rfloor$ bits.

### Worked example: carriers with bounded history capacity

In an exactly decoherent quantum family the number of histories is at most the rank of the branch space times the initial rank. For at most $k$ particles on a $d$-dimensional lattice moving a bounded distance per tick, capacity is $O(\log(1+t))$ bits and B's mean breadth is bounded; the same count excludes A's indefinite square-tick circuit. For a free boson field in a box that grows with time and a hard energy ceiling $E$, the number of states gives $\log_2 D_E(t)=O((Et/a)^{d/(d+1)})$, so $H_B(n)=O(n^{1/4})$ in three dimensions. The note states that reproducing the exact set of live B histories at a fixed tick length would need an energy ceiling growing at least linearly in $n$. **Reviewer's correction (not Astra's):** the note's own state-count bound, $\log_2 D_E(t)\le C(Et/a)^{d/(d+1)}$, set at least $n-O(\log n)$ at $t=n$, gives $E\ge c\,n^{1/d}$, which is linear only for $d=1$ and about $n^{1/3}$ for $d=3$, the case used here. The qualitative point stands: the ceiling must grow without bound. With only a uniformly bounded second energy moment the note gets $O(n^{7/16})$, still below $\sqrt n$. The note's finite state-count checks (budget 120 modes): exact $\log_2$ counts 34.00758, 58.98244 and 75.84682 against upper bounds 44.70027, 75.93239 and 98.63118 for $d=1,2,3$.

### What can be built

For a chosen horizon $N$, a board of $N+1$ rows and columns $-N,\dots,N$ with blank registers, a front moving one row per step, Hadamard-rotated fresh registers and reversible controlled copies realises the exact laws of A and B through $N$ with $O(N^2)$ prepared sites and an external schedule of local layers. Preparation, control, time and blank memory are resources and no clock is derived. As a control, generating a fair bit on each row under both policies makes the whole-field breadth $N$ on each side, so the source of randomness must be specified before the walker is given an advantage.

### What it bears on

- [The thermal baseline](../concept/thermal-baseline.md): a stronger rival in a finite closed device has a ceiling on breadth, and a bath that stays active must be counted in whole-field comparisons.
- [Persistence](../concept/persistence.md): the persistent relation's defeat in note 15 is a feature of an idealised law, not of finite physical carriers. Direction matters (reviewer's reading): the note removes the physical credibility of the dying-walk counterexample, so it is evidence against the extinct-rival objection to the forest. It is not evidence for the furnace, and the note itself says it narrows the physical objection to the ethical argument.
- [The rate principle](../claim/rate-principle.md): the physical conditions under which "every finite head start" and "every process that stops" are testable.

### Limits

From the note: finite energy by itself leaves the spectrum unspecified. An infinite medium, an unbounded external clock, fresh low-entropy registers or a different status for stochastic histories would each need another comparison. A common slowing of both clocks could change the budgets per draw. The result does not show that preserving a given relation maximises lushness, and a thermal successor can stay active.

### Checks

Confirmed in `checks.txt`: the ring rows above, the trap depth 18.41565979, live bits 96.348717, 9,993.030360 and 999,989.708467 at ticks 100, 10,000 and 1,000,000, the mean bits 15.917847, 159.572923 and 1,595.768723, the 360 mode-count inequalities and the board records through tick 14. Not listed there: the ring-of-100 entry at tick 100 in the note's table (equal to the line value by the stated $L>n$ rule, borderline at $L=n$), the "below 100" entry at a million ticks (it follows from the ceiling $L$), and the $n^{1/4}$ and $n^{7/16}$ exponents, which rest on the note's proofs and the state-count inequalities. `verify.py` was not run.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. The ring, Kac bound, finite-linear-representation argument, return-tail numbers and exponent table were re-derived and agree.

- One stated consequence is wrong in more than one dimension (the energy ceiling; see the reviewer's correction above).
- The verdict that the family fails "as an exactly decoherent family" under the finite-resource carrier models holds under one history convention: orthogonal branch vectors in the complete system. Note 17 uses the same convention to cap its rival. A classical stochastic gas with unrecorded draws is outside both.
- The first half of the verdict (no fixed finite-memory device realises either law for ever) removes the square-tick circuit as well as the walk, so it does not favour either side of the furnace question.

### Waiting on the author

1. Which resource limits count when the comparison is meant physically: fixed memory, finite energy, bounded accessible space, or an external clock the field must pay for?
2. Does the framework count the continuing bath in a whole-field comparison, so that a visible stop is not whole-field extinction?

### Sources

Research note 16 by Astra 6.3 (an AI system). These are not the author's words.

- [`Physical-Return-r1/Physical_return.md`](../../../research/Physical-Return-r1/Physical_return.md): the constructions and bounds.
- [`Physical-Return-r1/checks.txt`](../../../research/Physical-Return-r1/checks.txt): the numeric checks.
