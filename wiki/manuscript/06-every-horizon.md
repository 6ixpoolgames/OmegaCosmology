# Chapter 6: Every horizon

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/manuscript/06-every-horizon.html) · Earlier draft 4.3

> Draft 5 of chapter 6; LLM-written draft.

> *Draft 5 of this chapter, in the v4.3 manuscript draft. Drafted by an LLM writing lead working with the author; read the [notice for this section](index.md) first.*

> **TL;DR**
>
> **Lushness is read at every horizon, and the resulting profile is what two
> options are compared on. The options are ranked by volume, which is the
> profile taken whole.**
>
> - **The lushness profile of an option is its log lushness at every distance
>   into the future, and the comparison profile of two options is the difference
>   between their profiles.** A single horizon gives one reading of it, and one
>   reading can mislead.
> - **Every profile has a long-run rate of branching and an offset, which is a
>   lasting head start or deficit.** A stock of resources buys an offset; only a
>   continuing supply, or a structure that does more with the supply, changes
>   the rate.
> - **A structure that has to be built is behind before it is ahead.** It draws
>   level after its early deficit divided by its later advantage, so a short
>   horizon ranks it last and a long one ranks it first.
> - **A process that is breaking down can lead at first, because its failures
>   are real branches.** It falls behind when its losses arrive.
> - **Options are ranked by volume, which is the lushness profile taken whole,
>   and this ranking is adopted and not derived.** A higher rate beats any head
>   start if it lasts long enough, and volume says how long is enough.
> - **Lasting has no worth of its own: a structure is worth keeping only for
>   what it opens beyond whatever would replace it.**

Lushness has to be read at every horizon, because a reading at one horizon can
be reversed at the next. A seedling is behind a weed for a season and ahead of
it for a century. This chapter defines the object that holds all the readings at
once, which is the profile, and states the rule by which two profiles are
ranked.

Move 37 is a case of two horizons disagreeing. The professionals who would not
have considered the move were judging largely as players do, by what a stone
secures in the fighting around it. The machine was estimating something else,
its chance of winning the whole game (Silver et al. 2016). The two readings were
of one move at two distances, and the longer one was right.

---

### 6.1 The lushness profile

The **lushness profile** of an option is its log lushness at every horizon. The
**comparison profile** of two options from one present is the difference between
their profiles, horizon by horizon.

> \[ \Delta_n(a:b)=\ell_n^{a}(x)-\ell_n^{b}(x) \]
>
> *In words:* at each horizon *n*, the comparison profile is the log lushness of
> option *a* less that of option *b*, both taken from the same present *x*.

The comparison profile is the object of every comparison in this manuscript. A
verdict at a stated horizon is its sign at that horizon. An option that is ahead
early and behind late shows as a profile that crosses zero. The rest of the
chapter is about how the profile is built and how it is read whole.

---

### 6.2 Rate and offset

Every profile under a fixed finite law is a straight line plus a correction that
dies away. The slope of the line is the **rate**, and its height is the
**offset**.

The rate, written *h*, is the long-run growth of log lushness in bits per step.
Information theory calls it the entropy rate. The offset, written *b*, is the
lasting excess or deficit in log lushness against what the rate alone would
give. A positive offset is a head start.

> \[ \ell_n(x)=n\,h(x)+b(x)-\bigl(K^{n}b\bigr)(x) \]
>
> *In words:* the log lushness at horizon *n* is the rate times the horizon,
> plus the offset, less the part of the offset not yet realized by then
> (Theorem A.3.3).

The rate comes from where the development settles. A finite process eventually
enters a set of states that it cannot leave, called a closed class (Kemeny and
Snell 1960), and its rate is the average step entropy of the closed classes it
can reach, weighted by the chance of settling in each (Corollary
A.3.4). Everything that happens before settling goes into the offset.

Two presents that settle into the same closed class have the same rate, and they
differ only in offset (Theorem A.3.5). The practical form of this
result is that a stock buys an offset and a supply sets the rate. An engine with
a tank that holds eight units of fuel shows it. With fuel in the tank the engine
does one of four equally likely things at each step and burns a unit; with the
tank empty it waits; after every step a unit arrives with probability 0.3 if
there is room. Start it once with the tank full and once with the tank empty.
Both starts branch at 1.481 bits a step in the long run, a rate fixed by the
supply. The full tank leads by exactly 16 bits, which is eight units at two bits
each, and the lead never grows. A larger tank on the same supply would buy a
larger head start and nothing more.

This result sets the terms for Part III. In a finite world where every state can
eventually reach every other, all options share one closed class, and so they
share a rate. They can differ in rate in only three ways: if the laws contain
more than one closed class, as when a seed that sprouts and a seed that rots end
in different regions of the same physics; if what is built lasts indefinitely;
or if the set of reachable states keeps growing.

