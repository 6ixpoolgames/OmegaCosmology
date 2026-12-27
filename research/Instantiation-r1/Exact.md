# Can cheaper copies make the original more useful?

*Companion to [the cost of instantiation](Instantiation.md).*

**Yes, even when a new instance is a perfect substitute.** Cheap copies can make a team worth assembling. The incumbent then supplies one of its members. Once the team is worth assembling even without the incumbent, keeping that member saves exactly one launch.

## 1. One present, one decision

Fix a physical starting situation and a horizon. There is one incumbent, an accessible template that survives either decision, and room for at most $K\ge1$ active instances **including** the incumbent. Retaining the incumbent costs $r$ and launching each new instance costs $c$. Both arms can launch. The costs are nonnegative whole-history bits of alternative work displaced. Assume that work is actually available at these linear prices, with enough stock for the comparisons. Count all other costs and consequences in the production calculation.

The team size is chosen before further informative draws. Conditional on the current information, let $\Delta_k$ be the best gross gain over the best zero-instance plan from having $k$ instances available, before charging $r$ or $c$. Thus $\Delta_0=0$. Optimise over all subsequent uses, including leaving capacity idle, using other equipment and reorganising the work. All members are interchangeable for this calculation. In particular a replacement can reach the same position on time with the same useful records and relationships. There is no extra entropy from selecting a team size. An independent scheduling draw recorded under every policy can only average the conditional returns.

Write $[x]_+=\max(0,x)$. Define

$$
A(c)=\max_{1\le k\le K}\{\Delta_k-(k-1)c\}.
$$

Keeping earns $A(c)-r$ above the common baseline. Without the incumbent the best positive team of any size costs exactly one more launch, and the empty team remains available. Thus the best return without the incumbent is $[A(c)-c]_+$. The largest maintenance cost worth paying, allowing indifference, is

$$
\boxed{D(c)=A(c)-[A(c)-c]_+=\min\{c,A(c)\}.}
$$

This already prices the strongest alternative. The team chosen after losing the incumbent can be entirely different. In particular **the gross advantage can never exceed one launch cost**.

## 2. The exact peak

Put $p_*=\max_{1\le k\le K}\Delta_k/k$, the highest average gain per member. A team is worth launching from scratch precisely when $c\le p_*$. Therefore

$$
D(c)=
\begin{cases}
c & c\le p_*,\\
A(c)& c\ge p_*.
\end{cases}
$$

The two values agree at $p_*$. Every line in $A$ is nonincreasing, and at sufficiently high prices only the single member need be considered. Consequently the peak of $D$ is $p_*$. Lowering the launch price raises the case for retention somewhere exactly when $p_*>\Delta_1$, provided the price range spans the relevant region.

Retention wins strictly when $D(c)>r$. If $\Delta_1>r$, this means $c>r$. Otherwise the exact interval is

$$
\boxed{r<c<\max_{2\le k\le K}\frac{\Delta_k-r}{k-1}.}
$$

It is empty when $K=1$ or the upper endpoint is at most $r$. Somewhere on the full price range strict retention is possible exactly when $p_*>r$.

## 3. Where the team gain can come from

There are three separated ports. Each receives an independent fair bit after assignment. A port needs a local operator to report in time. Each operator can serve one port. A gate opens for 24 fresh independent fair trials if its one submitted answer is the parity of the three bits. The three input records survive in every case, with no other timely route to the gate.

Three operators can answer exactly. Any uncovered port leaves a fair bit independent of every available report. No prediction, shared strategy or extra processing of the other two bits can beat a half chance. Even the empty team can guess. Thus the baseline is 12 and $(\Delta_1,\Delta_2,\Delta_3)=(0,0,12)$. The task rewards a working connection. It assigns no special output to the incumbent.

At $r=2$ retention wins exactly for **$2<c<5$**. At $c=6$ the incumbent adds nothing. At $c=4$ the incumbent saves four bits. At $c=1$ the same saving has fallen to one. A cheaper relay able to serve the ports would have to enter the competing plans. The example establishes complementarity of the required functions.

## 4. When the number of crossings changes

Now choose whether to retain **before** learning the task, but allow both sides to launch **after** learning it. With a common task draw $s$, the gross advantage is $\mathbb E_s[D_s(c)]$. It is still at most $c$. Its peak need no longer be unique.

Use two ports. Let the gate supply $2B$ trials, with $B=16$ three quarters of the time and $B=48$ otherwise. The uncovered baseline is $B$ in each case, giving $D_B(c)=\min(c,[B-c]_+)$. The average advantage at prices 8, 16 and 24 is respectively 8, 4 and 6. At $r=5$ the two strict retention intervals are

$$
5<c<14\qquad\text{and}\qquad20<c<28.
$$

There can be arbitrarily many. For $j=1,\dots,J$ use $B_j=2\cdot4^j$ with probabilities $C/4^j$, where $C$ normalises the sum. At $c=4^j$ the contribution of task $j$ alone is $C$. At $c=2\cdot4^j$ only higher tasks contribute, giving at most $2C/3$ by summing their probabilities. A maintenance cost strictly between those levels separates at least $J$ intervals.

## 5. The last template

If losing the incumbent removes the only route to making any instances, the best return in that arm is the empty-team baseline. The corresponding gross gain from retention becomes $A(c)$ and can stay positive even at zero launch cost. This requires a real loss of access. Include a timely copy made before removal whenever the apparatus permits it. None of these functional comparisons establishes personal continuity or the ethical price of ending an individual life.
