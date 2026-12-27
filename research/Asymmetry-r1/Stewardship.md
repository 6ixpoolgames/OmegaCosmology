# When a dominant party benefits from giving up the last word

*Companion to [empowerment asymmetry](Asymmetry.md)*

**A party that cannot be punished can still prefer to surrender a veto.** The return comes from something another party can do before the veto would be exercised. If the stronger side can reproduce the work cheaply, or deliver an equally useful guarantee without transferring discretion, the result changes.

This is a test of one part of stewardship under capability asymmetry. Is there a reason to restore the weaker party's ability to direct some of its own work even when the stronger side can direct everything, and even when discretion restores an opportunity to offend?

## 1. A single encounter with no retaliation

A centre owns a plant with 20 positions. An operator with a previous established diversion can calibrate it. Both start from the same public record. There is one remaining run. No reputation, sanction or future threat can affect the centre.

* The centre can always calibrate for itself. This ties up eight of the 20 positions. It then completes twelve trials of its own. The operator separately completes three private trials and a fourth with probability one half. Separate production is **15.5** in expectation.
* If the operator calibrates, it gives up those private trials. All twenty plant positions become available. The centre can require calibration before any of its equipment is released. It cannot compel the earlier effort or take the operator's separate work. It has no transferable payment outside the plant.
* After calibration the operator privately learns which of eight projects needs its attention. The need is uniform conditional on every offer and allocation. The operator cannot change it to suit the offered positions. This private information comes too late for a fresh central assignment. The operator values trials for the indicated project. The other projects remain physically productive, and their trials count in full. There is no utility for someone else's trials in either party's private objective.
* The centre decides what to lock before the operator accepts. Each fixed position can be assigned irrevocably to any one of the eight projects. Alternatively the centre can hand over a switch, so the operator can route one position to whichever project it actually selects. All remaining positions serve the centre. The locks and available scheduling draws are common knowledge. The operator can refuse before making a commitment. On refusal the centre uses its own calibration.

The plant has five four-position modules. Handing over one switch occupies a whole module. One position is freely routed by the operator. The other three normally serve the centre. With probability $1/4$ a shared fault opens a second route on every released module. Misuse transfers one more position per module to the operator's project and knocks out the two remaining positions. The operator strictly prefers misuse whenever possible. Fixed assignments cannot activate that route. Unreleased modules can divide their four positions freely among fixed and central work. No additional position is available for isolating the fault within an open module.

The fourth private position's availability is unknown when the operator accepts. Any allocation lottery resolves and the wiring locks before the project need and fault are drawn. Neither can be used to choose the allocation. All these inputs are independent and enter the common history even if unused. Trials are independent fair bits. Count every position actually used, whatever its purpose. The difference in expected trial counts is the difference in whole-history log lushness. A trial on an unwanted project earns the same whole bit as a trial on a desired one.

## 2. Why fixed provision can fail

Let $q$ be the number of irrevocable fixed assignments and $x$ the number of switches released. A physical allocation satisfies $q+4x\le20$. No distribution of the fixed assignments helps more than any other in expectation. Each position matches the later project with probability $1/8$.

On any accepted plan the three expected returns are

$$
\begin{aligned}
U_{\rm operator}&=q/8+5x/4,\\
U_{\rm centre}&=20-q-7x/4,\\
H_{\rm plant}&=20-x/2.
\end{aligned}
$$

Each switch costs the centre one position plus three on the one-quarter fault. The whole loses only the two destroyed positions on that event. The additional position the operator takes was already productive.

The operator needs at least 3.5 in expectation. Thus

$$
q+10x\ge28,\qquad q+4x\le20
\quad\Longrightarrow\quad \boxed{x\ge4/3}.
$$

No fixed assignment of all twenty positions can attract the operator. **Even a centre willing to give away its entire output cannot buy the contribution through these fixed promises.** The obstacle is making a decision before learning what the position needs to be used for.

For a deterministic plan at least two switches are necessary. For lotteries whose results arrive after calibration, use expected counts in these linear inequalities. At least $4/3$ switches are still required in expectation. If the draw arrives before acceptance, test each accepted outcome separately. A rejected outcome returns the separate score.

The physical conclusion is about the effective ability to set the project. Asking the operator for its choice and then irrevocably obeying the answer implements that same ability. A system labelled centralised can do it.

## 3. What each objective chooses

| Deterministic plan | Operator | Centre | Whole |
|---|---:|---:|---:|
| Separate work | 3.5 | 12 | 15.5 |
| Any offer with no switch | Refused | 12 | 15.5 |
| Two switches and nine fixed positions | 3.625 | 7.5 | **19** |
| Three switches and no fixed positions | 3.75 | **14.75** | 18.5 |
| Four switches and no fixed positions | 5 | 13 | 18 |
| Five switches | 6.25 | 11.25 | 17.5 |

