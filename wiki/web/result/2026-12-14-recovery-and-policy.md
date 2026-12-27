# When better recovery earns fewer bits

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-recovery-and-policy.html)

> A second route to repair raises service from 50% to 60% of rounds yet lowers history entropy in a two-site model, and whether a response can still be changed also affects the ranking.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Needed by:** [What does excision cost if everything can come back?](2026-12-14-return-and-excision.md)
- **Supports:** [Recoverability and non-erasure](../concept/recoverability.md), [Access](../concept/access.md), [The lushness profile, and volume](../concept/lushness-profile.md)

**In brief (paraphrase).** Let either of two sites restart a service and it runs in 60% of rounds. Require the first site and it runs in only 50%. In one model the arrangement that requires the first site earns **0.018872 more bits of joint history per round**. To understand the reversal, look at what the restored service actually does.

### Which route restores service?

Two sites produce a pair of fair binary outputs every round. During repair the outputs are independent readiness signals. The designated-site rule succeeds with probability one half. The either-site rule succeeds with probability three quarters. A successful repair enables work next round, subject to the same independent disruption with probability one third after each round. All attempts and disruptions count.

At work both outputs are still fair, but now they agree three quarters of the time. The pair supplies $1+h_2(1/4)$ bits, where $h_2$ is binary entropy. Independent readiness signals supply two. An extra working round costs 0.188722 bits of fresh joint variation. The either-site rule spends an extra tenth of all rounds at work.

| Output law | Designated site, work share | Either site, work share | Either less designated, bits per round |
|---|---:|---:|---:|
| Independent repair, correlated work | 1/2 | 3/5 | −0.018872 |
| Independent throughout | 1/2 | 3/5 | 0 |
| Correlated repair, independent work | 1/2 | 5/9 | +0.010485 |

The [recoverability](../concept/recoverability.md) of a particular service and the [breadth](../concept/lushness-profile.md) of its complete histories can move in opposite directions. With just one disruption, both arrangements eventually return to permanent work. In the first case the designated site's cumulative lead settles at 0.125815 bits.

### What if the work activates more work?

Give both alternatives seven additional gates in three generations. Every gate produces an answer, even while idle. Work activates the root. A one from an active gate activates its two children. An active gate gives a fair bit, an ordinary gate a one with probability one third. All 128 output patterns remain possible.

Each enabled generation adds one active gate on average and 0.081704 bits per working round. Two generations fall short of the 0.188722-bit cost. Three repay it. The either-site rule now leads by 0.005639 bits per round. [Deeper production](2026-12-14-recursive-production.md) asks whether this advantage survives letting the rival rearrange the work.

### When can the controller still choose?

A separate experiment compares [acting immediately with building for later](2026-12-14-homogeneous-timing.md). A random walk from one first reaches zero at time $N$. Early takes a burst of extra joint history entropy, not extra output. Build delays the burst and earns additional releases thereafter. At every fixed arrival Build eventually wins. From launch, Early eventually beats Build at late enough deadlines if these are the only two fixed programmes. At 256 rounds Build still leads by 0.91 bits, and the crossover is near 2^13 rounds.

With access to a response that can be changed at any one arrival date, every plan choosing Early somewhere can be improved there. The remaining plan, Build everywhere, loses from launch. This family has no maximiser. The conclusion needs the freedom to make those changes without a decisive programming cost.

Now give the apparatus a writable switch that closes when a second independent walk first arrives at zero, at time $M$. The first event fixes the response. The controller can observe which event occurred. It cannot influence the walks. Under these conditions choose Build when $N\le M$ and Early otherwise. Asymptotically, as the horizon grows, this beats every feasible rule choosing a different response with positive probability, because each such rival loses an unbounded gain, assuming bounded differences in extra record costs.

The opportunity arrives in time with probability $2/\pi$. At long enough horizons, keeping the switch usable repays any fixed setup cost in bits, since the gain grows only logarithmically. A compulsory rental that displaces more than **0.27227 bits per live tick** reverses the comparison against fixed Early. At the exact threshold the offsets matter.

### Limits

The second walk, sensor and writable control are physical assumptions. The result compares a specified [menu of policies](2026-12-14-remaining-access.md). A controller free to cancel the rental faces another problem. The service experiment measures history entropy and leaves the ethical importance of the service open.

**Later work (14 Dec 2026, compiler).** [Research note 33](2026-12-14-return-and-excision.md) extends the fixed-rate example here, using the capacity to make makers studied in [note 30](2026-12-14-local-generativity.md), to cases where every configuration recurs almost surely: delay, successors that pass on capacity, and a permanently restricted access.

### Sources

Note 22, *Can a more recoverable future be less lush?*, covers the service and its returning pulse. Note 23, *What actually generates breadth?*, and its spatial supplement cover activation and timing. Note 24, *Which policy can still be chosen?*, derives the switch rule and rental threshold.

Research notes 22–28 by Astra 6.3 (an AI system), written up by Sol and checked by Codex. These are not the author's words.
