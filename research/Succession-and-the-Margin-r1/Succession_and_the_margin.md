# When does the last independent route pay for itself?

*Omega Cosmology · research note 41 · 14 December 2026 · Book I §§9, 12, 14 · Book II §§6, 13–14*

**Four generations can repay the entire cost of preserving the last independent route. With the same number of successors and the same total command capacity, an arbitrarily large tree can also fail to repay the price of even a small chance of preservation.** The difference in the two physical arrangements is how many projects can share one effective countermand before their decisions close.

There is a limit to the conclusion. We price a centre that keeps the last word. A permanent charter which needs no fresh override can escape the price. The distinction matters for the omnigenerator.

## 1. Only the marginal descendant counts

Give both programmes the same sites, births, planning, communications equipment, opportunity to delegate and time. Give the centre every ordinary benefit of the successors' discoveries. A transferred ability is productive for this comparison only to the extent that it changes the complete attainable law relative to the best available substitute. A genealogical count alone can be arbitrarily misleading.

[Note 37 §5](../Margin-of-Control-r1/Margin_of_control.md) gives one precise instance. There are $k$ fresh orders to be delivered on $d$ timely carriers, leaving $s=d-k$ spare symbols. Let $M$ be the number of external marks, $U$ the number of positions a substitute can already settle locally, and $A$ the additional positions the new line can settle. Within that model the gain in bits is

$$
\log_2 q\ \mathbb E\left[\min\{A,(M-s-U)_+\}\right].
$$

Subtract the deficits with $U$ and $U+A$ released positions. The formula applies with available release information and the appropriate ordered choice of positions as in note 37. It allows correlations. Independence located where the controller already has ample margin can contribute nothing to this difference.

In that note's ten-carrier example with independent marks, a first locally settled priority saves $\Pr(M>2)\log_2 11=1.112058\ldots$ bits. The requirement to deliver a fresh arbitrary vector of orders is substantial. The rest of this note weakens it to a single reliable countermand.

## 2. The price the successors have to beat

Use the finite hand of [note 40](../Last-Independent-Route-r1/Last_independent_route.md). A single bounded drive can renew the last independent relay or finish work at 32 partly prepared stations. Give the relay probability $p=\sin^2 a$ of transfer. A successful transfer already yields 1.5 conditional bits. The competing work and the transfer flag were both counted. Write $D(a)$ for the lead of full diversion before the new succession stage. With $t=9\pi/64$ and $J_m(x)=h_2(\sin^2 x)+m\sin^2 x$,

$$
D(a)=32[J_1(t)-J_1(t-a/32)]-J_{1.5}(a).
$$

Append identically supplied successor projects to both arms. They already exist and do work after failure or full diversion. Only the ability of an independent standard to reach the next decision changes. Let $B_T$ be the additional conditional entropy attainable over the best substitute through $T$ generations **given a successful transfer**, net of differential costs. Assume the continuation depends on the transfer result and is otherwise separable from the allocation above. Then the net advantage over optimal diversion is exactly

$$
\Delta H_T(a)=p B_T-D(a).
$$

The two thresholds differ.

| Question | Required conditional gain in bits |
|---|---:|
| Can some positive chance of transfer beat full diversion? | $B_T>\min_{a>0}D(a)/\sin^2a=0.2773743218\ldots$ |
| Can certain transfer beat full diversion? | $B_T>D(\pi/2)=2.3928705901\ldots$ |

The first number is the extra gain above the 1.5 bits already supplied. The second is the price of giving the relay the whole drive. For effects shared between the first and second stages, the exact calculation must instead use the actual joint continuation for each $a$. In particular, new descendants of the 32 competing starts cannot be silently cancelled if their production depends on the original allocation.

## 3. A physical implementation of a fresh veto

A generation contains $k$ projects sharing one deadline and a common command word of $b$ binary carriers. Record the carrier labels in their operative basis and the $k$ actual binary priorities. Each priority determines what a project will correct towards as the means of reaching the outcome change. The projects may encounter new pairs of incompatible ends. Only the binary choice needs a common interface. The centre need not know their content in advance.

Require the centre to be capable, after the previously recorded history, of transmitting at least one word that can force all $k$ projects to retain their existing priorities against any proposed revision. Label the old priorities zero. A single all-stop command is enough. Give the controller every other command and any joint distribution of priorities compatible with that guarantee. It can use centrally programmed local generators for all its ordinary work.

If no independent channel reaches the group, at least one command word permits only the all-zero priority vector. At most

$$
S=(2^b-1)2^k+1
$$

joint words remain. A concrete switch enables arbitrary local splits except on the reserved word, where it leaves all priority registers locked. Choose the reserved word with probability $1/S$ and each other command with probability $2^k/S$. Use independent fair writings on the latter. This attains the uniform law on the allowed words. The controller gets full credit for every permitted command, including the exceptional one.

An inherited protected route allows its holder to write either priority even under that command. With all $k$ routes operative, fair commands and fair writes attain $2^{b+k}$ equally probable records. Cooperation remains possible. Actual fair writes alone would not establish independent authorship. The test is whether a later local change can still succeed against the attempted countermand.

