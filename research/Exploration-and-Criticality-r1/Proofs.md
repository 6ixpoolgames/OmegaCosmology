# Derivations for the recurring cycle

[Note 70](Saturation_and_discovery.md) · [Note 71](A_recurring_cycle.md) · [Verification code](verify.py) · [Output](checks.txt)

## 1. Operations and payment

At the start of a tick, $x\in\{0,\ldots,K\}$ pending jobs occupy a common workspace. Initially $x=0$. A job is a physical capability to do one productive operation which can itself release two further jobs. Use a fixed order for taking the next job so that the schedule supplies no extra lottery. The three operations below consume the same time slot. A command can use the whole preceding record. Every outcome in the stated alphabet is distinguishable and retained. Logarithms are base two unless explicitly written ln.

* Ordinary activity has D possible records and leaves x unchanged.
* A probe has M possible direction records. It adds one job if the selected address is open and there is room. Each direction has probability $0<r\le1$ of being open. The current openings are unknown at commitment and independent of the direction draw. A fresh hidden set with identical marginals is drawn independently of the past on every tick. Its entire record exists even on ticks with no probe. The outcome is fixed given the set, direction and x. Count no extra hit bit. At $x=K$ a probe only produces its direction record.
* Work is available at $x\ge1$. Consume one job. There are a distinguishable outcomes with no replacement and b distinguishable outcomes producing two further jobs. Thus x goes down or up by one. At $x=K$ only the a terminal outcomes are allowed. This is a capacity limit on a two-place operation, with no right to spill a second output elsewhere.

Assume $a,b$ are positive integers. The full class for the main result has
$$
2b<M<D<2\sqrt{ab}.
$$
In particular $a>b$. One interpretation of $a=9,b=1$ uses two resources per job. Each can discharge to three distinct terminals, or the pair can instead be routed to two prescribed new job positions. Those positions need the same supply to work later. A single extra slot in the workspace is needed, since the old job releases its place. The resource does not both discharge and generate a new job. There is no extra payment for reproduction. The emission probabilities within each operation can be any law on its available records. A fresh inlet can prepare a column of amplitudes and route to orthogonal records with that law, controlled by existing labels. The deterministic change in the workspace is computed reversibly with the old labels retained. The model supplies routing, power, time and fresh registers to all programmes. At a finite deadline the required alphabets and circuit are finite. The model is an ideal control problem, with no claim of a unique fundamental interaction or costless computation in a general field.

Subtract the common entropy of the opening sets once. The actuator choosing the operation is a function of prior records. A separate lottery over operations, if it produces an additional independent record, is a different resource. The optimal immediate entropy for ordinary use is $\log D$. For probing it is $\log M$ and the same uniform law also maximises the whole return because every direction offers the same continuation. A fixed unchanging direction has the same chance of discovery in the random environment but forgoes that direction entropy. If the set has exactly k members, the uniform rule guarantees $r=k/M$ against any causal precommitment of sets, by [note 70, §3](Saturation_and_discovery.md). For that alternative test the sets may be deterministic and the guarantee concerns performance under the worst sequence. Section 7 gives the full rate argument for this alternative.

The common installation can keep producing ordinary output after a family ends, so this is a problem about saturation and renewal. The last job disappearing leaves a continuing substrate capable of probing.

## 2. The optimisation problem

