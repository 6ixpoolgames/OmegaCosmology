# A cooperative arrangement that earns its cost on every history

*Study 25 · [General result](Relations.md) · [Trust](Trust.md) · [Numerical checks](checks.txt)*

**A contribution can be worth securing in every circumstance even if checking one agreement consumes nearly all its output.** A batch of simultaneous commitments lets the institution put a hard ceiling on total checks without weakening anyone's individual incentive to tell the truth. In the example below every participant strictly prefers to enter and every relay strictly prefers accuracy. The gain is at least 44 bits per hundred workshops at every positive finite order.

## 1. The problem we had left open

In [Study 17](../Ethical-Geometry-r1/Joint.md) a contributor privately values work on the project they will endorse. They can perform seven trials alone. The institution can perform two. Together they can perform twelve. Eight concern one of two projects. Choosing the more productive project $C$ adds two further trials. Both $C$ and the contributor's later endorsement $L$ are independent fair bits. The contributor receives eight if the project matches $L$, zero otherwise. The institution chooses $C$ whenever still free. That yields only four expected trials for the contributor, so they decline.

Binding the decision to a relay's report of $L$ can earn participation. The relay values a zero report at one private unit. A proved false report costs it four. A sealed record of $L$ becomes available for checking only after the project is fixed. Half the ordinary routes are lost to reset before reporting. A spare costs $r$ fresh trials of other work. An actual comparison of a zero report with the sealed record costs $c$ trials. Transfers only reassign an existing stock.

At $r=4,c=10$, [one isolated workshop](../Ethical-Geometry-r1/Assessment.md) can profit from participation at Shannon and still lose at order two under every entry mechanism in that study. One checked shift can absorb most of the work. Can the institution change that geometry?

## 2. A common physical batch

Give the institution 100 simultaneous workshops on the same terms. The following scheduling powers are explicit additions to the isolated experiment.

1. Exactly 50 routes face reset, selected uniformly after entry. Bind the 50 surviving sites. Protect and bind 26 of the 50 others, chosen uniformly. Keep 24 decisions free. Roles are assigned independently of projects. An individual refusal leaves that site's outside work in place and does not change the draws for anyone else.
2. Choose an independent, hidden uniform subset of 20 of the 76 binding sites. Seal the selection until every report is committed. Compare a report with the late record only if the site is selected and reports zero. Relay decisions cannot affect the selection. Each relay gets paid for its own report. There is no opportunity for outside payments or early leakage.
3. The institution commits to the wiring, checks and penalties before contributions. No one can rescind them when a comparison proves inconvenient. A common schedule can implement the selection by a random permutation. Use an additional independent ticket per site for the comparison with uncoordinated checks below. Include all schedules, tickets, endorsements, productivity bits, reserve and sealed records even when they are not used. Their joint law is common. The deterministic choices and messages add no further randomness.

All displaced work is charged in the same units of fresh fair trials. Keep an independent reserve on both sides big enough for the most expensive schedule, for example 14 trials per site. The reserve has no other use in the participants' private objectives. Include it when calculating absolute breadth. The apparatus and common scheduling tapes are available to both alternatives. Any net extra cost of implementing the coordination is bounded explicitly below. This example does not turn 100 mutually exclusive histories into a common pool. It uses 100 actual sites operating on a single history.

### Decisions after adaptation

A relay with $L=1$ gains $1-4(20/76)=-1/19$ by reporting zero instead of one. If $L=0$ reporting zero already strictly pays. So all binding reports are accurate. The contributor's private expectation from entering is

$$
8(0.76+0.24/2)=7.04>7.
$$

Both decisions are strict. On free jobs the institution chooses $C$. When free output is higher in every affected circumstance, every increasing breadth comparison here favours that action. If binding can be revoked, control returns to $C$ and participation fails. Without checks, reports are always zero. Without backups only half the assignments can be informed and binding, giving at most six private trials in expectation. None of the three provisions is enough on its own under these controls.

