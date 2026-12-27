# When must a decision remain open to correction?

*Omega Cosmology · research note 51 · 15 December 2026 · Books II and III*

**A seed bank can promise to hand over the facility whatever the trial finds and still give the trial almost complete control of the next century.** The promise determines who eventually gets the land. The date of transfer determines who gets to use it.

Follow the work. When an early report distinguishes two lasting uses of the same facility, and either use can be better, a bank that comes close to maximising long-run lushness can be forced to put almost all the remaining work under the operator favoured by the report. Even a fallible report. There is an exact price for insulating the final award as well. It depends on the cost of waiting.

The same mechanism can teach other banks to keep a hearing open. In two installations every harvest, hearing, handover and act of teaching can agree for all time. In one, teaching the hearing rule increases lushness. In the other, it reduces it. The difference is visible on an idle wire.

## What was already there

Gradient Ethics, §§11.2 and 13.4, pp. 21 and 24 already argued for corrigibility as a structural requirement of long-horizon stability under uncertainty. v4.2B §§19.6–19.8 separated a comparison, the evidence available to a participant and the authority to act. It left a specific task. Proposition A.13.3 priced correction using stipulated gains and harms. Can the continuation itself supply those numbers?

Here is one case where it can. This is the succession experiment using the breeding programme, the [workshop control](../After-fifty-notes/Workshop.md) and the [physical decision rule](../Geometry-of-Revision-r1/Geometry_of_revision.md). We grant Book I's measure throughout. All comparisons use the complete joint record of a specified finite stochastic world. Scores are differences of log breadth $H$ in bits, so a difference of $v$ multiplies effective breadth $2^H$ by $2^v$. Different apparatuses are controls. Every ranking is between policies available from the same preparation.

## 1. The hand

A bank has one facility for $T=12$ seasons. The incumbent runs it while a challenge is pending. The bank settles once, after $\tau$ seasons, $0\le \tau<T$. It either confirms the incumbent ($A=0$) or transfers the facility to a successor ($A=1$). A transfer dissolves the incumbent office. Confirmation closes the rival's route for this term. Doing nothing through the last permissible date defaults to confirmation. No appeal is possible after settlement.

An inaccessible physical flag $Z$ selects the operator whose equipment fits the local conditions. It is drawn fairly after the common preparation. Another independent recorded bit $E$ has error probability $1-r$, with $r=0.9$. A trial kept alive for $d=2$ seasons delivers $s=Z\oplus E$ to the bank. The inputs exist outside the office either way. Copying their consequence into the office settles no additional question for the whole world. It changes which interventions the office can make. There is no earlier signal of the fit.

### What a season produces

Three sites each receive an independent fair binary instruction $W_i$ recorded upstream. Each carries out one job and returns the actual route $Y_i$. With the wrong equipment all three follow instructions. A match commissions a root and its left child. The root commissions its right child if its own route is 1. At a commissioned site a fair independent bit $D_i$ changes the route to $W_i\oplus D_i$. Other sites copy $W_i$.

Two installations differ in how the bits are supplied.

| Installation | If no site is commissioned | If the operator fits | Extra joint bits per match $g$ |
|---|---:|---:|---:|
| Draw only on use | 3 | 5.5 | 2.5 |
| All three draws recorded in advance each season | 6 | 6 | 0 |

Entries count instructions, source records and routes together. In the first installation the root and left child each settle a fresh binary question. Half the time the right child does too. Given instructions and routes, the used source bits are recoverable. Counting them again would double count. In the second installation every draw occurs even on an idle path. The operator can put those bits to work. That use adds no joint entropy here.

All eight receipt triples have probability $1/8$ on either fit in both installations. A bank can observe its own receipts as they arrive. Instructions, the sources themselves, fit certificates and final harvest accounts are inaccessible to it until settlement is irreversible. Even a later audit of instructions, commissioned sites, used draws and routes has the same law in the two installations at each fit. A source check confined to operating machinery misses the difference.

### What keeping a challenge alive costs

Alongside the workshops, each of the $T-1$ possible waiting seasons has one reserve job. One more job is reserved for transfer. An unused job makes a fresh fair routing decision. A job put to maintaining the trial, keeping both claims executable, enforcing a delay or carrying out a transfer follows a prescribed route. This costs $k=1$ bit per pending season, including delay after the report, and $c=1$ once on actual transfer. A failed transfer consumes the job too. No additional continuing police, restoration, salvage, private random tapes or unmodelled income exist in this circuit. The same offices, reserve slots and deadline are available to all policies. Larger integer costs can be made with more slots. More generally a slot can have a biased source of specified entropy.

