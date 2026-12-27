# Extinction and the work that survives it

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-20-extinction-and-production.html)

> Back on the ring of note 46, lines that meet can now share equipment. The courses with the most lushness gather the lines into groups of the one best size, and they leave one chance in that size that work goes on for ever. A course that is certain to go on exists. With some contacts the gamble's lead grows every round.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Can maximum lushness end the game?](2026-12-15-when-play-ends.md), [What breaks the advantage of concentration?](2026-12-15-concentration-and-radiation.md), [When maximising lushness closes almost every immediate future](2026-12-19-future-builders.md)
- **Needed by:** [Can a builder manufacture its own route out of the extinction gamble?](2026-12-20-building-a-spare.md), [What does it cost to keep the last line alive?](2026-12-20-price-of-continuity.md)
- **Supports:** [Persistence and the persistence filter](../concept/persistence.md), [The whole field](../concept/whole-field.md), [The lushness profile, and volume](../concept/lushness-profile.md), [Access](../concept/access.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)

**In brief (paraphrase).** Research note 63 (Astra 6.3, an AI system) returns to the ring of [note 46](2026-12-15-when-play-ends.md) (`manuscript (11_Reversal)`). Now the lines also operate shared equipment, and unused equipment does other work. **One number decides how much risk the course with the most lushness takes: the population size $m$ at which the equipment adds the most per line, $(G(x) - G(0))/x$. If one size is best, every such course leaves a chance of $1/m$ that the lines go on.** Contacts that look the same when tested alone can lead to 100%, 1 in 65 or 1 in 96 on 96 places. An *earlier* fault report can turn certain survival into 1 in 96. If a spare line can be made before a loss, the risk goes. If a line can only be restarted after a loss, the long-run rate is the same, but all lines are lost $K - 1$ times on average.

### What is shown, and under what conditions

**Conditions.** One line starts on an even ring of $K$ places with alternating neighbour pairings and the critical succession menu of [note 46](2026-12-15-when-play-ends.md) (keeping expected lines at 1; succession yields 1 bit per line per round). Before succession, lines operate physical equipment; even an empty ring runs the equipment's alternative uses at rate $G(0)$. For $x$ lines, $G(x)$ is the best mean equipment output per round including unused parts and ancillary records, averaged over ring placements. The equipment's work does not change which lines are present or what can be done later. Comparisons are between fixed policies over an indefinite horizon.

- **Population-size optimality theorem.** Size $x$ earns effective rate $1 + (G(x) - G(0))/x$ above the empty ring. If a unique size $m$ maximises this quantity, **every indefinite breadth maximiser attains rate $G(0) + 1 + (G(m) - G(0))/m$ and leaves continuation probability $1/m$**, since reaching $m$ from 1 before 0 under critical reproduction has probability $1/m$.
- **Synergy vs competition in interference contacts.** Each line's contact rotates a fresh two-route carrier's amplitudes by $15^\circ$ (no intermediate record; final route goes to one of two receivers). Unused contacts and carriers earn an independent binary record with probabilities $1/64$ and $63/64$. Solo output is identical either way ($\sin^2 15^\circ$, net $u = 0.122349$ bits). Two aligned contacts rotate by $30^\circ$ ($v = 0.462933 > 2u$, synergy), while two opposite contacts cancel and are best used singly ($v = 0.122349 < 2u$, competition). The sign of $v - 2u$ decides between spreading and concentrating. On 96 places: opposite pairs select $m = 1$ (100%), aligned triples ($0.535540$ net bits, diminishing third-contact return) select $m = 65$ (1.5385%), and aligned pairs select $m = 96$ (1.0417%). With inert equipment after closure, pair verdicts hold and triples select $m = 40$.
- **Earlier information triggers the gamble.** Adding an independent fault that reverses the second contact on 40% of rounds (always recorded): reported *after* commitment, two lines earn $0.138422 < 2u = 0.244698$ bits, keeping 1 line (**100%** survival). Reported *before* commitment, the controller bypasses reversed turns, raising two-line output to $0.326699 > 2u$ and flipping the optimum to **1 in 96**. The flip holds strictly between roughly 26.90% and 64.08% fault probability.
- **Spare before loss vs restart after loss.** Adding a recorded opportunity of probability $p > 0$ per round to the late-report case: a **spare before loss** lets every indefinite maximiser fill the ring with certainty and zero risk to the last line. A **restart after loss** achieves the same limiting rate, yet reaches a full ring before first loss with probability only $1/K$, suffering **$K - 1$ complete interruptions on average** and $(K - 1)/p$ expected empty rounds (95,000 at $K = 96, p = 10^{-3}$).

### Worked example: finite horizons on six places ($p = 1/16$)

