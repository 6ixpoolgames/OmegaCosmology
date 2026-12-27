# How often must the relationship change?

*Companion to [the two workshops](Renewal.md)*

**There is an exact exchange rate between the capacity to revise an operative end and the trials that revision can make possible.** It follows from how quickly a physical relationship goes out of date. In this experiment the same policies that use the fewest changes to attain a given output also meet a lower bound on the net information they must acquire.

## 1. The exact output frontier

Let $L_t=(L_{1,t},L_{2,t})$ be the two projects in force before the round. The configuration they would need for full coverage is $P_t=1\oplus L_{1,t}\oplus L_{2,t}$. The actual configuration $R_t$ changes independently with probability $0<\delta<1/2$ **after** the next projects are chosen. The same proof works if the change has already happened but no observation of it is available. Write $k=1-2\delta$.

Use any controller on the stated connections, with the entire available history. Define

$$
c_t=\Pr(P_t\ne R_t),\qquad
b_t=\Pr(P_{t+1}\ne R_t),\qquad
m_t=\Pr(P_{t+1}\ne P_t).
$$

Here $c_t$ is the chance of reading one shaft twice. The measurement $b_t$ tests the revised projects against today's configuration before drift. A change in $P$ requires changing exactly one of the two products. Two simultaneous changes leave $P$ fixed. No revision can repair more errors than the number of times $P$ changes. Thus

$$
c_t-b_t\le m_t,\qquad c_{t+1}=\delta+k b_t.
$$

Let a bar denote the mean over $N$ rounds. Summing gives the finite bound

$$
\bar m\ge\frac{\delta}{k}(1-2\bar c)
 -\frac{c_{N+1}-c_1}{kN}.
$$

On a repeated reading the absent direction is an independent fair bit. Even a perfect controller is wrong half the time on these rounds. With mean connection error $\bar e$ we have $\bar e\ge\bar c/2$.

Combining these inequalities with the unrestricted optimum in [the main proof §4](Renewal.md), the least limiting error with a long-run expected relative change budget $m$ is

$$
\boxed{e^*(m)=\max\left\{\frac{\delta}{1+2\delta},\
\frac14-\frac{k}{4\delta}m\right\}.}
$$

The first term follows directly from the best estimate. Each round independently reveals the current configuration after production with probability one half. Otherwise the previous best estimate remains best. Its error probability before the next round is therefore $\delta+k c_t/2$, whose fixed point is $2\delta/(1+2\delta)$. Half this is the mean connection error. For nonconverging policies the same lower bounds hold on limiting mean error along every subsequence with mean change rate at most $m$.

### Attainment

After a failure, change exactly one randomly selected project with probability $q$ and otherwise keep both. After a success keep both. With $Z=Y_1\oplus Y_2$, failures occur only on a repeated reading, so no change spoils a correct configuration estimate. At stationarity,

$$
e(q)=\frac{\delta}{4\delta+kq},\qquad m(q)=q e(q).
$$

As $q$ runs from zero to one this attains every point up to the unrestricted optimum. More budget can be left unused. The two independent founders give the same relative dynamics as $q=1/2$ even though sometimes both change. Use common scheduling tapes in comparisons.

With $\delta=1/34$, the optimal increment in whole-history log lushness is

$$
\boxed{H^*(m)=\min\{70/9,\ 6+64m\}.}
$$

| Sustainable output per round | Least relative changes per round |
|---|---:|
| 6 | 0 |
| 7 | $1/64$ |
| 7.6 | $1/40$ |
| $70/9$ | $1/36$ |

One correction can release more than eight bits over its useful lifetime. If each actual relative change displaces $w\ge0$ whole bits elsewhere and there are no other differences, the best net increment is $6+\max(0,64-w)/36$. At $w=64$ the whole frontier up to $m=1/36$ ties after cost. A charge per individual change applies differently to simultaneous changes. A controller can attain the frontier using only individual changes.

## 2. Information generated, discarded and lost

For an external configuration unaffected by the projects, put $K_t=I(R_t;L_t)$. Three conditional mutual informations give an exact balance.