The difference per fully reached group is

$$
\boxed{d(k,b)=-\log_2\left[1-2^{-b}(1-2^{-k})\right].}
$$

If only $u$ projects are reachable and the other $k-u$ remain locked under the reserved command, the numerator inside the log ratio changes from $(2^b-1)2^k+2^k$ to $(2^b-1)2^k+2^u$. Thus $d(k,b)$ is also an upper bound on any benefit under partial inheritance.

The command and priority registers can be prepared by controlled quantum rotations, reversible tests of the reserved word and conditional writes to blanks. The test can be uncomputed from the retained command. The protected channel is a classical permission or operative connection copied into prepared successor hardware. This requires copying only orthogonal settings. Both programmes include the same propagation schedule, blanks, and disturbances. The disabled route propagates the inactive setting. Deterministic copies add no bits. Other contacts, clocks and subsequent records are deterministic given the counted records or have the same conditional entropy.

The physical restrictions are material. The recorded command is the last route to the switch. There is no hidden shared key, unrecorded side channel or later change of the command basis. If a group can pool its commands, permit it to do so. If the commands are settled at separate deadlines, each conditional table must still support its own countermand. Correlating their preparations cannot increase joint entropy beyond the sum of those conditional ceilings. A standing lock can always close a project, but cannot create more allowed words than the generous ceiling above. A standing generator with *no* countermand requirement is a different rival, considered in §7.

## 4. Let the ability to revise reproduce

After a successful transfer the first successor can use the protected route. It can also install this ability in two successors. Only a site with the ability can pass it on. In generation $j=0,1,\dots,T-1$ there are $2^j$ sites in both programmes. Without the original route they still generate their own work under the veto-capable arrangement. Construction and the ability to make more workshops are available in both. The change is whether a fresh decision there can escape the final veto.

First use perfect inheritance. Give each generation two command bits per site. The inherited setting is known before that generation's command is prepared. Permission to install a protected route is available only through a live parent. In particular the centre cannot withhold the last transfer and then create the very same protected route somewhere else for free. Where it can create a substitute, include that ability on the diversion side.

**Separate decisions.** Each site's own two-bit word must support a veto. The price is $d(1,2)=\log_2(8/7)=0.192645\ldots$ bits. Even if the centre can redistribute its $2N$ command bits among $N$ separate sites, equal division is optimal. The function $d(1,b)$ is decreasing and convex in $b$. Apply Jensen's inequality. Independent uniform allowed laws attain the sum.

**A common decision.** The $N$ sites can instead pool all $2N$ carriers in time for one veto. One exceptional word can stop all projects. All other joint commands can be used at full capacity. The price is $d(N,2N)$. This gives up the simultaneous power to impose arbitrary separate orders. The comparison asks what follows from retaining just the blanket veto.

| Generations | Total sites | Gain with separate vetoes | Gain with one veto per generation |
|---:|---:|---:|---:|
| 1 | 1 | 0.192645 | 0.192645 |
| 2 | 3 | 0.577935 | 0.261908 |
| 3 | 7 | 1.348516 | 0.267201 |
| 4 | 15 | 2.889676 | 0.267223 |
| 5 | 31 | 5.971997 | 0.267223 |

All gains are conditional bits above the best veto-capable substitute. With separate decisions, a first successor unable to commission another cannot reverse the decision. After two generations a programme assigning the relay a 50% chance already leads by 0.104796 bits. After four, **guaranteeing preservation leads by 0.496806 bits**. The initial deficit and its later reversal both appear in the profile.

For the pooled case the sum over all finite depths is bounded above by $0.267223$ bits. The first four terms sum to $0.267222673076\ldots$. For the rest use $-\ln(1-x)\le2x$ for $x\le1/2$. Starting at $j=4$, the tail is at most

$$
\frac{2}{\ln2}\frac{2^{-32}}{1-2^{-32}} .
$$

This stays below even the 0.277374-bit threshold. **In that geometry full diversion beats every positive chance of transfer at every finite depth.** If both ways of commanding are physically available to the centre, the cheaper pooled option must be included. The separate case requires a real inability to pool before commitment.

## 5. The lineage can end almost surely and still repay the investment

Use separate decisions. On each edge a fresh recorded condition permits the transfer of the protected route with probability $\rho$, independently across edges. Record the condition even for inactive edges in both arms. Failed inheritance leaves the site fully productive under the ordinary veto arrangement. No return from another source occurs in this example.

Conditional on a successful initial transfer, the expected number of reached sites in generation $j$ is $(2\rho)^j$. At each such site independent revision permits the same additional $d(1,2)$ bits. Flags are common and recorded. By the chain rule,

$$
B_T=d(1,2)\sum_{j=0}^{T-1}(2\rho)^j .
$$

This uses fixed distinct receivers, equal two-bit links and the same active and inactive contact schedule. It counts no site twice. It is a difference of joint history entropies, not a count of descendants added as an independent reward.

