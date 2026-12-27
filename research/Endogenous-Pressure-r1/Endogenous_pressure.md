# Can making generators make further generation necessary?

*Omega Cosmology · Research note 56 · 18 December 2026 · Book I §§2.2, 8 and 9 · Book II §4*

**Yes, when descendants compete for a common resource. A construction rule can spread while building is optional and leave conditions in which no shallow rule can replace itself. If the claims on that resource outlast the population that created them, stopping together can end the lineage.**

The previous experiment supplied the chance that a stored charge would survive. Here every parent begins with enough storage. The number of successful handovers determines the shortage that the next generation faces. No gate tests depth, usefulness, entropy or the history of a rule's success.

[Proofs](Proofs.md) · [Exact checks](verify.py) · [Results](checks.txt) · [Research note 55](../Strong-Prototeleology-r1/Strong_prototeleology.md)

## 1. What the descendants inherit

Keep the pulse experiment from note 55. A workshop can turn its neighbour into a workshop. The new workshop can build the next one. A limit of zero keeps the founder working without building. A limit of two lets the founder and its child build. Each conversion occupies two stations for a round.

Each station sends two equal pulses in a round. A working workshop sends them to different ports half the time. An ordinary station does so once in sixteen. Each station engaged in conversion does so once in sixty-four. The first direction is fair. All stations, including those on unused lines, continue producing.

At handover, two different output pairs are sampled uniformly after production. The first charges the two empty ports. Each can hold one unit. The second fires them. A port needs two units to start a successor. The parent then retires.

**Change one physical feature.** There are K protected storage positions and room for twice as many lines. One position holds the two charges of one line until firing. Unprotected charge is lost. When more than K lines request service, select K uniformly without advance notice. The process allocates storage without reading the construction rule.

Write x for the extra requests per protected position. At the start there is one request per position, so $x=0$. If there are 116 requests per 100 positions, $x=0.16$. The chance of getting storage is now $1/1.16$.

If the firing pair stays together, one successor starts with or without storage. If it splits, only the receivers with an earlier charge can start. Let q be the chance of a split on firing, and w the chance the earlier pair split given that the firing pair split. The mean number of starts per parent is

$$
m(x)=1+\frac{q(w-x)}{1+x}.
$$

**A rule can replace itself on average precisely while $x\le w$.** This follows by counting successful starts. A rule with a larger w can tolerate more demand.

Suppose vacant places release their claims immediately. In the deterministic population limit, start with one occupied line per protected position and copy a single rule faithfully. After s seasons,

$$
x_s=w[1-(1-q)^s].
$$

A rule's own success takes it towards the limit of the conditions it can tolerate. A shallower rule with a smaller w can grow at the original present and decline at the later one. In a mixed population with faithful transmission, the highest w initially represented sets the limiting pressure. The proof needs no initial majority.

