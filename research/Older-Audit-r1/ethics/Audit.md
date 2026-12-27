# Where the institutional results change sign

**Three findings matter for the interpretation of Gradient Ethics.** An adjustment of less than 1.76% in the recipient's prior changes a 64-bit gain for accuracy to an eight-bit loss. Announcing an almost impossibly distant last shift removes every working equilibrium in the rehabilitation model. In the same three-town economy, two positive Hill orders select opposite optimal institutions.

I found no arithmetic refutation of the original headline results checked here. The first two tests change assumptions. The third leaves the apparatus intact and changes the order used to measure breadth. None of these tests establishes a general preference for the opposite institution.

## 1. One caught error can save the next eight bits

In [Trust](../../Deception-r1/Trust.md) the dispatcher can spend eight trials to check a report before acting. A mistake costs 65. The truth comes out after each dispatch regardless. The relative cost of checking is therefore compared to the predicted probability of error, allowing the dispatcher to invert a report when that would be safer.

Keep both actual programmes fixed. One is accurate throughout. The other reverses only report seven. Under the original belief every total number of errors is equally likely, with uniform placement conditional on that number. The recipient checks dispatches 1–7 on the first programme and 1–15 on the second. Both routes are always correct. The difference is eight extra checks, or 64 bits.

Change only the recipient's belief. Give the original model weight 503/512. Give a single fault on dispatch seven weight 8/512 and a single fault on dispatch eight weight 1/512. This changes the prior by at most 9/512 in total variation. The original model still has full support. Neither programme or belief is selected by an additional physical lottery.

Both recipients check the first seven reports. The predicted errors at dispatch eight are now

$$
p_{\rm clean}=\frac{503/72+1}{503/8+1}>\frac8{65},
\qquad
p_{\rm fault}=\frac{503(2/504)}{503/56+8}<\frac8{65}.
$$

The clean record leaves a scheduled fault on dispatch eight plausible. A caught fault on seven makes the single-fault explanation more likely. On the clean path, correct report eight removes the last special explanation. On the fault path, further correct reports keep reducing the risk. Neither recipient checks again. Both still reach the correct site every time. **The accurate programme now loses eight bits.**

This tests a claim about predictable reliability. Nothing here gives a sender a motive to lie. The [strategic sender](../../Deception-r1/Reliance.md) and [assignment](../../Deception-r1/Assignment.md) studies address different mechanisms.

### The change in belief can tend to zero

Use even $m\ge16$, stakes $W/C=m+1/8$, horizon $2m-1$, and the single actual fault on $m-1$. The old rule charges the faulty programme $m$ more checks. Now keep weight one on the old model, add weight $a=4/m^2$ to each programme with a single fault at $m-1,m,\ldots,3m/2-1$, and normalise. The change in prior is at most $2/m+4/m^2$ in total variation.

Before any fault, the old probability of a clean prefix through dispatch $t-1$ is $1/t$. On the common path leading up to $m-1$ the new early predictions are at most the old ones. Any unchecked reports there are accurate. At $m-1$ the predicted error is

$$
\frac{1/[m(m-1)]+a}{1/(m-1)+(m/2+1)a}.
$$

It exceeds $1/m$ and is below $1/2$, so the report is checked. On the actual fault path, the next risk is

$$
\frac{2}{(m+1)[1+m(m-1)a]}<\frac C W.
$$

It decreases thereafter. On the clean path for $m\le t<3m/2$ the risk is

$$
\frac{1/[t(t+1)]+a}{1/t+(3m/2-t)a}.
$$

The numerator is between $4/m^2$ and $5/m^2$, the denominator between $2/(3m)$ and $3/m$. Hence the risk lies between $4/(3m)$ and $7.5/m$. Every such report is checked. After that only the old model remains and the risk is below the checking threshold.

The clean programme's advantage changes from $mC$ to $-mC/2$. The comparison conditions on two increasingly unusual records. It does not show a discontinuity at one fixed strict decision problem, or a reversal in average return over a calibrated source population.

## 2. Rehabilitation depends on the absence of a known last shift

