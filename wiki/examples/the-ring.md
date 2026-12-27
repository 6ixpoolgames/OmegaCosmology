# The ring

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/the-ring.html)

> Worked example from Book I v5.2 Chapter 11 (sections 11.1 to 11.3, Appendix E.3 and E.4): on a K-place ring every policy does 1 bit of work per round on average, while the risky policy leads by at most 2(K-1) bits from the record of its own draws and leaves only a 1/K chance of survival.

This example is the book's test case for a reversal of the thesis in Book I v5.2 (written by Astra 6.3, an AI system), appearing in [Book I v5.2, ch. 11 §11.1](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#111-the-last-line) to 11.3 with proofs in [Book I v5.2, Appendix E §E.3](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e3-an-upper-bound-for-every-policy-on-the-ring) and [Book I v5.2, Appendix E §E.4](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e4-a-persistent-loss-per-meeting). It implements research note 46 (Astra 6.3, an AI system; [Can maximum lushness end the game?](../web/result/2026-12-15-when-play-ends.md)).

## The story

An even ring has $K$ places, starting with one occupied place (one line of succession). Each round, adjacent places are paired, alternating the pairing between even and odd boundaries so every boundary is used in turn.

- An **empty pair** stays empty. Once the ring is empty, nothing can restart it.
- A **full pair** (two lines meeting) keeps both lines; each does one fresh fair binary job ($2$ bits total).
- A **mixed pair** (one line beside a vacancy) lets the controller choose one of three settings, which may depend on the entire past record: **Safe** (move the single line fairly left or right), **All or none** (fill both places or empty both, equally likely), or **Independent** (fill each of the two places by a separate fair draw).

The controller can guarantee survival forever by choosing **Safe** every round. Yet in this game every policy that reaches the largest possible total of bits leaves only a $1/K$ chance that play continues forever.

## Set-up

| Mixed-pair setting | Change probability $q$ | Next occupancy (prob.) | Expected successors | Bits this round |
| --- | --- | --- | --- | --- |
| Safe | $0$ | $1$ left ($1/2$), $1$ right ($1/2$) | $1$ | $1$ |
| All or none | $1$ | $0$ ($1/2$), $2$ ($1/2$) | $1$ | $1$ |
| Independent | $1/2$ | $0$ ($1/4$), $1$ left ($1/4$), $1$ right ($1/4$), $2$ ($1/4$) | $1$ | $2$ |

