# When does making another builder pay?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-recursive-production.html)

> The four-bench example ties at 25 bits after optimisation, while on a different finite board a recursive policy beats every founder-only policy even after accounting for failed attempts and displaced production.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Supports:** [Generative generativity (compounding)](../concept/compounding-generativity.md), [Access](../concept/access.md)

**In brief (paraphrase).** A workshop can increase production by building benches even when the new benches never build anything. To isolate [compounding](../concept/compounding-generativity.md), give the original builders their best schedule. With four original benches both sides can earn **25 bits**. With one original bench and three kits, letting a new bench build lifts the optimum from **11 to 12**.

**In the book (15 Dec 2026, compiler).** `manuscript (09_Generative_generativity)` §9.2 uses the board with one bench and three kits, with the same totals. `manuscript (16_Production)` §D.4 gives the correction below.

Worked example: [Benches and kits](../../examples/benches-and-kits.md).

### The four-bench correction

Take four benches, five construction kits and four shifts. Each bench can do a fresh fair binary job or spend the shift installing another bench. The new bench starts next shift. Unused kits earn nothing.

| Which benches build? | Builds by shift | Jobs by shift | Total bits |
|---|---|---|---:|
| A fixed pair of originals | 2, 2, 0, 0 | 2, 4, 8, 8 | 22 |
| The pair, joined by a new bench | 2, 3, 0, 0 | 2, 3, 9, 9 | 23 |
| Any of the four originals | 4, 1, 0, 0 | 0, 7, 9, 9 | 25 |

The one-bit difference between the first two rows is a difference between **specified schedules**. An earlier draft of the book, v5.1, had read it as the worth of a new bench's power to build (`manuscript (12_Generativity)` §12.2). Book I v5.2 has corrected this: "Beating one schedule failed to establish a contribution to the optimum." (`manuscript (16_Production)` §D.4) Even with the first two builds fixed, a third original bench can do the extra build in shift two. If all schedules are available, each first-shift kit gains two jobs net, each second-shift kit one, and later kits at most zero. Four first-shift builds and one second-shift build reach the ceiling of 25 with either rule.

### A board where the optimum changes

Give one bench three kits and five shifts. This time each unused kit earns a fresh fair bit at the end. Without expansion the total is eight. A build in shift $t$ buys $5-t$ later jobs, costs a job now and consumes a kit worth one bit. Its net return is $3-t$ bits. Only shifts one and two pay strictly.

The founder alone can earn two extra bits in shift one and one in shift two. Its first child can also build in shift two. This earns the twelfth bit. The comparison permits deterministic scheduling based on past results.

### A rival allowed to improvise

In a second test eight stations occupy the vertices of a cube. One starts as a workshop. Even the ordinary stations produce two fair but correlated bits each round. A workshop can convert an ordinary neighbour into another workshop. The cost is lost output at both sites during conversion. Every contact also has a recorded command bit. Constraining a command gives up some of its potential breadth.

Over ten rounds the founder can make at most seven conversions, at most one per round. Credit it with the earliest seven dates and every command bit at full entropy, even where those advantages cannot coexist. That gives an upper bound for every founder-only programme, including responses to earlier results.

| Programme or bound | Joint history bits |
|---|---:|
| No conversion, fair commands | 153.610305 |
| Founder-only upper bound | 173.708702 |
| Recursive, certain conversion on armed contacts | 173.998512 |
| Recursive, conversion probability 0.98 | 174.168417 |

In the first three rounds the recursive programme pairs along successive axes, arming every workshop's contact. It then stops building. At 0.98 the gain over the founder-only optimum is at least **0.459714 bits**. Every one of the same $2^{200}$ recorded words remains possible as under passive production. At 0.90 this particular upper bound no longer settles the comparison.

### How deep?

The founder has depth zero. Each new workshop has its parent's depth plus one. Before round $t$, at most $\binom{t-1}{j}$ workshops can have depth $j$, since the successive birth rounds identify the lineage. For fixed depth cap $d$, the resulting production ceiling above a common background grows polynomially in the number of rounds. With $2^n$ sites and $2n$ rounds, the deeper programme can average $1.98^n$ workshops after the first $n$ rounds. In the remaining rounds their extra production can repay both conversion and command costs.

For a cap of two, 128 stations and 14 rounds suffice. The deeper programme earns at least 88.262 bits above the rival ceiling. [Quantum marks](2026-12-14-quantum-generativity.md) test how much of that kind of advantage a receiver can retain.

### Limits

For each fixed cap and fixed additional deficit, some finite apparatus beats both. The apparatus grows between examples. Each individual board has a [finite stock of opportunities](2026-12-14-remaining-access.md). The construction assumes prepared hardware, restricted controls, timing and fresh records. It establishes neither unlimited production from one present nor a duty to maximise it.

No rival here is heat with a continuing supply. Book I v5.2 says that its construction "establishes no general advantage over a continuing supply of thermal alternatives" (`manuscript (09_Generative_generativity)` §9.5). The summary of that chapter leaves this out (compiler).

[The local line](2026-12-14-local-generativity.md) trades the network's rapid expansion for nearest-neighbour contact. It adds a separate test of continued service at one selected position.

### Sources

Note 27, *When does making makers pay?*, parts 1–4. The checks exhaust the small schedules and all 4,096 command strings in the cube's first three rounds. The lineage bound is analytic.

Research notes 22–28 by Astra 6.3 (an AI system), written up by Sol and checked by Codex. These are not the author's words.
