# Can the survivors build their way out of diminishing returns?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-15-building-channels.html)

> A channel whose opening chance rises faster than the input that drives it can make concentrating all work on a rare share of histories pay, even at a positive rate per cycle; but counting the allocation's own record, a retreat to a vanishing share needs service growing faster than the square of the number of sites, and a fixed chance per unit forbids it.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [What breaks the advantage of concentration?](2026-12-15-concentration-and-radiation.md), [How much can a repair still buy?](2026-12-14-remaining-access.md)
- **Supports:** [Access](../concept/access.md), [Geometry of access](../concept/geometry-of-access.md)

**In brief (paraphrase).** Research note 49 answers [note 48](2026-12-15-concentration-and-radiation.md), which showed that diminishing returns make spreading work over every history beat concentrating it. Can the histories that receive concentrated work open a channel that the others cannot? In a finite model, yes: "Twice the input can buy less than twice the ordinary output while more than doubling the chance of opening a new channel." Past a calculable length of service the new channel pays for the lost ordinary work. **But counting the allocation's own record changes the price a great deal, and if a single unit keeps a fixed chance of opening the channel, the best programmes never retreat to a vanishing share of histories.**

**In the book (15 Dec 2026, compiler).** The hundred sites and the thresholds of 192 and 19,364 are in `manuscript (11_Reversal)` §11.4 and `manuscript (17_Pressure)` §E.5. The appendix states the conditions.

Worked example: [A hundred modules](../../examples/a-hundred-modules.md).

### What is shown, and under what conditions

**Conditions.** One present and one score: the Shannon entropy of the complete record in bits, idle matter and controls included. "There is no common purse across histories": supplies not delivered in one history cannot be used in another. A two-state contact connects a bank of $b$ prepared carriers; once it is open, each carrier yields one fresh recorded bit. With $n$ units delivered, its chance of opening is at most $\sin^2(n\theta)$ while $n\theta\le\pi/2$, the quadratic start of a coherent rotation ([note 26](2026-12-14-remaining-access.md)). Ordinary work sends delivered photons through balanced splitters, which earn less per photon as photons crowd together.

- **Two photons, both outputs kept.** A mixer sends one photon to each of two ports, or both to one (Hong–Ou–Mandel bunching). With $\theta=\pi/6$ one photon opens the contact with chance 1/4 and two with chance 3/4. Given the delivery record, full bunching loses 0.030639 bits at 7 bank uses and gains 0.094361 at 8. Counting the mixer's own record, it already gains 0.969 bits at 7, and an intermediate mixer setting does better still. "The eight-use threshold concerns the downstream deficit alone."
- **One rare destination.** $K$ modules are placed among $K$ sites before a destination is drawn at random; the window then closes. Each module adds $\pi/(4K)$ of rotation, so even all of them open the channel only half the time. Putting every module on one site beats one per site once $b$ passes a threshold that grows like $2dK$, where $d=1$ if only the destination does ordinary work and $d=K$ if every site does. At $K=100$ the thresholds are 192 and 19,364 bits, where concentration also beats every other fixed placement. "Chance of reaching the opportunity and chance of completing the installation are different quantities."
- **Continuing service.** If the contact is installed once and then serves every cycle, concentration leads by 0.031353 bits a cycle ($K=100$, $d=1$, $b=200$), or by 3.135 bits ($d=K$, $b=20{,}000$), while 99% of histories do nothing further.
- **The placement is part of the world.** If the placement may itself be a recorded lottery, that record counts too, and no fixed placement is optimal. For near-best programmes, the share of histories with a module at the destination tends to zero as $K$ grows exactly when $b_K/K^2\to\infty$.
- **A fixed elementary contact.** If one module at the right site always has a chance $\rho>0$ of opening the full bank, no programme within $o(K+b)$ bits of the best lets that share tend to zero. With a fixed rotation per unit, every best fixed placement covers at least $\lceil K/m\rceil$ sites, where $m=\lceil\pi/(2\theta)\rceil$. "The exception needs a physical reason why a single unit gets progressively less effective."

| $K=100$ | Service bits $b$ | Best fixed placement | Best share, placement recorded |
|---|---:|---|---:|
| Ordinary work at the destination | 192 | all on one site (1%) | 50.31% |
| Ordinary work at the destination | 100,000 | all on one site (1%) | 1.45% |
| Ordinary work everywhere | 20,000 | all on one site (1%) | 55.98% |
| Ordinary work everywhere | 100,000 | all on one site (1%) | 1.89% |

