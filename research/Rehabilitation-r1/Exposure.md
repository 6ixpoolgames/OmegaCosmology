# How much risk can the rest of the field bear?

*Collateral damage and the smallest grant in [the junction study](Rehabilitation.md)*

**A loss that the two contracting parties do not bear can reverse the whole ranking while leaving every one of their choices unchanged.** In the original three-section apparatus there is an exact threshold above which no programme of renewed access improves on exclusion. The threshold depends on the smallest available permission.

## 1. Charge the rest of the field

Return to the original permissions without a private award on refusal. Add an automatic line used by others. Each diversion on a fraction $x$ of the junction destroys $Dx$ trials there in expectation. One can implement a fractional loss by disabling an integer number of positions and using a common retained draw for one further position. The loss carries no information about the magnitude of the private opportunity. Neither customer nor operator benefits from those trials. Nothing else changes.

The customer still takes a block on which it expects service three quarters of the time. Whole production at full scale on such a shift now gains

$$
R=15-D/4 .
$$

The strict two-state policy of the [main study](Rehabilitation.md) has continuation scores

$$
H_F=\frac{16}{9}(R+1),\qquad H_P=8+\tfrac12H_F .
$$

At $D=80$ each full job costs five bits on average. Starting at full authority loses $64/9$ bits over the remaining programme. Starting at one section gains $40/9$. The full job is the reason the operator will serve the earlier small job. Both contributions belong in the comparison from the original record.

## 2. An exact cutoff with three sections

Under the original control menu there exists a programme with positive whole gain in a sequentially rational equilibrium exactly when

$$
\boxed{D<708/7.}
$$

The lower construction uses a scheduling lottery after the first shift. Strict incentives suffice at any strict inequality with adequately fine tickets. The upper bound allows every public history and lottery.

### Upper bound

At $D=708/7$, $R=-72/7$. Write $v,w$ for the expected current private work and whole gain respectively. On a two- or three-section job, the [private value bound](Bounds.md) implies that the high temptation is always taken. With the low temptation refused,

$$
w+\tfrac87v=x(-72/7+144/7)\le72/7.
$$

Additional low diversions reduce this expression, since each gains $6x$ privately and loses $(36+D)x$ in whole work. On one section, perfect service gives $8+(8/7)2=72/7$. Even the high diversion would reduce this expression, because $36+D>(8/7)48$. Inactive shifts contribute zero. Thus for all continuations, including immediately after acceptance before the temptation,

$$
H+\tfrac87 V\le144/7.
$$

At an accepted job where even the high temptation is sometimes refused, the grant must be one section. The operator can serve both opportunities and receive two plus at least sixteen in continuation value. Hence $V\ge18$ and the bound implies $H\le0$ from that decision onward.

Before the first such job, every active job takes the high opportunity for sure and has nonpositive expected current gain. Idle shifts add nothing. Split the history at the first accepted job of the indicated kind, before drawing the temptation. The remaining expectation is nonpositive, as is everything earlier. Bounded flows and geometric stopping cover histories that never reach that job. The same upper bound holds at larger $D$.

### Attainment from below

Begin with one section. A diversion ends eligibility. After service and another shift start the ordinary two-state policy at full authority on 31 of 32 equally likely tickets and on probation otherwise. The next private value is

$$
\tfrac{31}{32}\tfrac{292}{9}+\tfrac1{32}\tfrac{164}{9}=32.
$$

The largest temptation on the initial job is sixteen. Service is optimal at equality. The initial whole gain is

$$
8+\tfrac12\left(\tfrac{31}{32}H_F+\tfrac1{32}H_P\right)
=\frac{708-7D}{32}.
$$

For $D$ below the cutoff, slightly increase the probability of full authority to make service strictly optimal while keeping the gain positive. The comparison concerns the available policy at the initial record. An authority that cannot commit to a later costly release faces a separate credibility question.

## 3. Is the cutoff universal?

No. Give the same proportional technology finer grants. Use a final phase of full operation until the next diversion, then permanent exclusion. Its private and whole values at entry are $V_0=144/5$ and $H_0=8R/5$. This continuation can have very negative whole value.

Prepend a small job of size $x=V_0/120$. Service leads to the promised continuation. Diversion ends access. The high temptation pays $48x=0.4V_0$, strictly less than the stake $0.5V_0$. The customer and operator strictly prefer the job. Repeat the construction backwards. With $n$ preparatory jobs remaining,

$$
x_n=V_{n-1}/120,\quad V_n=(11/20)V_{n-1},\quad
H_n=24x_n+\tfrac12 H_{n-1}.
$$

Solving gives

$$
\boxed{H_n=2^{-n}\left[\frac{576}{5}\big((11/10)^n-1\big)+\frac85R\right].}
$$

For any fixed finite $D$, some finite number of preparatory jobs gives a positive result. The first release is tiny and the chance of reaching the risky phase is $2^{-n}$. The gain itself tends to zero as $n$ grows. There is no positive gain at zero risk.

For example at $D=120$ the three-section apparatus cannot win. In the finer apparatus three preparatory jobs suffice. The first grant is $0.0726$ of a junction and the expected gain is $1.7664$ bits. A common choice of sufficiently many subunits implements each finite rational schedule by scaling all trial counts together and reporting in the original units.

Each resolution defines a different starting apparatus. Within each comparison exclusion has the same hardware as reinstatement. This is no proof that a fixed machine has arbitrarily fine permissions.

## 4. Charge each opening

Suppose every preparatory job also displaces $k$ other trials, independent of its size. The institution pays this cost only on shifts actually reached. The score of the constructed programme becomes

$$
H_n-2k(1-2^{-n}).
$$

At $D=120$ and $n=3$ the margin for that charge is about one trial per opening. Any fixed $k>0$ eventually defeats the sequence as $n$ increases. This calculation tests the construction, without claiming a ceiling over all other programmes with overhead.

The conclusion concerns finite expected loss to separate work. Destruction of the junction itself, harm that changes subsequent survival, and irreversible loss of other agents require new continuation laws. Substituting a fixed charge for those consequences would assume away much of the problem.

[Policy bounds](Bounds.md) · [Verification](verify.py) · [Results](checks.txt)
