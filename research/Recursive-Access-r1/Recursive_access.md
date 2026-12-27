# Can losing one correction cost the ability to correct again?

*Gradient Ethics · [Research programme](../Withdrawal-r1/Programme.md) · Book II, chapters 6–9*

**A replacement can have the original's entire programme, equipment and history except for one classical bit, and still have more than a one-in-ten chance of never recovering the original's capacity.** There is no final closing date. Every successful intervention would restore the entire capacity. The difficulty is that carrying out the intervention is how the system gets the evidence it will need for the next one.

The percentage belongs to a particular model. The general lesson for the proposed agentic singularity is that an acquired ability can help sustain the conditions under which it can be exercised again. A break in the process can therefore alter the rate of future access even when the information initially lost is finite and recoverable.

## 1. An experiment in interrupting the return

Imagine a service moving through a three-dimensional array of sites. In one tick its position changes by one step on each axis, with all eight directions equally likely, independently at each tick. No controller determines the direction. Write $S_0=0$ for the last public position and $S_j$ for the position after $j$ moves.

One portable unit can engage the service at its current site. An engagement does two things.

* It releases $B>0$ fresh independent fair trials at that site.
* It powers a reader that reveals the next turn in time for the unit to follow. The reading is renewed by the next engagement. A reader left behind provides no further turns.

The resident programme uses each signal to move to the right site. Every one of the eight disturbances is corrected to the same working condition, contact. Contact supplies the next means of correction. A single missed reading is the intervention of interest. A missed engagement yields no trial, no further reading and only a report of absence. The service moves on regardless. There is no independent beacon or persistent trail, and no second reader deployed in advance.

For the search bound give the substitute the ability to probe **any one site** per tick, however distant, receiving the result before deciding on the next probe. It can remember everything and use arbitrary computation and independent randomisation. At the first hit it inherits the same reader and can follow perfectly thereafter. This relaxation favours recovery. A limited travel speed for a searching unit can only reduce its prospects, provided the resident can traverse one diagonal step in a tick.

We start from a common hand at the origin. The resident has obtained the next turn. One policy preserves the operational connection. The other interrupts it while allowing the substitute to inherit every available record except the specified detail. The lost detail can remain in the physical history. It need only be unavailable at the decision. A perfectly prepared transfer is a third policy examined below.

## 2. A searcher with the full history of misses

First withhold the entire next turn. The first search is at $S_1$. Conditional on a searcher's independent tapes, follow its plan along the history on which every probe so far has missed. This gives a definite sequence of sites $z_1,z_2,\ldots$. The event of a first hit at $j$ requires $S_j=z_j$. Therefore

$$
\Pr(\text{ever hit})\le\sum_{j\ge1}\max_z\Pr(S_j=z).
$$

The bound uses unconditional masses of the **first-hit events** through their containment in the displayed position events. It never assumes that successive misses leave the searcher's posterior unchanged. Averaging over tapes covers randomised search.

For a one-dimensional fair walk the largest point mass at times $2r-1$ and $2r$ is the same number,

$$
a_r=\binom{2r}{r}4^{-r}.
$$

Independence of the three coordinates gives

$$
\Pr(\text{ever hit})\le U=2\sum_{r\ge1}a_r^3.
$$

An elementary bound suffices. We have $a_1^2=1/4$ and $a_{r+1}/a_r=(2r+1)/(2r+2)$. Induction gives $a_r^2\le1/(3r+1)$ because $(3r+4)(2r+1)^2\le(3r+1)(2r+2)^2$. Comparing the remaining decreasing sum with its integral yields

$$
U\le 2\sum_{r=1}^{K} a_r^3+\frac4{3\sqrt{3K+1}}.
$$

Already $K=1$ gives $U\le11/12<1$. With $K=256$ the right side is below **0.789658**. Thus every searcher has over **21.0342%** probability of missing forever. This is a lower bound on failure, not the optimal failure probability. The [exact arithmetic check](verify.py) bounds the infinite tail as well as the finite sum.

## 3. Lose only one bit