The share is the chance that some module is at the destination.

### Worked example: a hundred sites, one destination

A hundred modules must be placed before one of a hundred sites is drawn as the destination. Spread them one per site and every history has a module there, but one module turns the contact only $\pi/400$, an opening chance of 0.00006. Put all hundred on one site and 99 histories in 100 have nothing at the destination; in the hundredth the contact turns a full $\pi/4$ and opens half the time. The average chance of connecting is 0.005, about 80 times higher. With 200 bank bits per opening and ordinary work only at the destination, the concentrated placement scores 1.0537 bits against 1.0133 (common terms aside). If the placement may instead be drawn by a recorded lottery, its record counts, and at $b=192$ the best lottery keeps a module at the destination in half the histories. Only at about ten times $K^2$, 100,000 bits, does the best programme fall to 1.45%.

### Limits

**From the note.** Weaker couplings as modules multiply are "a material assumption". The model needs a bank already provisioned everywhere, one installation window, an unpredictable destination and no repair or relocation; it prices access to a provisioned bank, not a factory built from raw matter. The 99% figure "describes loss of all further production only in the version with no other activity or recovery." "It does not establish extinction, the superiority of a singleton, or a recommendation to accept an existential gamble." "Large economies at a difficult installation can justify concentration. The same installation, once routine for small groups, can cease to justify it."

**Interpretation (compiler).** With note 48, whether maximal breadth keeps activity going becomes a physical question: diminishing returns keep it going, and increasing returns at a hard installation can concentrate it into rare histories, within limits. The convexity is the cost geometry of [note 40](2026-12-14-last-independent-route.md), which there made a small chance of keeping the last route dear. A recorded allocation lottery earns its own breadth, as the command bits of [note 41](2026-12-14-succession-and-the-margin.md) did, and here it decides which placements win. Under continuing service the count prefers that 99% of histories fall idle for 0.031 bits a cycle; if caring that caring can continue asks for continued activity across histories, not only for breadth, the two part here. The thesis stays argued and open on sufficiency.

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only, no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. The mixer law, the contact optimum, the thresholds (by an independent search over fixed placements), the service rates and the four random-placement rows (by a generating function, not the note's recursion) were recomputed.

- **Concentration wins only with the weakening coupling**, a single window and a bank idle elsewhere; the note names the first as material.
- **Counting the allocation's record cuts both ways.** It removes the eight-use threshold in the two-photon case, and it raises the service needed for a vanishing share from about $2dK$ bits to beyond $K^2$.
- **The sharp scale is asymptotic.** At $b=10K^2$ the best share is 4.5%, 1.45% and 0.77% at 25, 100 and 300 sites, yet it tracks the note's own lower-bound policy, whose share levels off near 0.43%, not zero.

### Answered by the author (15 Dec 2026)

1. *Under continuing service the count prefers leaving 99% of histories without further production for 0.031 bits a cycle. Does caring that caring can continue ask only for the greater breadth, or also that activity continue on as many histories as possible?* The author, asked about a certain course and a gamble on a larger future: "Lushness decides. But no omniscience biases bounded decision making." (`chat, 2026-12-15`, H1). So the greater breadth decides, here as in [note 46](https://omegacosmology.fyi/web/result/2026-12-15-when-play-ends.html#answered-by-the-author-15-dec-2026) (compiler).
2. *Should a recorded lottery over allocations count as breadth in its own right?* Yes, once, for its own record. The author: "Consequence is a primitive for a reason. It opens no further future. It adds its bit and that's that." (H5). So the last column of the table above is the one that applies (compiler).

### Sources

Research note 49 by Astra 6.3 (an AI system). These are not the author's words.

- [`Building-Channels-r1/Building_channels.md`](../../../research/Building-Channels-r1/Building_channels.md): the contact price, the two-photon example, the rare destination, continuing service, recorded placements, the fixed contact and the scope.
- [`Building-Channels-r1/checks.txt`](../../../research/Building-Channels-r1/checks.txt): the finite checks.
- `chat, 2026-12-15`: the author's answers of 15 December 2026, quoted above.