---

### 6.3 Building costs first

A structure that has to be built is behind before it is ahead, and the profile
shows by how much and for how long.

When one option has a higher rate and a lower offset than another, their
profiles cross. The crossing comes at the **crossover horizon**, which is the
deficit divided by the rate advantage.

> \[ T_\times=-\frac{\Delta b}{\Delta h} \]
>
> *In words:* the option that starts behind and branches faster draws level when
> the horizon reaches its starting deficit divided by its advantage in rate
> (Proposition A.3.7).

A workshop makes the point with numbers. It has 4 tools and can use them in any
of 4 equally likely ways at each step, which is 2 bits a step. One option is to
act now and go on doing that. The other is to build first: at each step the
workshop tries to double its tools and succeeds with probability ½, each attempt
being a 1-bit branch, and after the fourth success it holds 64 tools and uses
them in any of 64 equally likely ways, at 6 bits a step. Building has a rate
advantage of 4 bits a step and an offset of −40 bits, so the crossover horizon
is 10 steps.

| Horizon (steps) | Act now (bits) | Build first (bits) | Build minus act |
|---|---|---|---|
| 1 | 2.00 | 1.00 | −1.00 |
| 4 | 8.00 | 4.00 | −4.00 |
| 6 | 12.00 | 7.25 | −4.75 |
| 8 | 16.00 | 13.47 | −2.53 |
| 10 | 20.00 | 22.38 | +2.38 |
| 12 | 24.00 | 32.96 | +8.96 |
| 100 | 200.00 | 560.00 | +360.00 |

Building narrows the future while it lasts and widens it afterwards. A
comparison that stops before step 10 ranks building below acting, and one that
runs past step 10 ranks it above. The early deficit is the price of building,
stated in bits. It is no evidence against building, and it says what the
universe requires of anything that is to be built.

Farmers have a name for the short-horizon choice, which is eating the seed corn.
Grain that is eaten is a meal this winter, and grain that is planted is nothing
this winter and a harvest next year. The vault in Spitsbergen is the same
decision at the scale of a civilization. It was built, cooled and filled for
seven years before anyone asked for a single seed back, and through all of that
time a reading at a short horizon would have shown only the cost.

Where the two options eventually share a rate, as section 6.2 said they usually
do in a finite world, the same shape appears with a settling level in place of a
growing lead. The structure trails, draws level, and then holds a lasting head
start.

---

### 6.4 Collapse leads at first

A process that is breaking down can lead a sound one at first, because
breakdowns are real branches and the count includes them.

Two machines each start with 16 tools. The sound machine never breaks, and at
every step it uses its tools in any of 16 equally likely ways, which is 4 bits a
step indefinitely. The failing machine breaks with probability 0.1 at each step,
in any of 64 distinguishable ways, and loses a tool each time, until with no
tools left it stops.

| Horizon (steps) | Sound (bits) | Failing (bits) | Failing minus sound |
|---|---|---|---|
| 1 | 4.0 | 4.7 | +0.7 |
| 10 | 40.0 | 46.3 | +6.3 |
| 100 | 400.0 | 408.9 | +8.9 |
| 150 | 600.0 | 524.8 | −75.2 |
| 500 | 2,000.0 | 569.3 | −1,430.7 |

The failing machine is ahead for 109 steps, by as much as 22.8 bits, because
every way of breaking is a way for things to go. Then its losses catch up with
it. Its total approaches a finite limit of 569.3 bits, while the sound machine
adds 4 bits at every step without end.

This is the mirror image of section 6.3, and it matters as much. Noisy failure
looks like breadth until its consequences arrive. A penalty for failure would be
a catalogue entering by the back door, and none is needed. Reading the whole
profile is enough.

---

### 6.5 Ranking by volume

Two options are ranked by volume, which is the lushness profile taken whole.
Rate and offset are the rule of thumb for reading it.

> **Volume.** The volume of an option is its lushness profile taken whole. The
> difference in volume between two options from one present is read from their
> comparison profile, most simply as its limit: the difference in total log
> lushness over everything that follows.

Volume combines rate and offset with how long each lasts. A regime that ends at
a random time contributes its rate times its expected duration, plus its offset,
less a remainder that stays bounded (Theorem A.4.2). So a higher rate
beats a head start if it persists long enough, and volume says how long is
enough: the advantage in rate, times the expected duration, has to exceed the
deficit. The workshop that builds first is never more than 4.75 bits behind, and
once it has built it gains about 4 bits at every step, so it is ahead in volume
if it can expect to run for more than about ten steps.

When an advantage in rate never ends, the difference in volume grows without
limit, and the rule of thumb is exact.

> **Rate first, then offset.** For options *a* and *b* from one present, with
> rate difference Δ*h* and offset difference Δ*b*: if Δ*h* ≠ 0 the comparison
> profile grows without bound in the direction of Δ*h*; if Δ*h* = 0 it settles
> to Δ*b* (Corollary A.3.9).

