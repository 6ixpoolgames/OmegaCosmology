# Can maximum lushness end the game?

*Omega Cosmology · research note 46 · 15 December 2026 · Book I §§9, 13–14 · Omega Decision Theory*

**Yes, in a finite-capacity game. With room for $K$ active lines, every volume maximiser in the first device leaves a probability $1/K$ of play continuing for ever. Certain continuation is available. In a second device, an arbitrarily small persistent dependence between the outputs of neighbouring lines makes certain continuation necessary for optimality.**

The difference between the devices is measurable. It decides whether concentrating future work into a few surviving histories loses anything in the aggregate. Neither device rewards or penalises survival separately.

## 1. Specify the failure

There is one initial line of succession. A line can initiate activity, pass control to successors and alter which later operations are possible. Count any successor, regardless of identity. The game ends when there is no line left and no way for a later one to start. In this finite model that state admits a unique continuation. The past record remains. No further fresh question is settled.

This is stronger than losing a particular skill or population. It is a model of terminal closure. Applying it to the universe would require establishing that no relevant replacement can arise, including on the substrate left behind. A physical system that continues generating other distinctions after the project ends needs those distinctions counted.

Use the Book I volume order. Compare whole history entropies in bits through a common horizon. Take the limit of their difference for two fixed policies when the horizon is indefinite. A constant lead counts. No discount or probability of survival has been added to the score.

## 2. A local device with a hard capacity

Arrange an even number $K\ge2$ of positions around a ring. Initially one is active. In each round, neighbours interact in disjoint pairs. Alternate the two perfect matchings. A pair has two outgoing positions and the following operations.

* **Empty.** Both remain empty. There is no draw.
* **One occupied.** The gate can route one successor left or right on a fair draw. It can instead send successors to both positions or neither on a fair draw. It can also make the two occupation bits independently fair.
* **Both occupied.** Both lines continue. Each makes one fair local choice between two routes for its next operation. Record both choices. In the first device they are independent.

A route determines which of two subsequent connections is used. Its use and all copies are deterministic given the record. There is a finite fan-out and at most two fresh bits per pair. Each active line has the same expected number of successors under every allowed operation. This last fact follows from the gate table. It is the critical assumption about reproduction. It need not hold under other physics.

For a singly occupied pair write $q$ for the chance that the number changes. In the order empty, left, right, both, the probabilities are

$$
(q/2,\ (1-q)/2,\ (1-q)/2,\ q/2).
$$

The three settings above give $q=0,1,1/2$. Their conditional entropies are $1,1,2$. More generally the entropy is $1+h_2(q)$, with $h_2$ binary entropy. A finite quantum register can implement the distribution by amplitudes equal to the square roots of the four probabilities in the recorded basis. Selecting a setting is a deterministic function of already available history. Every fresh draw is specified in the gate table. There is no further random programme register. The comparison later allows every continuously adjustable $q$ where indicated.

Give the controller even the ability to use every past result before choosing the next setting. Gates in a matching can be visited in a fixed serial order. The winners we construct need only local information or a preassigned schedule. The finite resource bound is on active positions, local operations and outputs per round. Continuing the experiment indefinitely requires continuing supplies. It is not a finite-energy perpetual machine.

## 3. The identity behind the reversal

Let $X$ be the current number of active lines, including after each individual interaction. At a mixed pair it changes by $-1,0,+1$ with probabilities $q/2,1-q,q/2$. Its conditional expected change is zero and the conditional expected increase in $X^2$ is $q$. Put $q=0$ for the other pairs in these sums. At the end of round $n$,

$$
\mathbb E X_n=1,\qquad
J_n=\mathbb E\sum_{\text{through }n}q
=\mathbb E X_n^2-1\le K-1 .
$$

Here $J_n$ is the expected number of changes in population. The last inequality uses $X_n^2\le KX_n$. The number of changes is finite almost surely, since its expectation is bounded. Thus $X_n$ eventually settles at some $X_\infty$ with mean one. Individual decisions and movement can continue indefinitely.

Every round supplies one base bit per active position, plus the extra $h_2(q)$ on each mixed pair. Conditional on prior history the average number of base bits per round, averaged back to the start, is one. The chain rule gives

$$
\boxed{H_\pi(n)=n+\mathbb E_\pi\sum_{\text{through }n} h_2(q).}
$$

All sites, all outcomes, the selection of successors and all ordinary work are counted. There is no special bonus for who carries them. Even the marginal probability of occupation of each position is policy independent. In every pair the expected occupation of either outgoing position is half the incoming count.

