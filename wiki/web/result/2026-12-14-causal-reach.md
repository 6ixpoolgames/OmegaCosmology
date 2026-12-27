# How far can a common decision reach?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-causal-reach.html)

> After one launch at light speed, the territory in which every site's fresh discovery can still change a common answer due by a deadline is at most 1/27 of the volume the launch reaches, whoever governs; once regions stop interacting, inherited correlation can shift the total count only by a finite offset; and a centre cannot make a fresh stop command cheaper by letting its command bits reach overlapping groups.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [When does the last independent route pay for itself?](2026-12-14-succession-and-the-margin.md), [Can excision beat the best nonexcisive policy?](2026-12-14-last-independent-route.md)
- **Needed by:** [Which discoveries have to reach the decision?](2026-12-14-geometry-of-revision.md), [Can fresh choices come faster than separated sites can agree on them?](2026-12-25-faster-than-they-can-agree.md)
- **Supports:** [Excision and excisive policy](../concept/excision.md), [Geometry of access](../concept/geometry-of-access.md), [The lushness profile, and volume](../concept/lushness-profile.md)

**In brief (paraphrase).** Research note 42 asks how far a civilisation can carry a decision that must stay open to discoveries from all its parts, and what is left of coordination once its regions lose contact. After one launch at light speed, the sites whose discoveries can still change a common answer everywhere in time fill at most 1/27 of the volume the launch reaches. Once regions stop interacting, the correlation they inherited can change the total count by a finite number of bits and no more. And a centre that must be able to stop every project's revision cannot do it more cheaply by letting each command bit reach overlapping groups. **The first two limits bind a federation, a council and a singleton alike. They say where a common decision can still respond, not who should hold it.**

### What is shown, and under what conditions

**Conditions.** The score is Book I's: the Shannon entropy, in bits, of complete jointly distinguishable histories. A fresh input is a freely variable local input, the earlier preparation fixed, and its influence is tested by intervention.

- **Where a fact can change a common end.** Let every site $i$ need the same answer by an event $y_i$, with certainty under every intervention. An intervention outside $K=\bigcap_iJ^-(y_i)$, the past of every deadline, cannot change the answer's probability law: some site cannot be reached, and its answer is the common one. If disagreement has probability at most $\epsilon$, an outside input moves any site's answer by at most $2\epsilon$. A fixed objective pursued by locally adaptive means passes trivially.
- **The 1/27 bound.** One launch from an origin, stationary comoving sites in a flat expanding universe, one deadline, light-speed signals, no processing delay. A site learns something new only when the launch reaches it, and that news must reach every other site in time. Every pair then needs $\max\{|x|,|y|\}+|x-y|\le R$, where $R$ is light's comoving reach. The territory's diameter is at most $2R/3$, so its volume is at most $1/27$ of the ball of radius $R$; the centred ball of radius $R/3$ attains this. A front moving at $\beta c$ gives radius $\beta R/(1+2\beta)$; sites installed in advance give $R/2$.
- **A larger whole.** If the target is a ball of radius $0.8R$, only discoveries within $0.1R$ of the origin can still change the whole: 1/512 of it.
- **After separation.** Give $n$ regions one joint state, then only local operations, every later common cause counted in the starting state. The total correlation $C(T)$ of their recorded histories (regional entropies summed, minus the joint entropy) never falls, and never exceeds the correlation supplied, nor $C_\ast$, the regional entropies summed minus the largest. For any fixed policy, the regional gains over a late interval then add up to the joint gain within an amount that tends to zero, however long the interval. Avoiding duplicated records saves at most $C_\ast$ in all, so it cannot justify a sustained regional loss.
- **Overlapping vetoes.** Keep [note 41](2026-12-14-succession-and-the-margin.md)'s interface: $B$ command bits, $N$ binary priorities, and one word that must be able to stop every revision. By locality a priority must stop whenever the bits in its causal past match that word. If no bit reaches more than $r$ priorities, the centre gives up at least $\tfrac Nr\,d(r,Br/N)$ bits, with note 41's $d$. Equal separate groups attain this; overlap does not help.
- **A witness.** In note 41's tree, with two command bits per project, perfect inheritance and no bit reaching more than four projects, four generations cost the veto-keeping centre at least 0.277787 bits. A 36.6% chance of keeping the route then beats [note 40](2026-12-14-last-independent-route.md)'s full diversion by at least 0.00015 bits; with full pooling it trails by 0.0037.

