# Chapter 7: Above the baseline

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/manuscript/07-above-the-baseline.html) · Earlier draft 4.3

> Draft 4 of chapter 7; LLM-written draft.

> *Draft 4 of this chapter, in the v4.3 manuscript draft. Drafted by an LLM writing lead working with the author; read the [notice for this section](index.md) first.*

> **TL;DR**
>
> **The thermal baseline is present in every option, and a comparison shows what
> each option does over and above it. Structure can add branching above the
> baseline, and structure that builds more structure can add it at a growing
> rate.**
>
> - **The thermal baseline contributes to the lushness of every option, and it
>   cancels from a comparison only when its own behaviour is the same in both.**
>   Equal energy does not guarantee that, because the pace of events also sets
>   how fast histories branch.
> - **Burning buys a head start when the world afterwards returns to the same
>   long-run regime, and it changes the rate only when it changes the regime or
>   is channelled through a structure.**
> - **A structure is generative when it holds the slope of the lushness profile
>   above the slope that the baseline gives.** It does this by making more
>   states reachable at each step.
> - **A structure is generatively generative when it builds further generative
>   structure, so that its lead grows faster and faster.** This is compounding,
>   and it appears as a profile that curves upward.
> - **In a closed finite world every slope converges, so compounding runs for a
>   stretch and then levels off.** It continues only where the set of reachable
>   states keeps growing.
> - **This phenomenon has been described before, by Schrödinger, Lotka, Kauffman
>   and others.** The framework adds a measure that makes it comparable across
>   options.

Structure adds to lushness by raising the rate at which futures open, above the
rate that thermal motion supplies alone. Structure that builds more structure
raises that rate again and again. This chapter defines both effects on the
profile, shows each in numbers, and states the condition under which the second
can last.

The chapter answers the question that chapter 2 left standing. A framework that
counts every future honestly seemed bound to prefer a furnace to a forest. It is
not bound to, and this chapter says under what conditions structure comes out
ahead.

---

### 7.1 When the baseline cancels

The thermal baseline contributes to the lushness of every option, and it cancels
from a comparison only when its own behaviour is the same in both.

By the chain rule of chapter 5, the slope of a profile is the step entropy
expected at that time, and random molecular motion contributes to the step
entropy of every state. Write the history of an option as the history of this
background, *B*, together with the history of everything else, *Y*.

> \[ H(B,Y)=H(B)+H(Y\mid B) \]
>
> *In words:* the log lushness of an option is that of the background, plus that
> of everything else given the background.

If the background's own history has the same probabilities in two options, the
first term is the same in both and drops out of their comparison. What remains
is the second term, which is what each option does given the background. That is
where structure acts.

The condition is a strict one. Equal energy does not secure it, and neither does
equal temperature or equal sunlight. The pace at which things happen also sets
how fast histories branch, and pace is not fixed by energy. A switch that flips
at random between two states spends the same share of its time in each whether
it flips often or seldom, and it takes no net work to keep it flipping, yet the
fast switch has far more histories than the slow one. So a comparison has to
give the background the same law in every option, which is the second rule of
section 3.5. Whatever an option then does to the pace of the background is part
of what that option answers for.

The cleanest comparison is with doing nothing. Take an arrangement of matter,
and compare it with the same matter under the same law, left to thermal motion
alone. The comparison profile of the two is the arrangement's lushness above the
baseline, and the rest of this chapter is about its shape.

---

### 7.2 What burning buys

Burning buys a head start when the world afterwards returns to the same long-run
regime, and it changes the rate only when it changes the regime.

A fire releases the energy stored in what it burns, and the release is a burst
of thermal branching. Stored energy is a stock, and chapter 6 showed what a
stock buys under one condition. The engine with the full tank led the engine
with the empty tank by exactly the contents of the tank, because both engines
settled into the same long-run behaviour (Theorem A.3.5). Where a
burned hillside grows back, the same holds. The fire's lead is real, it can be
large, and it is bounded.