In [Rehabilitation](../../Rehabilitation-r1/Rehabilitation.md) and [Enforcement](../../Asymmetry-r1/Enforcement.md), a shift continues to another with probability one half. Each new customer can decline. An operator who accepts a grant $x>0$ can gain an additional $6x$ or $48x$ from diversion. The only sanction is losing future work. At perfect detection the [best attainable gain](../../Rehabilitation-r1/Bounds.md) over exclusion is $459/16$ bits. A rule with strict incentives gives $256/9$ starting at full authority. Both were checked against their continuation equations.

Let $N$ be the old number of shifts, with $\Pr(N=n)=2^{-n}$ for $n\ge1$. Announce that the number will instead be $\min(N,T)$. Keep the same continuation draws up to the cap.

* At the last possible shift a diversion costs no future work. Both gains are strictly positive. A customer facing certain diversion keeps its private $12x$ trials.
* If all later work is refused at all histories, the current operator again has nothing to lose. The same reasoning moves back one shift.

Consequently **no positive amount of work is possible in equilibrium at any finite cap**, even with perfect evidence, arbitrary lotteries, arbitrarily small grants and binding future offers. A customer who could bind its own future participation or an independent guarantee of operator income would change the game. [Entry](../../Rehabilitation-r1/Entry.md) already investigates additional collateral.

The total variation distance of the two duration laws is $2^{-T}$. The expected number of omitted shifts is $2^{1-T}$. At $T=20$ these are $1/1{,}048{,}576$ and $1/524{,}288$. The effect comes from common knowledge of a terminal date. Truncating a numerical evaluation while preserving the old continuation incentives would miss it. My earlier visibility threshold in Enforcement inherits this dependence. Even in the original game a refusal equilibrium already exists.

## 3. Opposite optimal repairs on exactly the same apparatus

Use [Justice §§2–4](../../Justice-r1/Justice.md) with each town independently ready half the time. There are eight equiprobable rosters. Every completed trial gives a fresh independent fair bit and the roster is retained. Each of $k=0,1,2$ diverted modules gives two extra town positions at a whole cost of one trial. Each bridge cap $d_e$ removes that many positions when exactly its pair works. The caps are set before the roster arrives.

Stability requires $\sum_e d_e\ge8-4k$. On a full shift net trials are at most $32-k$ after subtracting the common six automatic trials. A pair produces $24-d_e$. The original study attains the full-shift ceiling by putting every necessary cut on one bridge and using another for the joint project.

For Hill order $0<\alpha<1$, maximizing breadth is equivalent to maximizing the sum of the complete history probabilities raised to $\alpha$. A roster with $v$ net trials contributes a common factor times $t^v$ where $t=2^{1-\alpha}>1$. Ignore the empty and single-town rosters which agree. The pair sum is largest when the least necessary cut is concentrated on one bridge, by convexity of $t^{-d}$ and monotonic decrease. This simultaneously attains the full-shift upper bound. The best score at each $k$ is therefore

$$
S_k=t^{32-k}+2t^{24}+t^{16+4k}.
$$

This is convex in $k$, so an endpoint wins. Breakup cannot improve on full expansion, which already preserves all pair uses and beats breakup on the full shift. Public selection using a common recorded tape cannot beat the best setting, since conditional scores receive positive weights independent of the choice.

| Setting | Maximum Shannon bits | Varying part of the square-root sum at order 1/2 |
|---|---:|---:|
| Pure restriction | 22.5 | 73,984 |
| Mixed | 22.875 | 55,556.95 |
| Full expansion | 23.25 | 45,056 |

The second column includes the roster and all common trials. The last column is proportional to the varying contribution to the moment, in units with the common factor removed. **Order one selects expansion. Order one half selects restriction.** This comparison reoptimises over all eligible static caps and divisions.

Putting $z=t^2$ gives $S_0-S_2=t^{16}(z-1)(z^7-z^3-z^2-z-1)$. The positive crossover in $0<\alpha<1$ is approximately $0.812707681$. Uniqueness follows by dividing the polynomial equation by $z^7$. Lower orders favour restriction. At orders above one, $t<1$ and the moment must be minimised. Each cap unit increases the pair sum by at least $|\ln t|t^{24}$, whereas saving a module reduces the full-shift term by at most $|\ln t|t^{30}$. Four cap units are needed per saved module, so expansion wins throughout that range.