**Exact tie.** Always use $q=0$. One line continues for ever. Always use $q=1$ instead. Every round still earns exactly one bit on average. Yet the second rule eventually leaves either no line or $K$ lines. To see this, any nonuniform configuration encounters a mixed pair within two rounds unless one has already occurred. The two matchings together connect the ring. With $q=1$ every mixed encounter changes the count, and there can only be finitely many such changes. Since the final mean is one, the chance of filling the ring is $1/K$.

The two policies therefore have identical lushness profiles at every round and radically different survival. The comparison does not depend on the equality clause alone.

## 4. Every optimal policy takes the risk

For the three-setting device $h_2(q)\le2q$. More generally assume the device offers zero and a least positive setting $q_0$. Put $c=h_2(q_0)/q_0$. Since $h_2(q)/q$ decreases with $q$, we have

$$
H_\pi(n)-n\le cJ_n\le c(K-1).
$$

Use $q_0$ on every mixed pair. The expected number of mixed encounters is at most $(K-1)/q_0$. As above, the configuration eventually empties or fills. Now $J_\infty=K-1$ and the upper bound is attained in the limit. For the three-setting case $c=2$.

For $c>0$ any volume maximiser must also have $\mathbb E X_\infty^2=K$. Equality in $X^2\le KX$ requires $X_\infty\in\{0,K\}$ almost surely. Thus

$$
\boxed{\Pr_\pi(\text{play continues for ever})=1/K\quad
\text{for every volume maximiser}.}
$$

Adaptive coordination has already been allowed in the upper bound. A policy ensuring survival on every history must instead have $X_\infty=1$ almost surely. It has $J_\infty=0$ and earns the base profile $n$.

### How close can a continuing policy come?

Let $s=\Pr(X_\infty>0)$. The elementary inequality $X(K-X)\ge (K-X)\,\mathbf 1_{\{X>0\}}$ implies

$$
\mathbb E X_\infty^2-1\le K(1-s).
$$

The sharp supremum of the limiting bonus above $n$ at survival $s\in[1/K,1]$ is $cK(1-s)$. Use safe routing for a few rounds. The fair routes already recorded can determine which histories stay safe permanently and which then start using $q_0$. If a fraction $a$ stay safe the survival probability is $a+(1-a)/K$ and the bonus is $(1-a)c(K-1)$. Dyadic fractions require only finitely many prior choices. Arbitrary fractions can be obtained as limits or by reading fair digits until a comparison with a fixed threshold is decided. There is no extra free lottery.

Consequently **within $\eta$ bits of the optimum means survival at most $1/K+\eta/(cK)$**. In the standard device with 100 positions, every policy within one bit of the optimum leaves at most a 1.5% chance of continuation.

### An arbitrarily small margin

For a different fixed gate menu offer only $0$ and $q_0=1-2^{-30}$. With 100 positions the entire optimal lead over certain continuation is about $0.000002899$ bits. Every optimiser still leaves only a 1% chance. Taking $q_0$ closer to one makes the numerical lead as small as desired. The case $q=1$ itself is the exact tie. The menu is material. In particular a continuously adjustable selector at arbitrarily small positive $q$ has no finite constant $c$ in this argument.

## 5. Change one physical property

Keep the whole device. When a pair has two active lines, keep each marginal choice fair but let their signs have correlation $\rho$. Equal outcomes each have probability $(1+\rho)/4$ and unequal outcomes each $(1-\rho)/4$. This is the actual joint record. There is no additional random source recorded elsewhere. If the implementation leaves further records include them before claiming a deficit.

The double pair now produces $2-d$ bits, with

$$
d=1-h_2((1+\rho)/2).
$$

This is the information repeated by the two choices. No penalty for concentration has been stipulated. Let $D_t$ count doubly occupied pairs at the start of round $t$. The exact profile becomes

$$
H_\pi(n)=n+\mathbb E\sum h_2(q)-d\sum_{t=1}^n\mathbb E D_t .
$$

The bonus is sublinear even if all $q\in[0,1]$ are available. There are $Kn/2$ interaction slots and $\mathbb E\sum q\le K-1$. By concavity the total bonus is at most $(Kn/2)h_2(2(K-1)/(Kn))$ once the argument is at most $1/2$, hence $O_K(\log n)$.

### How often do two lines meet?

For any adaptive policy,

$$
\lim_{t\to\infty}\mathbb E D_t
=\frac{\mathbb E[X_\infty(X_\infty-1)]}{2(K-1)}
=\frac{J_\infty}{2(K-1)} .
$$

Here is a proof that avoids conditioning on knowing when the last change occurs. Starting after round $m$, couple the process to one which always routes a sole child fairly. The chance they ever separate is at most $J_\infty-J_m$, by summing the probabilities of changes in the original process. This tends to zero.

