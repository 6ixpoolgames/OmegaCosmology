# Derivations for extinction and production

[Research note 63](Extinction_and_production.md) · [Program](verify.py) · [Results](checks.txt) · [Original ring, note 46](../When-Play-Ends-r1/When_play_ends.md)

All logs are base two. The quantity optimised is joint history entropy through a common round. For the indefinite comparison, a fixed policy beats another when their entropy difference has a strictly positive limit, allowing infinity. The proof below establishes existence of a maximiser for the specified finite menus and identifies the survival law of every maximiser when the productive size is unique.

## 1. A class of production laws

One occupied position starts on an even ring of K places. Each round begins with work on the configuration S. Let $g(S)$ be the maximum conditional entropy of this work, including all unused alternatives. A controller may use the earlier record. The same maximum must be available from that configuration on every visit. Work records persist and can inform future controls. Work leaves the occupied set and the later menus unchanged. In particular this reduction does not cover a permanent installation unless its effects have already been accounted for. The two alternating matchings then operate as in note 46. Each matching uses a fixed serial order. All outcomes of previous contacts can be used in subsequent decisions.

An empty pair earns zero gate bits and remains empty. A full pair earns two and stays full. At a mixed pair safe routing earns one bit by sending one line to a fair choice of site. Other settings from a fixed finite menu give a gain of one line with probability u, a loss with probability d and a fair single route with the remaining probability. Here u and d denote transition probabilities, separate from the contact returns of the introductory note. Require $u+d>0$ for these other settings. The four outcome labels carry all the fresh information at the gate. The manual choice of a setting is a function of the available history. There is no separate fresh programme lottery.

First allow any menu with a finite strictly positive least ratio $r=\min_{u>0}d/u$. Additional settings with $u=0$ are allowed. All menus are available at every mixed encounter. The chapter's two settings beyond safe routing have $(u,d)=(1/4,1/4),(1/2,1/2)$, hence $r=1$. Write

$$
w(0)=0,\quad w(x)=1+r+\cdots+r^{x-1},\qquad
G(x)=\binom Kx^{-1}\sum_{|S|=x} g(S),\qquad
F(x)=x+G(x)-G(0).
$$

Assume that $R=\max_{x\ge1} F(x)/w(x)>0$. This holds in every example here. The term x accounts for the ordinary succession gates. Work paid through a different entropy at a risky gate will enter the finite correction.

**Result.** The best achievable rate is $G(0)+R$. If the maximum defining R occurs uniquely at m, every rate maximiser has

$$
\Pr(X_\infty=m)=\frac1{w(m)},\quad
\Pr(X_\infty=0)=1-\frac1{w(m)},
$$

where $X$ counts occupied sites. The conclusions apply to the indefinite volume maximisers of §3. At a tie there can be a further finite difference. The count process alone need not decide it.

### Why rearranging the work cannot beat this rate

Apply the following calculation at each gate, including within a round. Given the present count x, the expected change of w on a risky move is $r^{x-1}(ru-d)\le0$. Put $B=w(K)$ and $U(w)=2Bw-w^2$. Then

$$
\mathbb E[\Delta U\mid\mathrm{past}]
=2(B-w)\mathbb E[\Delta w\mid\mathrm{past}]
-\mathbb E[(\Delta w)^2\mid\mathrm{past}]
\le-\mathbb E[(\Delta w)^2\mid\mathrm{past}].
$$

U is nonnegative and the smallest expected squared change of w on a risky move is strictly positive for a finite menu. The expected number of risky uses is therefore bounded uniformly over policies and deadlines. There are almost surely finitely many. Consequently X settles and $\mathbb E w(X_\infty)\le1$. At $r=1$ on the original menu $\mathbb E X_t=1$ at every date. The preceding proof also handles mixtures of different biases without assuming conservation of the mean population.

## 2. The occupation average and attainment

Let $P_t$ be the safe transition on sets during round t. It acts by independent fair swaps on the paired sites. Within each count the uniform law is invariant for each matching. Adjacent swaps generate every placement with that count. Any prescribed sequence can be executed with positive probability by inserting stays. Over sufficiently many alternating pairs of rounds every entry on each fixed-count class is positive. The kernel then has a common uniform component. On signed vectors of total zero in each class its repetitions contract the sum of absolute values geometrically. The constants may depend on K.

Let $\mu_t$ be the configuration law at the start of round t, and L the projection replacing a placement by a uniform one of its count. Under any policy

$$
\mu_{t+1}=\mu_t P_t+e_t,\qquad
\|e_t\|_1\le2\Pr(\text{a risky use in round }t).
$$