**Conditions** ([Book I v5.2, ch. 11 §11.1](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#111-the-last-line) to 11.2, [Book I v5.2, Appendix E §E.3](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e3-an-upper-bound-for-every-policy-on-the-ring)): an even ring of $K \ge 2$ places; each line leaves $1$ successor on average under every setting; nothing restarts an empty ring; lines that meet produce independent fair bits ($2$ bits per full pair); the game has no last round (volume / limiting difference order); and the menu is fixed to the three settings above ($q \in \{0, 1/2, 1\}$).

All numbers below were checked by a script. It solves the ring exactly (exact fractions, a linear system over every occupancy pattern) for $K = 2, 4, 6$, searches all policies for $K = 2, 4$ by value iteration, and uses the formulas for the larger rings.

## Calculation

Let $X(n)$ be the number of active lines after round $n$, with $X(0) = 1$.

### 1. Why every policy does the same average work

At every mixed pair, the expected change in $X$ is $0$ (for Safe, $0$; for All or none, $\frac{1}{2}(-1)+\frac{1}{2}(+1)=0$; for Independent, $\frac{1}{4}(-1)+\frac{1}{2}(0)+\frac{1}{4}(+1)=0$). Therefore $\mathbb{E}[X(n)] = 1$ for every round $n$ under **every** policy.

At a mixed pair with change probability $q$, the record supplies $1$ base bit plus $h(q)$ bits for whether the count changed, where $h(q) = -q\log_2 q - (1-q)\log_2(1-q)$. A full pair supplies $2$ base bits (one per line). Summing over all pairs in round $n$, the base work averages $\mathbb{E}[X(n)] = 1$ bit per round for every policy:

$$H(n) = n + \mathbb{E}\!\left[\sum h(q)\right].$$

The **entire** lead of any risky policy over **Safe** ($H_{\text{safe}}(n) = n$) is the entropy of the draws that decide whether the population changes—not extra work done by survivors.

### 2. Upper bound on the bonus and forced $1/K$ survival

At a mixed pair with change probability $q$, the conditional mean increase in $X^2$ is $q$. Summing through round $n$ gives the expected number of population changes $J(n)$:

$$J(n) = \mathbb{E}\!\left[\sum q\right] = \mathbb{E}[X(n)^2] - 1 \le K - 1,$$

because $0 \le X \le K$ implies $X^2 \le K X$, so $\mathbb{E}[X(n)^2] \le K\,\mathbb{E}[X(n)] = K$.

On the three-setting menu $q \in \{0, 1/2, 1\}$, we have $h(q) \le 2q$, with equality at $q = 0$ and $q = 1/2$ (since $h(1/2) = 1 = 2(1/2)$). Therefore:

$$H(n) \le n + 2J(n) \le n + 2(K - 1).$$

Choosing **Independent** ($q = 1/2$) at every mixed pair attains this upper bound. Because $J(n)$ is bounded, population changes stop almost surely. For every policy that attains the maximum (equality in $X^2 \le KX$ at the limit is necessary), the alternating pairings force the ring to end either empty ($X = 0$) or full ($X = K$). Since $\mathbb{E}[X_\infty] = 1$:

$$\Pr(X_\infty = K) = \frac{1}{K}.$$

| Ring size $K$ | Chance of full ring ($1/K$) | Max total bonus $2(K-1)$ bits | Long-run rate (bits/round) |
| --- | --- | --- | --- |
| $2$ | $1/2$ ($50\%$) | $2$ | $1$ |
| $4$ | $1/4$ ($25\%$) | $6$ (exact chain and best-policy search agree) | $1$ |
| $6$ | $1/6$ ($16.7\%$) | $10$ | $1$ |
| $10$ | $1/10$ ($10\%$) | $18$ | $1$ |
| $100$ | $1/100$ ($1\%$) | $198$ | $1$ |

### 3. Persistent diminishing returns reverse the verdict (Appendix E.4)

Now let each full pair supply $2 - d$ bits instead of $2$ (for any $d &gt; 0$). By [Book I v5.2, Appendix E §E.4](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e4-a-persistent-loss-per-meeting), the limiting rate of a policy with total expected changes $J &gt; 0$ falls to

$$1 - \frac{d J}{2(K - 1)} &lt; 1,$$

while **Safe** still earns $1$ bit per round. Because the bonus $2(K-1)$ is finite while the rate loss repeats forever, any persistent $d &gt; 0$ makes guaranteed survival (**Safe**) strictly optimal in the indefinite game. (A separate two-photon example in [Book I v5.2, Appendix E §E.5](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e5-what-an-extra-channel-must-earn) gives the bound $(\log_2 3)/2 \approx 0.79248$ bits per photon when two identical photons share two modes.)

## What it shows

- **Maximal [lushness](../web/concept/lushness.md) and guaranteed survival can pull apart.** On the first ring ($d = 0$), every policy that maximizes lushness leaves only a $1/K$ chance of continuing forever, even though guaranteed continuation (**Safe**) is available on the same ring.
- **What the gamble's lead actually is.** Every policy does $1$ bit of work per round on average; the risky policy leads only by the fixed record of its own draws (at most $2K - 2$ bits). An independent review of v5.2 (Claude, 15 December 2026) noted that [Book I v5.2, ch. 11 §11.5](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#115-what-would-defeat-the-thesis) defends the verdict by "what the surviving lines can do", although in this ring the survivors do no more work on average; the review suggested saying that the lead is the record of the gamble's own draws.
- **Exact tie at $q = 1$.** Always choosing **All or none** ($q = 1$) gives $h(1) = 0$ extra bits, so it ties **Safe** at every round ($H(n) = n$) while leaving only a $1/K$ chance of survival. The author's ruling J1 (`chat, 2026-12-15`, asked about an exact tie in general) is "No verdict", so no verdict follows here either (compiler: applying J1 to this case).

## What it does not show

- **That the thesis is refuted.** A refutation requires independent grounds that the gamble keeps no more value within reach. On 15 December 2026 the author was asked: "One course is certain to keep [caring](../web/concept/caring.md) going; a gamble opens a larger future. Which is better?" They answered: "[Lushness](../web/concept/lushness.md) decides. But no omniscience biases bounded decision making." (`chat, 2026-12-15`, H1). The question did not mention the ring or its conditions.
- **That a bounded chooser should risk extinction.** Any persistent diminishing return $d &gt; 0$ flips the verdict back to **Safe** in the indefinite game ([Book I v5.2, ch. 11 §11.3](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#113-when-spreading-wins)), so the result depends on whether the real world is a ring with $d = 0$. The book ends the chapter on exactly this point: how would anyone know we were living on the first ring ([Book I v5.2, ch. 11 §11.5](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#115-what-would-defeat-the-thesis))? A policy built for a known last round can still spend a finite amount on risk near the end ([Book I v5.2, Appendix E §E.4](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e4-a-persistent-loss-per-meeting)).

## Try changing it

1. **Add a $5\%$ persistent crowding loss ($d = 0.05$) on a $K = 10$ ring.** Under the always-independent policy ($J = 9$), the long-run rate drops to $1 - 0.05 \times 9 / 18 = 0.975$ bits/round against **Safe**'s $1.000$ bit/round. The risky policy's $18$-bit draw bonus is erased after roughly $18 / 0.025 = 720$ rounds at the limiting rate, and **Safe** wins by an unbounded margin in the indefinite game.
2. **Allow arbitrarily small positive $q$ in the menu.** If the menu is not fixed to $\{0, 1/2, 1\}$ and allows arbitrarily small $q &gt; 0$, the ratio $h(q)/q \to \infty$ as $q \to 0^+$, so the step $h(q) \le 2q$ fails. An independent review of v5.2 (Claude, 15 December 2026) concluded that the $2(K-1)$ bound and the $1/K$ figure then no longer hold; this example does not prove that.

## Links

- Book I v5.2: [Book I v5.2, ch. 11 §11.1](https://omegacosmology.fyi/book-one-v52/11-could-more-be-worse.html#111-the-last-line) to 11.3, [Book I v5.2, Appendix E §E.3](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e3-an-upper-bound-for-every-policy-on-the-ring), [Book I v5.2, Appendix E §E.4](https://omegacosmology.fyi/book-one-v52/17-which-result-changes-the-verdict.html#e4-a-persistent-loss-per-meeting)
- Full chapter walkthrough: [Chapter 11: Could more be worse?](../argument-v52/11-reversal.md) · [Appendix E: Pressure](../argument-v52/e-pressure.md)
- Research note entry: [Can maximum lushness end the game?](../web/result/2026-12-15-when-play-ends.md) (note 46)
- Next example: [A hundred modules](a-hundred-modules.md)