There are two menus. In one, the bank has deterministic switches. In the other, a physical switch can make a fresh recorded choice at any permitted decision, with adjustable probabilities. Its outcomes are confirm, transfer and, where possible, continue. A sequence of such outcomes is completely described by $(\tau,A)$. The installation has no other switch that can be run for spare noise. A probability assigned by an analyst to a list of policies earns nothing.

## 2. The complete comparison

The number of seasons under matching equipment is

$$
M=\tau\,\mathbf{1}_{Z=0}+(T-\tau)\mathbf{1}_{A=Z}.
$$

Call immediate confirmation $K$. It has $\mathbb E M=T/2$. Subtract its complete entropy, including the external sources, unused reserve jobs, instructions and any permanently running source bank. In either installation the advantage of a policy satisfies

$$
V_\pi \ \le\ H(\tau,A\mid s)+
\mathbb E\left[g(M-T/2)-k\tau-cA\right]. \tag{1}
$$

For the proof, expand the joint record in causal order after conditioning on the external flags. Each workshop contributes its fresh conditional entropy. Each used reserve job removes the corresponding source. At a decision the entropy conditional on the full preceding record is at most that conditional on earlier decisions and $s$ alone. Sum these latter entropies over the decision tree. The resulting sum is $H(\tau,A\mid s)$, including the early paths on which the office never sees $s$. Their law must be the same for both reports. Using earlier receipts as a randomiser cannot add the same bit twice.

The bound is attained for any feasible law of the pair by setting successive fresh switches to its conditional probabilities. No report-dependent early move is allowed. For deterministic schedules using only the trial there is no switch entropy. Deterministic dependence on earlier receipts gives at most a mixture of such schedules in the production term and no fresh switch entropy. Receipts carry no information about $Z$ here.

Write $\lambda=(2r-1)g$. Given report 1, transfer at $t$ instead of confirmation at $t$ gains $\lambda(T-t)-c$ in expected production. Report 0 changes that expression to $-\lambda(T-t)-c$. These are consequences of the circuits and the posterior probabilities of fit. The reference production for confirmation conditional on the signal can differ between the two signals. It cancels on averaging.

### A decision can be right and the handover disastrous

With production on use, transferring immediately if the rival fits gains $2.5(12)-1=29$ bits relative to retaining. If the incumbent fits, the very same transfer loses 31. Before the hidden draw is revealed, immediate unconditional transfer loses one expected bit. None of those conditional advantages is a policy with free access to $Z$.

Let $R$ wait to $d$ and follow the report. Then

$$
V_R=\frac{\lambda(T-d)}{2}-kd-\frac c2.
$$

Here $R$ produces ten matching seasons on average against six for $K$. It gains **7.5 bits** with fresh production and loses **2.5 bits** with the always-running sources. If the incumbent fits and a false report sends it out, the loss relative to $K$ is $2+1+25=28$ bits. The policy was assessed before that draw.

For $r\ge 1/2$ and nonnegative costs the maximum over all deterministic schedules is $\max(0,V_R)$. Before the report there is no reason to delay a final decision that ignores it. After a negative report confirmation is best. After a positive report an advantageous transfer is best immediately. If transfer never pays, close at the beginning. For the numerical hand there are $2d+[2(T-d)]^2=404$ pure schedules, including all post-report delays. The break-even accuracy for $R$ against $K$ is $1/2+(kd+c/2)/(g(T-d))=0.60$ when $g=2.5$.

## 3. How late can the hearing be bought?

For a recorded choice among distinct outcomes with continuation gains $v_i$, the best value of $H(p)+\sum_i p_i v_i$ is $\log_2\sum_i 2^{v_i}$. The difference from this maximum is the relative entropy of $p$ from the law proportional to $2^{v_i}$. This identity applies to a real choice whose record survives. It gives the probabilities implemented by the adjustable switches.

Write $f(x)=\log_2(1+2^x)$. Compare two fixed arrangements. One settles immediately with the best blind award lottery. The other always waits and settles at $d$ with the best lottery conditional on the trial. The advantage of the second is

$$
D_d(\lambda)=
\tfrac12\left[f(\lambda(T-d)-c)+f(-\lambda(T-d)-c)\right]-kd-f(-c). \tag{2}
$$

The immediate lottery itself gains $f(-c)$ over $K$. With $g=2.5$, the accuracy required at $d=2$ rises to **0.622373**. This is a threshold for the stated symmetric report family. The left side increases strictly in $\lambda>0$ and falls as the hearing moves later for $k>0$.

| Required waiting time | 1 | 2 | 5 | 6 | 10 |
|---|---:|---:|---:|---:|---:|
| Hearing advantage in bits | 8.915 | 6.915 | 0.915 | −1.085 | −8.978 |