This follows by coupling to a safe round until the first risky decision. Since $LP_t=P_tL=L$, convolving the geometric bound with the summable disturbances gives

$$
\sum_t\|\mu_t-\mu_t L\|_1<\infty .
$$

The bound is uniform over programmes. It does not condition on knowing when the final population change occurred. Therefore replacing expected $g(S_t)$ by expected $G(X_t)$ changes the cumulative optimum estimate by a bounded term with a limit for each policy. The difference between the gate entropies and the usual count x is bounded in absolute value by one bit per risky use. Hence

$$
\limsup_n H_\pi(n)/n\ \le\ G(0)+\mathbb E F(X_\infty)
\le G(0)+R\,\mathbb E w(X_\infty)\le G(0)+R .
$$

Equality requires $\mathbb E w(X_\infty)=1$ and all positive limiting counts to attain the ratio maximum.

Pick a maximizing m. Use the setting attaining r on mixed encounters until the first time the count reaches m or zero, then switch immediately to safe routing. At intermediate counts a mixed pair is met within two rounds unless a risky encounter has intervened. There is a positive chance bounded uniformly away from zero at fixed K of reaching a boundary within a fixed block by successive gains or successive losses. The mean hitting time is finite. The process w has constant mean under this choice. At the boundary its mean is still one, by bounded convergence. This gives the claimed hitting probability and attains the rate with optimal work at each set. From one line, reaching a larger m can involve a serious risk even though no energy changes hands between alternative histories.

## 3. The indefinite comparison, including finite leads

Let $D_t\ge0$ be the expected difference between $g(S_t)$ and the actual conditional work entropy. The preceding estimates give

$$
H_\pi(n)-n(G(0)+R)
=C_n-\sum_{t=0}^{n-1}\big[R-\mathbb EF(X_t)+D_t\big].
$$

The correction $C_n$ converges to a finite number by §2. Every summand in brackets is nonnegative since $\mathbb E w(X_t)\le1$. The left side consequently has a limit, finite or negative infinity. The target-hitting policy in §2 has a finite limit by its finite mean hitting time and exact attainment of g. These estimates also show that the optimal finite-horizon rate approaches the same bound, even when the policy changes with the deadline.

For existence assume finite observed states, output alphabets and actions as in the examples. Take the state to be the placement and the parity of the round. Treat a complete within-round feedback tree as a single action with a conditional expected entropy reward. Its final state law is part of that action. Earlier records may influence the choice of tree but do not change its available laws. For $0<z<1$ the maximum of present reward plus z times expected future value is a contraction with factor z in the maximum norm. Iteration yields a value vector. Choosing a maximizing action in each state attains it and the same recursion bounds every history-dependent policy.

There are finitely many such stationary choices. One recurs along a sequence of discounts tending to one. Subtract the common rate from each reward. The discounted sum equals

$$
(1-z)\sum_{n\ge1}z^{n-1}[H_\pi(n)-n(G(0)+R)].
$$

As z increases to one, the weight on every fixed finite prefix vanishes. The displayed average tends to the limiting difference just proved, including negative infinity. The recurring choice thus maximises this difference against every fixed rival. It has a finite limit because the hitting policy does. This establishes existence under the book's order. It provides no intrinsic time discount.

If $G(x)-G(0)$ is linear and $r=1$, this rate test does not settle which risk to take. With the original gates and no additional work, [note 46, §4](../When-Play-Ends-r1/When_play_ends.md) obtains the decisive finite premium $2(K-1)$ and the chance $1/K$. A unique ratio maximum makes every full optimiser obey the survival result of §1, even though the simple hitting rule need not maximise the finite correction.

## 4. Derive production from a shared carrier

Give each place one drive and supply $K/2$ signal carriers. Use groups of m neighbouring contacts with $m=2$ or 3 dividing K. Each group can route one carrier. The extra carriers when $m=3$ take their ordinary alternative use. A drive can operate only when its position has a line. The controller chooses which eligible drives to use before the carrier starts. It can bypass all of them. No action can send two carriers through one group or transfer a drive to the next group.

Each unused drive and unused carrier performs a separate two-route discharge with probabilities $1/64$ and $63/64$. Its outcome remains recorded. A used drive performs a specified interaction instead, giving up that discharge. These are alternative uses of the same slots. Supply the same work envelopes, travel time, clock, modes and output memory to every policy. At zero alternative return take all such discharges to have a determined route.

On the one-excitation subspace of two degenerate modes each programmed contact applies
$$
U_\sigma=\exp(-i\sigma\theta X),\qquad
X=|0\rangle\langle1|+|1\rangle\langle0|,\qquad \theta=\pi/12 .
$$