All illustrated accepted plans are strictly attractive to the operator. With two switches a minimum of eight fixed positions is needed even at indifference. That leaves at most 8.5 for the centre. With three switches no fixed assignments are needed. Each additional switch costs the centre more. Thus the centre strictly prefers three to self-supply and to every other deterministic arrangement. The whole prefers two. Reoffending occurs with probability one quarter on both.

**Lotteries.** By the participation inequality $q+7x/4\ge(7/40)(q+10x)\ge4.9$. With an unresolved draw, zero fixed positions and an average $14/5$ switches attain this cost. Use two switches with probability $1/5$ and three otherwise. The centre earns 15.1 and the whole earns 18.6.

The whole optimum instead reaches $20-2/3=58/3$. Release one switch and sixteen fixed positions with probability $2/3$, or two switches and twelve fixed positions otherwise. The average is $4/3$ switches. Both exact optima use acceptance at indifference. Each can be approached with strict participation by a small increase in the probability of the larger grant. One common fifteen-way draw implements both exact lotteries.

These are separate optimisations. A centre acting only for itself has no reason to choose the allocation that maximises the whole. Conversely, an authority using the whole ranking must actually control the positions it proposes to give away. A better score is no power to compel implementation.

## 4. The price of retaining a veto

Suppose the centre can cancel any assignment, including a promised switch, after calibration but before activation. The centre gets all twenty for itself by cancellation. There is no later interaction. If nothing can make a promise binding, the operator foresees cancellation and declines. The centre earns twelve. Given access to the locking mechanism, the same centre willingly gives up its future veto. This gains 2.75 private trials under the simple deterministic rule.

The extra option to **choose** a lock cannot reduce the best outcome. What costs the centre here is being unable to commit to leaving an earlier decision alone. A voluntary lock lasting just through the deadline suffices. A cost to install it must be charged. The simple plan remains privately worthwhile at an additional cost below 2.75 of the centre's otherwise productive trials, provided the cost leaves the offered jobs intact.

That is a limited argument for self-restraint without reciprocal punishment. The operator's unperformed calibration still matters. If the centre has already obtained it, the argument arrives too late.

## 5. Ways to break the result

**Cheaper replacement.** Let the centre's own calibration cost $C$ instead of eight, with all other opportunities unchanged. The best separate outcome gives the centre $20-C$ and the whole $23.5-C$. With the above lotteries, the centre strictly benefits from delegation exactly when $C>4.9$. Some delegation strictly improves the whole exactly when $C>25/6$. At $C=4.5$ the two rankings disagree about whether to restore control at all. At $C=4$ neither favours it. Fractional costs can be implemented with common recorded availability draws after the decision.

**A timely alternative channel.** Give the centre an independent timely reading of the project and a protected conditional assignment device. It can promise four matching trials without opening the vulnerable switches. The operator strictly accepts. The centre earns sixteen. The whole earns twenty. If instead only the operator can choose the reading sent to the device, the operator retains the effective last word over those jobs. The two arrangements differ on who can change their destination.

**Advance warning of the fault.** A binding mechanism able to read the fault before release can open five switches only when sound and keep everything central otherwise. The operator expects 3.75 and strictly accepts. The centre gets 16.25 and the whole gets twenty. This retains discretion on the sound branch while avoiding the opportunity to divert.

**Less uncertainty.** In the fixed arrangement let the most likely project have probability $\pi$. The greatest expected private value from $q$ fixed positions is $\pi q$. For $N$ positions and outside value $a$, fixed provision is feasible at indifference exactly when $\pi N\ge a$. With switches available, the necessary inequality becomes

$$
\pi N+(5/4-4\pi)E[x]\ge a.
$$

If $\pi N<a$, a transfer is necessary for this offer to work, and can help only if $5/4>4\pi$. At eight equally likely projects the previous bound follows. Even the generous benchmark of a **safe** switch with no diversion gain would still require some local discretion here. The result does not rely on the operator valuing the opportunity to offend. If the operator can freely decide which project to value in response to the offer, four positions fixed on any one project can suffice. The timing and independence of the private need do real work.

## 6. Limits of the analogy

All finite inequalities survive surrounding the plant with arbitrarily much unrelated output controlled by the centre. The important qualification is that it cannot substitute that output for the operator's own work or use it to supply a new guarantee. The centre is overwhelmingly powerful in aggregate yet still depends on one particular contribution. Remove that dependence and this derivation of restraint disappears.

This model secures consequential choice over some future uses of work. It cannot establish a universal need for independent valuers. A standing charter or an automatic device may reproduce the same decisions. Nor does a later private project represent every form of revising one's ends. The result identifies a particular cost of permanent control when a decision must remain responsive to an aim that is settled later.

[Empowerment asymmetry](Asymmetry.md) · [Verification](verify.py) · [Results](checks.txt)