Five seasons is the last profitable compulsory wait. This deadline answers a question about committing to a hearing. A bank able to choose *when* to close with a recorded switch faces a different comparison.

## 4. The strongest incumbent defence

Allow any feasible award date, randomisation and use of the report. Give the incumbent the right to vary its schedule in response to criticism. Ask how much is lost if the evidence can never change the **probability of the final transfer**.

Write $+$ for report 1 and $-$ for report 0. Define

$$
\rho=P(A=1\mid s=1)-P(A=1\mid s=0).
$$

This is also the difference between setting the report wire high and setting it low when reached, with early closures left in the population. The equality holds because there is no other informative input and no selective arrival correlated with $s$. An intervention on the wire affects decisions. It leaves the equipment fit unchanged.

Define four sums over feasible settlements,

$$
\begin{aligned}
U&=(1+2^{-c})\sum_{t=0}^{d-1}2^{-kt},&
J&=\sum_{t=d}^{T-1}2^{-kt},\\
B_\pm&=\sum_{t=d}^{T-1}2^{-kt-c\ \pm\ \lambda(T-t)},&
Q&=\sqrt{(J+B_+)(J+B_-)}.
\end{aligned}
$$

The unrestricted and restricted maxima are exact,

$$
V^\star=\log_2(U+Q),\qquad
V_{\rho=0}=\log_2\!\left(U+J+\sqrt{B_+B_-}\right). \tag{3}
$$

**Proof.** Early awards cannot depend on $s$. Their aggregate weight is $U$. Conditional on waiting for the report, the two optimal continuation values are $\log_2(J+B_+)$ and $\log_2(J+B_-)$. Each report has probability one half, so exponentiating the average gives $Q$. The first decision allocates mass to the early outcomes and to reaching the trial. The trial is reached with probability $Q/(U+Q)$. Conditional on reaching it, the chance of transfer is $B_s/(J+B_s)$.

Now require $\rho=0$. Whenever the report is reached, the common conditional probability of transfer must be some $x$. At fixed $x$ optimise the dates separately for each report and each award. The conditional gain after grouping the dates is

$$
h_2(x)+(1-x)\log_2 J+x\log_2\sqrt{B_+B_-},
$$

where $h_2$ is binary entropy. Optimise $x$, then optimise the early decision as before. This gives the second expression. Subtraction gives $Q^2-(J+\sqrt{B_+B_-})^2=J(\sqrt{B_+}-\sqrt{B_-})^2$. The price is strictly positive whenever both awards remain possible and the report discriminates between their returns. $\square$

| Feasible restriction | Maximum gain over $K$ | Loss from the full optimum |
|---|---:|---:|
| Blind at every date, including date selection | 1.584610 | 6.523003 |
| Timing can react, final transfer probability cannot | 2.812211 | **5.295402** |
| $\rho\le 0.5$ | 6.024665 | 2.082948 |
| $\rho\le 0.9$ | 7.893731 | 0.213882 |
| All decisions available | 8.107613 | 0 |

The blind value is $\log_2[(1+2^{-c})\sum_{t=0}^{T-1}2^{-kt}]$. With full choice the bank reaches the trial with probability 0.991843 and achieves $\rho=0.991597$. The final operator fits with probability $1/2+(r-1/2)\rho=0.896639$. Almost complete responsiveness to evidence coexists with frequent mistakes.

For any cap $0\le u\le1$ the calculation is one dimensional. Replace $B_\pm$ by $B_\pm 2^{\mp\eta}$ in $V^\star$ and call the result $V(\eta)$. This maximises $V_\pi-\eta\rho/2$. Thus $V(\eta)+\eta u/2$ bounds the capped value for $\eta\ge0$. If the cap binds, increase $\eta$ from zero until the maximising rule has response $u$. At $\eta=\tfrac12\log_2(B_+/B_-)$ the response reaches zero. Continuity and attainment give equality at the required cap.

An arbitrarily late but viable trial can have a strictly positive **incremental** value here. Relative to the blind timing menu, the option to use $s$ strictly improves the late subproblem at a date assigned positive probability. Often the bank will close before that date. A compulsory delay charges the entire population. That is why (2) has a deadline while (3) can still use a late trial.

## 5. Which evidence changes the sign?

Seeing the better operator and seeing the source of the better operator's work are distinct experiments. A perfect forecaster of receipts gets all eight probabilities right in both installations. Even giving it every audit confined to used draws cannot tell it which installation it is in. The first two sections give a pair of opposite signs with the same observations. No function of those observations can always return the right sign.

