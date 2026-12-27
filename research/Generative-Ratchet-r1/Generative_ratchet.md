# Can a population keep raising the generativity it needs?

*Omega Cosmology · Research note 57 · 18 December 2026 · Book I §§2.2, 8 and 9 · Book II §4*

**A population can pay to relieve its own shortage and still make every fixed depth of construction inadequate for replacement. This can happen repeatedly along one history, starting with no active builders.**

There are two ways this can happen. When a shared installation grows, ordinary work can come to require longer chains of builders. Even when the distribution of work stays the same, competition can make the rare ability to handle a longer job decisive. In the second case, a population with delayed feedback can match the long-run growth of the maximum attainable log lushness.

[Proofs](Proofs.md) · [Exact checks](verify.py) · [Recorded results](checks.txt) · [Note 56](../Endogenous-Pressure-r1/Endogenous_pressure.md) · Book I, Chapter 9

## 1. What changed

Chapter 9 establishes that for any proposed limit on how many generations of makers need to be considered, there is a finite system in which going deeper pays. The size of the system changes between comparisons.

Note 56 lets the descendants create their own shortage. They can make an ability necessary that their ancestors could afford to do without. In a fixed installation the population approaches a fixed pressure.

Now let the population spend some of its successful transmissions on installing more capacity. Can the process keep making its previous solution inadequate?

We use **depth** to count how many successive generations of workshops build another workshop on one line. We test **replacement** by asking whether one parent can leave at least one expected successor at the current level of demand. An initially profitable type can fall below this threshold even while the total number of available places grows. We also test the actual ancestry of later descendants.

## 2. What the population pays

Begin with sixteen occupied lines and sixteen protected storage positions. Each line has a founder workshop. It can convert the adjacent station into a workshop, which can then convert its own neighbour. Each conversion costs the work of both stations for a round. All founders retire at handover.

Each station sends two equal pulses per round. The pair splits between two ports half the time at a working workshop, once in sixteen at an ordinary station and once in sixty-four at either station during a conversion.

Two different output pairs are sampled uniformly after production. The first charges the ports. Each can hold one unit. The second fires them. A port needs two units to start a successor. Storage preserves the first charge until firing. When there are too many lines, draw lots for storage without revealing the result before production.

A served parent leaves at least one successor and sometimes two. An unserved parent leaves one unless the firing pulses split. Let q be the chance of a split at firing and w the chance of a split at charging given a split at firing. Let x count the excess requests per protected place. The mean number of starts per parent is

$$
m(x)=1+\frac{q(w-x)}{1+x}.
$$

A rule can replace itself before shared costs exactly when $w\ge x$. At the starting present $x=0$. Even a founder that never builds can grow in number.

One installer inspects a randomly selected served line each season. When that line would have had two successors, the installer automatically uses the second start to fit one unit of equipment while the installation is incomplete. That child is forgone. Once all the equipment has been fitted, the next such child occupies the new place. The pulses operate a switch between copying and installation. The supply of materials and energy is external.

Each new place relieves demand. The same mechanism that finances the new place generally produces many more successors elsewhere. The balance determines the next shortage. If each extra child automatically came with its own protected place, the shortage would never arise. No one measures depth, fitness or lushness to assign the work.

## 3. When expansion changes the work

Give each possible input line one contact for each protected output. Adding storage now requires another contact on every line. The installer also has to provide two new input lines and the charger. If K protected outputs are already available, the next addition costs $4K+5$ forgone starts. A signal travelling one link per round takes K rounds to traverse a row.

Every founder starts with construction disabled. At each copying a switch flips with probability 1% in either direction. An enabled line builds on a fair positive command whenever it can. The new workshop can do the same. A single permission can pass from builder to builder.

For a control, keep all the same copying errors. Count each family size, including zeros, then assign those sizes randomly among the parents before copying their rules. The total number of children at that handover is unchanged. The future can differ.