Here $\sigma$ is a fixed or physically reported sign. Starting in mode 0 the probability of ending in mode 1 is $\sin^2(\theta\sum \sigma)$. The gates commute. The final modes remain orthogonal, with no intermediate occupation mark, which-path record or independent random setting other than those explicitly described. Phases of the two contacts are fixed by their couplings. The controller can leave out a contact but cannot change its sign. If one measures the motion between contacts, the calculation changes.

These are finite number-preserving operations with externally available timing. The ring gates themselves can use conditional amplitudes on distinct outcome records as in note 46. An indefinite run presupposes an indefinite supply. A source scattering in every unused channel regardless of the control, a different access to the drives, a surviving environment mark or an unrestricted thermal machine calls for a fresh calculation.

Write $b=h_2(1/64)$ for the alternative return, or $b=0$ for inert slots. For j aligned contacts let $H_j=h_2(\sin^2(j\theta))$ for $j=1,2,3$. Using i of the available contacts gives net $H_i-(i+1)b$. Use the maximum of these and zero. The three increments from adding successive contacts are positive at the stated b. Thus $f_0=0$ and

$$
f_1=H_1-2b,\qquad f_2=H_2-3b,\qquad f_3=1-4b .
$$

An opposed pair using both yields zero signal entropy. Its optimum is $f_2=f_1$ by bypassing one. All probabilities in these examples are conditional on the physical past. The entropies of the recorded alternatives of the stock are included even on histories without a living line.

## 5. Which structures reward concentration?

With uniform placement of x lines the mean additional work is

$$
G(x)-G(0)=\frac{K}{m}\sum_{j=0}^m
\frac{\binom xj\binom{K-x}{m-j}}{\binom Km} f_j.
$$

This follows by sampling the occupied members in a particular group. Independence between groups is unnecessary for this averaging. Conditional on the placement and settings the fresh product outcomes in different groups are independent in the apparatus. No order needs to be assigned to distinct physical histories.

For two contacts put $\delta=f_2-2f_1$. At critical reproduction $r=1$ the ratio of §1 is

$$
\frac{F(x)}x=1+f_1+\frac{\delta(x-1)}{2(K-1)} .
$$

Positive $\delta$ forces the full target, negative $\delta$ the single line. More generally any group law with $f_j\le j f_1$ favours one line weakly. It does so strictly if every $j\ge2$ has strict inequality. Conversely if **any** feasible size has a positive average excess over $x f_1$, the guarantee of survival loses on rate. The gain of a second line in isolation need not answer the question for larger groups.

For triples put $e=f_3-3f_2+3f_1$. Counting singletons, pairs and triples within a group gives

$$
\frac{F(x)}x=1+f_1+\frac{\delta(x-1)}{K-1}
+\frac{e(x-1)(x-2)}{3(K-1)(K-2)} .
$$

At $K=96$ the unique maximum is 65 with the alternative uses and 40 without. The first extra line increases efficiency. Later additions can reduce it. All 96 choices are certified in [the calculation](verify.py).

**How hard is it to make a second line?** Even holding the production contacts fixed, changing the succession law can reverse the answer. In the aligned pair example $\delta>0$. If $r\le1$ then $x/w(x)$ is nondecreasing. The best target stays K, with probability $(1-r)/(1-r^K)$ of reaching it for $0<r<1$. At $r=1$ the probability is $1/K$. For $r>1$,

$$
w(x)\ge x\left(1+\frac{(r-1)(x-1)}2\right)
$$

by expanding the sum of powers. Equality holds at two. Hence a unique optimum at one line occurs precisely when

$$
r>1+\frac{\delta}{(K-1)(1+f_1)}.
$$

Below this threshold the second line alone improves the ratio. At equality the first two rates tie. With 96 sites and the alternative uses the threshold is between 1.00204679 and 1.00204680. The ratio r concerns the odds of losing versus adding one line on the best available risky operation. It measures a property of the reproduction menu. For instance at $r=1.003$ there cannot still be an available fair opportunity to change the population. The work interaction has stayed the same.

### Observation timing

Let a common recorded disturbance reverse the second contact with independent probability p in each pair and round, whether used or unused. Placement is fixed before this draw. Its record contributes $h_2(p)$ to the background per pair. For one eligible line the gain is always $f_1$. After commitment the fault report is too late to help, giving $f_2^{\rm late}=\max(f_1,(1-p)H_2-3b)$. Earlier reporting gives $f_2^{\rm early}=(1-p)(H_2-3b)+p f_1$. These expressions use conditional entropies given the fault, since it is in the final record either way.