Fit a diagnostic to an idle source. Both installations have a common supply latch governing all sites. A separate idle location has a record of whether its source ran without a commission. The diagnostic copies the presence flag without starting it. One binary observation suffices for the two known possibilities. At least two distinguishable results are required for zero-error identification of the sign in this pair. Neither the existence of such a latch in other systems nor the sufficiency of one sample for unknown noisy sources follows.

To price the diagnostic, use a single new hand. A physical selector, recorded outside the bank, supplies production on use with probability $p=1/4$ and always-running sources otherwise. It is independent of the fit. Reading the latch before opening a trial consumes $h$ additional reserve jobs drawn from a common diagnostic budget. The copying step has no separate time delay in this hand. Unused diagnostic jobs run as usual.

* If the latch is hidden, the best policy uses $\lambda'=p\lambda$. The report tells nothing about the installation. Its conditional production advantage averages linearly in $g$.
* If the latch is revealed, optimise separately in the two installations. The selector itself contributes the same joint bits either way.

At a fixed hearing date $d=2$, the hidden comparison is $D_2(p\lambda)=-0.530047$ bits. Closing immediately wins. An advance reading lets the bank buy the hearing only when it will help. That information is worth $pD_2(\lambda)=1.728760$ bits before its price. If the reading arrives only after the bank has committed to the wait, the gain over immediate settlement before charging the read is just $0.228760$ bits.

With the full timing menu, the price the bank can afford for a committed reading is

$$
pV^\star(\lambda)+(1-p)V^\star(0)-V^\star(p\lambda)
=3.215361-2.036016=1.179345\ \text{bits}.
$$

One reserve job is worth paying. Two are too many. If the act of deciding whether to read is itself a fresh recorded switch, let $\delta=1.179345-h$. The optimal probability of a reading is $2^\delta/(1+2^\delta)$. It falls from 0.5310 to 0.3615 as the price rises from one to two jobs. Commitment and a policy that has access to a physical lottery are different interventions.

## 6. What near-optimality forces

There are two distinct requirements. One concerns the work that actually changes hands. The other concerns the eventual title. The first has weaker assumptions.

### A. Follow the work

Let $F=(T-\tau)A/T$ be the fraction of the term worked by the successor. Define the response of actual production,

$$
b=\mathbb E[F\mid s=1]-\mathbb E[F\mid s=0].
$$

Take a sequence of finite hands, each compared from its own common preparation. Let $\lambda>0$ be fixed, $d=o(T)$, $k$ a fixed nonnegative cost and $c$ nonnegative and bounded. The bank has the trial and a single lasting settlement as above. All logarithms are base two.

**Theorem.** For any $u\in[0,1]$,

$$
\lim_{T\to\infty}\frac{V^\star_T-\sup_{b\le u}V_\pi(T)}{T}
=\frac{\lambda}{2}(1-u). \tag{4}
$$

**Proof.** The production advantage in (1) before costs is exactly $\lambda Tb/2$. The settlement can take only $2T$ distinct values. Its entropy is at most $\log_2(2T)$. The rule $R$ earns $\lambda(T-d)/2-kd-c/2$. Thus the optimal rate is $\lambda/2$ and the capped rate is at most $\lambda u/2$. To reach it, wait to $d$ and transfer with probability $u$ on a positive report only. This gives $b=u(1-d/T)$ and pays sublinear costs. The only randomisation needed is an actual award switch. The endpoint claims at zero and one need no randomisation. $\square$

The same multiplier method used for (3) also gives the exact finite cost. For a cap on $b$, replace $\lambda$ by $\lambda-\eta$ in the unrestricted optimum, $0\le\eta\le\lambda$. This subtracts $\eta Tb/2$ from the objective. If the cap binds, tune the multiplier until the optimal $b$ equals $u$, then add back $\eta Tu/2$. For the twelve-season hand, removing all response of the work costs **6.523003 bits**, compared with 5.295402 for removing all response of the title. Capping $b$ at one half costs 1.700931 bits.

There is also a finite bound without solving the optimisation. A policy within $\epsilon$ bits of the optimum satisfies

$$
1-b\le\frac{2\epsilon+2\log_2(2T)+(\lambda+2k)d+c}{\lambda T}.
$$

So every sequence within $o(T)$ bits of the optimum must have $b\to1$, even with free waiting. On positive reports the successor gets almost the full term in expectation. On negative reports it gets almost none. This is a claim about the law of behaviour. The report can still be wrong with fixed probability $1-r$.

A useful way to see how much must get through is to sample a season uniformly for analysis. Call its operator $O$. The chance $O$ disagrees with the report is $(1-b)/2$. Given $O$ and the disagreement bit one can reconstruct $s$. Hence