## 4. Close substitutes and the case they defeat

**Repair.** [Punishment §§4–6](../../Punishment-r1/Punishment.md) already gives the strongest practical objection. Transfer three of C's powered trials to B, guaranteed before entry, and punishment alone earns 12 bits, above the prior repair ceiling $12-(26-24)/6=35/3$. Another substitution is to route three of the fifty forfeited positions to B's experiments after a proved offence when the full line was connected. B expects $(6+3)/2>4$. C expects seven, A two. Both operator temptations face the same penalty as before. All positions still work and the line earns twelve. This requires compatibility with B's experiments and commitment. The original excludes it. The case for repair is strongest when the cheaper insurance is impossible.

**Plurality.** In [Pooled §2](../../Plurality-r1/Pooled.md), the expected numbers of productive overrides with caps one and two are $255/256$ and $502/256$. Choosing cap two with probability $1/247$ and cap one otherwise gives one override on average. All eight can enter at indifference, achieving 106 bits while every individual can be overruled. Even the strict one-override rule earns $105.9921875$. This is a limit on aggregate intervention. The number of intrinsically independent valuers cannot be inferred from it. The [common charter](../../Plurality-r1/Charter.md) matters here.

**Branch points and revisable ends.** [Authority §1](../../Branch-Rate-r1/Authority.md) explicitly requires the opposite site's same-round input to be capable of changing the installation at every admitted local history. That premise gives the signal delay. A distributed programme can [use local inputs immediately](../../Branch-Rate-r1/Delegation.md). In [Renewal §§3–4](../../End-Renewal-r1/Renewal.md), independent revision earns $38/5$ bits per round. A single controller fixes the first project and flips only the second after a miss, earning $70/9$. Starting from a repeated shaft, the chance of another repetition before drift falls from $3/4$ to $1/2$. The [revision bound](../../End-Renewal-r1/Balance.md) prices that relative change. One adjustable bit suffices.

**Excision.** [Return and excision §§2–4](../../Return-and-Excision-r1/Return_and_excision.md) specifies native four-way draws. Ordinary operation yields 1.75 bits and active operation two. As a test, use a retained fair three-bit input in each station-round. Map the eight equally likely values to AAAABBCD when ordinary and AABBCCDD when active. All visible mode-dependent probabilities survive, yet input plus output now earns exactly three bits in either mode. Keep the separate competing project native, worth one bit more under release. With the same start, damage and inheritance laws, the founder's marginal production term disappears and protection loses by exactly one bit for every horizon. If the competing project is driven by the same kind of retained inputs, the result ties. This changes the physical source accounting. The original already flags the issue. Identical visible output laws do not settle the comparison.

## 5. What the tests warrant

When all common inputs are retained and the differing work consists of independent fair trials, the Shannon score is common input entropy plus expected completed trials. Under those assumptions an ordinary expected-output objective reproduces the institutional comparisons. The [general geometry](../../Ethical-Geometry-r1/Geometry.md) and [continuation tests](../../Ethical-Geometry-r1/Continuations.md) help specify what the next decision maker can change. The existence of an informative continuation does not establish that the actual apparatus supplies it or that its interests govern the whole.

The robust contribution is to identify which permissions, response channels and incentives connect a decision now to later production. Claims that truth, rehabilitation, expansion or independent authorship are generally selected by the geometry require separate support. The controls above should accompany any such claim.

### Independent checks

Run [check.py](check.py) with Python 3 and assertions enabled. It uses only the standard library and imports no original study code. It checks the two programme paths, the family of altered priors for even $m$ from 16 through 128, the junction witnesses and the 20-shift cap, all $3\cdot17^3$ combinations of modules and bridge caps, and selected control calculations. The Hill-order numerical root and square-root sums use floating point. The general statements above use the displayed arguments. This is a targeted audit of these mechanisms, not a line-by-line certification of every companion proof or an empirical study.
