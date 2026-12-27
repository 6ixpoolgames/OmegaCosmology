# Can the sender produce the means of concealment?

*Supplement to [What could the verifier have built?](Generativity.md)*

**Four temporarily private bits suffice to reverse the twenty-five-bit workshop result.** These bits come from work the crew did on the previous visit. The recipient knows the rule and optimises through the last dispatch, including the effect of today's visit on tomorrow's information.

## 1. A limit that survives feedback

Use fresh equipment each season. The fair binary condition $X$ is independent of the past. A correct deployment earns $W$ extra private trials. Route 1 earns $B$ further trials for a different party. An independent check before dispatch uses $C$ private trials. These are net outputs after charging for kits and alternative uses as in [the workshop](Generativity.md). Other parties run their equipment to capacity. The only effect on subsequent seasons is through information and decisions. Charge all fresh physical records once.

Let $M$ count incorrect dispatches, $V$ checks and $A_t$ the chosen route. Compare any sender and response with an understood truthful channel. Using report minus truth throughout this note,

$$
\Delta H_n=B\,E\sum_{t=1}^n(A_t-X_t)-W\,E M-C\,E V.
$$

The recipient can always check every season and dispatch correctly. A recipient who maximises its own expected total output under the actual reporting mechanism must therefore satisfy

$$
W\,E M+C\,E V\le nC.
$$

Each extra visit requires a mistake and some mistakes reduce visits. Hence

$$
\boxed{\frac{\Delta H_n}{n}\le C\left(\frac BW-1\right)_+.}
$$

This bound allows arbitrary feedback from earlier actions to later reports, including a sender who changes tactics. The independent fallback must remain available on every history, including histories reached by using it. The recipient must understand the environment well enough to secure that fallback in expectation. An uncertain learner need not achieve it against every particular sender. The inequality also fails as an argument if the wrong deployment changes future physical capacity beyond what $W,B,C$ already cover.

With $B=2W$ and a fixed check cost, the sender can at most earn the whole field $C$ extra bits per season, however large the workshops grow. The mistake frequency is at most $C/W$. Does the gain necessarily go to zero with that frequency?

## 2. One action changes tomorrow's evidence

Use $B=2W$. A high dispatch starts two external workshops. Their operators have immediate access to the fresh results of those trials. A fixed set of $m$ results reaches the sender before the next dispatch and reaches the recipient only after that dispatch. Everything else available from the prior season is public by then. Take $m\le W$, so there are enough actual trial results. This schedule is the same under truth. There is no extra random source. We can keep the original eight-way scheduling draw public or let the sender ignore it.

Let $s$ indicate whether the last crew took route 1. Initially $s=0$. Install the following known programme.

* At $s=0$, report truthfully.
* At $s=1$, always report high when $X=1$. When $X=0$, report high only if the private results fall in a fixed set of probability $r$. Otherwise report low.

In either case the current condition is revealed after dispatch. The delayed records can then be audited in full. Conditional on any public past with $s=1$, the hidden results are fresh independent fair bits from the last production run. They are independent of the next power condition. On the ambiguous high report the probability of power at site 1 is $1/(1+r)$.

Take $0<C<W/2$ and $0<r\le C/W$. The recipient could avoid creating new private records by sending the crew to site 0. It could also check and then choose either route. We must compare both with following the report.

## 3. Solve the recipient's entire decision

Let $U_j(s)$ be the largest expected private production, omitting the constant salvage baseline, with $j$ remaining seasons. Set $D_j=U_j(0)-U_j(1)$ and $D_0=0$. Following each report without checking gives

$$
D_j=\frac r2(W+D_{j-1}),\qquad
0\le D_j\le\frac{Wr}{2-r}.
$$

Indeed, starting from state 1 the extra chance of a wrong high dispatch is $r/2$. It costs $W$ now and changes the next state from 0 to 1 on precisely those events.

For induction suppose the bound holds with $j-1$ remaining. Knowing the condition makes correct dispatch optimal because $D_{j-1}<W$. Thus a check, if purchased, leads to correct dispatch. With a certain report, dispatch directly. On an ambiguous high report the advantage of direct high over direct low is

$$
W\frac{1-r}{1+r}-D_{j-1}>0
$$

since $r<1/2$. The gain available from learning the condition before paying for a check is

$$
\frac{r}{1+r}(W+D_{j-1})
\le\frac{2Wr}{(1+r)(2-r)}< C.
$$

The last inequality uses $Wr\le C$ and $(1+r)(2-r)>2$. Hence following the report is strictly optimal, proving the recurrence at the next horizon. The recipient has considered sacrificing today's output to deny the sender tomorrow's opportunity. That sacrifice costs too much.

## 4. The whole-field verdict

Let $z_t=P(A_t=1)$ and $z_0=0$. Then

$$
z_t=\tfrac12+\tfrac r2 z_{t-1},\qquad
\Delta H_n=\frac{Wr}{2}\sum_{t=1}^n z_{t-1},\qquad
\boxed{\lim_{n\to\infty}\frac{\Delta H_n}{n}
=\frac{Wr}{2(2-r)}>0.}
$$

On a wrong high the private installation loses $W$ and the others earn $2W$. No other production changes within that season. Later changes in the probability of this event enter through $z_t$. The first season ties and every longer finite comparison favours the selective rule.

In the seven-shift, seven-kit case $W=25,C=2$. After a high dispatch use four results from the external workshop and send the false high only if all four are zero. Then $r=1/16$ and the gain approaches **$25/62$ bit per season**. The earlier eight-ticket rule, using no extra evidence from previous visits, earned truth $9/8$ bits per season. Both programmes are available on an apparatus that gives the sender both the ticket and the delayed records. The eight-ticket upper bound only applies when those eight values exhaust the usable private distinctions.

For fixed positive integer $C$ and growing integer $W$ take $m=W$ and $r=2^{-W}\lfloor 2^W C/W\rfloor$. Then $Wr\to C$ and the limiting extra production per season approaches $C/4$. Even the first $m=\lceil\log_2(W/C)\rceil$ bits suffice to keep a positive lower bound by requiring all zeroes. That choice gives $C/2<Wr\le C$. An implementation must make these records available and perform this test within the reporting deadline. In the finite example it is a fixed test of four bits. A growing family requires growing facilities or time on both sides.

The comparison is between installed reporting rules. It supplies no guarantee that unconstrained senders will honour an announced rule. The recipient is correctly calibrated. An openly described coarse recommendation with the same physical consequences would achieve the same gain. The result identifies the value of information withheld until after commitment under conflicting local aims. It assigns no independent value to producing a false belief.

**The two limits can coexist.** As production grows the frequency of wrong decisions can go to zero while the amount at stake on each grows. Cheap verification bounds the extra output that selective reporting can induce. A growing supply of privately available distinctions can keep that output positive.