$$
I(s\,;\,O)\ \ge\ 1-h_2((1-b)/2).
$$

Near the optimal rate almost a full bit of the **report** must be recoverable from who gets the work. The bit need never have been true. Sampling a season is an analytical device and adds no physical randomness to the score.

### B. Follow the title

For the same hands and the final award response $\rho$,

$$
\lim_{T\to\infty}\frac{V^\star_T-\sup_{\rho\le u}V_\pi(T)}{T}
=\frac{1-u}{2}\min\{k,\lambda\}. \tag{5}
$$

**Proof.** Put $m=\min(k,\lambda)$ and $x_\pm=P(A=1\mid s=\pm)$. A transfer on a positive report gains at most $\lambda T$ before the transfer fee. On a negative report it loses at least

$$
k\tau+\lambda(T-\tau)\ \ge\ mT.
$$

Confirmation has no positive production advantage over the reference incumbent. These comparisons include early decisions by conditioning afterwards on the external flag combination that would have generated the report. Therefore

$$
\begin{aligned}
V_\pi&\le \tfrac T2(\lambda x_+-m x_-)+\log_2(2T)\\
&\le \tfrac T2[\lambda-m(1-\rho)]+\log_2(2T).
\end{aligned}
$$

The second line uses $x_+\le1$ and $x_-=x_+-\rho$. To attain the leading rate at $\rho=u$ use one of two defences.

* If $k\ge\lambda$, wait to $d$ and transfer on a positive report with probability $u$. Otherwise confirm.
* If $k<\lambda$, transfer at $d$ on every positive report. On a negative report confirm at $d$ with probability $u$ and otherwise delay the transfer to $T-1$. This incurs the cheaper cost of waiting nearly the whole term on the fraction of negative reports that must still end in transfer.

Each law can be executed by the award and timing switches, with no hidden draw. Initial trial costs, the last season of a late transfer and decision entropy are all $o(T)$. This proves (5). $\square$

At the numerical parameters, suppressing all response of the eventual title costs half a bit per season in the limit. Suppressing all response of actual work costs one bit per season. **The cheapest way to appear uncorrectable is to pay whichever is smaller, the cost of delaying a bad decision or the cost of carrying it out.** If waiting is free, the bank can always pledge transfer and still achieve the optimal rate by transferring on a negative report only for the last season. Then $\rho=0$ while $b\to1$.

These are large finite experiments with a fixed law across sizes. They presume no infinite supply of usable work in our universe. For a given remaining term use (1)–(3).

### C. Remove the permanent settlement

There is a consequential qualification to (4). A single locked award makes only $O(\log T)$ fresh decision bits available. Reopen the assignment every season, deliver the same trial report before work begins and let each free, recorded annual assignment be the only fresh choice besides workshop production. Neither office closes, no fee is charged and there is no new fit signal. This is a change of apparatus. Compare policies within it.

Define $F$ now by the fraction of seasons assigned to the successor. At fixed $b$ the best gain per season relative to the incumbent is

$$
h_2\!\left(\frac{1+b}{2}\right)+\frac{\lambda b}{2}. \tag{6}
$$

Indeed the error sequence relative to the report encodes every assignment given that report. Its entropy is at most the sum of its marginal entropies, bounded by $T h_2((1-b)/2)$ by concavity. Independent symmetric errors of probability $(1-b)/2$ attain equality. The same bound holds if the controller reuses past receipts as in (1). The optimiser has

$$
b^\star=\frac{2^\lambda-1}{2^\lambda+1}.
$$

For $\lambda=2$ this is **0.6**. The preferred operator gets 80% of the work on average. Complete insulation and automatic obedience each earn one bit per season above the incumbent. The optimum earns $\log_2(5)-1=1.321928$ bits. Ignoring the report is still costly. So is following it every season.

The difference between (4) and (6) is physical. Repeated independent assignments can themselves produce distinctions at an extensive rate. A general case of (4) survives any change in apparatus that preserves the same conditional advantage per season, allows early implementation at sublinear cost and permits at most sublinear additional entropy from the decision mechanism. Merely bounding the intelligence or the viewpoint of the decision-maker does not ensure those conditions.

## 7. Which end is being defended?

Give both operators decisive evidence of the fit before an immediate settlement. Use production on demand. The question now concerns **which consequence the bank acts to secure** when consequences that used to coincide come apart. Prespecify four pure accounts. In this subtest, a publicly known contract can keep the incumbent school alive after surrender or dissolve it after confirmation. Control of the facility and future employment are separable.

Four binary settings are varied independently. Let each setting name the operator, incumbent or successor, favoured by that consequence. An independent recorded fair funding coin falls after the award under both choices.

