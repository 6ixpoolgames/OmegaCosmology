# When a continuing cost defeats a gain from deception at every order

*Study 25 · [General result](Relations.md) · [Institutional design](Workshop.md) · [Calculations](checks.txt)*

**In the dispatch experiment truth beats constant misreporting at every positive finite Hill order from round 511 onwards.** Shannon alone switches at round 10. Some histories always favour the false programme, even after the common verdict has settled. The verdict concerns the two specified programmes from their common present.

## 1. A class of relationships

Suppose two fixed programmes encounter a sequence of independent, identically distributed circumstances. The recorded inputs are common. Under the reference programme, a round produces a complete fresh record. Each record atom either triggers a change of behaviour under the alternative or leaves it undiscovered. Both events have positive probability. For the alternative the input process persists. Relative to the reference it changes the number of fresh fair trials as follows.

- Before the first trigger there is no change.
- The first trigger gains $g>0$ bits.
- Each round thereafter loses $c>0$ bits, even on a round with no further error.

Use enough common reserve that these changes are feasible. The trigger depends on data retained in either programme. The fair output positions affected by the change do not determine future triggers or the later response. Count verification, displaced work and all compensating production in $g,c$. Fractional gains would require corresponding multiplicities, and the graphs of production need not admit them. The formulas concern the resulting recorded laws.

Put $t=2^{1-q}$ for $0<q<\infty$, so $0<t<2$. Under the reference, weight each one-round terminal atom with probability $p_i$ in proportion to $p_i^q$. Write $r(t)$ for the resulting fraction of weight that does not trigger. This mathematical change of weights factors the power sum of the histories. It does not change the physical law or anyone's beliefs.

**Assume $r(t)$ is nondecreasing in $t$.** This holds, for example, when the circumstances are fair and a nontriggering circumstance generates at least as many fresh bits as the triggering one. The additional work in those rounds matters because a very late trigger can follow many unusually rich rounds.

## 2. Why there is a single last crossover

The ratio of the alternative and reference whole-record power sums for $n$ rounds is

$$
R_n(t)=r^n+(1-r)\sum_{j=0}^{n-1} r^{n-1-j}t^{g-cj}.
$$

Here $r=r(t)$ and $j$ counts subsequent rounds after the first trigger. Each extra fair bit multiplies the power sum by $t$. The reference-weighted chance of no trigger is $r^n$. For $q\ne1$ the difference in log breadth is $\log_t R_n(t)$. Use continuity at one.

The no-trigger term is neutral for the sign. Conditional on a trigger, let $J$ have weights proportional to $r^{-j}$ for $0\le j<n$. Then the sign of the difference is the sign of

$$
G_n(t)=\frac{\ln\mathbb E_t\,t^{g-cJ}}{\ln t},
\qquad G_n(1)=\mathbb E_1(g-cJ).
$$

Two facts decide the problem.

1. **$G_n(t)$ increases with $t$.** At fixed probabilities the function $s\mapsto\ln\mathbb E\exp(s(g-cJ))$ has second derivative equal to a variance and vanishes at zero. Its secant slope from zero increases with $s=\ln t$, strictly when $n>1$. Increasing $r$ also shifts probability towards smaller $j$, since the ratio of new to old weights decreases with $j$. This increases the same certainty equivalent, on either side of one.
2. **$G_n(t)$ decreases with the horizon.** The next term in the conditional sum adds a strictly smaller value of $g-cJ$ to the existing list. At $t=2$ the sum of $r(2)^{-j}(2^{g-cj}-1)$ eventually becomes negative. Indeed $r(2)$ lies strictly between zero and one, and the summands eventually stay below $-1/2$.

It follows that the **first horizon of strict reference superiority at every positive finite order** is the first $n$ with

$$
\boxed{\sum_{j=0}^{n-1} r(2)^{-j}\big(2^{g-cj}-1\big)\le0.}
$$

An equality at the endpoint suffices because $q=0$ is excluded and the comparison in $t$ is strict for $n>1$. This theorem applies to a finite gain followed by continuing costs with the specified trigger structure. It does not imply that any detected falsehood produces such costs.

For a fixed order, the limiting rate of the reference lead follows from the larger exponential base among $r$ and $t^{-c}$ in the geometric sum. A tie gives at most a polynomial factor. In bits per round the lead is

