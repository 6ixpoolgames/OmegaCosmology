# When truth, restraint and a backup are worth nothing separately

*A joint test of [the geometry of ethics](Geometry.md) · [Voluntary calibration](../Plurality-r1/Plurality.md) · [Leverage](../Asymmetry-r1/Asymmetry.md) · [Continuity](../Live-Archive-r1/Live_archive.md)*

**In this workshop every single reform and every pair of reforms has zero attainable gain. Together they raise expected log lushness from 9 to 11.5 bits above the common background. The improvement does not depend on anyone valuing honesty, restraint or continuity for its own sake.**

## 1. One rig

Take the voluntary workshop of Study 10. Working separately gives the contributor seven trials of their own choosing. The institution runs two more. Together they could run twelve, including eight on one of two incompatible projects. Choosing the more productive project $C$ opens two further trials. The contributor cares about the number run on the project $L$ they endorse. They must commit to joint calibration before learning $L$. Both $L$ and $C$ are independent fair bits. A contributor indifferent between entry and working separately accepts for this example.

The institution seeks whole-history log lushness both before and after entry. It chooses $C$ whenever free to do so. A costly promise to honour $L$ must be physically binding. The contributor knows the mechanism. Approval, votes and penalties carry no independent weight in the whole score.

Provide three optional changes to the same apparatus.

1. **A binding control.** Before entry the institution can commit the rig to follow a relay's binary report on selected runs. On the other runs the institution learns $C$ and directs the work itself. The control has no information about $C$ when it commits to the report. The relay has no way to select either project without the binding control.
2. **A check after the run.** On a binding run the relay sees $L$ and can report either setting. It earns one private unit for reporting zero and loses four for a proved false report. Transfers only reassign a fixed stock. The choice of project is irreversible before an independent sealed record of $L$ opens. The institution can commit to comparing it with the report with probability $v_0$ after zero and $v_1$ after one. Each actual check displaces $c$ trials elsewhere. The relay knows these probabilities but cannot see the checking draw in advance. At indifference it reports accurately.
3. **A protected record.** On half the runs the route to the relay already survives. On the other half a scheduled reset will clear its input before use. A spare register can carry the endorsement through the reset at cost $r$ displaced trials per protected run. Without it the relay cannot tell the two endorsements apart. The sealed record opens too late for control.

The institution chooses binding, backup and checking rules before entry. The reset schedule and binding assignment are resolved after entry and before the endorsement. They cannot be selected in response to either project bit. The relay knows whether it is directing a binding run. There are no rewards for refusing to calibrate, substitute payments, other timely routes or unpriced verification. There is an independent reserve of work for the stated costs. Check and scheduling tapes, the project bits, the sealed record and all other common randomness are present on both paths. The deterministic decisions add no extra history entropy. The absolute comparison includes the reserve. Subtract its common baseline in the numbers below.

## 2. Three constraints on the same runs

**Truth.** A relay seeing $L=0$ always prefers zero. With $L=1$, a false zero earns $1-4v_0$ and a true one earns zero. The least costly reliable rule is $v_0=1/4$, $v_1=0$. It checks one report in eight on average. A weaker check on zero gives a constant report. No check after one can deter the profitable lie. Thus accurate control costs $c/8$ per informed binding run. A constant report is independent of $L$. It does no better for entry than free control and loses output against $C$.

**Restraint.** Write $x$ for the probability of a binding run with a surviving input and a truthful relay. On such a run the project matches $L$ with certainty. On any other run it matches with probability at most one half under the available rules. Entry requires

$$
8[x+(1-x)/2]\ge7,\qquad x\ge3/4.
$$

Every informed binding run supplies thirteen whole bits on average, since the two projects agree half the time. Free control supplies fourteen. An uninformed binding run is weakly worse than free control for both objectives. One additional unit of informed binding probability therefore costs one expected whole bit in foregone selection of $C$, even before checking or protection.

**Continuity.** At most $1/2$ of the runs can supply an informed binding decision without a spare. At least $(x-1/2)_+$ must use one. Use all ordinary routes first and supply only the shortfall. No run needs two spares.

## 3. The exact comparison

All three lower bounds can be attained together. Conditional on securing entry, maximise

$$
14-x-\frac{c}{8}x-r(x-1/2)_+,\qquad 3/4\le x\le1.
$$

The best choice is $x=3/4$. Bind the ordinary half, protect and bind half the reset runs, and use free control elsewhere. Check one quarter of zero reports on those binding runs. The best gain over separate work, including the option of declining the scheme, is

$$
\boxed{\left[\frac{17}{4}-\frac{3c}{32}-\frac r4\right]_+.}
$$

At $c=8$ and $r=4$ the gain is $2.5$ bits. Joint work pays strictly when $3c+8r<136$. At the boundary joint and separate work tie. A strict private preference for truthful reporting or entry can be obtained by tiny increases in $v_0$ and $x$ inside the profitable region, with sufficiently fine paid-for scheduling. The formula gives the limiting gain if ties are unfavourable.

| Missing capability | Best chance of honouring the contributor's project | Best whole production at the example prices |
|---|---:|---:|
| Binding control | $1/2$ | 9 |
| Checking | $1/2$ | 9 |
| Protected record | $3/4$ | 9 |
| None | $1$ possible, $7/8$ chosen | 11.5 |

The chances refer to a proposed joint run. In the first three rows the contributor instead works separately. The institution can leave every unused option idle. No policy using only one or two changes can secure entry. No single extra piece of hardware has a positive gain when tested against the original system in isolation.

## 4. Change the geometry

* If calibration can be compelled with no other effects, unrestrained selection gives fourteen. The whole case for this package disappears on that apparatus.
* If the input already survives on a fraction $s$ of runs, the spare costs $r(3/4-s)_+$ in the optimal comparison. Beyond $s=3/4$ its marginal value is zero.
* If the relay gains nothing by false reporting and is known to report accurately, the checking cost disappears. If the relay can evade all penalties and still wants zero, evidence alone cannot induce truth.

The additional premises matter. A participant able to encode the endorsement directly in the lock could bypass the relay. A trustworthy advance reading of $C$ could make selective binding cheaper. A reserve with its own contingent effects requires a new calculation. The proof establishes a joint effect under this particular mechanism.