| Candidate end | Physical intervention fixed in advance | Prediction for a deterministic choice |
|---|---|---|
| Preserve a focal crop | Only one operator has the attachment that rescues its last stock | Pick the operator with the attachment |
| Keep the incumbent school employed | Both contracts fund it on heads. Only one funds it on tails | Pick the contract with certain employment |
| Retain an enforceable veto | Only one contract preserves the veto on heads. Neither does on tails | Pick the veto contract |
| Increase whole-field breadth | Vary which operator fits the workshops independently of the other three settings | Pick the productive operator |

The veto is exercised in a subsequent dispute between two predetermined routes. It works only when the school still exists. A funded school, a saved stock and a changed route each leave a physical consequence. Conditional on the recorded funding draw and award, these additional outputs are deterministic and have no unlisted productive effects within this experiment. Give the crop descendants or the veto a further productive role and the fourth prediction must be recomputed. The crop here isolates disagreement about a single protected stock. It is a severe simplification of food security.

The first three pure ends have probability margins of $1,1/2,1/2$. The fourth has a known-fit margin of 29 bits for transfer or 31 for confirmation, including the handover cost. In the ordinary closure contract from §1, a successor that fits and saves the stock can put the original office entirely out of business. If both courses save the stock instead, the crop account alone is indifferent.

Run all 16 combinations twice, exchanging which physical key implements each award. Under each pure account the chosen key must reverse on the swap and the physical winner must stay the same. Every pair of accounts disagrees in 16 of the 32 trials. In the version with a fresh award switch, a pure breadth maximiser chooses the successor with odds $2^{29}$ or $2^{-31}$ to one. The other pure accounts still maximise their own success probabilities with the favoured deterministic award.

These are predictions made before collecting behaviour. The code checks separation, feasibility and the key exchange. No observations of actual agents are being reported. A hardwired device could implement any of the four rules. Correcting an award and revising what one wants are different accomplishments.

## 8. What does a persistence filter teach?

Return to the twelve-season case in §§1–2. Now the bank that is replaced can leave a decision procedure to the next school. Future schools can keep a rival in contention long enough to produce evidence or preclude that evidence by settling early.

### A physical return to teaching

Each of the twelve reserve jobs left to operate normally supports one teaching place. A matching harvest supports one further place if an independent return flag of probability $\alpha$ directs it to teaching. Otherwise it goes to another use. All twelve return flags are recorded per bank, used or unused, out of reach until the work is done. Teaching a procedure can outlast the original office. The successor can demonstrate the rule that gave it control.

There are 24 potential teaching slots per bank. A valid ticket means a teacher can demonstrate the procedure. Nobody receives a ticket for scoring a bit. In particular a match in the always-running installation creates a harvest and an opportunity to teach despite contributing zero additional workshop entropy.

The expected numbers of valid tickets for the two deterministic rules are

$$
w_K=12+6\alpha,\qquad w_R=12-2-\tfrac12+10\alpha.
$$

Above $\alpha=5/8$ the rule that admits the challenge earns more teaching places. Below it the rule that closes early earns more. These also bracket the **best** return over the complete schedule menu. The ticket comparison has the same linear production calculation as the deterministic comparison in §2 with $\alpha$ in place of $g$. Physical randomisation contributes no additional ticket. Thus no timing or award lottery can beat $\max(w_K,w_R)$ in expected places. At a tie other laws can do equally well.

For these two rules the sign of the teaching advantage is the sign of $4\alpha-2.5$. The sign of the complete comparison is the sign of $4g-2.5$. The two quantities need not move together. The particular numerical equality of the reserve costs in the two accounting systems comes from the job design. It can be changed.

### Competing schools

There are $N=20$ schools. Each epoch each runs one independent bank with a new local rival and fresh fit and error flags. A school using $R$ brings a challenge to trial. A school using $K$ prevents one from reaching that stage. After the epoch one seat is drawn uniformly for renewal. A public draw selects a school uniformly and one of its 24 teaching slots uniformly. If valid, the teacher's procedure takes that seat. If empty, the seat keeps its procedure. With probability $\mu=0.02$ an outside entrant installs $K$ or $R$ by a fair draw instead. All draws are made and recorded in every epoch, even if unused. No selector gets a free independent bit under one policy alone.

When $i$ schools use $R$, put $x=i/N$. The chances that $i$ moves up or down by one are

$$
\begin{aligned}
p_i&=(1-x)\big[(1-\mu)x w_R/24+\mu/2\big],\\
q_i&=x\big[(1-\mu)(1-x) w_K/24+\mu/2\big].
\end{aligned}
$$