This mechanism has a relative in [resource competition theory](https://pmc.ncbi.nlm.nih.gov/articles/PMC2041898/). A competitor can drive a shared resource below another competitor's requirement. The specific questions here concern how the ability to make further builders changes this requirement and how much whole-field breadth follows from it.

## 2. Start with no builders

Now use a finite population. Start every founder at depth zero. Its construction mechanism is present but disabled. Each transmitted limit has a 1% chance of moving up one step and a 1% chance of moving down one. Outward attempts stay at the endpoint. The inherited rule builds on a fair positive command whenever the limit allows it. All limits from zero to sixteen are accessible.

We used sixteen rounds, seventeen stations per line, 100 million storage positions and 100,000 seasons. These deliberately large finite numbers make rigorous probability bounds informative. No large population was simulated.

For each season, inspect the demand before production. Test what an incoming parent could achieve at that demand, even if it knew the entire previous history and could schedule its builds freely. The test asks whether each strategy can supply **one expected successor**. It grants the rival more freedom than the inherited rules use.

| Conditions produced | Ordinary inheritance | Comparison |
|---|---:|---:|
| No depth-two schedule can replace itself, but a deeper schedule can. Test loads from $1/7$ to 0.20. | Over 84% | Under 0.12% with every parent limited to two builds |
| No depth-three schedule can replace itself, but a deeper schedule can. Test loads from 0.164 to 0.20. | Over 45% | Under 7% with family sizes randomly reassigned |

The percentages are bounds on the expected fraction of seasons in the stated intervals. Outside them, further cases can qualify. A schedule that builds in the first seven rounds can replace itself throughout both intervals.

The second comparison is especially informative. Keep all the same errors. Count exactly the same successful starts at the handover. Randomly assign the resulting family sizes, including zeros, to the parents before copying their rules. This removes the association between a particular rule's production and how many copies it gets. The random assignment is drawn and recorded under both settings. Future production can now diverge.

The first comparison also establishes a gain in **whole-field lushness**. Over the experiment, ordinary inheritance earns more than ten extra bits per protected position per season on average against every depth-two schedule in the model. This counts unoccupied stations, failed transfers and the unused portions of the shared supply. It uses the direct preparation of pulse pairs in note 55.

## 3. What if everyone stops together?

With immediate release, collective withdrawal works. The population can shrink. Every protected parent produces at least one successor, so at least K lines survive. The need to keep building concerns replacement at the attained scale.

Now let installed contacts continue to carry ordinary traffic after their original occupants leave. They keep requesting service until disconnected. Allow parallel connection of new lines but at most eight disconnections a season. This is a separate physical hypothesis. It can be replaced by a measured bound on how soon enough storage can be freed.

Start again with depth-zero founders. The chance that demand first crosses 16.4% above supply within 25,000 seasons and lands no higher than 16.65% above supply exceeds $1-10^{-18}$. If no parent can build past three generations, the probability of crossing at all by then is below $10^{-59}$. The interval is a test applied to the histories. No controller uses it to decide what to build during this initial experiment.

**Compare two courses from exactly the same crossing state.** Both can decline further expansion. Every original parent retires.

| Course over the next 50,000 seasons | Probability bound |
|---|---:|
| Keep the inherited rules and copying errors. Accept successors up to the installed capacity. | Extinction below $10^{-29}$ |
| Let everyone coordinate, but allow no parent to build past three generations. | Survival below $4\times10^{-22}$ |

This time there is no requirement to preserve population size. One remaining descendant would suffice. The equipment cannot release enough storage before the population runs out of descendants.

The ancestry test is stronger still. The chance that even one surviving line has 24 or fewer seasons of **actual fourth-generation construction** among its ancestors since the crossing is below $6\times10^{-15}$. The test counts what ancestors did. An unused permission contributes nothing.

The rate of release matters. If the best shallow mean is at most $1-\delta$ while the overload lasts, an initial population N has survival probability at most $N e^{-\delta s}$ after s such seasons. Comparing this time with the earliest possible relief gives a physical test for when an accessible retreat disappears.

## 4. Does this pressure select for lushness?

Here the answer depends on which rules can arise. In the inherited fair-command family, depth nine yields the most bits per occupied line while depth ten tolerates the greatest demand. There is a mismatch.

A stronger result is available when the controller can choose its timing. Return to immediate release. Keep the same storage allocation and admission rule. Let every controller decide whether to build before each round's output, with access to earlier records. The common command stream remains present.

**Building in every round except the last two maximises the joint entropy of the entire population history.** This holds for every integer K, every season length of at least sixteen rounds and every finite number of complete seasons. The proof gives the alternative its full advantage from leaving more descendants where charge is unavailable. At most half the parents can be unprotected. The largest future return on that advantage falls short of the immediate cost.

The table asks how little additional breadth would suffice to replace one line, compared with the common ordinary production of its stations. For sixteen rounds the maximum is about 73.995002 bits.

| Extra requests per 100 storage positions | Required extra bits per occupied line, lower bound |
|---:|---:|
| 0 | No building needed |
| 16 | 22.98 |
| 20 | 36.59 |
| 24 | 62.13 |
| 25 | 72.15 |
| 25.157600577… | Within two billionths of a bit of the maximum |

The final demand is the level produced in the deterministic limit by that optimal schedule. A population containing it and permitting faithful copying of all available schedules reaches at least this pressure in that limit. It would be a mistake to assign that pressure to the preceding experiment with noisy fair commands.

There is a strict exception to perfect agreement. If every earlier pulse pair stayed together, using the final round to convert one more station can increase the mean number of successors at this demand while losing breadth. The history is rare. For longer seasons the absolute gap between maximum breadth and the least needed at the optimal schedule's pressure tends to zero, even when strategies concentrate construction on selected histories. The bound in [§8](Proofs.md) accounts for adaptive timing.

## 5. What has and has not been derived

The direction of the feedback comes from three facts in this apparatus. A successful handover can give rise to two claims on the next supply. Storage stays scarce as claims multiply. A rule that more often supplies both charges can still transmit under greater pressure. The reproductive advantage, the level of pressure and the minimum work required at that pressure were calculated independently of a reward for lushness.

Several boundaries are essential.

* Expand storage one for one with occupied lines and the shortage disappears. Allocate storage after seeing which firings require it and the calculation changes.
* Let empty connections go immediately and the entire population retains a route back to a smaller scale. A lasting dependence on builders requires a delay, an irreversible commitment or some other independent obstacle to retreat.
* Retain a full seven-bit random ticket at every station-round and the reproductive process is unchanged while the whole-field entropy advantage vanishes. The relation between production and fresh distinctions must be established physically.
* The hardware, drive, storage budget, timing, material supply and capacity to vary the inherited rule were supplied. The results establish neither the origin of that apparatus nor a universal trend towards complexity.

For prototeleology, the advance is that the persistence filter can change what future persistence requires. A capacity can be optional at its origin, spread through the consequences of its exercise and become necessary to the descendants who inherit the resulting conditions. Whether creating that dependence was good is a separate comparison of complete histories from the earlier present.