### Count the actual record

Write $M$ for the number of binding jobs with $L=C$ and $A$ for the number of selected zero reports. Against 900 separate trials, the net gain on a complete tape is

$$
\begin{aligned}
\Delta &= 24(14)+76(12)+2M-26(4)-10A-900\\
       &=44+2M+10(20-A)\ \ge\ 44 .
\end{aligned}
$$

The minimum is attainable. All binding jobs can disagree and every selected report can be zero. The mean gain is $44+76+100=220$ bits since $\mathbb E M=38$ and $\mathbb E A=10$. Even charging all 20 inspections whether or not used leaves the floor unchanged and a mean of 120.

By [the comparison theorem](Relations.md), **the whole-record gain is at least 44 log bits at every positive finite order**. This holds with arbitrary other common production contingent on the tapes, provided it cannot change the incentives, cost or response opportunities. A fixed extra implementation cost below 44 displaced bits leaves a positive uniform margin. At 44 there is still strict gain at every finite order on the original full-support tapes, but no positive uniform margin. Repeating the fixed design on fresh batches with intact stocks gives at least 44 bits per completed batch. This rate assumes the specified renewal of supplies.

### Change the correlations alone

Keep the binding and backup assignments. Give each binding site a separate hidden independent chance $20/76$ of being selected for checking, instead of the fixed quota. These draws can use uniform 19-way tickets. The marginal probabilities, incentives, participation, physical cost per check and Shannon gain of 220 are unchanged. Extremes of total cost have changed.

All input tapes can be uniform in the full description. The order-two gain equals $-\log_2\mathbb E\,2^{-\Delta}$. In either schedule $M$ is independent of the zero-report pattern because $C$ is fair and independent. Write $a=10/76$ for the individual probability of an actual check. Thus

$$
\begin{aligned}
J_{\rm independent}&=2^{-244}(5/8)^{76}(1-a+a\,2^{10})^{76},\\
J_{\rm quota}&=2^{-244}(5/8)^{76}\left[(1+2^{10})/2\right]^{20}.
\end{aligned}
$$

The first exceeds one and the second is below one. Order two rejects the independent scheme against separation and favours the quota. The differences from separate operation, in log bits per batch, are

| Schedule | Worst tape | Shannon gain | Order-two gain |
|---|---:|---:|---:|
| Independent selections | −516 | 220 | −242.795 |
| Fixed quota | +44 | 220 | +115.505 |

The theorem compares the quota to separation. Low orders can reward unusually inexpensive histories in the independent arrangement. The quota need not beat independent checks at every order.

## 3. A general threshold for this family

Suppose separated work produces $F$ trials at a site. Free joint work yields $G$, binding work at worst $B\le G$. Let $f$ be the fraction that must be bound to secure entry, $s$ the surviving fraction, and $\tau$ the audit probability needed to prevent a profitable false report. Here $f=3/4$, $s=1/2$, $\tau=1/4$. Use actual fractions $x\ge f$ bound and $y\ge\tau x$ selected for potential audit, both fractions of the whole batch. Allocate surviving routes first. The worst per-site surplus is

$$
G-F-(G-B)x-r(x-s)_+-cy.
$$

For the minimum to be attained, the least productive assignment and a report triggering a check must be jointly possible on every binding site. This holds in the example. The expression decreases weakly with both fractions. Its supremum as quotas are made finer and participation and reporting approach their incentive thresholds is

$$
\boxed{G-F-(G-B)f-r(f-s)_+-c\tau f.}
$$

A strictly positive value permits strict entry and truth for sufficiently large batches when $f,\tau<1$ and the incentives are strict just above their thresholds. A negative value rules out this uniform guarantee within the stated quota family. More generally, for binding roles determined in advance of reports and a secret audit list independent of projects and reports, each informed binding relay must have selection probability at least $\tau$ if truthful reporting is required in every such role. Expected checks on an all-zero report vector therefore reach at least $\tau xN$. Some realisation reaches at least that many. A uniform quota attains this lower bound up to rounding. A mechanism that can use information about the projects or other reports has a different constraint.