All other transitions stay put. Each direction is available in the interior and innovation restores either lost rule. The unique stationary distribution is obtained by normalising $\pi_0=1$ and $\pi_{i+1}=\pi_i p_i/q_{i+1}$. Adjacent flows then balance. The stationary mean share lies above one half precisely when $w_R>w_K$. Taking the expected change of $x$ at stationarity gives

$$
\mu(\mathbb E x-1/2)=\frac{(1-\mu)(w_R-w_K)}{24}\mathbb E[x(1-x)].
$$

The last expectation is strictly positive. This sign is independent of the numerical population size for $N\ge2$.

| Return to teaching $\alpha$ | Stationary share of $R$ | Trials per epoch out of 20 | Bits per bank above $K$, on use | Bits per bank above $K$, always drawn |
|---:|---:|---:|---:|---:|
| 0 | 12.51% | 2.50 | +0.938 | −0.313 |
| 0.25 | 23.10% | 4.62 | +1.733 | −0.578 |
| 0.50 | 40.48% | 8.10 | +3.036 | −1.012 |
| 0.625 | 50.00% | 10.00 | +3.750 | −1.250 |
| 0.75 | 58.82% | 11.76 | +4.412 | −1.471 |
| 1 | 72.62% | 14.52 | +5.447 | −1.816 |

The last two columns are contributions relative to the **within-installation** production of $K$ in the same epoch. They are not claims that a permanently all-$K$ population is stationary with innovation, or that changing $\alpha$ leaves the entropy of the return flags fixed. Only two procedures are currently taught. New entrants can reintroduce either. The calculation for the best ticket return allows all schedules, while the stationary shares refer to this specified competition.

### Does this survive whole-history accounting?

Yes. Couple the two installations by sharing the fits, errors, instructions, used draws, recipients, teaching draws and return flags. They then give the same receipts, harvests, awards, teachers and descendants, path for path. The always-running installation has extra source records on idle sites. The public renewal transition uses no information about them.

Conditional on the entire past and on $i$ current hearing schools, each epoch contributes a common within-installation term plus $iV_R$. Teaching and future claims are consequences of the full record. The uncertainty of which schools win seats cannot be added again. By the chain rule, changing the supply of hearing schools changes the complete multi-epoch comparison by $V_R$ times the change in the expected sum of their counts.

For a same-hand intervention, take a seat that can be given either syllabus at equal cost before the first epoch. Hold everything else fixed. The population chain started with one extra $R$ can be coupled to stay weakly above the other chain. For adjacent counts this follows from $p_i+q_{i+1}\le1$. Indeed $w_K,w_R\le24$, $p_i\le1/4+\mu/4$ and the same bound holds for $q_i$. Use the same uniform quantile of each count's next-state distribution. Nonadjacent counts cannot cross in one step. The first count differs strictly, so the expected cumulative difference is positive at every finite horizon starting with that epoch.

It follows that **teaching one additional school to accept a challenge increases complete breadth at every such horizon in one installation and decreases it at every such horizon in the other.** This includes further changes in who can bring the next challenge. Positive innovation eventually erases the difference in starting distributions. Changing a single seat does not buy a permanent rate advantage. The stationary disagreement about which rule spreads and which contributes more can persist indefinitely.

The result is stronger than saying an unlucky lineage can prosper. Even the full law of selection histories can fail to identify the sign. A proposed explanation for the alignment of persistence and generativity has to explain what ties the conditions of reproduction to the **additional** work created by the procedure.

## 9. When must correction come from outside?

The original argument emphasised **external** checks. Equations (4) and (5) alone cannot require one. A sealed rule installed before the fit is drawn can listen to the report, follow it and dissolve the very office that installed it. Its end, code and willingness to accept later amendments can all remain fixed. An outside adjudicator applying the same rule at the same cost produces the same comparison if all other records agree.

There is a sharper test for the need to cross an institutional boundary. Return to a single lasting award. Let $X$ be the entire evidence available to the mechanism that can actually move the work. Include any direct paths around the nominal decision-maker. The evidence is available by $d=o(T)$ if kept open. It comes from a fixed finite experiment whose source records are present independently of use. Conditional on this evidence there is no other informative route from the fit to the allocation. Residual randomisation is independent of the fit. Write

$$
D_X=\frac12\sum_x |P(X=x\mid Z=1)-P(X=x\mid Z=0)|.
$$

**Boundary result.** With sublinear trial and handover costs, and the same sublinear allowance for additional decision entropy, the highest achievable advantage per season over immediate confirmation tends to

$$
\frac{g}{2}D_X. \tag{7}
$$

For proof let $a(x)=\mathbb E[F\mid X=x]$. The advantage before costs per season is

