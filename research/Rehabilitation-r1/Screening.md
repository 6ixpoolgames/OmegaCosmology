# What does a clean probation record establish?

*Companion to [the rehabilitation study](Rehabilitation.md)*

**Increasing the chance of reinstatement can make a successful test less informative.** In this example a partner will sometimes work with a returning operator. Guaranteeing eligibility after a clean test makes imitation attractive enough to wipe out the partner's expected gain. Limiting eligibility can make the test worth running.

## 1. One record, two possible responses

Start after a proved diversion of work. The old offence and everything publicly known about it are the same in every comparison. A private opportunity to divert remains. Conditional on the starting record, the operator is equally likely to have low or high capacity to use diverted equipment. The operator knows which. The type remains fixed through a probation job and a later live job. The earlier record does not reveal it.

The operator cares about how many of its own experiments it can complete. These are its available positions on each job.

| Job | Do the assigned work | Divert, low type | Divert, high type |
|---|---:|---:|---:|
| Probation | 8 | 2 | 12 |
| Live | 4 | 2 | 8 |

Twelve trial positions are already scheduled on the first shift and eight on the second. The operator can redirect the indicated number to its own experiments. Unclaimed positions serve unrelated work, including when the operator is excluded. All twenty trials run either way. The extra output for the operator is a transfer.

* Running and checking the probation job displaces one other trial. Diversion there interrupts a small installation, costing another $d$ trials. Start with $d=1$. The result of the check is public. Failure carries no automatic exclusion.
* After the test an independent ticket opens eligibility with probability $u$, whatever the result. Even with eligibility the prospective partner can refuse. The partner can run 24 private trials alone. Connecting commits its equipment and enables 36 trials if served, zero if the operator diverts. The operator acts after the partner commits. There is no second live job.

The institution sets the rule before probation. Without a test it can exclude the operator or allow the partner to decide directly. The payoffs and odds are common knowledge. There is no earlier signal of type available to the partner and no binding promise of later service. Both types can decline the programme for zero positions and strictly prefer taking the probation job when offered.

Use a uniform three-way eligibility ticket, a private fair bit for the operator and a private four-way ticket for the partner. All are independent of each other and the type. Generate and retain the same inputs in every arrangement, including the unused ones. Neither party sees the eligibility draw before the probation decision. The partner sees the test result and eligibility before deciding, never the operator's private bit. These finite tickets suffice for all the choices below. The type and inputs are counted once. All completed trials are fresh independent fair results. Actions and the check record add no further draws.

## 2. Solve the test with imitation

On the live job the low type serves and the high type diverts. Without probation the partner expects $36/2=18$ trials by connecting and declines. This gives the same production as exclusion.

The low type strictly prefers a clean test. Even if failure guaranteed it the live job it could earn only $2+4<8$. The high type cannot always imitate in equilibrium. If both types always passed, passing would reveal nothing and the partner would decline. The high type could then gain four by diverting immediately. Thus some failures occur, every failure identifies the high type, and the partner declines after failure by choice.

The high type can take twelve now and fail, or take eight and keep a chance of earning eight more. Write $p$ for the probability of actually getting the live job after a pass, including both eligibility and the partner's decision. Write $x$ for the probability the high type imitates the low one. Then

$$
\begin{aligned}
\text{High type prefers imitation} &\iff 8+8p>12 \iff p>1/2,\\
\text{Partner prefers connection after a pass} &\iff \frac{36}{1+x}>24 \iff x<1/2.
\end{aligned}
$$

The second line follows because the low type always passes and the high type passes with probability $x$. The ticket carries no further evidence about type.

**If $0<u<1/2$**, even certain acceptance by the partner gives too little reason to imitate. Thus $x=0$. Every pass identifies the low type and the partner connects whenever permitted, so $p=u$.

**If $u>1/2$**, any $x<1/2$ would make the partner always accept when permitted, giving $p=u>1/2$ and inducing certain imitation. Any $x>1/2$ would produce refusal and no imitation. The only equilibrium frequencies are therefore

$$
x=1/2,\qquad p=1/2.
$$

The high type can imitate on one private bit value. After a pass the partner connects on three out of four private ticket values at $u=2/3$, or two out of four at $u=1$. Both parties are indifferent at the stated frequencies. A quarter of all operators divert on probation and an eighth divert on the live job. All those who divert on the live job passed the test.

If an exact half-opening were added to the menu, $p=1/2$ and any feasible $0\le x\le1/2$ could be sustained. Perfect separation there relies on the high type declining to imitate at indifference.

## 3. The whole record

Relative to exclusion, the low type's live job gains twelve trials, the high type's loses twenty-four. A high type failing probation costs $d$ more. The full difference in bits is

$$
\Delta H=6p(1-2x)-1-\tfrac d2(1-x).
$$

At $d=1$ the available choices give the following results. Live reoffence is measured per original case, including those never reinstated.

| Rule | Probability of live work | Live reoffence | Whole gain in bits |
|---|---:|---:|---:|
| Exclusion or direct offer | 0 | 0 | 0 |
| Test, never eligible | 0 | 0 | $-3/2$ |
| Test, one ticket in three | $1/6$ | 0 | $+1/2$ |
| Test, two tickets in three | $3/8$ | $1/8$ | $-5/4$ |
| Test, always eligible | $3/8$ | $1/8$ | $-5/4$ |

The one-in-three rule wins even though half the probation jobs end in a real diversion. When eligibility is certain after a pass, fewer operators divert on probation. Some have simply moved the diversion to the larger installation.

Two changes expose the limits.

* **Raise the cost of a failed test.** The one-in-three gain is $1-d/2$. At $d=4$ it loses one bit. The higher eligibility settings lose $1+d/4$ each. Exclusion or a direct offer now beats every test on this menu.
* **Reveal the scheduling ticket before the test.** With one open value in three, the open cases now play the always-eligible game. Closed cases offer no future job. At $d=1$ testing everybody gives $(-5/4)/3+(2/3)(-3/2)=-17/12$ bits. Even skipping the closed tests gives $-5/12$. The draw is identical. What changed is whether the operator can use it when deciding to imitate.

## 4. When can a clean test strictly separate the types?

Keep equal prior odds and the same incentives for the low type. Let the high type give up $g>0$ trials by passing instead of diverting on probation, with $v>g$ to gain by diverting on a live job. Let the partner earn $W$ on success and $O$ outside, with $O<W<2O$. Checking costs $C$ and a probation diversion still costs $d$.

For strict separation the partner must accept every eligible pass and the high type must prefer the immediate gain, so $uv<g$. The whole gain under separation is $u(W-O)/2-C-d/2$. Thus strict separation and a positive whole gain are possible together exactly when the available schedule contains a probability satisfying

$$
\boxed{\frac{2C+d}{W-O}<u<\frac gv.}
$$

Too few openings cannot pay for the test. Too many make passing worth imitating. In the example the interval is $(1/4,1/2)$.

This is a result about learning whom to rely on. No operator's underlying incentives on the live job have improved. The separation depends on the size of the temptation during probation, the value of the later job and the timing of the evidence. It gives no general reason to restrict reinstatement when the work itself, the ability to divert or the operator's future stake can change.

[Verification](verify.py) · [Results](checks.txt)