In the routing process each pair independently swaps its occupations with probability one half. Each matching preserves the uniform law on configurations with a given count. Over enough rounds there is positive probability of any prescribed finite sequence of adjacent swaps, interleaved with stays. These swaps connect all configurations with that count. Some finite power of the two-round transition therefore has a strictly positive minimum entry and contracts differences from uniform upon repetition. At a uniform placement of $x$ lines a specified pair is full with probability $x(x-1)/(K(K-1))$. Multiply by $K/2$, let time grow, then let $m$ grow. All counts are bounded.

### The sign flips

We now have a rate formula under **every** permitted adaptive policy,

$$
\boxed{\lim_{n\to\infty} H_\pi(n)/n
=1-\frac{d}{2(K-1)}\,J_\infty.}
$$

Every policy taking a positive chance of changing the count has $J_\infty>0$. For any $d>0$ it loses by an unbounded number of bits to keeping one line going. Every indefinite volume maximiser therefore ensures survival. This conclusion even allows arbitrary continuously adjustable gates on mixed pairs.

There is a quantitative guarantee. Cauchy–Schwarz gives $1=(\mathbb E X_\infty)^2\le s\,\mathbb E X_\infty^2$. For a rate within $\epsilon$ bits per round of the optimum,

$$
\boxed{s\ge \frac{1}{1+2(K-1)\epsilon/d}.}
$$

At $d=0$ the guarantee disappears. The important physical question is whether concentrated successors lose fresh generativity persistently, after all substitutes and other records are counted. A single shared bit once is a different matter from shared information in every generation.

## 6. A known deadline changes the answer

Set $K=2$ with $q\in\{0,1/2,1\}$. The first nonzero change settles the count at zero or two. Trying $q=1/2$ whenever possible for $m$ rounds gives a lead over safe routing of

$$
B_m=(2+d)(1-2^{-m})-dm/2.
$$

The chance of still having one line before round $i$ is $2^{1-i}$. Such a round earns an additional bit. Otherwise half the probability of having left the single-line state sits in the double state and incurs the deficit $d$. Summing gives the formula.

For $d>0$ postponing risk until the last $m$ rounds is optimal for a fixed number of attempts. It saves possible double-state losses. More formally, with $j$ rounds remaining from one line the optimal bonus satisfies

$$
V_j=\max_{q\in\{0,1/2,1\}}
\{h_2(q)+(1-q)V_{j-1}-qd(j-1)/2\},\qquad V_0=0 .
$$

The full gamble $q=1$ cannot improve on waiting. The advantage of trying $1/2$ instead of waiting decreases with $j$ since $V_{j-1}$ cannot decrease. The last positive increment of $B_m$ thus gives the optimum. For a sufficiently long experiment use $m=\lfloor\log_2(2+4/d)\rfloor$ final rounds, with the preceding count also optimal at an exact integer logarithm.

| Correlation | First round where risking throughout trails safety | Optimal final risk rounds | Chance of a line at the deadline |
|---:|---:|---:|---:|
| 0.1 | 556 | 9 | 0.50097656 |
| 0.01 | 55,453 | 15 | 0.50001526 |
| 0.001 | 5,545,179 | 22 | 0.50000012 |

These are programmes aimed at different terminal dates. A fixed policy maximising the indefinite volume never risks the line for $d>0$. Extending a finite scorecard indefinitely need not give the same terminal behaviour. A genuine physical end with no subsequent play and an artificial evaluation cutoff have different meanings.

## 7. Scope and verdict

This is a counterexample to a general guarantee that maximising whole-history breadth reliably preserves play. It is conditional evidence against ethical sufficiency **if** the second foundation independently requires preserving the last opportunity to continue in these circumstances. A view that accepts concentrating all future activity into rare, correspondingly richer survivors can accept the first device's verdict. The equations do not decide that dispute.

The apparatus has critical reproduction, no external restart, a specified menu of settings and fixed output laws. Its infinite version is a sequence of finite local experiments with continuing supplies. An autonomous thermodynamic implementation that exhausts all alternatives in our universe has not been established. In particular, an extinct player can leave active matter. No such possibility may be excluded when applying the argument to the whole field.

[Note 47](../Graceful-Failure-r1/Graceful_failure.md) asks what can be certified without these gate laws. [Verification script](verify.py) · [Recorded checks](checks.txt). The checks enumerate labelled histories, solve finite optimal controls by backward induction, and test the limiting occupancy and information formulas. The asymptotic claims use the proofs above.
