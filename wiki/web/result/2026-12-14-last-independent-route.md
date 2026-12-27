# Can excision beat the best nonexcisive policy?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-last-independent-route.html)

> In one finite quantum apparatus where keeping the last route to independent revision costs a shared drive that 32 experiments already partway would use better, withdrawing the drive beats every policy that keeps any chance of the route; if a fresh chance can be made at a cost proportional to it, or the independent continuation exceeds 1.777 bits, complete excision is no longer optimal.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [Is a perfectly coordinated plurality a singleton?](2026-12-14-coordination-and-refusal.md), [Who can change what counts as success?](2026-12-14-revision-of-ends.md)
- **Needed by:** [How far can a common decision reach?](2026-12-14-causal-reach.md), [When does the last independent route pay for itself?](2026-12-14-succession-and-the-margin.md)
- **Supports:** [Excision and excisive policy](../concept/excision.md), [Terminal solitude](../concept/terminal-solitude.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)
- **Challenges:** [The thesis, second reading: the proposal](../claim/thesis-proposal.md)

**In brief (paraphrase).** Research note 40 asks whether removing the last route by which an independent project can revise its own ends can keep more breadth than the best policy that keeps that route, when the rival has the same pooling, technology and freedom to coordinate. Its answer is yes in one finite apparatus, and it names what decides the question in general: the physical cost of leaving the smallest opening. If a fresh chance of keeping the route can be made at a cost proportional to that chance, complete excision is never optimal. If, as in the model, a chance $p$ costs a scarce drive in proportion to $\sqrt p$, and other work would use that drive better, complete excision can be optimal. **This is a finite case of the hard case that an earlier draft, v5.1, called the productive singleton. It is not a refutation: the note gives no independent reason to prefer the smaller count, and on 15 December 2026 the author said that note 40 is addressed (G3; see "Where it stands" below).**

### What is shown, and under what conditions

**Conditions.** An ideal finite controlled quantum system. One drive, with a total budget of $\pi/2$ in integrated spectral half-width (units of $\hbar$), acting on single registers only: no joint gate, no coherent routing register, no fresh random selector and no feedback from unresolved launches. Rotating a register through angle $a$ costs at least $a$ by a cited quantum speed limit, so a chance $p$ of activation costs $\arcsin\sqrt p$. 32 experiments under the centre's charter have registers already at $\pi/8$; the relay register is blank. The score is the Shannon entropy of the complete record (every launch label and the outcomes it enables), compared when the work ends, as in `manuscript (10_The_ethical_step)` §10.5, and at each synchronised stage. An active experiment adds 1 fair bit; a working relay adds 1.5 bits (a fresh local choice of priority and, on one of its two results, a further fair outcome). The later corrective actions that the priority governs add nothing beyond these. After the window nothing else can carry or regenerate independent direction, and the work then stops. The note does not claim that the drive restriction, the shortage of routes or these rates follow from quantum mechanics.

- **Two readings of keeping the route.** *Guaranteed*: the project keeps the physical ability to pursue a revised end against the centre's objection. *Some route remains*: a positive chance that it does. A willing successor may take the power over.
- **When a small opening beats none (general).** Let a policy add a fresh flag $S$, the route surviving with probability $p$, at a net cost $C(p)$ in the rest of the record. If $C(p)\le Kp$ for arbitrarily small $p$, every $p<2^{-K}$ beats complete excision, since $h_2(p)\ge p\log_2(1/p)>Kp$. A flag fixed by a draw already counted adds nothing. This gives no guarantee of a healthy chance of survival.
- **When it does not (the model).** Excision is withdrawing all of the drive from the relay, so that it fails with certainty. For each chance $p$ the best course spends $\arcsin\sqrt p$ on the relay and divides the rest equally over the experiments, which is optimal by concavity. With 1.5 bits per relay activation the record is strictly smaller for **every** $p>0$ than under excision, at launch (21.957488 bits under excision) and at the end (27.807195 bits).

| Chance of keeping the route | Best final bits | Lead of excision |
|---:|---:|---:|
| 100% | 25.414325 | 2.392871 |
| 50% | 27.623023 | 0.184172 |
| 25% | 27.707224 | 0.099971 |
| 1% | 27.658005 | 0.149190 |
| 0.01% | 27.784385 | 0.022810 |
| 0% (excision) | 27.807195 | 0 |

- **What "best" means.** Against a guaranteed route the gap is 2.392871 bits, and any fixed floor on the chance leaves a positive gap. If any $p>0$ counts as keeping the route, every such course loses, but their supremum equals the excision value, so there is no best nonexcisive policy.
- **The reversal.** The lead vanishes at a relay yield of $m_\ast\simeq1.7773743$ bits per activation, where keeping about a 36.63% chance ties. With 2 bits, a 50% chance beats excision by 0.065828 bits.

### Worked example: why a small opening fails here

A 1% chance of keeping the route needs the relay turned through $\arcsin 0.1\approx0.100$ radians, about 6% of the drive. Spread over the 32 experiments instead, that drive is worth 0.245 bits. The relay returns 0.096 bits: 0.081 for the new launch distinction and 0.015 for its work. Excision leads by 0.149 bits. Cut the chance a hundredfold, to 0.01%, and the angle falls only tenfold, because it grows with $\sqrt p$, while the relay's return falls about sixtyfold; excision still leads by 0.023 bits. The experiments are already partway through their rotations, so they use the first increment of drive better than a blank relay can. Where the opening instead cost about $Kp$, the same comparison would turn the other way below $p=2^{-K}$.

### Limits

