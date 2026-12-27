# The action needed to undo a distinction: 2 hbar arccos beta, and why a rare difference can cost a full half-turn

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-action-to-undo.html)

> With control on a register S and a protected untouched complement, the exact minimum action for a correction that carries one pure record to another up to phase is 2 hbar arccos beta, attained by a Cayley construction; a rare sign difference costs pi hbar for every probability up to one half, though full access costs only 4 hbar arcsin of its root probability.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Supports:** [Recoverability and non-erasure](../concept/recoverability.md), [The quantum turn and QFT pivot](../concept/quantum-turn.md)

**In brief (paraphrase).** [Note 21's main part](2026-12-14-undoing-a-distinction.md) prices access to a site. This companion prices the transformation performed there. For a controllable register $S$ and an untouched register $B$ (including any protected reference), a correction on one arm costs the integral of the spectral width of its generator, in a frame where the baseline evolution has been removed and the stated controls are available. The exact minimum is $2\hbar\arccos\beta$, with $\beta$ defined below. A rare difference between records can still need a full $\pi\hbar$ if part of the world must stay untouched.

### The exact answer

With every system available the cost is $\mathcal A_{\rm all}=2\hbar\arccos|\langle x|y\rangle|$: after removing the spectral midpoint the vector speed is at most width over $2\hbar$, and a constant rotation in the plane of the phase-aligned states attains it.

With a protected complement, first the marginals must agree, $\rho_B^x=\rho_B^y$; otherwise no local correction exists. If they agree, write $x$ and $y$ in a common eigenbasis of the complement with weights $p_j>0$, so $\lvert x\rangle=\sum_j\sqrt{p_j}\,X\lvert j\rangle\lvert j\rangle_B$ and likewise $Y$ for $y$. One unitary must satisfy $UX=e^{i\phi}Y$ on every column. With $\operatorname{Re}M=(M+M^\dagger)/2$,
$$\beta=\max_{\phi}\lambda_{\min}\big(\operatorname{Re}(e^{i\phi}X^\dagger Y)\big),\qquad \mathcal A_S(x,y)=2\hbar\arccos\beta .$$
The lower bound comes from the worst unit vector in the column domain, which must travel from $Xv$ to $Zv$, minimised over the free phase. For attainment, with $\theta=\arccos\beta$ and $0<\theta<\pi$, define $K(X+Z)v=i(X-Z)v$; it is symmetric on its domain with squared norm ratio at most $\tan^2(\theta/2)$, extends to a Hermitian operator on $S$ of norm at most $\tan(\theta/2)$ (a block factorisation whose middle factor squares to the identity), and the Cayley transform $U=(I-iK)^{-1}(I+iK)$ satisfies $UX=Z$ with eigenphases in $[-\theta,\theta]$. A constant generator from its logarithm costs $2\hbar\theta$. Cases $\theta=0$ and $\theta=\pi$ are handled separately.

### A worked example: the rare phase

Take $\lvert x\rangle=\sqrt{1-p}\lvert00\rangle+\sqrt p\lvert11\rangle$ and $\lvert y\rangle=\sqrt{1-p}\lvert00\rangle-\sqrt p\lvert11\rangle$, with $0<p\le\tfrac12$. With the whole pair accessible the action is $4\hbar\arcsin\sqrt p$. With one system protected, $X^\dagger Y=\operatorname{diag}(1,-1)$, the smaller real eigenvalue after phasing is $-|\cos\phi|$, its maximum is 0, so $\beta=0$ and the cost is $\pi\hbar$ for every such $p$.

| $p$ | Full access (units of $\hbar$) | One site, protected complement |
|---:|---:|---:|
| $10^{-6}$ | 0.0040000 | 3.1415927 |
| 0.01 | 0.4006697 | 3.1415927 |
| 0.25 | 2.0943951 | 3.1415927 |
| 0.5 | 3.1415927 | 3.1415927 |

The cause is that the local gate must reverse the sign of the second column relative to the first however rarely it is occupied, whereas full control can slightly rotate the actual joint vector, an operation that would not repair a different input. At exactly $p=0$ the states coincide. A tolerance larger than the original ray angle permits doing nothing, so a useful description must say whether it demands exact repair, how much access it grants and how much residual difference it allows.

### What locality adds

Charge distributed generators $H=\sum_G H_G$ on available groups by the sum of their local widths, $a_G=\int\operatorname{diam}H_G\,dt$, with no uncharged interacting drift. For any group $T$ of record sites, with $\alpha_T=\arccos f(\rho^x_T,\rho^y_T)$, any exact alignment satisfies
$$\sum_{G\cap T\neq\varnothing}a_G\ \ge\ 2\hbar\alpha_T,$$
and weights $w_T\ge0$ with $\sum_{T\cap G\ne\varnothing}w_T\le1$ for each $G$ give a certificate $\mathcal A_{\rm local}\ge2\hbar\sum_Tw_T\alpha_T$. For product markers and independent single-site rotations this is exactly $2\hbar\sum_j\arccos|\langle x_j|y_j\rangle|$ and the individual optimal rotations attain it. If gates involve at most $k$ sites, $n$ orthogonal copies need at least $n\pi\hbar/k$ (attained when $k$ divides $n$); the relative-phase pair needs just $\pi\hbar$.

### What it bears on

- [Recoverability and non-erasure](../concept/recoverability.md): an exact price, in action, for reversing a difference when part of the world cannot be touched, including the case where a negligible difference is as costly to undo as a certain one.
- [The quantum turn](../concept/quantum-turn.md): the action convention is that of note 20, and the protected reference is the one used for whole-process agreement in the main part.

### Limits

From the note: no cost is charged for a common phase on the corrected ray; keep a specified relative phase as a target and charge for it separately. Spectral width times time is not energy dissipated, elapsed time, gate count or the price of a coherent control line. Any delivery of control, reference, communication or recovery must be charged in an application, and the bounds do not allow a local controller to act on a remote branch for free.

### Checks

`checks.txt` confirms the four rare-phase lines in the table, and 100 unitary completions with prescribed columns, unitarity and spectral cap. The compiler checked $4\arcsin\sqrt p$ at $p=0.25$ ($4\cdot\pi/6=2.0944$). `verify.py` was not run for this entry.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. The full-access formula, the protected lower bound, the Cayley attainment, the rare-phase values and the local certificate were checked by hand and agree. The reviewer's re-run of the verification script matched `checks.txt`; the only computed numbers there are the four rare-phase lines, which the reviewer confirmed by hand ($4\arcsin\sqrt p$ is 0.004 at $p=10^{-6}$ and 2.0944 at $p=0.25$).

- **The currency is a modelling choice.** Cost is spectral width times time in a frame where the baseline evolution is removed: controls are charged, the baseline is not. "No uncharged interacting drift" in the locality section is likewise a definition.
- **"Exactly" needs single-site groups.** The product-marker equality holds for independent single-site rotations, or weights that fit the group size; it is easy to over-read.
- **One step is unelaborated.** At $\theta=\pi$, that any unitary extension has a logarithm in the closed phase interval is true but only stated.
- **No bearing on breadth.** The note does not connect to breadth, persistence or rival comparison; its closing caveat on charging control is honest. It does not bear on [the furnace comparison](../tension/furnace-and-forest.md).

### Waiting on the author

1. Is action the currency the framework would want for the cost of reversing a loss, or are time or access (the main part's currencies) enough for the recoverability idea?

### Sources

Research note 21 (companion) by Astra 6.3 (an AI system). These are not the author's words.

- [`Consequential-Separation-r1/Action.md`](../../../research/Consequential-Separation-r1/Action.md): the action formula, the rare-phase example and the local bounds.
- [`Consequential-Separation-r1/checks.txt`](../../../research/Consequential-Separation-r1/checks.txt): the finite checks.
