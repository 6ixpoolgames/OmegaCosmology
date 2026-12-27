# The action needed to undo a distinction

*Research note 21 · Technical companion to [The cost of making two futures equivalent](Consequential_separation.md)*

**Access to a site has a price. The physical transformation performed there has another.** This companion solves the second problem for an ideal finite system. It also shows how an arbitrarily weak distinction can require a large exact correction if part of the world must be left untouched.

## 1. The currency

Fix a controllable register $S$ and an untouched register $B$, including any protected reference. Allow all time-dependent Hermitian generators on $S$. Use a frame in which the baseline evolution has been removed and the stated controls are actually available. A correction on one arm has action cost

$$
\mathcal A[H]=\int_0^t(\lambda_{\max}(H(s))-\lambda_{\min}(H(s)))\,ds.
$$

The cost ignores a common phase on the corrected ray. Relative arm phase can move a fringe. If its precise value matters, keep it as a specified target and charge for its control separately. Spectral width times duration has units of action. It is distinct from energy dissipated, elapsed time, gate count and the price of operating a coherent control line. A bound on instantaneous width turns a minimum action into a minimum duration when the necessary generator can be run at that bound.

Write $\mathcal A_S(x,y)$ for the infimum over such operations that carry $|x\rangle$ to $|y\rangle$ up to phase by acting only on $S$. An impossible correction has infinite cost. Concatenation and running inverse controls in reverse order prove the extended triangle inequality and symmetry. Positive separation of distinct rays follows from the angle bound below.

With every system available,

$$
\boxed{\mathcal A_{\rm all}(x,y)=2\hbar\arccos|\langle x|y\rangle|.}
$$

To see the lower bound subtract the midpoint of the spectral interval at each instant. The vector speed in Hilbert space is then at most the width divided by $2\hbar$. Its length bounds the angle on the real unit sphere, using real part of the inner product. Minimising the endpoint angle over phase gives the ray angle. A constant rotation in the plane of the phase-aligned states attains it. This is the action convention from [note 20](../Quantum-Omega-r2/Quantum_Omega.md).

## 2. A protected outside world

First check $\rho_B^x=\rho_B^y$. If false, no local correction is possible. If true, choose a common orthonormal eigenbasis of their common positive support with weights $p_j>0$. Write

$$
|x\rangle=\sum_{j=1}^r\sqrt{p_j}\,X|j\rangle\otimes|j\rangle_B,
\qquad
|y\rangle=\sum_{j=1}^r\sqrt{p_j}\,Y|j\rangle\otimes|j\rangle_B .
$$

The columns of $X,Y$ are orthonormal lists on $S$. We need a single unitary satisfying $UX=e^{i\phi}Y$ on every column. Put $\operatorname{Re}M=(M+M^\dagger)/2$ and

$$
\beta=\max_{\phi\in[0,2\pi]}
\lambda_{\min}\big(\operatorname{Re}(e^{i\phi}X^\dagger Y)\big).
$$

**Exact answer.**

$$
\boxed{\mathcal A_S(x,y)=2\hbar\arccos\beta.}
$$

