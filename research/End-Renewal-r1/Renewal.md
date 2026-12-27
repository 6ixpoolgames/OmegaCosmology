# Can pursuing different ends produce the information that makes them productive?

*Gradient Ethics · [Research programme](../Withdrawal-r1/Programme.md) · [Compulsory work](../Compulsion-r1/Compulsion.md)*

**Yes. Two workshops can start with no information about a hidden feature of their equipment, choose every new project blindly and end up carrying useful knowledge in the relationship between their projects. Neither project on its own carries any of that knowledge.** What keeps it current is the return of projects that work together and the possibility of changing them separately when they fail.

A single institution can do even better by coordinating the changes. The strongest necessity we obtain is a rate at which the operative ends must be able to change relative to one another. The same proof gives a minimum rate at which their relationship to the world must be renewed.

## 1. Where the information comes from

The [previous study](../Compulsion-r1/Compulsion.md) began with a project that usually suited the available drive. Here the fit has to develop. [Selective return](Returns.md) can make the project reflect the world. [Manufacturing tools](Tools.md) can make the world reflect the project. Two workshops reveal a different effect. The knowledge can belong to a combination of projects that each look uninformative in isolation.

Two workshops each pursue one of two products, $L_1,L_2\in\{0,1\}$. Both products work and use the same resources. The installed choice governs which product is finished, repaired and continued when the means change. For instance, if a switch $s_i$ exchanges the two finishing routes, the workshop uses route $L_i\oplus s_i$ to keep producing $L_i$. Here $\oplus$ means addition modulo two.

Each product line also engages a particular shaft. Both products are committed before the two shafts turn in independent fair directions $X_0,X_1$, freshly set each round. The first workshop engages shaft $L_1$. The second engages shaft $L_2\oplus R$, because its two supply couplings can be straight or crossed. The hidden configuration $R$ begins as a fair bit independent of both project choices. Between rounds it changes with probability $\delta$ independently of everything else, where $0<\delta<1/2$.

Pursuing the two projects leaves direction marks

$$
Y_1=X_{L_1},\qquad Y_2=X_{L_2\oplus R}.
$$

The workshops get one engagement each. A shaft cannot be inspected separately before commitment. The marks show direction but carry no shaft identifier. An additional readout or the ability to visit both shafts while pursuing the same product would change the experiment.

A third machine must couple the two shafts. It has to install a straight connection if they turn alike and a reversing connection if they turn differently. It needs the bit $T=X_0\oplus X_1$. A fit releases eight independent fair trials before the equipment moves on. A failed coupling releases none. Use $Z=Y_1\oplus Y_2$ for the connection.

* With two different shafts engaged, the marks determine $T$ exactly.
* With the same shaft engaged twice, the other direction is fresh and unseen. Any decision, even using the whole available past, succeeds with probability one half. The proposed rule chooses straight.

This is why the projects matter to production elsewhere. They determine what can be learned before a deadline. There is no reward for choosing different products. When the supply couplings cross, **choosing the same product** gives the two different observations.

### What is counted

Use the same present, shaft supply, initial configuration, disturbances, replacement proposals, route changes and record slots in every comparison. Both workshops always work. A successful coupling supplies the power to latch both current project specifications for the next round. If it fails, the latches release. Each workshop then adopts its own next proposal, a fair bit independent of the apparatus, the past and the other workshop. No one is told which product to try. No one chooses a project for its diagnostic value.

The proposals are recorded in all arms, including when unused. Histories include the physical sources even when the controllers cannot read them. Conditional on those common records, the commands, marks, choices and latch states are determined. A working coupling adds eight independent records. The entropy chain rule therefore makes the **expected number of released trials** the difference in whole-history log lushness above the common background. All other production, including that of the two workshops, is held equal. The latch uses the engagement stroke, with no reduction to the eight trials in this apparatus. Different costs must be charged in a physical application.

## 2. The information develops from zero

Write $C_t=1$ when both products engage the same shaft in round $t$, and $c_t=\Pr(C_t=1)$. Initially $c_1=1/2$. The expected whole increment is

$$
H_t=8(1-c_t/2).
$$

When the projects reach different shafts, the machine always operates and both projects return. When they reach the same shaft, half the couplings still work. On the other half both workshops draw again. Exactly half of those draws change the relative choice. Thus before the supply coupling can change, a fraction $3/4$ of the coincidences remain. After the independent change,

$$
c_{t+1}=\delta+(1-2\delta)\frac34c_t,\qquad
\boxed{c_\infty=\frac{4\delta}{1+6\delta}.}
$$

The advantage over the initial six bits is strict for every $0<\delta<1/2$. For illustration choose $\delta=1/34$ so that the limiting fit rate can be compared with [Study 11](../Compulsion-r1/Compulsion.md). Then

$$
c_t=\frac1{10}+\frac25\left(\frac{12}{17}\right)^{t-1},\qquad
H_t=\frac{38}{5}-\frac85\left(\frac{12}{17}\right)^{t-1}.
$$

The coupling succeeds **75% initially and 95% in the limit**. Even a return rule that is never told which shaft was touched develops an advantage of 1.6 bits per round. Over $N$ rounds the exact gain over six per round is