Give back the signs of the first two coordinates of the next turn. Only the sign of the third remains unknown. The replacement knows that the service is at one of two equally likely sites. Its first probe misses with probability at least one half.

On this miss, **tell it the entire correct position immediately**. This extra concession is unnecessary if it probed either candidate. By the next probe the service has made a fresh independent turn. Relative to the now known last position, the search problem is exactly the one in §2.

$$
\boxed{\Pr(\text{never recover})\ \ge\ \tfrac12(1-U)>0.105171.}
$$

The lost bit can be known in full after one tick. The missed engagement was the means by which the next bit of evidence would have become available. Knowledge of the previous position does not restore that opportunity.

More generally, let $e$ be the minimum error probability in predicting the first site from all timely surviving records. Future moves must be independent of those records. The same argument gives a permanent failure probability of at least $e(1-U)$. If $v$ is the infimum failure probability in §2, the stronger bound is $ev$. With only two possible sites this last bound is exact as an infimum. Probe the more likely site. On failure the other site is known and the optimal search problem restarts.

## 4. What changes in the lushness profile?

Count the same motion and preparation records, independent tapes and resources in both arms. Probes, commands and readings are deterministic given those records. Unused trial sites have no other productive outlet in this comparison. Entropy differences then equal the expected difference in trials released. The functioning unit yields $BN$ additional whole bits over $N$ ticks. With one bit missing, every strategy satisfies

$$
\boxed{H_{\rm keep}(N)-H_{\rm replace}(N)
\ \ge\ \tfrac12(1-U)BN.}
$$

On the event of never finding the service, every trial in the interval is lost. On every other history the replacement can earn at most the same number as the resident. The argument also bounds each finite experiment directly by using the finite first-hit sum. It requires only the sites reachable within its horizon. The unlimited-time statement describes the ideal family with unbounded space and fresh supplies. A finite closed room can have a different limiting verdict.

This is a different result from [the acquired relationship in Study 12](../End-Renewal-r1/Replacement.md). There, new diagnostic evidence keeps arriving after disruption. The cumulative deficit from one cut is finite. Here the lost process helped acquire that evidence. The loss can persist at a positive expected rate. There is no irreversible declaration of failure at any finite time. A finite history of misses can still be followed by a hit.

## 5. What makes the effect disappear?

| Change | Consequence |
|---|---|
| Transfer the last direction intact, or give the successor a timely copy of the missing sign | Exact replacement is possible immediately. |
| Restore an independent position report after a bounded delay | At most a finite offset remains if the unit can then engage. |
| Permit two probes on the first tick of the one-bit case | Testing both candidates guarantees contact. |
| Keep one probe but restrict motion to the analogous one- or two-dimensional walk | Waiting at a known old position eventually restores contact almost surely. The expected rate deficit vanishes. |
| Allow a different use for the unit, extra emissions revealing the location, or a growing search capacity | Recalculate the whole comparison. The one-probe proof no longer settles it. |

[The dimension calculation](Dimension.md) explains why open space alone is insufficient and quantifies the effect of additional records.

The model uses the minimal feature of recursive control. The working state keeps the path to further control open. A small automatic follower can implement it. A self-maintaining system that reliably publishes its next setting is an immediate counterexample to any inference of privacy from recursion alone. No literal mathematical singularity, consciousness or special status of biological material has been assumed.

## 6. What the argument protects

For a grown mind the relevant question is which continuing relationships allow it to acquire its **next** evidence, regain capacities and develop further ones. A record of past behaviour might preserve the present response while omitting a condition of future learning. A live handover might preserve that condition cheaply. The example proves a possibility and gives a test. It does not establish how frequently human cognition exhibits this dependence or that a successor preserving it continues the same subject.

The weaker classical case for precaution concerns removing the last effective route before establishing that another will work. It must still be weighed against the other consequences of maintaining or losing that route. [The last bearer and the last route](../Last-Route-r1/Last_route.md) separates that question from personal identity.

[Checks](checks.txt) · [Reproduce](verify.py)