$$
\begin{cases}
\min\{c,-\ln r(t)/\ln t\}, &0<q<1,\\
c, &q\ge1.
\end{cases}
$$

At Shannon the expected wait for a trigger is finite, giving the same result directly. A bounded loss of trust that is eventually repaired can give a finite advantage and zero rate advantage instead.

## 3. The dispatch calculation

Use the [original Bayesian learning experiment](../Deception-r1/Deception.md). A fresh fair site bit $X$ identifies the private job. The sender sees it and a uniform eight-way scheduling ticket. The dispatcher sees the ticket and the site after acting. Correct dispatch supplies eight private trials. Route one supplies sixteen additional trials for a separate installation even on the wrong dispatch. A spare instrument either verifies the site or performs one further trial.

The dispatcher privately maximises expected private trials. With posterior $u$ for site one, the three payoffs are $8(1-u)+1$, $8$, and $8u+1$. A sufficiently confident report avoids a check. The prior gives the accurate, constant-high and selectively false programmes probabilities $9/10,1/20,1/20$. Early high reports give $u\ge160/169>7/8$ until the first contradiction on the constant-high path. Under the truthful programme a low report identifies the site, and observations can only rule out rivals. Dispatch remains accurate without checking.

On the constant-high path, the first $X=0$ produces eight extra whole bits, since sixteen trials are gained and eight lost. After that a high report leaves site-one probability either $1/2$ or $16/25$ while the constant and selective programmes remain possible, so the dispatcher checks every later time. These checks ensure correct dispatch and displace one trial per round. No private reward for sincerity enters. Thus $g=8$ and $c=1$.

On the truthful path the two sites yield nine and twenty-five fresh trials respectively, in addition to the same four bits of recorded inputs. Hence

$$
r(t)=\frac{t^{16}}{1+t^{16}},\qquad r(2)^{-1}=\frac{65537}{65536}.
$$

The sign test in §2 equals approximately $+0.0221708842$ at $n=510$ and $-0.9856413967$ at $n=511$. The [check](verify.js) evaluates both signs by exact integer arithmetic. At 510 some sufficiently small positive orders still favour constant high. At 511 all positive finite orders favour truth, and continue to do so at every later horizon with this same policy pair.

| Order | First round strictly favouring truth |
|---:|---:|
| 2 | 10 |
| 1 | 10 |
| 0.9 | 12 |
| 0.75 | 19 |
| 0.5 | 51 |
| 0.25 | 155 |
| 0.1 | 315 |
| 0.01 | 486 |
| All positive finite orders together | 511 |

The large delay has a physical source in the model. A truthful high-site round supplies $2^{16}$ times as many descendants as a low-site round. At the support-count limit those descendants give long runs of high sites considerable weight. A last-round false high still pays for itself on one such tape at **every** horizon. The complete-field advantage arises without pointwise dominance. The Shannon difference for constant minus truthful remains $10(1-2^{-n})-n$.

### What this does and does not say about trust

The [single caught error](../Deception-r1/Trust.md) provides the other kind of theorem. For a correct dispatch worth 65 and a check displacing eight trials, with the stated error-count prior the predictive error probability before report $t$ is $(e+1)/(t+1)$ after $e$ earlier errors. The initial seven reports are checked. A reversal at report seven is caught before anyone acts. It causes eight additional checks of accurate reports before reliance resumes. Both crews always reach the correct site. At and after dispatch fifteen the uninterrupted programme has **exactly 64 extra bits at every order**, since it produces 64 extra independent fair trials on every tape. The rate difference tends to zero.

The original [selective dispatch programme](../Deception-r1/Deception.md) also survives the audit of this argument. Even after its rule is fully learned, a high report gives $8/9>7/8$ while the current ticket is hidden. The dispatcher accepts an occasional error. Every mistaken high creates eight additional whole trials on its input tape, and other rounds agree with truth in that learned regime. At a fresh comparison with this behaviour fixed the selective rule wins at every finite order. With the ticket visible in time, the dispatcher instead checks on ticket zero and is accurate elsewhere. Truth then saves a trial on those tickets and wins at every finite order under the corresponding informed behaviour. These last comparisons isolate the already learned responses. The original priors and transients cannot be silently discarded for a comparison starting before learning.

What survives across the whole family is a relationship between evidence, adaptation and displaced production. A ban on false statements would require another premise.