| Long-run quantity | Own family size | Shuffled family sizes |
|---|---:|---:|
| Share of parents with building enabled | 59.46% | 50% |
| Excess requests per 100 protected places | 15.0146 | 14.2708 |
| Protected places divided by the square root of elapsed seasons | 0.09785 | 0.09144 |

These are almost-sure limits derived from the transition probabilities. Neither a growth rate nor a target load is an input.

### How much depth is necessary?

Give an incoming rival the entire previous record, including that season's earlier output pulses. Let it schedule the construction as it likes. Limit only the longest chain it can build. If the limit is a fraction y of the number of links in the row, the largest attainable w tends to

$$
\frac1{16}+\frac7{16}\left(y-\frac{y^2}{2}\right).
$$

The first build supplies a workshop for almost the whole season. Each later generation has one fewer round in which to work. Adding those contributions gives the curve. The [bound in §3](Proofs.md) allows a rival to build only on histories it finds promising.

At a limit of 21.5% of the row, even the best schedule can tolerate only 14.6451 extra requests per 100 places. It can replace itself under shuffled inheritance. It cannot replace itself under ordinary inheritance.

**Under ordinary inheritance the least sufficient depth limit approaches 22.58% of the row length.** Every fixed limit eventually fails. A founder confined to any fixed number of generations approaches 0.99524 expected successors. The enabled rule approaches 1.00325. The small difference is sustained.

This percentage is a limit on what a programme must be able to do on some histories. We can also ask what surviving families actually did.

**With probability one, for every sufficiently large n, every descendant present at season 2n has ancestors who built through at least 49% of their row in more than 59% of the seasons from n to 2n.** Every bearer changed. The construction had to happen repeatedly. The median actual depth of the whole population grows to half the row length.

The enabling switch is already available in the machinery. Expansion lengthens the work that one inherited rule can perform. The next experiment separates the evolution of that limit from the changing size of a typical job.

### How closely does the requirement track lushness?

Count the whole retained history, including ordinary production on unused lines. Relative to that common production the limiting extra bits per occupied station per round are

| Test | Extra bits |
|---|---:|
| Least compatible with replacement at the attained pressure | 0.04286 |
| Population under ordinary inheritance | 0.09851 |
| Maximum available on the line | 0.33135 |

The minimum allows a rule to concentrate construction on selected histories. The population's cumulative excess over ordinary production grows as the number of complete seasons to the power $5/2$. Its leading coefficient is 46.66% larger than the shuffled control's. Every fixed depth limit gives at most quadratic growth on the same supplied apparatus.

The persistence filter imposes a positive minimum here. There is a large gap between that minimum and the most the line can produce.

## 4. When the work stays the same

Keep the installer. A storage module feeding two inputs now costs one forgone start. Production tracks are supplied separately. Draw a fresh length independently for each line from the same distribution every season. The length is known before construction. Pulse records arrive only after construction ends.

The result works for any fixed distribution with lengths of at least sixteen rounds, arbitrarily long possible jobs and finite mean squared length. In the numerical case the mean is 31 rounds. After sixteen rounds, and after each further round, the job ends with probability one in sixteen. The length is drawn before the job begins.

Each parent now transmits an integer depth limit. Start everyone at zero. An edit occurs on 2% of copies. It can only add or remove one generation. At every positive limit removal is more likely. The bias weakens at large limits. Under shuffled family sizes the expected inherited limit never exceeds 1.25.

Within its limit the inherited rule builds as early as possible and leaves the last two rounds for production. We supply this timing ability. Its advantage follows from the conversion cost. A conversion with two productive rounds left pays for itself. A conversion with one round left loses ground. Rivals can choose any timing based on the job length, prior seasons and independent commands.

**Under ordinary inheritance the fraction of parents below any given finite depth limit tends to zero.** This holds with probability one from the original sixteen founders. At all finite dates every parent still has a finite limit. Typical work stays finite too. The average number of actual builds approaches 29 in the numerical case.

The difference lies in the rare jobs. Once a rule can handle the first forty generations, another generation matters only on a job long enough to use it. There is always a positive chance of such a job. Copying errors supply neighbouring limits, and the rules that supply the successful starts get their own descendants back.

