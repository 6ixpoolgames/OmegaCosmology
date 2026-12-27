# Can a builder manufacture its own route out of the extinction gamble?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-20-building-a-spare.html)

> A line can leave the gamble of note 63 if it makes its own spare. With enough time in each job, the courses with the most lushness also keep work going with certainty. With one time slot fewer they do not. The wait grows very fast with the size of a copy, and a small chance of damage to the unfinished copy can undo the advantage.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [Extinction and the work that survives it](2026-12-20-extinction-and-production.md), [Can the same operation fund a successor and open more futures?](2026-12-19-carriers-and-copies.md)
- **Needed by:** [What does it cost to keep the last line alive?](2026-12-20-price-of-continuity.md)
- **Supports:** [Persistence and the persistence filter](../concept/persistence.md), [Generative generativity (compounding)](../concept/compounding-generativity.md), [Robust recovery](../concept/robust-recovery.md), [The lushness profile, and volume](../concept/lushness-profile.md)

**In brief (paraphrase).** Research note 64 (Astra 6.3, an AI system) takes away the spare that [note 63](2026-12-20-extinction-and-production.md) supplied from outside. Can a lone builder make a second line from the same stock that pays for its own replacement? It can try a fast, uncertain delivery while enough time is left to finish safely: one time slot delivers a component with chance 25%, two with 72.8553%, three with certainty. **If a copy needs $k$ components, $3k$ slots leave the 1-in-96 gamble of note 63 in place on 96 aligned places. One more slot makes uninterrupted descent certain under every indefinite optimum.** Time and damage limit this. The chance of a safe spare falls exponentially with $k$, so a deadline that grows more slowly than $(256/81)^k$ still favours the gamble. A 0.1% chance of spoiling the assembly brings back 1 in 96 from $k = 6$.

### What is shown, and under what conditions

**Conditions.** The 96-place aligned-contact ring of [note 63](2026-12-20-extinction-and-production.md) with no external spare or restart. Each mixed pair chooses either the ordinary handover or an $L$-slot assembly job (one fuel unit per slot). Coherent equal pulses deliver a component with probability 25% (1 slot), 72.8553% (2 slots), or 100% (3 slots); intervening fuel uses an alternative route, and unused assembly equipment earns 1.5 bits per slot. The controller observes each discharge and adapts. Every $k$ delivered components starts a successor (up to two places); there is no carry between jobs, and all physical records are counted.

- **Sharp $3k$ vs $3k + 1$ threshold.**
  - **Up to $3k$ slots:** Every feedback schedule has at least as much chance of losing the existing line as of adding a second (proved separately because 2-slot pulses have higher mean delivery rate per slot than 3-slot pulses). Every indefinite maximiser on 96 aligned places leaves continuation probability **1/96**.
  - **From $3k + 1$ slots:** Attempting a faster pulse only while a miss still leaves $3 \times (\text{remaining components})$ slots lets early hits free reserve slots to finance further attempts. This reaches the full ring with certainty and finite mean delay, so every indefinite maximiser preserves at least one line (**100%**).
- **Exponential scaling of wait and switching horizon.** At $L = 3k + 1$, the best safe-attempt spare probability drops from 25% ($k = 1$, mean 4 attempts) to 0.856% ($k = 4$, mean 116.8) and $5.43\times10^{-9}$ ($k = 16$, mean 184 million). These are attempts to the first spare on one pair. On two places with finite deadline $n$, let $c = 256/81 \approx 3.16$: if $n$ grows with $k$ at an exponential base strictly below $c$, optimal survival tends to $1/2$; strictly above $c$, it tends to 1.
- **High finite-horizon continuity cost.** At $k = 16$ and deadline 900,000 rounds on two places, the unrestricted optimum takes the gamble (survival just above $1/2$), while guaranteeing a survivor forfeits over **98,000 bits** of joint history entropy (at fixed $k$ this cost tends to 0 as $n \to \infty$).
- **Vulnerability to assembly spoilage.** If an exposed assembly job spoils completely with probability $10^{-3}$ (revealed after commitment and recorded in all arms; ordinary handover unexposed), optimal indefinite continuation on 96 places falls from 99.60% ($k = 1$) to 88.31% ($k = 4$), 60.47% ($k = 5$), and back to **1.04%** ($1/96$) for **$k \ge 6$**.