This is an application of the prescribed-column unitary extension problem. Compare [Fung, Chau, Li and Sze, equations 8–9](https://arxiv.org/pdf/1404.4134#page=4). The argument here includes the free phase of the target and stays within the given register dimension.

**Lower bound.** Remove the spectral midpoint from any proposed evolution. Its final unitary maps $X$ to $Z=e^{i\phi}Y$ for some phase. Every unit vector $v$ in the column domain must travel from $Xv$ to $Zv$. The largest real-sphere angle required is $\arccos\lambda_{\min}(\operatorname{Re}X^\dagger Z)$. The same control must work for every $v$. Minimise the bound over $\phi$.

**Attainment.** Fix a maximising phase. Write $\theta=\arccos\beta$. For $0<\theta<\pi$, define on the range of $X+Z$

$$
K(X+Z)v=i(X-Z)v .
$$

The denominator cannot vanish on a nonzero vector since $\beta>-1$. This partial operator is symmetric on its domain, since $(X+Z)^\dagger i(X-Z)$ is Hermitian. For $\|v\|=1$ put $a=\operatorname{Re}\langle Xv,Zv\rangle$. The squared norm ratio is $(1-a)/(1+a)\le\tan^2(\theta/2)$. Extend $K$ to a Hermitian operator on $S$ of norm at most $\tan(\theta/2)$ as shown below. The Cayley transform

$$
U=(I-iK)^{-1}(I+iK)
$$

satisfies $UX=Z$. Its eigenphases lie in $[-\theta,\theta]$. A constant generator from this logarithm costs at most $2\hbar\theta$, proving equality. For $\theta=0$ use the identity. At $\theta=\pi$ any unitary extension has a logarithm in the closed phase interval and suffices for the upper bound.

**Extension detail.** Divide the partial operator by $\tan(\theta/2)$ and split the space into its domain and the orthogonal complement. Its prescribed columns are $\binom{A}{C}$ with $A=A^\dagger$ and $C^\dagger C\le I-A^2$. Write $C=D\sqrt{I-A^2}$ for a contraction $D$ obtained by inversion on the positive support and zero on the kernel. Then

$$
\begin{pmatrix}A&C^\dagger\\ C&-DAD^\dagger\end{pmatrix}
=
\begin{pmatrix}I&0\\0&D\end{pmatrix}
\begin{pmatrix}A&\sqrt{I-A^2}\\\sqrt{I-A^2}&-A\end{pmatrix}
\begin{pmatrix}I&0\\0&D^\dagger\end{pmatrix}.
$$

The middle factor squares to the identity. Hence this is a Hermitian contraction with the required columns. Restoring the scale completes the proof.

## 3. A rare consequence

Take

$$
|x\rangle=\sqrt{1-p}|00\rangle+\sqrt p|11\rangle,\qquad
|y\rangle=\sqrt{1-p}|00\rangle-\sqrt p|11\rangle .
$$

For $0<p\le1/2$, if the entire pair is accessible the minimum action is $4\hbar\arcsin\sqrt p$. If one system must remain untouched then $X^\dagger Y=\operatorname{diag}(1,-1)$. The smaller real eigenvalue after phasing is $-|\cos\phi|$. Its maximum is zero. The local correction costs $\pi\hbar$ for **every** positive $p$ in this range.

At $p=10^{-6}$ the full action is approximately $0.004\hbar$. The one-site action is still $\pi\hbar$. At exactly zero the two states coincide. An error tolerance larger than the original ray angle permits doing nothing. Thus a physically useful description must say whether it demands exact repair, how much access it grants and how much residual difference it allows.

The discontinuity has a simple cause. The local gate has to reverse the sign on the second column relative to the first no matter how rarely it is occupied. Full control instead permits a small rotation of the actual joint vector. The latter operation need not repair a different input. Requiring agreement of a **process** on every input uses the protected reference from §6 of the main note.

## 4. What locality adds

If arbitrary many-body generators cost only their spectral width, any two orthogonal pure records are separated by $\pi\hbar$. To price a distributed implementation, consider instead generators $H(t)=\sum_G H_G(t)$ supported on available groups $G$, charged by the sum of their local spectral widths integrated over time. Take the infimum over physical decompositions and protocols. There is no uncharged interacting drift in this model.

For every group of record sites $T$ put $\alpha_T=\arccos f(\rho_T^x,\rho_T^y)$. Any exact alignment with bills $a_G=\int\operatorname{diam}H_G(t)\,dt$ must satisfy

$$
\sum_{G:\ G\cap T\ne\varnothing}a_G\ \ge\ 2\hbar\alpha_T .
$$

**Proof.** Compare the evolution with the one keeping only terms disjoint from $T$. The latter leaves the reduced state on $T$ unchanged. In its interaction picture the remaining generator is a unitary conjugate of the sum of terms meeting $T$. Spectral width is subadditive. The resulting full ray angle is at least the reduced angle by the purification formula for fidelity. Apply §1.

For nonnegative weights $w_T$ with $\sum_{T:\ T\cap G\ne\varnothing}w_T\le1$ for each available $G$, summing the bounds gives a certificate

$$
\mathcal A_{\rm local}\ge2\hbar\sum_T w_T\alpha_T.
$$

For product markers and independent single-site rotations this yields exactly $2\hbar\sum_j\arccos|\langle x_j|y_j\rangle|$. The individual optimal rotations attain the bound. If gates can involve at most $k$ sites, giving each singleton weight $1/k$ shows that $n$ orthogonal copies require at least $n\pi\hbar/k$. When $k$ divides $n$ and disjoint groups of $k$ can each rotate freely, this is attained. The two relative-phase states in the main note require just $\pi\hbar$ by one local phase flip and the global lower bound.

The estimates supply a quantitative form of the requirement to reach each surviving distinction. They do not allow a local controller to act coherently on a remote branch for free. Any physical delivery of control, reference, communication or recovery must be included in an application.

[Main note](Consequential_separation.md) · [Finite checks](checks.txt)
