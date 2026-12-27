# When does the last independent route pay for itself?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-succession-and-the-margin.html)

> Letting projects carry on after note 40's window, keeping the last independent route repays even its guaranteed cost after four generations when a centre that keeps the last word needs a separate stop command for each later decision, repays no chance at any depth when one command can stop a whole generation, and earns nothing against a centre that governs by a permanent charter it never overrides.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [Can excision beat the best nonexcisive policy?](2026-12-14-last-independent-route.md), [How much margin does the last word require?](2026-12-14-margin-of-control.md)
- **Needed by:** [How far can a common decision reach?](2026-12-14-causal-reach.md)
- **Supports:** [Excision and excisive policy](../concept/excision.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)

**In brief (paraphrase).** Research note 41 asks what [note 40](2026-12-14-last-independent-route.md) left out: the world after the window. It keeps note 40's first stage, then lets projects carry on in both courses for further generations and lets a kept route pass down to them. A centre that keeps the last word must be able to stop each project's revision with a reserved command; a project holding the route can revise anyway. **What decides the comparison is how many projects one stop command can govern before their decisions close. If each later decision needs its own, four generations repay even a guaranteed route; if one command can stop a whole generation, no depth repays any chance. A centre that binds itself by a permanent charter, needing no fresh override, escapes the price, and against it note 40's verdict stands.** Neither case is a refutation, and the note gives no reason beyond the count.

### What is shown, and under what conditions

**Conditions.** The first stage is note 40's finite quantum apparatus, unchanged (one drive of $\pi/2$ on single registers, 32 experiments already at $\pi/8$, a blank relay yielding 1.5 bits per activation, the Shannon entropy of the complete record as the score); $D(a)$ is full diversion's lead there when the relay gets angle $a$, a chance $p=\sin^2a$. Then a binary tree of successor projects, $2^j$ in generation $j$, works in **both** courses alike, and the later work depends on the first stage only through whether the transfer succeeded. Each generation's projects commit a binary priority at a shared deadline; the centre has two command carriers per project, and their recorded values count. Without the route, the centre must be able to send one reserved word that makes every project it governs keep its priority: a single all-stop veto. A holder of the route can revise even under that word, and only a holder can pass it to its two successors; the centre cannot recreate it. Priorities are fair coins: the count does not ask whether a revision is right.

- **The price to beat.** If the route adds $B$ bits to the later record given a successful transfer, a chance $p$ gains exactly $pB-D(a)$ over full diversion. Some chance wins if $B>0.277374$ bits (set by a chance near 37%, the cheapest per unit of chance); certain preservation wins if $B>2.392871$ bits.
- **The price of a veto.** For $k$ projects sharing one veto over $b$ carriers, the veto rules out the records in which the stop word is sent and some project revises anyway. That costs $d(k,b)=-\log_2[1-2^{-b}(1-2^{-k})]$ bits. For one project on two carriers, 7 of 8 records remain: $\log_2(8/7)=0.192645$ bits. If only some projects in a group hold the route, the gain is at most $d(k,b)$.
- **Separate decisions.** If each project's decision needs its own veto, even when the centre may redistribute its carriers, $T$ generations of perfect inheritance give $B=(2^T-1)\times0.192645$ bits. Two generations let a 50% chance win by 0.104796 bits; four (15 projects) let certain preservation win by 0.496806.
- **One veto per generation.** If a generation can pool all its carriers in time for one veto, $B$ stays below 0.267223 bits at every depth, and full diversion beats every chance of keeping the route, however deep the tree. The centre takes this cheaper arrangement wherever it can, so the separate case needs a real inability to pool before commitment.
- **In between.** If at most $w_j$ projects of generation $j$ can share one veto, the total gain is unbounded when $w_j$ grows no faster than about half the base-2 logarithm of the generation's size, and bounded when it grows faster. The constant comes from two carriers per project and is not universal.
- **Imperfect inheritance.** If each successor receives the route with probability $\rho$, some chance wins at a finite depth for $\rho>0.152734$, certain preservation for $\rho>0.459746$. At $\rho=1/2$ certain preservation first wins at 13 generations, by 0.111515 bits, though only about 22.7% of lineages reach generation 13.
- **Robustness.** At four generations the certain-preservation win survives an extra cost below 0.033 bits per project, a 1% failure of the veto (by 0.319 bits) and local priorities that follow a recorded recommendation 60% of the time (by 0.061). At a 5% veto failure it fails.
- **The escape.** "We price a centre that keeps the last word. A permanent charter which needs no fresh override can escape the price." A local generator installed by the centre, writing priorities that no one ever needs a fresh power to suppress, fills every record too: "The advantage priced here is then zero." Against such a centre the route adds nothing later, and full diversion beats every chance at every depth, as in note 40.

| Generations | Projects | Gain, separate vetoes | Gain, one veto per generation |
|---:|---:|---:|---:|
| 1 | 1 | 0.192645 | 0.192645 |
| 2 | 3 | 0.577935 | 0.261908 |
| 3 | 7 | 1.348516 | 0.267201 |
| 4 | 15 | 2.889676 | 0.267223 |
| 5 | 31 | 5.971997 | 0.267223 |

Gains are bits given a successful transfer, over the best veto-keeping arrangement. To beat full diversion: 0.277374 for some chance, 2.392871 for certainty.

### Worked example: fifteen projects, two ways of commanding them