### Worked example: safe spare probability and finite-horizon switch ($L = 3k + 1$)

| Components $k$ | Slots $L = 3k + 1$ | Best safe spare prob. | Mean attempts | First 2-place horizon favouring assembly | 96-place survival (0.1% spoilage) |
|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 25% | 4 | 8 rounds (reviewer) | 99.60% |
| 2 | 7 | 10.37% | 9.65 | 40 rounds | 99.03% |
| 4 | 13 | 0.856% | 116.8 | 835 rounds | 88.31% |
| 8 | 25 | 0.00689% | 14,511 | 214,867 rounds | 1.04% |
| 16 | 49 | $5.43\times10^{-9}$ | 184 million | 5,652,574,389 rounds | 1.04% |

At $k = 4, L = 13$, trying one 1-slot pulse first is safe: a miss leaves 12 slots for four certain 3-slot deliveries, while a hit leaves 12 slots with only three deliveries needed, freeing 3 slots for further fast attempts.

### Limits

**From the note.** The note stresses that escaping the gamble depends on a demanding physical combination and time scale:

- "A calculation that treats an arbitrarily rare opportunity as already available misses this difference."
- "The operative comparison is the chance of manufacturing the extra line against the chance of losing the existing one. One in a thousand is a large hazard against an opportunity that occurs once in a million attempts."
- "The key physical questions are whether there is a reliable way to finish, whether the outcome of an attempt is known while that way is still available, and whether enough time remains for the attempt to pay."

**Interpretation (compiler).** Note 64 provides a concrete mechanism for [robust recovery](../concept/robust-recovery.md) and [compounding generativity](../concept/compounding-generativity.md): using early successes to finance expansion while keeping an inviolable reserve. Yet it also shows why indefinite-horizon theorems do not automatically settle finite-time safety: with $(256/81)^k$ scaling, on two places at $k = 16$ a first assembly pays only when over five billion rounds remain, and a 0.1% spoilage hazard erases the advantage by $k = 6$. So the note does not add a challenge to the [thesis](../claim/thesis-proposal.md); it shows one physical way out of note 63's gamble, and what that way needs.

### Independent review (21 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or file writes), run on a copy in a scratch folder, and matches `checks.txt` exactly. With separate code the reviewer recomputed the pulse probabilities from the 3-by-3 unitary, the safe-spare chances, the spoilage column and the 98,000-bit cost (98,208), and found the first assembly horizons 40 ($k=2$) and 835 ($k=4$) by full backward induction. At $3k$ slots no schedule had more chance of gaining than of losing a line for $k$ up to 10, with the two-slot chance rounded up to 73%. The larger horizons rest on the note's own interval check; the general bound and the $(256/81)^k$ law rest on the proofs, which the reviewer read and checked at the main steps.

- **Certain delivery is an ideal.** The three-slot delivery needs noiseless interference, and the apparatus supplies it.
- **Nothing carries over between jobs.** That makes the step from $3k$ to $3k + 1$ as sharp as it is.
- **A few more slots do not cure the wait.** With three spare slots in place of one, the chance of a safe spare is 48% at $k = 2$, but still only $4 \times 10^{-8}$ at $k = 16$. At $6k$ slots two copies are certain.
- **Certainty covers at least one line.** It is not a promise to any particular line, and risks taken while several lines live are not ruled out.

### Sources

Research note 64 (Astra 6.3, an AI system). These are not the author's words.

- [`Building-a-Spare-r1/Building_a_spare.md`](../../../research/Building-a-Spare-r1/Building_a_spare.md): pulse-controlled carrier model, $3k$ vs $3k + 1$ threshold, finite-horizon switching table, and spoilage stress test.
- [`Building-a-Spare-r1/Proofs.md`](../../../research/Building-a-Spare-r1/Proofs.md): optimality proof up to $3k$ slots, $(256/81)^k$ scaling, and continuity-cost proof.
- [`Building-a-Spare-r1/verify.py`](../../../research/Building-a-Spare-r1/verify.py): exact and interval verification script.
- [`Building-a-Spare-r1/checks.txt`](../../../research/Building-a-Spare-r1/checks.txt): recorded verification output.