The condition matters, because a fire can also change the regime. A hillside
that burns and does not grow back has moved to a different long-run behaviour,
and then the fire has changed the rate, usually for the worse. A fire that is
passed through a structure can change the rate for the better. A hearth, a kiln,
a forge and an engine are all fires that have been given work to do, and a
resource that is spent can pay for a construction that widens what follows
(section 6.3). Burning produces an offset, and it becomes generative when it is
channelled. A large part of human history is the record of that.

So no theorem settles the matter between the furnace and the forest. It is a
comparison of volumes, made under one law with the baseline counted in both
options, and it can go either way. What this chapter establishes is narrower,
and it is enough for the argument. Structure is able to hold the rate above what
the baseline gives, and where it does so for long enough it outweighs any head
start. Whether a particular structure does is a question about that structure.

---

### 7.3 Generative structure

A structure is **generative** when it holds the slope of the lushness profile
above the slope that the baseline gives.

> **Generative.** An arrangement *a* is generative over a stretch of horizons if
> its comparison profile against the baseline, Δ*ₙ*(*a* : baseline), rises
> throughout that stretch.

Structure raises the slope by making more states reachable. A step cannot branch
more than the logarithm of the number of states it can reach (Proposition
A.2.4), and thermal motion alone reaches only what random jostling can
reach from where the matter now sits. A catalyst lowers a barrier and makes a
set of reactions reachable that were permitted and never happened. A membrane
holds a gradient that random motion would flatten, and the gradient drives
processes that could not otherwise run. A record lets what happens next depend
on what happened before. Each of these changes the table of step probabilities,
and each adds to the step entropy at every later step for as long as the
structure stands.

The workshop of chapter 6 is the simplest case. With 4 tools it does one of 4
equally likely things at each step. Against the same matter with no tools, it
adds 2 bits to the step entropy at every step, and its lead over the baseline is
a straight line of slope 2.

Persistence is what turns a single contribution into a slope. A structure that
the baseline grinds down in a few steps adds an offset and is gone. A structure
that maintains itself, or is maintained, goes on adding, and section 6.6 gave
the worth of each further step that it lasts.

---

### 7.4 Structure that builds structure

A structure is **generatively generative** when it builds further generative
structure, so that its lead in slope itself rises. This is compounding.

> **Compounding.** An arrangement compounds over a stretch of horizons if the
> slope of its comparison profile against the baseline increases throughout that
> stretch, so that the profile curves upward.

A second workshop shows the difference. It also starts with 4 tools and uses
them at every step, but at each step it also tries to double its tools, and
succeeds with probability ½. Its step entropy with *k* tools is one bit for the
attempt plus log₂ *k* for the use, and the logarithm of its tools grows by half
a bit a step on average. Its log lushness after *n* steps is 3*n* + *n*(*n* −
1)/4, which is quadratic in the horizon.

| Horizon (steps) | Uses 4 tools (bits) | Doubles its tools (bits) | Lead | Lead gained in the last step |
|---|---|---|---|---|
| 1 | 2 | 3.0 | 1.0 | 1.0 |
| 4 | 8 | 15.0 | 7.0 | 2.5 |
| 8 | 16 | 38.0 | 22.0 | 4.5 |
| 16 | 32 | 108.0 | 76.0 | 8.5 |
| 32 | 64 | 344.0 | 280.0 | 16.5 |

The first workshop is generative: it leads the baseline by 2 bits a step,
always. The second is generatively generative. Its lead over the first grows by
one bit in the first step and by sixteen and a half in the thirty-second,
because what it builds is more capacity to build. The baseline is the same in
both columns and has already dropped out.

The distinction is the central one of Part III. A generative structure opens
futures. A generatively generative structure opens futures in which more futures
are opened, and nothing else in the measure grows that way.

---

### 7.5 Compounding needs room

Compounding lasts only as long as there is room for it, and in a closed finite
world the room runs out.

Give the second workshop a ceiling. Its bench holds 64 tools and no more, so
that after four successful doublings it can only use what it has.