One project with two command bits and one binary priority has eight possible records. A centre that must be able to stop the project's revision reserves one command word after which only "keep" may follow, leaving seven equally likely records: $\log_2 7=2.807$ bits against 3. The veto costs 0.193 bits a project. Four generations of a binary tree hold 15 projects. Give each its own veto and the centre forgoes $15\times0.193=2.890$ bits, more than the 2.393 bits that guaranteeing the route cost in note 40, so keeping it with certainty leads by 0.497 bits. Let each generation instead pool its carriers so that one word stops all its projects. The single project still costs 0.193 bits; two projects on four carriers cost $\log_2(64/61)=0.069$; four on eight, 0.0053; eight on sixteen, 0.00002. The total never reaches 0.2673 bits, below the 0.2774 that even the most favourable chance needs. Same tree, same projects, same carriers: the difference is how many decisions one stop word can reach before they close.

### Limits

**From the note.** Each depth is its own finite comparison, providing and paying for the whole tree on both sides; no exponential rate in physical time, and no sustained production in a closed finite universe, follows. Where the stages interact, the calculation must follow the joint continuation: "new descendants of the 32 competing starts cannot be silently cancelled if their production depends on the original allocation". New independent origins can lower the first lineage's value ([note 33](2026-12-14-return-and-excision.md)). Fair writes alone do not show independent authorship; the test is whether a later local change can succeed against the countermand. "If a centre can still remove all independent authorship by installing an unanswerable stochastic process, the broader ethical question remains open." Ethical sufficiency stays open.

**Interpretation (compiler).** Read with note 40, in the count alone the last independent route is worth what it saves the rival in later control: the breadth a centre gives up by keeping a fresh veto over the decisions the route would reach. That pays when the rival must keep many separate vetoes over a lineage the route reaches, for long enough. It does not when the veto can be pooled, when the world stops soon after the window, or ever against a centre bound by charter. The count does not reward independence as such: a chartered process that no one overrides earns exactly what an independent project earns. A productive singleton (an earlier draft, v5.1, `manuscript (14_Reversal)` §14.4) that keeps the last word everywhere can lose. One that binds itself does not, and against it that draft's sentence stands: "The thesis favours the singleton." The case now turns on whether independent authorship, as distinct from freedom from override, is what the ability to revise one's own ends means, the question [note 36](2026-12-14-revision-of-ends.md) left open. The thesis stays argued and open on sufficiency.

**Later work (15 Dec 2026, compiler).** [Research note 42](2026-12-14-causal-reach.md) drops the partition into veto groups. If no command bit can reach more than $r$ projects, by any path, the centre still gives up at least what equal separate groups of $r$ would, so overlapping reach does not make the last word cheaper. With reach at most four, a 36.6% chance of keeping the route repays at four generations, by 0.00015 bits; certain preservation needs eleven (compiler's computation).

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only, no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. The thresholds, the veto counts (by brute force), the table, the centre's best grouping (an exact search over all groupings and carrier splits up to 14 projects), the inheritance cut-offs and the robustness figures were recomputed at 50 digits. The thresholds agree with note 40's reversal at 1.7773743 bits, as they must.

- **The headline drops what decides it**: later projects alike in both courses, a rival required to keep a fresh veto everywhere, no pooling, perfect inheritance, two carriers per project, small extra costs and veto errors.
- **"Even a small chance" is loose.** Under note 40's geometry small chances are the dearest per unit of chance; the pooled tree repays no chance at all.
- **The same later work in both courses carries weight.** In a reviewer's sketch (not in the note) where every active start seeds a lineage of the same shape, the extra experiments that full diversion activates seed extra lineages: certain preservation then trails by 0.266 bits per lineage site at every depth, and a chance near 87% leads by 0.085.
- **Independence earns** only the breadth of records in which a project revises against a stop word, with the centre's command bits counted as breadth; being right, or authoring the revision, earns nothing. **"Repay" is in expectation:** at half inheritance most lineages die before the gain arrives.
- **Beyond the note's table:** with separate vetoes a best route-keeping chance exists and beats excision from two generations on (about 43% at two; about 74% at four, by 1.519 bits).

### Waiting on the author

1. Which structure of later decisions makes note 40's comparison fair: decisions that each need their own veto, or one veto that can govern many? The book asks where the difference tends (`manuscript (10_The_ethical_step)` §10.5), and here it is unbounded in one structure and capped below the price in the other.
2. Is the singleton the thesis means a centre that keeps the last word, or does a centre that binds itself by a permanent charter count too? Against the second, the count gives the route nothing.
3. If a centre removes the last independent route and governs by processes it never overrides, has it removed independent correction or recreated it? In later work the count ties the two. At an exact tie the thesis gives no verdict (question 4), so a reason to prefer independent authorship there does not contradict it. But against such a centre note 40's lead remains. If independent authorship is sufficient reason to keep the route even then, that is a sound reversal and the thesis is false (`manuscript (11_Reversal)` §11.5); if not, the count stands.
4. **Settled (15 December 2026).** *Does that tie mean equal value, or silence?* Silence: an exact tie gets "No verdict" (the author, `chat, 2026-12-15`, J1; it replaces the remarks of 12 December, D4).

### Sources

Research note 41 by Astra 6.3 (an AI system). These are not the author's words.

- [`Succession-and-the-Margin-r1/Succession_and_the_margin.md`](../../../research/Succession-and-the-Margin-r1/Succession_and_the_margin.md): the price to beat, the veto count, inheritance, pooling, the attempts to break it and the scope.
- [`Succession-and-the-Margin-r1/checks.txt`](../../../research/Succession-and-the-Margin-r1/checks.txt): the finite checks.
