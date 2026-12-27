# When does full disclosure win?

*General comparison for [the deception study](Deception.md)*

**A sender can profit the whole field by hiding information exactly when some mix of circumstances induces an action that produces more for the whole than the recipient's separate responses would.** The necessity holds for every reporting system in the model. The converse requires enough control over reporting to produce that mix and reveal the remaining circumstances separately.

## 1. Test one unresolved distinction

Take a finite set of conditions $x$ with positive probabilities $p_x$. The recipient chooses a response $a$ using the evidence available before a deadline. A response can include a check followed by a contingent action. Fix the recipient's local objective $u(x,a)$ and tie rule. Let $a(q)$ maximise expected local output at beliefs $q$ about the condition.

Let $h(x,a)$ be the conditional entropy of the **whole** additional output given the condition and the response. Count all common physical inputs once, including a sender's ticket. Assume the same resources, that those inputs are retained in the history, that the message and response are determined by them, and that beyond the effect through the response there is no other difference in production. A ticket can affect the report but has no further effect on output given $x,a$. The designs here use fresh independent fair trials, so $h$ is the number enabled. If reporting itself changes production or resources, these assumptions require revision.

Under full disclosure the recipient takes $a(e_x)$ where $e_x$ puts all its mass on $x$. For any distribution $q$ define

$$
D(q)=\sum_x q_x\big[h(x,a(e_x))-h(x,a(q))\big].
$$

For a recipient who understands the reporting rule, let $Q$ be the posterior at the decision. The difference in log lushness between full disclosure and the report is exactly

$$
\boxed{H_{\rm full}-H_{\rm report}=E D(Q).}
$$

Condition the difference on each received signal. Its true distribution of conditions is precisely the posterior. Average over signals. This counts the input entropy equally under both policies and uses no term for the words of the report.

Consequently $D(q)\ge0$ everywhere attainable suffices for full disclosure to win or tie. Strict inequality on all nontrivial mixtures makes any residual uncertainty costly. In the binary case draw the line joining whole production at the two fully disclosed endpoints. At any intermediate belief the vertical distance from the induced production up to this line is $D(q)$. One need not assume that the entire production curve is convex.

For the converse suppose $D(q)<0$. Choose a positive $\alpha$ small enough that $\alpha q_x\le p_x$ for all $x$. On input $x$ send a common message with probability $\alpha q_x/p_x$, otherwise reveal $x$. The common message has probability $\alpha$ and posterior $q$. All other messages reveal their conditions. The report wins by $-\alpha D(q)$. This construction requires a ticket implementing the indicated probabilities and enough labels. The ticket must be present and counted on both sides. With a restricted alphabet or fixed ticket law the isolated mixture may be unavailable. Then the exact test uses the attainable **distributions** of posteriors, as in [the finite reporting bound](Learning.md).

## 2. A positive theorem with conflicting interests

Let $X$ be zero or one. Divide a crew of $L$ units between the two routes. Write $a$ for the fraction sent to route 1. As in [the feedback experiment](Feedback.md), each ordered pair of units, including a unit paired with itself, can run a private trial when either member reaches the powered route. The fraction of pairs able to run is $1-(X-a)^2$.

At $q=P(X=1\mid\text{evidence})$ the expected private production per pair is

$$
1-q(1-q)-(a-q)^2.
$$

The recipient therefore chooses $a=q$ whenever that split can be made. Suppose other installations earn $b$ trials per pair times the fraction sent to route 1. They prefer more traffic there regardless of the condition. They can be arbitrarily productive. Yet $E a=E q=P(X=1)$, the same fraction as under full disclosure. On average they have gained no traffic. The exact advantage to full disclosure is

$$
\boxed{H_{\rm full}-H_{\rm report}=L^2 E[Q(1-Q)].}
$$

Each unresolved distinction costs its residual variance times the size of the apparatus. This holds even for selective reporting with private tickets. A known reversal of the words loses nothing. The result follows from the operational response and the linear use of traffic. Merely having accurate beliefs would not suffice for an indivisible dispatch.

## 3. Change only what the other installations can do

Give every ordered pair two external devices. A device of the first kind runs if the first member is on route 1. A device of the second kind runs if **either** member is there. Let $\lambda$ of the two devices be of the second kind, the rest of the first. External output per pair is

$$
(2-\lambda)a+\lambda(2a-a^2)=2a+\lambda a(1-a).
$$

All three designs have exactly the same external output at the two fully informed allocations. The recipient has the same objective, evidence and response. With feasible posterior splits the result becomes

$$
\boxed{H_{\rm full}-H_{\rm report}=(1-\lambda)L^2 E[Q(1-Q)].}
$$

| Devices triggered by either member | Result for any genuinely ambiguous report |
|---:|---|
| 0 | Full disclosure wins |
| 1 | Exact equality in history entropy |
| 2 | The ambiguous report wins |

The external devices now benefit from distributing the crew. That benefit can replace what the private devices lose. In the selective example $Q=8/9$ with probability $9/16$, otherwise zero. At $L=18$ the split is exact and the three differences are respectively $+18,0,-18$ bits per round. There is no spare checking device in this variation. Each comparison holds its apparatus fixed.

For the entire eight-ticket family a finite crew suffices. Every positive-probability posterior after learning a deterministic map has denominator at most 16. Taking $L$ divisible by every integer from 1 through 16 makes each allocation possible. The smaller 18-unit example covers the specified selective map. At arbitrary $L$, use the nearest available split. The exact difference per pair is then

$$
q(1-q)+(a-q)^2+2(q-a)-\lambda a(1-a).
$$

Rounding can change the sign. With one unit and the selective report the recipient chooses route 1 at $q=8/9$. Even the linear design loses to selective reporting by $1/16$ bit per round. The ability to divide the response matters.

## 4. From learning to the rate

The finite-crew result also covers the [Bayesian learner](Learning.md) facing any fixed deterministic programme of positive prior weight $w$ that responds to the public past and current condition and ticket. Inputs are fresh each round. The actual programme may change how it uses them. Use a crew that can implement every true posterior split. The learner acts on its current estimate and may initially be wrong.

At each public past there are only finitely many possible current reporting tables. On each message of positive probability the best informed allocation is unique. With a finite grid, some fixed $\epsilon>0$ of disagreement in report predictions is therefore required to change any such choice. More explicitly, for each table and message compare the unnormalised expected private outputs of the best action and each alternative. The minimum positive margin over this finite list stays positive. Changing a fraction $D_t$ of predictions alters either output by at most $L^2 D_t$, so half that minimum divided by $L^2$ suffices as $\epsilon$.

By the earlier proof $\sum_t E D_t\le\ln(1/w)$. The expected number of rounds with a different response is at most $\ln(1/w)/\epsilon$. Production varies by at most $3L^2$ per round. Thus the cumulative full-disclosure advantage differs from

$$
(1-\lambda)L^2\sum_{t=1}^n E[Q_t(1-Q_t)]
$$

by a bounded amount, where $Q_t$ is the **true** probability given the recipient's current evidence and the actual reporting rule on the visited history. A learner on the truthful path can also incur its own bounded initial cost. Full disclosure has the same expected informed production at every past, so this comparison never requires the two policies to generate identical pasts.

Positive average residual variance gives a strict rate advantage for the linear design and a strict rate disadvantage for the two devices triggered by either member. Zero average residual variance alone settles no finite difference. This proof uses repeated fresh opportunities with no carry-over in production capacity. If today's dispatch changes tomorrow's equipment or the recipient strategically influences tomorrow's reports, those consequences need their own comparison.