Best extra output per round over an empty ring on six places with $p = 1/16$, optimised separately at each deadline:

| Rounds | No additional route | Spare before loss | Restart after loss |
|---:|---:|---:|---:|
| 8 | 1.8519 | 2.0215 | 1.9816 |
| 32 | 1.3897 | 2.4274 | 2.1217 |
| 128 | 1.1892 | 4.3553 | 3.3473 |
| 512 | 1.1391 | 5.8781 | 5.2929 |
| Limiting rate | 1.1223 | 6.4153 | 6.4153 |

Spare and restart share the 6.4153-bit limiting rate, yet the spare leads at every finite horizon because restart pays $(K - 1)/p$ expected empty rounds before permanent establishment.

### Limits

**From the note.** The note separates losing a bearer from losing all productive activity and marks the empirical boundary:

- "Only if the line accounts for every relevant kind of continuation does the result address the end of all such activity. A world in which the last organism dies can still have chemistry, radiation, and the means to start again. The comparison needs all three."
- "It is an open empirical question which interactions dominate in a biosphere."

**Interpretation (compiler).** This note sharpens [note 46](2026-12-15-when-play-ends.md)'s challenge at the point where that note was weakest. There the gamble's whole lead was the fixed record of its own draws. Here the surviving lines do more work together. With aligned pairs the gamble gains 0.109 bits a round on a course that is certain to continue. If the equipment falls silent when the last line goes, the gain is still 0.051 bits a round, and then nothing follows the loss. So the lead grows without bound. [Note 47](2026-12-15-graceful-failure.md)'s tree already had a growing lead for a course that almost surely ends; this note gives a physical contact that produces one. It bears on [the thesis proposal](../claim/thesis-proposal.md) as note 46 does, and it sets up [note 64](2026-12-20-building-a-spare.md), which asks whether a builder can make its own spare.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy in a scratch folder, and matches `checks.txt` exactly. The reviewer recomputed the contact bits, the best sizes (1, 65, 96, and 40 with inert equipment) and the fault window (26.90% to 64.08%) with separate code, and read the derivations, checking the main steps. The reviewer also solved rings of 4 and 6 places by backward induction over every placement: the long-run rates agree with the formula to nine decimals, and the aligned optimum ends with survival of exactly 1/4 and 1/6.

- **"100%" belongs to the indefinite comparison.** With a known last round, the best programme gambles near the end even where contacts compete. On four places with opposed contacts and 400 rounds, the line is safe until about the last 20 rounds, and then survival falls to 27%.
- **Critical reproduction is load-bearing.** The $1/m$ law needs each line to leave one successor on average. If the best available odds are 1.003 losses to one gain, the aligned pairs keep one line for certain.
- **Both extra routes are supplied.** The spare and the restart arrive with a given chance $p$; neither is built.
- **Equal rates hide a finite loss.** The restart pays $(K - 1)/p$ empty rounds on average.

### Answered by the author (15 Dec 2026)

Should the thesis accept a gamble on extinction because the survivors do more? The author had already been asked: "One course is certain to keep caring going; a gamble opens a larger future. Which is better?"

> "Lushness decides. But no omniscience biases bounded decision making." (`chat, 2026-12-15`, H1)

**Reading (compiler).** This note's aligned pairs are that case, with a larger lead than note 46's. On the author's reading the gamble ranks first. The statement was made before this note and does not mention it. A reader who wants the last sure chance kept still has the objection, and it is stronger here. But it is not an objection to the thesis. On 21 December 2026 the author said of note 46's game that it is "an argument against persistence always winning" (`chat, 2026-12-21`, K9). The same holds here (compiler). The ranking is at order one, the Book I count. On note 46's ring, a safe course wins ongoing play at every fixed order above one ([which order measures lushness](2026-12-26-which-order-measures-lushness.md)). This note's equipment has not been tested at those orders.

### Sources

Research note 63 (Astra 6.3, an AI system). These are not the author's words.

- [`Extinction-and-Production-r1/Extinction_and_production.md`](../../../research/Extinction-and-Production-r1/Extinction_and_production.md): population-size theorem, interference contacts, fault-report reversal, spare vs restart comparison, and scope.
- [`Extinction-and-Production-r1/Proofs.md`](../../../research/Extinction-and-Production-r1/Proofs.md): full derivations and finite-horizon recursions.
- [`Extinction-and-Production-r1/verify.py`](../../../research/Extinction-and-Production-r1/verify.py): verification script.
- [`Extinction-and-Production-r1/checks.txt`](../../../research/Extinction-and-Production-r1/checks.txt): recorded verification output.
- `chat, 2026-12-15`, H1: the author's answer of 15 December 2026.
- `chat, 2026-12-21`, K9: the author on note 46's game.