$$
\frac85\left[N-\frac{17}{5}\left(1-(12/17)^N\right)\right].
$$

The initial equality costs a finite offset. For every $N>1$ the total gain is positive. A continuing supply of fresh rounds is required for a continuing rate.

### What the ends know

The two projects engage different shafts exactly when $1\oplus L_1\oplus L_2=R$. So their relative choice estimates the unknown configuration with error $c_t$. In the independent replacement process, exchanging both product labels leaves the law unchanged for either configuration. Each workshop's end alone stays fair even given $R$. Flipping $R$ and the second product together preserves the law as well. Consequently, in bits,

$$
I(R_t;L_{1,t})=I(R_t;L_{2,t})=0,\qquad
\boxed{I(R_t;L_{1,t},L_{2,t})=1-h(c_t),}
$$

where $h(x)=-x\log_2 x-(1-x)\log_2(1-x)$ is binary entropy with zero terms taken by continuity. The joint information grows from zero to **0.531004 bits**. Even the unconditional distribution of the two ends stays uniform over the four pairs. Taking a census of the ends alone would miss the entire change.

The pair still knows nothing in advance about the fresh directions or their parity. What it has acquired is the ability to obtain better evidence about them. The information that the current marks supply about $T$ on their own is $h((1-c_t)/2)-h(c_t)/2$. It rises from 0.311278 to 0.758277 bits. The first number follows because an unequal pair of marks certifies a reversing connection. Equal marks can be a repeated reading.

## 3. Is independent revision doing the work?

Let $q$ be the probability that the relative project choice changes after a failed coupling. Leave it fixed on success. For a constant $q$,

$$
c_{t+1}=\delta+(1-2\delta)(1-q/2)c_t,\qquad
c_\infty=\frac{\delta}{2\delta+(1-2\delta)q/2}.
$$

| Response to failure | $q$ | Limiting whole bits at $\delta=1/34$ |
|---|---:|---:|
| Retain both projects or flip both together | 0 | 6 |
| Each follows the same fair instruction to stay or change | 0 | 6 |
| Each independently decides whether to change with probability one half | 1/2 | 7.6 |
| Select one workshop at random to change and leave the other alone | 1 | $70/9$ |

In the last three rows each workshop individually has exactly a one-half chance of changing after failure. Only the dependence between their decisions changes. All lottery records can be supplied to every design. The best response requires no new observation. It requires a way to make one project change while the other continues.

**A stronger control.** Let an independent second copy of the shaft process supply the latch feedback while the real machine supplies the trials. Give both comparisons the same extra test equipment and records. The entire process of project choices and tenures has the same distribution. Its relationship to the productive equipment vanishes. The target machine now earns six bits per round. The source of the gain was the connection from actual production to the next pair of commitments.

## 4. The strongest common controller

Allow a common controller to choose all projects, retain every earlier available observation and decide the connection in any way. It can compel every action. It knows how the apparatus works. It cannot read a hidden shaft identifier or current coupling by another route.

After the trial it knows $T$ from the connection it chose and whether that connection fitted. When $T=1$ the shafts turned differently, so the marks reveal whether the two workshops engaged the same shaft. Together with the projects this identifies $R$ exactly. When $T=0$ the marks are equal and fair under either configuration. No information about $R$ arrives that round, regardless of the projects.

Thus the timing of the informative observations is independent of every policy. Between observations the most recent known configuration remains the best prediction because $\delta<1/2$. Before the first such observation both predictions tie. A controller that always covers both shafts under its best prediction minimises the chance of missing a shaft in every round. With the stated connection rule this means **change exactly one project after failure and neither after success**. When the two shaft directions differ this corrects every bad estimate. Otherwise it preserves the previous best estimate. No sacrifice of present output can accelerate learning.

The last row of the table is therefore the optimum even against policies using the full history. The controller can fix one workshop's project forever and change the other as needed. It can also commission two local controllers to do exactly the same work.

## 5. What has to survive?

[The renewal bounds](Balance.md) apply to any controller on this apparatus. To sustain at least 7.6 bits per round, it must change the relative project choice at least once per 40 rounds on average. The operative pair must also acquire at least 0.08468 bits of net information per round about the changing equipment to replace what the subsequent drift destroys. The independent replacement rule attains both bounds.

There are three distinct results. The environment supplies fresh distinctions. Pursuing the projects determines which distinctions can affect subsequent action. Returning successful combinations and reopening failed ones builds a predictive relationship without installing a correct answer in the agents. The mechanism needs persistence in the external conditions, a physical path from success to continuation, and a way for projects to change relative to one another.

This derives an instrumental advantage for maintaining that capacity under compulsory work. It leaves open the indispensability of independent **valuers**. The common controller achieves the optimum by preserving the relevant capacity within one organisation. It can interpret both operative projects as means to a single higher end. A purpose-independent sensor with timely access to both shafts would also change the result. These alternatives matter to any claim about the ethical sufficiency of the whole-field ranking.

[Single-workshop filter](Returns.md) · [Information and revision rates](Balance.md) · [What has to survive replacement?](Replacement.md) · [Checks](checks.txt) · [Source](verify.py)