| Horizon (steps) | Lead, no ceiling (bits) | Lead, ceiling of 64 tools (bits) | Ceiling: lead gained in the last step |
|---|---|---|---|
| 4 | 7.0 | 7.0 | 2.5 |
| 8 | 22.0 | 20.5 | 3.7 |
| 16 | 76.0 | 52.0 | 4.0 |
| 32 | 280.0 | 116.0 | 4.0 |

Under the ceiling the workshop compounds for about a dozen steps. Its gain per
step climbs from 1 bit to 4 and stays there, and from then on it is an ordinary
generative structure with a larger slope.

The general result is the offset theorem again. In a finite world where every
state can eventually reach every other, all developments settle into one closed
class and share one long-run rate (Theorem A.3.5). A compounding
structure in such a world produces a stretch of upward curvature and then a
constant lead. The curvature can continue only if the ceiling keeps rising,
which means that the set of reachable states has to keep growing. Compounding
without limit is a property of open worlds, in which what is built enlarges the
space of things that can be built.

A model with a fixed set of states can therefore show a stretch of compounding
and can never show more. That is a limit of such models and not of the
phenomenon, and it is the reason the evidence for compounding in the next
chapter is taken from the world and not from a model.

---

### 7.6 Earlier accounts of compounding

The phenomenon defined in this chapter has been described many times, in other
terms.

Schrödinger (1944) asked how a living thing avoids the decay that the second law
imposes on everything else, and answered that it feeds on a flow of order from
its surroundings. Lotka (1922) proposed that natural selection favours whatever
captures and uses more of the available flow of energy. Kauffman (1986, 2000)
showed how sets of molecules that catalyse one another's formation can sustain
and extend themselves, and described the growth of the biosphere as a continual
expansion into the adjacent possible. Maynard Smith and Szathmáry (1995) traced
the history of life as a series of transitions, each of which created a new kind
of unit capable of building further kinds. Deutsch (2011) argued that the growth
of knowledge has no natural ceiling, because each explanation makes new problems
and new explanations reachable.

Each of these describes structure that makes more structure possible, and each
is describing the upward curve of section 7.4. What the framework adds is a
measure, derived without reference to life or knowledge, on which that curve can
be read and compared from one option to another. It also adds a claim, which
chapter 9 states and which this chapter has not made: that the curve is what
value follows.

The definitions are in place. Whether anything in the world actually compounds,
on a scale that matters, is a question of fact.

---

### Status of chapter 7

| Status | Claims |
|---|---|
| **Definitions** | the baseline in the measure; lushness above the baseline; generative; generatively generative, or compounding |
| **Theorems, in Appendix A** | the chain rule (A.2.1); the ceiling set by the reachable states (A.2.4); the offset theorem (A.3.5); the verdict over everything that follows (A.3.9) |
| **Computed** | the two workshops (7.4); the ceiling (7.5) |
| **Argued** | the baseline cancels only under a matched law for the background (7.1); a fire buys an offset where the world returns to the same regime, and changes the rate where it changes the regime or is channelled (7.2); structure raises the slope by making more states reachable (7.3); lasting compounding needs a growing set of reachable states (7.5) |
| **Conditional** | "burning buys an offset" holds where both options enter the same closed class of one finite law (Theorem A.3.5), and not in general |
| **Not claimed** | that every structure is generative; that organization leads at every horizon; that any model with a fixed set of states shows lasting compounding; that the upward curve is value (that is the thesis of chapter 9) |

### References cited in chapter 7

- Deutsch, D. (2011). *The Beginning of Infinity.* London: Allen Lane.
- Kauffman, S. A. (1986). Autocatalytic sets of proteins. *Journal of Theoretical Biology* 119(1), 1–24.
- Kauffman, S. A. (2000). *Investigations.* New York: Oxford University Press.
- Lotka, A. J. (1922). Contribution to the energetics of evolution. *Proceedings of the National Academy of Sciences* 8(6), 147–151.
- Maynard Smith, J., and Szathmáry, E. (1995). *The Major Transitions in Evolution.* Oxford: W. H. Freeman.
- Schrödinger, E. (1944). *What Is Life?* Cambridge: Cambridge University Press.