| Time from now | Light's reach $R$ | Report back $R/2$ | Full mutual response $R/3$ |
|---|---:|---:|---:|
| 1 billion years | 0.967 | 0.483 | 0.322 |
| 10 billion years | 7.377 | 3.689 | 2.459 |
| 50 billion years | 15.732 | 7.866 | 5.244 |
| Limit in this model | 16.678 | 8.339 | 5.559 |

Comoving billions of light years on today's scale; flat matter plus a constant $\Lambda$, Planck values.

### Worked example: one shared state, two ways to read it

Give $n$ laboratories one entangled state whose qubits all agree when read in one basis, and let each read once. Each laboratory alone sees one fair bit. If all read in that basis they see the same bit: one bit in all. If one reads in that basis and the rest in the other, the $n$ bits are independent. Choosing the bases well gains $n-1$ bits, exactly the ceiling $C_\ast$. Now let every laboratory append fresh readings for ever. The gap stays at $n-1$ bits, and each later reading adds the same to both. The gain can be had in advance and gives no reason to keep a live veto. It is a fixed lead, not a rate, so any gain elsewhere that accumulates without bound overtakes it (`manuscript (08_Preparation)` §8.4; compiler).

### Limits

**From the note.** The separation result needs local operations on a state of finite total correlation, which relativity alone does not give; region entropies in quantum field theory can diverge, and "No finite correlation budget for the entire cosmos is assumed here." The convergence is uniform in the interval, not in the policy. The veto bound prices "a fresh enforceable veto in the given recorded interface"; an earlier lock or a controller that delegates without a veto needs its own comparison. The witness margin is "sensitive to additional differential costs". "We have no theorem identifying their descriptions in all physically reachable presents, or excluding a real advantage to excision wherever it saves a scarce resource."

**Interpretation (compiler).** Beyond its causal reach a common decision can fix its ends in advance, wait, or let local differences carry the news; the limit "applies to a unanimous council as fully as to one sovereign". Once regions separate, one charter carried by all of them shows up in the count only as inherited correlation, a finite offset. Under the author's stated default that heat death is inevitable, "the only thing anything ever buys is an offset" (5 to 6 December, A6), so the comparison is between that offset and the total regional loss to the end. The veto bound closes one escape from note 41; with reach at most four, certain preservation first wins at eleven generations (compiler's computation). None of this is the independent ground that a refutation needs (`manuscript (11_Reversal)` §11.5). [Note 43](2026-12-14-geometry-of-revision.md) prices what a decision loses when a discovery cannot reach it. The thesis stays argued and open on sufficiency.

**Later model (26 Dec 2026, compiler).** For two workshops that recede from each other, the paired choices that can still change both sites fall, and a charter with the same local powers loses nothing ([faster than they can agree](2026-12-25-faster-than-they-can-agree.md)).

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only, no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. The reviewer recomputed the distances by integrating the expansion, tested the correlation ceiling on 3,000 random three-qubit cases, checked 40,960 further command wirings against the veto bounds, and recomputed the witness and note 41's threshold. Nothing disagreed.

- **The exact limit belongs to one experiment**: one launch, news learned on arrival, one deadline, light-speed signals, no delay. Sites installed in advance give $1/8$. It is a ratio of volumes, not of projects or breadth.
- **The separation result needs** a finite correlation budget and no later contact; whether the cosmos supplies either is open.
- **The witness is knife-edge.** Its gain clears note 41's threshold of 0.277374 bits by 0.0004. The reach of four is stipulated, and note 41's conditions carry over: later work alike in both courses, a rival bound to keep a fresh veto, command bits counted as breadth.

### Waiting on the author

1. Once regions can no longer exchange signals, does one charter carried by all of them still make them a singleton, the "sole effective source of direction" of an earlier draft (v5.1, `manuscript (14_Reversal)` §14.4), or a plurality with a common origin?
2. The witness turns on the choices in note 41's [questions 2 to 4](https://omegacosmology.fyi/web/result/2026-12-14-succession-and-the-margin.html#waiting-on-the-author).

### Sources

Research note 42 (Astra 6.3, an AI system). These are not the author's words.

- [`Causal-Reach-r1/Causal_reach.md`](../../../research/Causal-Reach-r1/Causal_reach.md): the common-answer limit, the 1/27 bound and its scale, separation and inherited correlation, the overlapping-veto bound, the witness and the scope.
- [`Causal-Reach-r1/checks.txt`](../../../research/Causal-Reach-r1/checks.txt): the finite checks.