At the original prices the limiting floor is $5/8$ bit per site. With $r=4$ the audit price boundary for a positive uniform floor is $c<40/3$. Shannon alone would allow $c<104/3$ under the limiting assignments and checking only zeros. The interval between the two thresholds measures a real exposure to the worst histories on this apparatus.

## 4. Two other relationships in the same class

**A credible exit that nobody exercises.** In [the hold-up game](../Justice-r1/Investment.md), the owner of the measuring head can give up three private trials to calibrate. An available exit after investment changes the cheapest offer the partner can make and keep the head. With the connector disconnected, the offer is two either way so calibration is refused. With four extra outside trials after calibration, the offer rises from two to six, covering the three sacrificed trials. The partners book in both settings. Output rises from 13 to 18 bits and nobody leaves. At the separate bank setting in §6, an extra installation actually destroys one bit holding calibration fixed. It still beats disconnection 17 to 13 by inducing investment. A finer restriction secures the same investment without the bank and wins 18 to 17. Counts are uniform in each calculation, so all positive orders give all three signs.

**Limited power to overrule a later end.** In [the plurality experiment](../Plurality-r1/Plurality.md), unrestrained authority chooses $C$ and the contributor declines. A protected switch following the contributor's nomination earns eight against seven. The joint rig then yields at least twelve against nine on every tape. It earns at least three bits per site at every order before additional costs. The power to nominate could be implemented by a binding charter. The conclusion concerns who can actually revise the choice at the deadline. The number of legal or biological persons has no separate coefficient.

## 5. Where justice still depends on the order

In [the three towns](../Justice-r1/Justice.md), take independent readiness with probability one half. All eight rosters then have equal probability. Expand the agreement with two modules, divert one, or divert none. Let $h=0,1,2$ count the modules *saved* compared with full expansion. Subtract the same six reserve trials. Full attendance produces at most $30+h$ trials and exactly two towns on bridge $e$ produce at most $24-d_e$. Here $d_e$ positions on that bridge are blocked in advance. Summing the three pair participation constraints gives $\sum d_e\ge4h$. The bound is attained by blocking $4h$ positions on just one bridge and using a different bridge for the joint run. Other rosters are unchanged. Breaking up gives at most 28 on the full roster and cannot improve a pair beyond 24, so expansion dominates breakup.

Put $t=2^{1-q}$. For $q>1$, minimise the sum of $t$ raised to the work in each roster. Relative to expansion, losing the bridge positions increases this sum by at least $4h(-\ln t)t^{24}$, using $e^z\ge1+z$. Saving the modules reduces it by at most $h(-\ln t)t^{30}$. Expansion wins. At one it wins by at least $3h/8$ bits against each alternative with $h>0$.

For $q<1$, maximise the sum. At fixed total reduction $4h$, convexity puts the largest sum at an extreme allocation, with all reductions on one bridge. Extra reductions only hurt. The attainable total for the four affected rosters is

$$
t^{30+h}+2t^{24}+t^{24-4h}.
$$

Strict convexity in $h$ leaves only the two endpoints. Restriction wins exactly when $t^{32}-t^{30}>t^{24}-t^{16}$, or

$$
t^{14}>1+t^2+t^4+t^6 .
$$

Dividing by $t^{14}$ leaves a strictly decreasing right side and one crossing on $(1,2)$. Thus pure restriction wins for $0<q<0.8127076812\ldots$ and full expansion above the crossing. At equality the two endpoint scores coincide. These conclusions hold over the module, cap and division choices in the model. A common independent assignment tape cannot improve on the best setting since the conditional power sums combine with positive coefficients. A timely roster signal or different equipment changes the comparison.

The lost pair positions and the saved full-roster production occur in different circumstances. Their trade is real, and the order controls how much it matters. The result confines the stronger conclusion to the relationships that earn it.