This is an established ordering. It is the overtaking criterion used to compare
programmes of growth that never end (von Weizsäcker 1965), and it is the
ordering by gain and then bias in average-reward dynamic programming (Veinott
1966).

Ranking by volume is adopted and not derived. The profile is the object, and a
profile does not by itself rank two options whose profiles cross. The framework
ranks by the whole profile because the substrate argument located value in
everything that can follow, with each branch at its probability, and every other
rule has to favour some stretch of time. A fixed horizon favours what comes
before it, and a discount favours the near over the far. The rule is stated for
the finite models of Appendix A. Where a profile oscillates without settling,
the limit is taken as a long-run average.

Volume can be read from the profile in two ways, and the two agree. One is the
total, which is the limit of the comparison profile. The other is the area under
it, which is the comparison profile added up over horizons. Whenever the totals
differ, the area differs in the same direction, because a lasting lead is
counted again at every later horizon. The readings part only when two totals are
exactly equal, as when one option opens a branch now and another opens the same
branch a step later. The area then favours the earlier branch, and the total
calls it a tie. Exact equality of that kind is not expected in anything real
(section 9.2), so the manuscript does not choose between the readings. The
profile is the object, and both are summaries of it.

No horizon is discounted in any of this. A finite horizon is a truncation, which
counts everything before it in full and everything after it not at all. Later
branching does count for less than earlier branching in one respect only: it is
weighted by the probability of reaching it, and that weight is physics and not
preference.

---

### 6.6 What lasting is worth

Regimes end, and the way they end belongs to the tree with everything else. A
machine wears out, a population dies off, an institution dissolves, and each
such ending is a physical event with a probability at every step, called the
**hazard**.

A regime that ends at a random time contributes its rate times its expected
duration, plus its offset, less a remainder that stays bounded however long it
lasts (Theorem A.4.2). So when two profiles cross, the ranking depends
on how long the regime is likely to run, and each step's new branching is
weighted by the probability that the regime survives to that step.

Lasting has no worth of its own. Each further step that a regime is expected to
last is worth its rate less the rate of whatever would replace it (Proposition
A.4.8). A workshop that adds 4 bits a step is worth keeping for about 2
bits a step if a poorer successor at 2 bits would follow it. If a richer
successor at 5 bits would follow, each further step of the old workshop costs
about 1 bit, and it narrows the whole by surviving. Persistence is valuable for
what it keeps open and for nothing else.

The cost of ending a regime early follows the same logic. It is the regime's
excess over its successor, per step, divided by the hazard of its ending plus
the hazard of its being rebuilt (Proposition A.4.9). Irreversibility
is the case in which nothing can rebuild it, and then the whole excess over its
expected remaining life is lost.

The tools are now in hand: a count, and a way of reading it across time. Every
example in this chapter was a clean one, with tools and tanks and nothing else
going on. The real world is not clean. The thermal baseline runs under every
option at every horizon, adding its own branching to every profile. So what does
a structure add that the baseline does not already supply?

---

### Status of chapter 6

| Status | Claims |
|---|---|
| **Definitions** | lushness profile; comparison profile; rate; offset; crossover horizon; hazard |
| **Theorems, in Appendix A** | the rate and offset identity (A.3.3); where the rate comes from (A.3.4); the offset theorem (A.3.5); the crossover horizon (A.3.7); the verdict over everything that follows (A.3.9); regimes that end at random times (A.4.2); what lasting is worth (A.4.8); the cost of an early end (A.4.9) |
| **Computed** | the engine and its tank (6.2); build first or act now (6.3); the sound and the failing machine (6.4) |
| **Adopted, not derived** | ranking by volume, the profile taken whole (6.5). Its two readings, the total and the area, agree wherever totals differ; the agreement in the periodic case awaits a check |
| **Argued** | that the whole profile, and no single horizon, is the object of comparison, and that it is ranked by its limit; that an early deficit is a price and not a verdict |
| **Not claimed** | that organization leads at every horizon, or at any; that options in a finite world differ in rate (they usually share one); that lasting is good in itself |

### References cited in chapter 6

- Kemeny, J. G., and Snell, J. L. (1960). *Finite Markov Chains.* Princeton: Van Nostrand.
- Silver, D., et al. (2016). Mastering the game of Go with deep neural networks and tree search. *Nature* 529, 484–489.
- Veinott, A. F. (1966). On finding optimal policies in discrete dynamic programming with no discounting. *Annals of Mathematical Statistics* 37(5), 1284–1294.
- von Weizsäcker, C. C. (1965). Existence of optimal programs of accumulation for an infinite time horizon. *Review of Economic Studies* 32(2), 85–104.
