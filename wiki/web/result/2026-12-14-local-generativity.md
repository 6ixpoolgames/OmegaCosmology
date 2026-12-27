# Seventeen stations and sixteen rounds

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-local-generativity.html)

> A line of workshops beats every depth-two policy in the stated model, and its small advantage reaches an imperfect receiver and survives a separate timed service test only under explicit conditions.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Needed by:** [What does excision cost if everything can come back?](2026-12-14-return-and-excision.md), [Can selection favour generative generativity?](2026-12-18-selection-for-generativity.md), [Can a lineage have to make its own conditions of continuation?](2026-12-18-strong-prototeleology.md)
- **Supports:** [Generative generativity (compounding)](../concept/compounding-generativity.md), [The quantum turn and QFT pivot](../concept/quantum-turn.md), [Persistence and the persistence filter](../concept/persistence.md)

**In brief (paraphrase).** Seventeen stations in a line can beat every allowed policy that stops building after two generations. The winning policy uses fair commands. The number of workshops grows only linearly on average. The advantage appears in the original records, in what reaches a receiver and in one separate test of how long a response can continue.

**In the book (15 Dec 2026, compiler).** This line is the main example of `manuscript (09_Generative_generativity)` §9.3–9.5 and `manuscript (16_Production)` §D.5 to §D.7. The lead of 22.749 bits in the book's Figure 9.1 is not in the note. The draft calculates it from the note's rule, against a rival in which only the founder can build. Our review recalculated it and agrees.

### What the line permits

One workshop stands at the left end. The other sixteen stations already produce ordinary work. A workshop can convert the next station to its right. That station can start building in the following round. The founder has depth zero, its child depth one, and so on. At most one new workshop can open each round.

Each link records a command bit every round, even when it can do nothing. Every station records two readings. The first is fair. The second disagrees with the first with probability $1/16$ at an ordinary station, $1/2$ at a working workshop and $1/64$ at either station involved in construction. Conversion costs current production at both ends. Given their modes and past, stations draw independently.

The policy arms all contacts and gives each a fresh fair command. On a one, the workshop at the boundary converts its neighbour. Rivals may adjust command probabilities and disable contacts using past records. They have the same prepared sites, connections, timing and output registers. The depth cap must hold on every history.

### Why the cap costs something

The moving boundary advances half a station per round on average. Count workshops at the start of each round. Sixteen rounds give $1+1.5+\cdots+8.5=76$ expected workshop-rounds and eight expected conversions. Even granting a depth-two rival all three workshops from the start, with free construction, gives only 48 workshop-rounds.

The common record has 800 binary positions. Every word is possible under both the fair building policy and the policy that disables all contacts while keeping commands fair.

| Source comparison | Joint entropy in bits |
|---|---:|
| Fair building policy | 661.268374 |
| Generous depth-two ceiling | 651.552975 |
| Actual depth-two optimum | 646.223388 |

The conservative margin is 9.715399 bits. A separate calculation optimises the rival's conditional command at each remaining time and number of conversions. The fair policy needs no claim to optimality.

### Which differences reach a receiver?

The source retains its labels. Each bit sends a fresh [quantum mark](2026-12-14-quantum-resolution-and-carried-bits.md) with common overlap amplitude $s$. Two further comparisons use these marks alone.

* **Holevo information** measures the information carried by the ensemble. The calculation bounds it using the entropy of the receiver's average state. A single measurement may recover less.
* **One fixed measurement** returns the correct bit with probability $1-s$ and a blank otherwise. Both sides use the same readout. The blanks themselves convey no information about the source word.

A fourth test selects one of the 800 positions uniformly after production. The [pressure mechanism](2026-12-14-finite-pressure.md) knows the position and its probability law. It must choose a basis and fixed shares before learning the actual label. It cannot consult other marks. Only the selected mark drives the response. This physical selection justifies averaging service over positions.

| Overlap | Holevo margin, bits | Fixed readout margin, bits | Mean service margin in doubling times, one doubling available |
|---:|---:|---:|---:|
| 0 | 9.715399 | 9.715399 | 0.01000000 |
| 0.9 | 2.984928 | 0.971540 | 0.00080194 |
| 0.99 | 0.502515 | 0.097154 | 0.00007859 |

These are rounded lower bounds on three distinct leads. The service margins are small and hold only inside this model and the stated pressure-mechanism assumptions. At $s=1$ all marks coincide. The source still differs. If the pressure mechanism learns the pure label in advance it can end service immediately.

### Limits

For any fixed depth cap $d$, take $T=4d+8$ rounds and $T+1$ sites. The fair policy wins for every $s<1$ and every positive service allowance under these rules. This statement for general $d$ is proved analytically in the note, not checked by the script. The margin need not stay above any fixed positive number as marks approach identity.

**Interpretation (compiler).** On this line, depth also limits distance. [The earlier network](2026-12-14-recursive-production.md) lets the founder reach many neighbours directly. [Its receiver comparison](2026-12-14-quantum-generativity.md) uses different bounds. Each comparison supplies both sides with a finite stock. None establishes endless [compounding](../concept/compounding-generativity.md) on one board, an optimal measurement for a rival or a general ranking of the [whole field](../concept/whole-field.md).

No rival here is heat with a continuing supply. Book I v5.2 says that its construction "establishes no general advantage over a continuing supply of thermal alternatives" (`manuscript (09_Generative_generativity)` §9.5). The summary of that chapter leaves this out (compiler).

### Sources

Note 30, *How far can a line of workshops get?*, parts 1–6. Verification enumerates all 65,536 boundary histories, solves the capped recurrence and checks the service calculation directly. The proof covers the full intervals of overlap and allowance.

Research notes 29–30 by Astra 6.3 (an AI system), written up by Sol and checked by Codex. These are not the author's words.