- If $\rho<1/2$, the gain has ceiling $d(1,2)/(1-2\rho)$. The threshold for some transfer probability to win at a finite depth is $\rho>0.152734\ldots$. The threshold for certain transfer to win is $\rho>0.459746\ldots$.
- At $\rho=1/2$ the gain is $T\,d(1,2)$. Certain transfer first wins at 13 generations, by 0.111515 bits. Only about 22.72% of these lineages still reach generation 13.
- Above $1/2$ the conditional gain grows geometrically in logical generations until the apparatus runs out of prepared opportunities.

For the critical case let $z_j$ be the probability of surviving to generation $j$, starting at $z_0=1$. Then $z_{j+1}=1-(1-z_j/2)^2=z_j-z_j^2/4$. The only possible limit is zero. Almost every lineage eventually ends in the ideal continuing process, while no fixed finite offset bounds the expected cumulative gain across the finite experiments. Nothing guarantees survival in the realised history.

A common per-reached-site opportunity cost $c$ replaces $d(1,2)$ by $d(1,2)-c$. At four generations with perfect inheritance the certain-transfer victory tolerates less than 0.033121 bits of extra cost per site. At arbitrarily large depth with $2\rho\ge1$, any strictly positive net increment can eventually cover the fixed initial deficit. Costs charged even to sites outside the lineage must be counted separately.

## 6. How much pooling is enough?

There is a middle regime between one veto per site and one for the entire generation. At generation $j$ with perfect inheritance put $N=2^j$. Suppose at most $w_j$ sites can combine their decisions under one last word. Allow arbitrary groupings subject to that limit, including redistribution of the $2N$ command bits. If there are $R$ groups, summing their costs gives

$$
\sum_i d(k_i,b_i)
\ge \frac{1}{2\ln2}\sum_i 2^{-b_i}
\ge \frac{R}{2\ln2}2^{-2N/R}
\ge \frac{N}{2w_j\ln2}2^{-2w_j}.
$$

The first inequality uses $k_i\ge1$. The second follows from convexity, and the last from $R\ge N/w_j$. For $w_j$ proportional to $j$, split into $\lceil N/w_j\rceil$ nearly equal groups. For sufficiently large $j$ each contains $w_j$ or $w_j-1$ sites. With two bits per site the previous logarithm bound gives an upper bound of the same order.

Thus with $w_j=\max(1,\lceil\lambda j\rceil)$ for $\lambda>0$, the best achievable veto cost in generation $j$ is of order $2^{(1-2\lambda)j}/j$. For $\lambda\le1/2$ the accumulated gain from preserving independent revision is unbounded, including harmonic growth at equality. For $\lambda>1/2$ it is bounded. A bounded gain can still repay a particular offset. The early terms then matter.

In this binary model, pooling only a little more than half the base-two logarithm of the current generation size suffices to bound the cumulative cost. That is much less than pooling the whole generation. The numerical coefficient depends on the two command bits per site and the one reserved word. It is not a universal constant.

## 7. Attempts to break the comparison

**Direction.** Let a local priority follow a previously recorded recommendation with probability 0.6, independently of the command, instead of using an unbiased local split. Give the veto rival its full optimum. The per-site advantage is still $d(1,2)-[1-h_2(0.6)]$. With 15 sites certain transfer leads by 0.0610645 bits. Exact repetition of a recorded recommendation would earn no new bit.

**Allow failure.** A single two-bit command reserved for veto may instead allow the contrary answer with probability at most $\epsilon\le1/2$ on that command. For this relaxation the conditional entropy on the reserved word is at most $h_2(\epsilon)$. The six pairs on the other words can be used freely. Maximising over the probability of the reserved word gives $\log_2(6+2^{h_2(\epsilon)})$ bits. This is an upper bound even if a genuine intervention test is stricter. With an unbiased local split the four-generation guaranteed win survives 1% error by 0.319467 bits. At 5% this particular four-generation guarantee fails.

**Substitutes.** If a local generator installed by the centre can write arbitrary priorities and no one ever needs a fresh power to suppress them, it too can fill all eight words. The advantage priced here is then zero. If the installed process really can protect a revised end against the centre, it already has the operational independence being investigated. If a centre can still remove all independent authorship by installing an unanswerable stochastic process, the broader ethical question remains open.

**Unknown ends.** The blanket veto needs no catalogue of possible future aims. It needs a way of denying the entire revision. The crucial physical question is whether a new method of setting priorities also lies beyond the existing means of blocking it. Merely discovering more names for ends does not imply that.

**Scope.** Each finite comparison provides its entire tree and pays for all contacts on both sides. Increasing depth changes the hand. Routing and creation take time, and a common decoder can require a larger causal region. No exponential rate in physical time or sustained production in a closed finite universe follows. New independent origins can reduce the marginal value of the first lineage, as in [note 33](../Return-and-Excision-r1/Return_and_excision.md). These examples establish a conditional existence result and a counterexample. Ethical sufficiency remains open.

[Checks](checks.txt) · [Source](verify.py) · Run `python -I -B verify.py` using the Python standard library. The script checks the initial thresholds, finite command tables, optimal allocations on small boards, transmission distributions, tail bound, partial pooling estimates and reversal margins.