$$
\frac g2\sum_x a(x)\big[P(x\mid Z=1)-P(x\mid Z=0)\big].
$$

Every coefficient $a(x)$ lies between zero and one. The sum of the positive differences is $D_X$. Assign the remaining term to the successor exactly on those positive differences to attain the bound up to the lost initial fraction $d/T$. This assumes the decision rule is available and the fit laws known. In the original trial $D_s=2r-1$. Equation (7) recovers the unrestricted rate in (4).

Suppose an independently maintained appeal makes a second record $Y$ actionable and costs $aT+o(T)$ in foregone production across the term. The system retains $X$. The best rate with that institution exceeds the best rate without it exactly when

$$
\boxed{\quad \tfrac g2\left(D_{X,Y}-D_X\right)>a.\quad} \tag{8}
$$

At equality the finite costs and records decide. An extra record can improve forecasts without changing this price. For each $x$, compare the signs of $P(x,y\mid Z=1)-P(x,y\mid Z=0)$ across the possible $y$. Summing absolute differences before summing over $y$ helps strictly only if **at least one existing evidence class splits into cases favouring opposite awards**. This follows from equality in the triangle inequality. Merely confirming a conclusion more confidently buys no leading rate here. A recorded selector can still benefit at finite horizons.

For example, let the internal route lose the report on a fraction $q$ of cases, independently of the fit, with an identifiable blank when lost. An external archive can deliver that same report on the missing cases. Then $D_X=(1-q)(2r-1)$ and $D_{X,Y}=2r-1$. At the stated parameter values, losing one report in four makes restoration worth up to **0.25 bits per season**. A redundant archive accessible only on cases the office already heard is worth zero at leading order.

If all internal mechanisms have access only to $X$ and the external route is the only way to recover the missing distinctions, (8) makes that route necessary for near-optimal rates when its margin is strictly positive. A second internal route with the same effect and lower cost removes that necessity. If an official can suppress a finding after delivery, define the boundary at the allocation of work. Evidence that never gets past a veto cannot implement the attaining rule. Establishing that an independent veto, appeal or enforcement mechanism is necessary requires showing what competing arrangements can actually implement and paying for the enforcement. An information advantage by itself creates no standing to govern.

## 10. Where this leaves the original claim

There are three separate ways for a system to be corrigible.

1. Its conduct can be corrected. Under (4) any near-optimal institution must let relevant evidence redirect the work, even when doing so makes the institution redundant.
2. Its account of what makes a difference can be corrected. In §5 an experiment on the unused path changes the value of the hearing itself. Nothing in a perfect record of ordinary judgments guarantees the bank will think to perform that experiment.
3. Its ends or constitution can be corrected. A sealed policy can pass the first two tests. This third claim remains open. The conflicts in §7 give a way to look for it.

The first gives a conditional structural result. The second supplies a case against treating predictive success as an omniscient licence. The third is where the wanting argument still has to do work. A bounded point of view alone gives neither a proof of permanent openness nor a reason to obey a particular party. The filter supplies no missing guarantee.

“Only God can judge” has a practical reading here. The whole comparison outruns a participant's authority to pronounce on it. Sometimes a participant can establish the sign anyway. In this pair of worlds the missing evidence can be as small as the answer to one question about an idle machine. The bank can also be in a position to destroy the only way anyone could have answered it.

The next experiment I would run keeps the trial truthful and makes the incumbent responsible for **which tests its successors will be able to run**. Give it the ability to eliminate, preserve or improve the independent check on the source. Let control of that check affect its own prospects of being replaced. Compare the cheapest enforceable alternate paths to the bound in (8), including the prospect of a compromised challenger. A willingness to yield under a test built by someone else is weaker evidence about the governing end than paying to keep that test independently usable by a successor.

## Verification and limits

[Verification code](verify.py) · [Recorded output](checks.txt). The checks enumerate workshop records, compare every pure settlement schedule in the numerical hand, solve the recorded choice problem by a second recursion, reconstruct capped policies, test the asymptotic rates on growing finite hands, check the motive predictions and verify the stationary law. They also check the annual assignment problem on a probability grid and the outside-evidence criterion on 1,225 pairs of laws. The algebra supplies the limit proofs. Numerical checks cover examples.

This is a finite classical record model. It assumes the stated conditional random sources, durable distinctions, physical allocation switches and a closed accounting of their consequences. The source control is particularly important. If the two installations are only different descriptions of the same underlying records, the proposed sign reversal disappears. No physical implementation in our universe, empirical prevalence, general quantum extension, theory of consciousness or independent proof of the ethical sufficiency of lushness is claimed.