**From the note.** The result concerns the last route in a specified finite system. It does not identify the last valuer in our universe, show that cosmological re-emergence can be prevented, or cap what an independent successor could generate over a longer future. Another channel already operating, a cheap conditional selector, an unaided transfer or a joint interaction would each require the argument to be redone, and a route that can be kept with the same complete history law defeats any strict case for excision. Excision here withdraws a resource; deleting a person earns no entropy of its own. The note ends on a conditional: if preserving independent direction has sufficient reason in its own right even when its complete continuation is smaller, the sufficiency claim of Book I is wrong.

**Interpretation (compiler).** Book I v5.2 asks two things of a refutation: "establish a strict lead under the complete comparison and give independent grounds for holding that the larger future leaves no more value within reach" (`manuscript (11_Reversal)` §11.5). The note gives the first inside a toy and not the second. It is a finite case of the productive singleton. Book I v5.2 leaves that case out. The earlier draft, v5.1, said of it: "The thesis favours the singleton." (`manuscript (14_Reversal)` §14.4) Here the thesis favours excision, as that draft said it must. Whether that refutes the thesis turns on two questions this entry does not settle: is the model a fair comparison, and is the independent project's continued ability to revise its own ends a reason the count misses? The thesis stays argued and open on sufficiency. Nor does the model contradict the author's remark on copies (`chat, 2026-12-14`, F1): "The argument is that 2 unique things has the potential to be better than 2 of the same thing." The model grants the unique project more per activation, and shows that potential going unrealised when reaching it costs more than the same drive yields elsewhere.

**Later work (14 Dec 2026, compiler).** [Research note 41](2026-12-14-succession-and-the-margin.md) drops the premise that the work stops after the window: projects carry on in both courses for further generations, and a kept route can pass down to them. Against a centre that must keep a separate stop command over each later decision, four generations repay even a guaranteed route; if one command can stop a whole generation, no depth repays any chance; and a centre that binds itself by a permanent charter escapes the price, so against it this entry's verdict holds at every depth.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only, no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. The proof of the strict result was followed step by step, and the constants, the table, $m_\ast$ and the 2-bit gain were recomputed at 50 digits. An optimiser over all 33 angles, and 4,000 random unequal allocations, found nothing better than excision with equal division.

- **The headline drops the conditions that decide it.** The policy class is restricted by stipulation, and the restriction produces the result: the note's own small-opening bound shows that a fresh opening at a proportional cost would defeat complete excision. In the reviewer's scans at 1.5 bits, excision is optimal only with at least 12 competing experiments, a head start between about 0.195 and 0.46 radians, and a budget below about $1.19\pi$. With the relay given the same head start the best course keeps it at about 31%; with every register blank, at about 67%. The example sits well inside the region, so it is no artifact of exact tuning, but the competitors' head start is the main driver.
- **A best nonexcisive policy exists only under the guaranteed or floored readings.** Against any floor between about 0.25% and 30.6%, the best course keeps a 30.6% chance and trails by 0.093331 bits, 0.34% of the record.
- **For every finite relay yield, a small enough opening still loses** (at 2 bits, every chance below about 22%). A larger continuation can make a substantial chance win, never a tiny one.
- **Correction is scored at zero by construction.** The corrective actions add no entropy, and the fresh local choice is scored as a fair coin, so independent revision earns only its unpredictability and the 1.5 bits it enables.
- **The lead at every stage** needs the three stages synchronised as the note names them. If the relay's work were recorded before the experiments' outcomes, keeping the route would lead at that intermediate horizon. At the end, which is what the book compares (`manuscript (10_The_ethical_step)` §10.5), the excision lead stands.
- The speed-limit converse is cited, as in [note 39](2026-12-14-coordination-and-refusal.md), for drives that are sums of single-register terms; the script checks achievability and the inequalities, not the converse.

### Where it stands (15 December 2026)

The author's view:

> "I think note 40 is addressed." (15 December 2026; `chat, 2026-12-15`, G3)

What answers it: [note 41](2026-12-14-succession-and-the-margin.md) lets the world
run on, and then the count itself can repay keeping the route; and this note
already shows that complete excision never wins where a fresh chance costs only
in proportion to its size. What note 41 does not cover, and the two narrower
questions that are left, are in
[the productive singleton](https://omegacosmology.fyi/web/claim/thesis-proposal.html#the-productive-singleton).
The questions below are the ones the review put on 14 December. They are kept
as a record.

1. Is a last route whose whole continuation is a bounded 1.5 bits, competing for one drive with experiments already partway, in a world that then stops, a fair comparison in the sense of the v5.1 draft (`manuscript (14_Reversal)` §14.6)? If not, which omitted effect decides it, and how tightly can it be bounded? The note bounds one: the reversal near 1.777 bits.
2. If it is fair, does the independent project's continued ability to carry its own revised standard forward give sufficient reason to keep the route although the count is smaller? By v5.1 (§14.4) a yes makes the thesis false and needs a reason consistent with the two foundations; a no keeps the thesis and accepts excision in such a world.
3. Does any positive chance of survival count as keeping the route (then no best route-keeping course exists), or only a guaranteed or floored chance?
4. **Settled (15 December 2026).** *Where keeping the route is free, the two courses tie and no strict case for excision remains. Is that tie equal value or silence?* Silence: an exact tie gets "No verdict" (the author, `chat, 2026-12-15`, J1; it replaces the remarks of 12 December, D4). So the count gives no strict reason to keep a free route, and none to remove it.

### Sources

Research note 40 by Astra 6.3 (an AI system). These are not the author's words.

- [`Last-Independent-Route-r1/Last_independent_route.md`](../../../research/Last-Independent-Route-r1/Last_independent_route.md): the two readings, the small-opening bound, the drive model, the strict result, the reversal and the scope.
- [`Last-Independent-Route-r1/checks.txt`](../../../research/Last-Independent-Route-r1/checks.txt): the finite checks.