The two critical probabilities for the sign are

$$
p_{\rm late}=\frac{H_2-2H_1+b}{H_2},\qquad
p_{\rm early}=\frac{H_2-2H_1+b}{H_2-H_1-b}.
$$

At $p=2/5$ late information protects the single line. Early information justifies risking it under the stipulated measure. This is a statement about optimal behaviour on the specified menus. A controller can still choose to protect the line in the early-report experiment.

## 6. Safe establishment and return after interruption

Use the critical gate menu and give every round an independent flag with probability p of success. Include the flag in the record in every case. It is known before the succession gates. The following are two distinct physical connections to that signal.

* **Before.** On success, at most one mixed pair chosen during this round can deterministically become full. Consuming the flag gives up the ordinary bit of safe routing at that encounter. The extra power and connection are in the common inventory for this regime.
* **After.** Only if the round starts empty can the flag activate a new line at one fixed site for the following round. It cannot rescue a population lost during the current round.

In either experiment, the realised count has nonnegative conditional drift. At a gate or return step the expected increase of $X^2$ is at least the conditional probability of a change, since $2X\mathbb E\Delta X\ge0$. Hence the expected number of changes is at most $K^2-1$. Risky operations cause a change with probability at least a half, deterministic uses cause one for certain. With return after loss the expected number of empty rounds is finite for $p>0$, since each gives probability p of increasing the count.

The argument of §2 applies again. Each additional operation that changes the ordinary safe law is among the summably many disturbances. The rate is at most $G(0)+\max_x F(x)$, with the flag entropy included in $G(0)$. In these examples $F$ is strictly increasing. In the uniform placements couple x occupied sites to $x+1$ by adding a uniform vacant site. The available work cannot decrease because bypass is allowed. The additional line also supplies its own succession bit. The rate therefore requires $X_\infty=K$ almost surely.

With a spare before loss, wait safely for successive opportunities. Every nonuniform configuration has a mixed encounter within two rounds. The expected time to fill is at most $2(K-1)/p$. With return after loss, try the independent setting on every mixed pair until full or empty. On failure wait to restart and repeat. Each episode takes finite mean time and has chance $1/K$ of filling. Again the expected time to fill is finite. This proves attainment. For the finite-lead argument of §3, replace R by $F(K)$ and bound $\mathbb E F(X_t)$ by that maximum. The same proof gives existence of full optimisers.

The conclusions below hold for **every** optimiser, irrespective of how long it waits. With the spare before loss, zero is absorbing, so reaching K almost surely requires no interruption. With the restart, consider each episode from a single line until it reaches zero or K. This hitting time is almost surely finite conditional on entering the episode because the final count must be K. The count stopped at the boundary has constant conditional mean one. Take the limit using boundedness to obtain a chance $1/K$ of success even conditional on the preceding episodes. Thus the number of interruptions has tail $(1-1/K)^j$ for at least j interruptions. After each failure the conditional expected waiting time is $1/p$. The expected total number of empty rounds is precisely $(K-1)/p$.

The empty rounds still contribute background bits. If the opportunity is possible only for a limited time, the preceding indefinite result cannot be applied just because p is positive. For instance, the chance of even one flag through n rounds is at most $np$. At a fixed deadline the optimised excess approaches the no-route result as p tends to zero. One can bound any improvement by a uniform bound on total variable output times $np$ by conditioning on whether a flag ever succeeds. At a fixed positive p the two routes give the same limiting rate. Thus taking the deadline to infinity first can give a different answer.

## Checks

Run from this directory with Python 3.10 or later.

~~~text
python -I -B verify.py
~~~

The [checker](verify.py) bounds the binary entropies by rational intervals using integer square roots and the series for the natural log of $(1+z)/(1-z)$. It uses rational arithmetic for the 96 target sizes, checks the gap from the runner-up against the enclosure error and compares the placement formula with direct enumeration up to twelve sites. The finite examples use floating-point backward induction on each matching. A second two-site recurrence checks 64 cases. For one line with j rounds left, write $a=1+f_1$, $b'=2+f_2$ and $V_0=0$. Without a flag,

$$
V_j=a+\max\{V_{j-1},(j-1)b'/2,\ 1+V_{j-1}/2+(j-1)b'/4\}.
$$

These options follow from the three gate settings. The code subtracts all background production and flag entropy once. The finite runs check examples of the equations. The statements about arbitrarily late horizons follow from the preceding proofs.

[Recorded output](checks.txt) · [Back to the research note](Extinction_and_production.md)