Let $V(x)$ be a continuation value in bits. The one-step operator is
$$
(\mathcal B V)(x)=\max\left\{
\begin{array}{ll}
\log D+V(x),\\
\log M+(1-r)V(x)+rV(\min(x+1,K)),\\
\log(a\,2^{V(x-1)}+ b\,2^{V(x+1)}) & (x>0).
\end{array}\right.
$$
Omit the b term at K. The third expression follows by optimising the recorded outcomes by [note 70, §2](Saturation_and_discovery.md). This recursion is an upper bound even with full history feedback, since no additional state variable affects future menus. It is attained by using the conditional maximisers. Iterating from zero solves each finite deadline.

For the indefinite comparison we construct $\rho,V$ with $\mathcal B V=\rho+V$. For any earlier record, let $\ell$ be the difference between this right side and the actual conditional reward plus expected next V. Then $\ell\ge0$. Summing the entropy chain rule for any programme gives
$$
H_n=n\rho+V(0)-\mathbb E V(X_n)-\sum_{t<n}\mathbb E\ell_t . \tag{1}
$$
Here $H_n$ excludes only the common environment contribution. Since V is bounded for fixed K, a policy always taking a maximiser attains the best long-run rate. This identity also bounds the finite-deadline advantage over that fixed policy by the span of V.

## 3. Solve simultaneously for the action at every occupancy

Set $A=\sqrt{ab}$, $\tau=\sqrt{a/b}$, $\Lambda=2^\rho$ and $U_x=2^{V(x)}$ with $U_0=1$. We will verify that the maximum uses probes at zero and work everywhere else. The resulting equations are
$$
\Lambda=M(U_1/U_0)^r,\qquad
\Lambda U_x=aU_{x-1}+bU_{x+1}\quad(1\le x\le K),\qquad U_{K+1}=0 .
$$
Use $U_x=\tau^x f_x/f_0$. Substitution gives the following three positive solutions, with the last boundary zero.

| Region | $f_x$ | $\Lambda$ |
|---|---|---|
| Trigonometric | $\sin((K+1-x)\theta)$ | $2A\cos\theta$ |
| Linear | $K+1-x$ | $2A$ |
| Hyperbolic | $\sinh((K+1-x)u)$ | $2A\cosh u$ |

Determine the parameter from
$$
\Lambda=M(\tau f_1/f_0)^r . \tag{2}
$$
For $\theta\in(0,\pi/(K+1))$ the ratio $f_1/f_0$ rises from $K/(K+1)$ to infinity and $\Lambda$ decreases. For $u>0$ the ratio falls from the same starting number to zero and $\Lambda$ rises. This follows by differentiating the logs, since $z\cot z$ decreases on $(0,\pi)$ and $z\coth z$ increases on $(0,\infty)$, as is seen by multiplying their derivatives by the squared denominator. Thus there is precisely one solution. Take the trigonometric branch if $2A>M(\tau K/(K+1))^r$, the linear one for equality, and the hyperbolic one otherwise.

Assume $2A\cos(\pi/(K+1))>D$, true at all sufficiently large K and from $K=5$ for the numerical example. Then $\Lambda>D>M$. In all three solutions $f_x^2>f_{x-1}f_{x+1}$ for $1\le x\le K$ by the elementary subtraction identities. Thus $V(x+1)-V(x)$ decreases strictly. At every positive x the return to probing relative to V is strictly below its value at zero, including at the full boundary where it is $\log M$. Ordinary output earns less than $\rho$. Work therefore wins strictly at all positive occupancies. Probing wins strictly at zero. Neither switching point was imposed on the optimiser.

The unique optimal probability of producing two jobs at x is
$$
p_x=\frac{bU_{x+1}}{\Lambda U_x}=\frac{A f_{x+1}}{\Lambda f_x},\qquad 1-p_x=\frac{A f_{x-1}}{\Lambda f_x}. \tag{3}
$$
Use uniform probabilities within either group. Set $p_K=0$. The expected number of new jobs per serviced job is $2p_x$. Its excess over one is $-\tan\theta\cot((K+1-x)\theta)$ on the trigonometric branch, $-1/(K+1-x)$ on the linear branch and $-\tanh u\coth((K+1-x)u)$ on the hyperbolic branch. These are controlled expectations given the actual occupancy. The children do not evolve independently of other jobs competing for the workspace.

## 4. Recurrence and comparison with fixed rivals

At each fixed finite K, every positive state admits a string of terminal outputs leading to zero in at most K ticks, with a positive minimum probability over starting states. Conditional on still working the same bound applies in the next block. Thus every run of work ends almost surely and has finite mean. Probing takes a mean $1/r$ ticks to reach the first job. Under the stationary optimum the cycles start afresh at each return to zero. In particular they recur infinitely often with probability one on an indefinitely supplied board.

Let T count the work ticks between obtaining one job and returning to zero. Write $t_x$ for the mean time from x and $e_x=t_x-t_{x-1}$. First-step conditioning gives $e_K=1$ and $(1-p_x)e_x=1+p_x e_{x+1}$ for $1\le x<K$. Multiplying by $(\Lambda/A)f_x^2$ and summing cancels all the interior differences. Hence
$$
\mathbb E T=e_1=\frac{\Lambda}{A}\frac{\sum_{x=1}^K f_x^2}{f_0 f_1}.
\tag{4}
$$
The stationary occupancy probabilities satisfy
$$
\frac{\pi_x}{\pi_0}=\frac{r\Lambda}{A}\frac{f_x^2}{f_0 f_1},\qquad 1\le x\le K .
\tag{5}
$$
Substitute in $\pi_0 r=\pi_1(1-p_1)$ and $\pi_xp_x=\pi_{x+1}(1-p_{x+1})$ for $1\le x<K$ to verify the formula. Thus the fraction of time probing is $1/(1+r\mathbb E T)$.

Starting at one, the probability of reaching L jobs before losing the last job, for $1\le L\le K$, is
$$
P_L=\frac{f_L}{f_1}\frac{\sin\theta}{\sin(L\theta)}
\tag{6}
$$
on the trigonometric branch. Use $\sinh u/\sinh(Lu)$ for the last factor on the hyperbolic branch and $1/L$ on the linear branch. Indeed if $h_x$ is the desired probability from x, $h_0=0$, $h_L=1$, and $h_x=(1-p_x)h_{x-1}+p_xh_{x+1}$ in between. The sequence $f_x h_x$ solves the same linear recurrence as f with left endpoint zero and right endpoint $f_L$. Its solution gives (6).

**The indefinite comparison is stronger than the average rate when $0<r<1$.** For each fixed K the stationary maximiser eventually beats any fixed rival differing on a history of positive probability, at all sufficiently late deadlines. A rival with divergent total expected slack loses by (1) and boundedness of V. Otherwise its per-step expected slack goes to zero. At each state the space of controls is a finite union of compact probability simplexes. Slack is continuous within each of these, and only the optimal control has zero slack. Therefore the expected distance of the rival's next-state law from the optimal row at its current state goes to zero. This argument allows time dependence and memory.

Let P be the optimal transition matrix and $\nu_t$ the rival's occupancy law. Then $\nu_{t+1}=\nu_t P+o(1)$ in total variation. A fixed power $P^{2K}$ has all entries positive, by visiting zero, waiting there and climbing to the desired state. Its rows have a common positive mass, so deleting that common part when comparing two mixtures gives a contraction factor strictly below one. Iterating in blocks of $2K$ with errors tending to zero gives $\nu_t\to\pi$, as for the optimiser. The terminal expectation difference in (1) vanishes. The sum of the rival's slacks tends to a strictly positive number after any genuine departure. This proves the claim. For $r=1$ we use only the rate and cycle results. Allowing a different programme for each deadline also changes the claim.

## 5. Three regimes as the workspace grows

Fix the operation alphabets and r. Define
$$
r_c=\frac{\log(2A/M)}{\log\tau}.
$$
It lies strictly between zero and one by $2b<M<2A$. All quantities below concern the exact stationary maximiser. We first allow long times on each finite board and only then increase K. Write $L=\lfloor zK\rfloor$ for a fixed $0<z<1$.

### Scarce discoveries, $0<r<r_c$

Equation (2) gives the trigonometric solution and
$$
\theta\to0,\quad f_1/f_0\to B=\frac{(2A/M)^{1/r}}{\tau}>1,\quad
d_K=\pi/\theta-(K+1)\to d=\frac{1}{B-1}.
$$
Indeed $f_1/f_0=\cos\theta-\cot((K+1)\theta)\sin\theta$ forces $(K+1)\theta\to\pi$. Expanding at that endpoint yields the limit for $d_K$. Thus $f_x=\sin((x+d_K)\theta)$, and
$$
\log(2A)-\rho\sim\frac{\pi^2}{2\ln(2)\,K^2},\qquad
2p_x-1\ \longrightarrow\
\begin{cases}
1/(x+d) & x\text{ fixed and positive},\\
0 & x\to\infty,\ K-x\to\infty,\\
-1/(j+1) & K-x=j\text{ fixed}.
\end{cases}
$$
For the middle case bound the absolute cotangent by the reciprocal distance to the nearer zero of the sine. In (4) the sum is asymptotic to $K/2$ by a Riemann sum and $f_0 f_1\sim\pi^2d(d+1)/K^2$. Therefore
$$
\mathbb E T\sim\frac{K^3}{\pi^2d(d+1)},\qquad
P_L\to\frac{1}{1+d},\qquad P_K\to\frac{1}{(1+d)^2}.
\tag{7}
$$
For $P_L$ the sines at L cancel in the limit. At K the additional factor is $\sin\theta/\sin(K\theta)\to1/(1+d)$. Conditional on work, the stationary law of $x/K$ has limiting density $2\sin^2(\pi z)$ by (5). Hence almost all work ticks have conditional expected offspring arbitrarily close to one. This is a statement about the distribution of time spent at different occupancies. A given seed can still fail immediately.

### The threshold, $r=r_c$

The finite solution is trigonometric with $f_1/f_0=(\cos\theta)^{1/r_c}$. Substituting into the cotangent identity gives $\cot((K+1)\theta)=O(\theta)$ and $(K+1)\theta\to\pi/2$. Thus $f_0,f_1\to1$ and the sum of squares is again asymptotic to $K/2$. Equations (3)–(6) give
$$
\mathbb E T\sim K,\qquad P_L\sim\frac{\pi}{2K}\cot\left(\frac{\pi z}{2}\right),\qquad
2p_x\to1\quad\text{if }K-x\to\infty .
$$
The limiting conditional density is $2\cos^2(\pi z/2)$. Near replacement persists even though the positive limiting chance of reaching a fixed fraction of capacity has vanished.

### Frequent discoveries, $r>r_c$

For large K the solution is hyperbolic. Its parameter tends to the unique $u>0$ solving
$$
2A\cosh u=M\tau^r e^{-ru}.
$$
The two sides increase and decrease respectively and are strictly ordered at zero. To see convergence, bracket the positive root by two positive arguments and use $f_1/f_0\to e^{-u}$ at each fixed argument. The bracket can be arbitrarily narrow. It follows that $f_x/f_0\to e^{-ux}$ at fixed x. The ratios are bounded by $e^{-ux/2}$ for large K by the exponential form of the hyperbolic sine. Summing the geometric bound in (4) and using (3) and (6) gives
$$
\mathbb E T\to\coth u,\qquad
P_L=\exp(-2uzK+o(K)),\qquad
2p_x\to1-\tanh u\quad\text{at fixed positive x}.
$$
The conditional occupancy law now has a geometric tail. At every occupied x the mean offspring is bounded strictly below one uniformly for all sufficiently large K. The rate approaches $\log(2A\cosh u)$, strictly above the limiting rate in the scarce regime.

## 6. A general theorem for any finite offspring menu

The following proof does not use the two possible offspring counts, the trigonometric solution or a stationary assumption on competitors.

Give a working job a finite alphabet of recorded outcomes i. Outcome i leaves $j_i\ge0$ jobs in place of the one consumed. Write $s_i=j_i-1$. Require at least one $s_i=-1$, at least one $s_i>0$, and a **negative** average of the $s_i$ under uniform choice of records. In other words, immediate entropy maximisation alone depletes the stock. Exclude outcomes that exceed capacity and keep the probe and ordinary rules of §1. Define
$$
F(w)=\log\sum_i2^{w s_i},\qquad
Q_w(i)=2^{w s_i-F(w)},\qquad G(w)=\log M+rw .
$$
Then $F'(w)=\mathbb E_{Q_w}s_i$ and $F''(w)=\ln(2)\operatorname{Var}_{Q_w}(s_i)>0$. There is a unique $w_0>0$ where $F'(w_0)=0$. Assume $\log M<\log D<F(w_0)$. These inequalities make ordinary output a real competitor to a probe while allowing renewed work to beat it. Set
$$
r_c=\frac{F(w_0)-\log M}{w_0}.
$$
The boundary may be outside the feasible range of r. Let $w_*=w_0$ if $r\le r_c$. If $r>r_c$, let $w_*$ be the unique crossing of F and G in $(0,w_0)$. The crossing exists by strict monotonicity there and the endpoint signs.

**Theorem.** The best limiting entropy rate as K grows, taking long times first, is $R=F(w_*)$. In any sequence with expected history bits per tick tending to R from an empty start, the following hold in expected fractions of time.

* At $r<r_c$ almost every tick is work. At almost every work tick the conditional outcome law approaches $Q_{w_0}$, whose expected number of children is exactly one.
* At $r=r_c$ the same conclusions hold.
* At $r>r_c$ almost every work tick uses a law close to $Q_{w_*}$, whose mean number of children is $1-c$ with $c=-F'(w_*)>0$. A fraction $c/(r+c)$ of all ticks goes to probes. Almost all of these probes approach uniform use of the direction records.

Here closeness means that for every fixed positive tolerance the expected fraction outside that tolerance goes to zero. These are statements about the conditional laws at the actual histories reached. They allow individual outcomes to be very different from their means.

### Upper bound and necessity

For any work law P, assigning zero mass to disallowed records,
$$
H(P)+w_*\mathbb E_P\Delta x=R-D_{\rm KL}(P\Vert Q_{w_*}).
$$
Ordinary activity gives at most $\log D$ in this account, and probes give at most $G(w_*)$. Put $\delta_O=R-\log D>0$, $\delta_S=R-G(w_*)\ge0$. For counts of ordinary and probe ticks $N_O,N_S$, the full identity from $X_0=0$ is
$$
nR-H_n=w_*\mathbb E X_n+\delta_O\mathbb E N_O+\delta_S\mathbb E N_S
+\mathbb E\sum_{t<n} D_t
+r w_*\mathbb E N_{S,K}.
\tag{8}
$$
Here $D_t$ is the divergence of the current outcome law from $Q_{w_*}$ on work and from uniform on each other operation. $N_{S,K}$ counts probes at full capacity. Formula (8) follows by summing the one-step identities. The number $w_*$ is an accounting coefficient fixed by the output menu. No stock reward has been added to the score.

Every term on the right is nonnegative. A strict rate gap follows if a positive fraction of work ticks stay a fixed distance from the designated law, since the minimum divergence outside any such neighbourhood is positive by compactness. The mean deviation also tends to zero by boundedness. At scarce r, $\delta_S>0$ forces the probe fraction to zero as well. In the remaining cases the final stock divided by n tends to zero in expectation, as do the ordinary fraction and wasted probes at K. If the probe fraction is $z_n$ in expectation, stock balance gives $rz_n-c(1-z_n)=o(1)$ with $c=-F'(w_*)$. This proves the threshold and frequent cases, including zero limiting probe fraction at equality.

### Attainment

Let $J=\max_i s_i$. Use a uniform probe at zero and $Q_{w_*}$ when $1\le x\le K-J$. Above that band choose one specified terminal outcome until there is room again. The accounting loss per visit to the upper band is a fixed constant. In the interior the mean change is nonpositive, so
$$
\mathbb E[\Delta(x^2)\mid x]=2x\mathbb E[\Delta x\mid x]+\mathbb E[(\Delta x)^2\mid x]\le J^2.
$$
The same bound holds at zero. In the upper band the change is $1-2x$. Summing from zero and using nonnegative final square bounds the expected fraction of upper visits by $J^2/[2(K-J)]$ for $K>J$. In the scarce case the interior mean is zero, so $r\mathbb E N_S=\mathbb E N_{\rm upper}+\mathbb E X_n$ for this policy. In the other cases $\delta_S=0$. Equation (8) now puts the gap at most $O(1/K)+O(K/n)$ at fixed r. This proves attainability in the stated order of limits. The optimum found in §§3–5 gives a sharper error in the binary example.

### Why a fixed depth loses when discoveries are scarce

If every seed can generate jobs only through depth h, then one successful probe can supply at most $B_h=\sum_{i=0}^h (J+1)^i$ work ticks, including the founder. This restriction withholds reproducing outcomes at the final depth. It leaves the rest of the menu and the accounting unchanged. Pathwise $N_{\rm work}\le B_h N_S$ from an empty start, so $(N_S+N_O)/n\ge1/(1+B_h)$. For $r<r_c$ equation (8) gives
$$
H_n/n\le R-\frac{\min(\delta_O,\delta_S)}{1+B_h}.
\tag{9}
$$
Thus every fixed maximum depth loses to some sufficiently large finite workspace allowing renewed descent. This does not require an infinite family on any realised history. It requires access to arbitrarily deep production across the sequence of comparisons. The bound is for a depth restriction within this menu. Releasing a different, more productive operation at the cutoff changes the comparison.

For the original two-group model $w_0=\log\tau$, $R=\log(2A)$ on the scarce side, and $Q_{w_0}$ puts probability $1/(2a)$ on each terminal record and $1/(2b)$ on each reproducing record. A time average of one offspring could arise from alternating deliberate depletion with deliberate growth. The divergence term in (8) rules out such sustained alternation at the limiting optimum. This is what the argument adds to [replacement balance](../Universal-Surplus-r1/Replacement_balance.md).

### A quantitative bound at a given capacity

On a work tick let $\mu_t$ be the conditional expected number of successors under the policy, and $\mu_*=1+F'(w_*)$. Put $b_{\max}=J+1$. Then
$
D_t\ge\frac{2(\mu_t-\mu_*)^2}{b_{\max}^2\ln 2}.
$
To see this, map each record i to a binary variable with probability $j_i/b_{\max}$ of success, using the same map under both laws. This is a mathematical comparison only. The divergence of the joint law of record and variable equals the original divergence by the chain rule. Decomposing it in the other order bounds it below by the binary divergence. At a fixed reference probability, that divergence as a function of its first probability has zero value and slope at equality, and second derivative at least $4/\ln 2$. This proves the bound, including endpoints by continuity.

In the scarce regime count a tick as outside the desired range if it is ordinary activity, search, or work with $|\mu_t-1|\ge\eta$. Let $B_n$ be this count. Equation (8) gives at every deadline
$
\frac{\mathbb E B_n}{n}\le
\frac{R-H_n/n}
{\min\left(\delta_O,\delta_S,2\eta^2/(b_{\max}^2\ln 2)\right)} .
\tag{10}
$
With $a=9,b=1,M=4,D=5,r=1/4,K=256$ take $\eta=0.1$. The last denominator term is the smallest. If the limiting lower rate is at least the exact optimum $\rho$ for this K, the limiting upper fraction is at most
$
\frac{2\ln 2}{0.1^2}(\log 6-\rho)
\le \frac{-2\ln\cos(\pi/257)}{0.1^2}<0.015 .
$
The first bound on the gap uses $\theta<\pi/257$ from §3. The last inequality follows from $\cos x\ge1-x^2/2$ and $-\ln(1-y)\le y/(1-y)$ for $0\le y<1$. A policy within $\epsilon$ bits per tick of the optimum has the same bound with $\epsilon$ added to the gap. This statement bounds expected time fractions. No individual outcome produces a fractional number of children.

## 7. Two controls on the interpretation

### A finite difference caused entirely by what the discovery can do next

Let $a=9,b=1,M=4,D=5,r=1/4$ and $K\ge5$. Write $C_j(x)=2^{(\mathcal B^j 0)(x)}$. At zero with $j+1$ ticks left a probe wins exactly when
$$
4^4 C_j(1)>5^4 C_j(0).
$$
Direct substitution in §2 gives

| Remaining ticks after this one, j | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $C_j(0)$ | 1 | 5 | 25 | 125 |
| $C_j(1)$ | 1 | 10 | 55 | 325 |

For instance $C_2(2)=100$ and $C_3(1)=9\cdot25+100$. The first strict win is at four ticks including the probe. The extra time is what makes a previously inferior operation worth trying.

Now disconnect the production of successors. Keep all ten work records at an uncrowded job, with the tenth discharging the job instead of making a pair. Keep the same bound or a smaller menu at the upper boundary. With $W(x)=x$ bits the immediate entropy plus expected change of W is at most $\log 10-1=\log 5$ for work, $\log 4+1/4<\log 5$ for probes and $\log 5$ for ordinary activity. From zero, summation proves that even one probe of positive probability loses against ordinary use at every deadline containing it. This comparison permits the controller to save discoveries. It also permits it to decide when to spend them. The visible directions, chance of finding a job and immediate ten-way record at the first job are unchanged.

### Unknown addresses chosen in response to earlier history

Consider instead a fixed public rule that chooses a set of exactly k openings from the past before the fresh probe draw. The controller does not know the current set at commitment. The selection is revealed afterwards and has no independent entropy given the rule and the past. Evaluate a policy against the worst such rule, allowing the rule to know the policy. Here $r=k/M$ with $0<k<M$.

The uniform probe gets exactly r conditional success at every nonfull state under every rule. Hence the stationary policy from §3 attains the same rate $\rho$. For a rival, at any probe with $V(x+1)-V(x)\ge0$ choose the k least probable directions as openings. Their combined probability is at most r. With a negative slope use the k most probable instead. In both cases the rival's expected continuation is at most the one in §2. The same bound applies at capacity. The rule is causal and can be specified on the tree of histories in advance. Thus (1) is an upper bound against this rule, proving the claimed worst-case rate. In this variant the environment contribution is zero. The random-set and worst-case calculations are separate experiments.

## 8. Checks

[The checker](verify.py) bounds the carrier threshold in note 70 with rational arithmetic, evaluates the finite-deadline recursion, and checks the signs in §7. It solves (2) in the three regions, compares (3)–(6) with direct conditional balances, and iterates the unrestricted finite Bellman operator on a small board. It also tests (8) and the construction with several possible offspring counts. See [the output](checks.txt). Finite numerical checks supplement the proofs. They do not establish the limiting claims.