| Inherited limit | Excess requests tolerated per 100 places under the inherited timing |
|---|---:|
| 0 | 7.8875 |
| 14 | 22.3497 |
| 40 | 25.9591 |
| 62 | 26.2079 |
| 110 | 26.2511 |
| No fixed limit | 26.2521 |

The population drives demand to the last row. A separate bound excludes **every** timing under each fixed cap, including timings absent from the table. The shuffled control's limiting upper bound on expected demand is below 23.6 excess requests per 100 places.

### A sequence of actual replacements

The [proof in §6](Proofs.md) establishes three facts together.

1. At arbitrarily late dates a finite rule actually present can produce more than one expected accepted child, after paying for storage and allowing for overflow.
2. For every such limit there comes a time after which no rule confined to it can produce one expected child, even before costs.
3. At a later date some deeper rule actually present exceeds replacement after costs. The argument repeats.

All three statements hold on the same trajectory. The population can spend some periods below replacement. A date with a higher requirement need not immediately follow the opening of a new place.

This is also a result about what ancestors **used**. Fix any finite depth. Eventually every surviving ancestry over the intervals from n to 2n contains a positive fraction of seasons that went deeper. The guaranteed fraction decreases with the chosen depth.

### How far the agreement with lushness goes

At the pressure approached by this population, any rule still able to replace itself must come arbitrarily close to the largest attainable expected breadth per line. In the numerical example the maximum is 375.52 extra bits. The permitted shortfall tends to zero in absolute bits.

There is a stronger comparison. At each finite horizon let an optimiser choose any permitted schedule from the common starting present. Count the complete history. Divide the extra bits over ordinary production by the square of the number of seasons. The evolving population and the optimiser approach the same limit, about 8.173 in this example. Every fixed depth cap has a strictly smaller upper bound.

The population does this without an objective function for breadth. The same timings that make the receivers more likely to start two successors also contribute more fresh distinctions to the field. The population builds the pressure that makes departures from those timings increasingly expensive.

### The information condition is real

Let the builders read the pulses during production. In a sixteen-round job with no earlier split, converting during the final round can slightly improve the chance of replacement while losing breadth. This rare gain is strictly positive. A sufficiently large finite limit can keep that gain while giving up even rarer long jobs. It then clears the old threshold.

That breaks the sharp conclusion about every fixed limit in this second experiment. The expanding crossbar already gives the rival access to the pulse record. Its growing depth requirement survives.

## 5. What this adds to prototeleology

**A persistence filter can repeatedly change the conditions of its own operation.** What was sufficient to produce successors can become insufficient through the success of the successors themselves. The population can manufacture part of the relief and still raise the requirement. The need can fall on ordinary work or on an increasingly rare part of the work.

The experiments distinguish four claims.

* A real, growing requirement for work by successive generations is possible.
* Competition can favour that work even against a copying bias towards shorter chains.
* In one specified physical preparation, the pressure requires a positive minimum of whole-field generativity. With delayed observations and a supplied timing rule it can select enough depth to match the leading term of the maximum extra bits.
* Both populations can survive a general withdrawal from building. Protected parents guarantee a floor. The dependence concerns replacement at the attained load and the ancestry that actually persists. [Note 56](../Endogenous-Pressure-r1/Endogenous_pressure.md) treats a separate obstruction to retreat.

The stock of materials, drive, contacts, copying apparatus and fresh pulse preparation are assumptions. The second experiment also presumes a fixed supply of rare long jobs. Infinite limits describe continued supply. Every specified finite run can be accommodated with finite resources, exactly in the first experiment and with arbitrarily small truncation error in the second. No unbounded growth follows for a closed finite stock.

Replace direct pulse preparation by a full random ticket retained at every operation, and all reproduction results survive while the advantage in joint entropy disappears. The physical source of fresh distinctions matters.

For Book I the strongest claim is that a fixed depth can become inadequate repeatedly **within one developing system**. The universal claim that whatever persists must maximise lushness remains unsupported. Neither result derives felt desire or a duty to continue.
