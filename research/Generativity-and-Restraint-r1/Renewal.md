# Can the larger system actually sustain itself?

*Companion to [When making another generator creates a reason to yield](Restraint.md)*

**The answer depends on the founding stock and what counts as sustaining the system.** The pair can finance its own renewal and beat the best solo rate in expected whole-history bits. For any fixed initial stock, there is still a positive chance of losing every workshop. There is no promise of certain survival.

## 1. The balance

Start with one live builder and stock $S_0$. Each round begins by commissioning $n_t\in\{0,1,2\}$ new working sites, before their local draws. Commissioning zero when the previous generation expires ends the line. Without a builder there is no later installation. Installation itself includes the cost of copying the construction capability. The inherited receiver has no other use in this comparison.

Write $a_t$ for loads sent, $k_t$ for marks sent and $w_t$ for units spent on fresh trials. At the numerical parameters the stock equation is

$$
Z_t=72\,1[a_t=1]-36a_t-k_t-7n_t,\qquad
S_t=S_{t-1}+Z_t-w_t\ge0.
$$

Expenses incurred before the receipt must also be affordable. The cash-flow example below reserves enough even for a failed double load. Transfers between participants cancel. No proceeds are credited merely for producing a successor. The apparatus uses an external resource flow at a common finite rate and stores unused kits without decay. Any finite horizon needs only finite provision and storage. An indefinite run assumes continuing supply and expandable storage. Stronger restrictions require a new rate calculation.

Let $I_t$ mark a solo round, $J_t$ a pair round, and $Y_t$ a pair round whose frozen decision rule includes a yielding response. Freeze all scheduling tapes but no current reading. The [one-round bound](Restraint.md) gives

$$
\mathbb E[Z_t\mid\text{prior information}]\le 5I_t-2J_t+\tfrac{23}{3}Y_t.
$$

It also holds for arbitrary adaptive history use. Fixed physical protocols have a common finite bound on messages per round. For an upper bound one can discard every message charge after the first if necessary. The latter capped receipts are bounded, dominate actual receipts pathwise, and satisfy exactly the same bound by the first-mark argument.

Summing and using nonnegative closing stock gives

$$
\mathbb E\sum_{t=1}^T w_t+\mathbb E S_T
+7\,\mathbb E\sum_{t=1}^T J_t
+5\,\mathbb E\sum_{t=1}^T (1-I_t-J_t)
\le S_0+5T+\tfrac{23}{3}\,\mathbb E\sum_{t=1}^T Y_t .
$$

Equivalently, the charge per pair round in this rearrangement is seven. No-yield policies, including those that periodically retire the rival to fund another expansion, can extract at most $S_0+5T$ trials. If no trials are consumed and the pair is subsidised from solo rounds alone, the long-run pair fraction can be at most $5/7$ without yielding. This is a necessary bound, with no claim that every mixture covers its interim bills.

The same inequalities hold up to $o(T)$ almost surely, with realised counts replacing expectations. For completeness subtract the conditional means from the bounded capped receipts. The centred increments have zero conditional means, so cross terms vanish and the variance of their sum is at most a constant times $T$. At $T=j^2$ the chance of exceeding $\epsilon T$ in absolute value is bounded by a constant times $1/j^2$. These probabilities have a summable tail, so only finitely many such deviations occur almost surely. Bounded increments fill the intervals between squares. Apply the same argument to the indicator of an exercised yield minus $Y_t/9$. On any path of sustained two-site operation outside this null set, at least $6/23$ of rules and $2/69$ of actual rounds in the lower limit must exhibit the corresponding responses. This argument does not condition the next reading on future survival.

## 2. Positive surplus with finite stock

Use the priority rule every round with both sites. In a funded round $Z$ is $-14$ if neither is ready, $21$ if the first is ready and $22$ if only the second is ready. The probabilities are $4/9$, $1/3$ and $2/9$. The mean is $17/3$. Keep $D=87$ in reserve to cover both installations, two possible load expenses and one mark. Stop installing if stock falls below $D$.

It is possible to release, for example, **11 trials every two rounds** with sufficiently high survival probability to beat five in unconditional long-run mean. Use the expense schedule five then six, after the receipts. Define the two-round net increment $X=Z_1+Z_2-11$, of mean $1/3$. For sufficiently small $\theta>0$,

$$
M=\mathbb E e^{-\theta X}
= e^{11\theta}\left[\tfrac49 e^{14\theta}
+\tfrac13e^{-21\theta}+\tfrac29 e^{-22\theta}\right]^2<1.
$$

Indeed the value at zero is one and the derivative there is $-1/3$. On a hypothetical unlimited-credit run the probability of ever losing $K$ units at a pair boundary is at most $e^{-\theta K}$. To prove it, exponentiate the negative cumulative increment as above and freeze that variable at the first crossing. At each step its conditional expectation cannot increase. It starts at one and is at least $e^{\theta K}$ on a crossing. Bound the probability through any fixed number of steps and take the limit.

With $S_0=D+19+K$, no crossing means the first round in each pair can lose nineteen and still leave the required reserve. The stopping policy therefore agrees with the funded plan forever on that event. For $\theta=1/2000$ and $K=6000$, $M<1$ and the success probability is at least $1-e^{-3}$. The lower bound on the expected long-run trial rate is

$$
\tfrac{11}{2}(1-e^{-3})>5.22>5.
$$

The same founding stock is available to every competitor. This bound is conservative. It is a pooled-stock policy, separate from the individual contract calculation. With separate reserves the exhibited fee leaves each operator positive mean increments. Each can budget a smaller personal withdrawal than that increment. The same exponential argument and a union bound then give high joint survival probability from sufficiently large individual reserves. This does not solve the strategic problem for an owner whose preferences change with its reserves.

All positive reserves in this argument can also be reached from a smaller viable founding position on a finite sequence of successful solo rounds. This gives positive probability of reaching the larger regime. The high unconditional rate bound uses the stated large founding stock. It does not assume the favourable founding sequence has already occurred.

## 3. Converting these claims to lushness

At every date the two potential sites produce their readiness draws, even if unoccupied or the line has ended. Keep these records and any common scheduling inputs under every policy. All signalling, construction, costs and transfers are deterministic conditional on those records and past trial results. Each of the $w_t$ new trials appends one independent fair bit. No independent results exist on idle slots. The installation choice and number of new trials in a round are fixed before the corresponding results. The history retains the distinctions. By conditional entropy at each step, whole-history bits in excess of the common process are $\mathbb E\sum_t w_t$.

This justifies the rate comparison. If the supply itself produces equally many fresh trials without a workshop, or if processing changes the background, the substitution must enter the calculation. [The Rényi comparison](Renyi.md) shows why a different accounting of rare failures changes even the asymptotic conclusion.