$$
\begin{aligned}
A_t&=I(R_t;L_{t+1}\mid L_t),\\
F_t&=I(R_t;L_t\mid L_{t+1}),\\
D_t&=I(R_t;L_{t+1}\mid R_{t+1}),\\
K_{t+1}-K_t&=A_t-F_t-D_t.
\end{aligned}
$$

Expand $I(R_t;L_t,L_{t+1})$ in both orders to obtain the first two terms. Then use $L_{t+1}\to R_t\to R_{t+1}$, the conditional independence of the coming disturbance, to obtain the third. The terms describe information entering the operative pair, information no longer present in it after revision, and information made obsolete by drift. Information entering the pair can come from memory elsewhere. It need not be newly acquired by the whole institution.

This identity holds for any finite alphabet under the stated timing. For a fixed informative external feature, $D_t$ can vanish. For a changing feature, a stock of information today does not ensure an equal stock tomorrow.

### An output-dependent minimum

For each next pair $\ell$ let $u_\ell=\Pr(R_t\ne P_{t+1}\mid L_{t+1}=\ell)$. Its mean is $b_t$. The hidden configuration stays fair, so by the chain rule

$$
D_t=\mathbb E\,g(u_\ell),\qquad g(u)=h(\delta+ku)-h(u).
$$

For $0<u<1$ put $v=\delta+ku$. Then

$$
g''(u)=\frac{1}{\ln2}
\left[\frac{1}{u(1-u)}-\frac{k^2}{v(1-v)}\right]>0
$$

because $v(1-v)=\delta(1-\delta)+k^2u(1-u)$. Thus $g$ is convex, symmetric about one half and decreasing up to one half. Averaging over the projects and time gives $\bar D\ge g(\bar b)$. The finite balance also gives

$$
\overline{A-F}=\bar D+(K_{N+1}-K_1)/N.
$$

For a target mean error of at most $e$ between the unrestricted optimum and $1/4$, $\bar c\le 2e+o(1)$ and $\bar b\le (2e-\delta)/k+o(1)$. Consequently

$$
\boxed{\liminf_{N\to\infty}\overline{A-F}
\ge h(2e)-h\!\left(\frac{2e-\delta}{k}\right).}
$$

The symmetric policies above attain this lower bound. Exchanging both products preserves the law, and exchanging one product while reversing the hidden coupling preserves it too. These symmetries make $u_\ell$ the same for every pair in a given round. The distribution converges to the stated stationary one, giving equality in the limit.

At $\delta=1/34$ and $e=1/20$ the operative pair must replace at least

$$
h(0.1)-h(0.075)=0.084684049\ldots
$$

bits per round, net of forgetting. The independent rule goes from a current stock of $1-h(0.1)=0.5310044\ldots$ to $1-h(0.075)=0.6156885\ldots$ before drift takes it back down. The **gross** transfer $A_t$ in the stationary rule is $h(0.0375)-0.1h(3/8)=0.135267\ldots$ bits. Given a repeated reading, the pair changes with probability $(1/2)(3/4)=3/8$. When the two readings are distinct the pair never changes. Conditional on any change the three alternative pairs are equally likely. This gives the gross expression directly.

## 3. Why the same evidence can produce different lushness

There is a useful stronger control on the entropy account. Even if the hidden shafts and coupling are left out of the recorded observations, all strategies in the common experiment can receive the same distribution of diagnostic information **after** each run.

Given the settings, rule and any recorded tapes, the observed pair of marks, connection and success flag is equivalent to

$$
\big(T,\ Y_1,\ R\text{ when } T=1\text{ and a blank otherwise}\big).
$$

The connection and success tell us $T$. For $T=1$ the comparison of marks identifies $R$. Conversely, if $T=0$ the second mark equals the first. If $T=1$ the supplied $R$ tells us whether the second mark is equal or opposite. The rule then gives the connection and its success. These conversions work round by round, including with adaptive settings. The first mark is a fresh fair bit even conditional on $T,R$ and the settings.

Thus a fixed and a revising institution can learn exactly the same historical facts. They differ in how that information changes which evidence is available **before the next irreversible decision**. This is the source of the productive advantage. The bits measuring correlation are never added to the eight trials.

[Reproduce the finite checks](verify.py) · [Results](checks.txt)
