# How much margin does the last word require?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-margin-of-control.html)

> With ten carriers, two possibly late, six priority registers and an environment that copies rail labels of timely carriers, a centre that can impose any priority word matches the best local scheme while at most two copies occur and loses exactly one symbol per further copy; the shortfall depends on the copy-count law, which at the same mean of two gives 0, 0.467 or 1.5 symbols.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-14

- **Depends on:** [Who can change what counts as success?](2026-12-14-revision-of-ends.md)
- **Needed by:** [Can a bounded singleton win under uncertainty?](2026-12-14-control-and-adapters.md), [When does the last independent route pay for itself?](2026-12-14-succession-and-the-margin.md)
- **Supports:** [Excision and excisive policy](../concept/excision.md), [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md)

**In brief (paraphrase).** Research note 37 prices one form of central authority: the power to freshly select any combination of priorities at a deadline, despite disturbances, so that the resulting priorities are the selected ones. The price is a margin of spare carriers. While the environment's separate records of the timely carriers stay within the margin, the centre loses nothing in recorded breadth against the best local scheme. Each further record costs exactly one symbol. **This is a result about a specific kind of authority, a specific code and a specific score, and the headline numbers hold only inside those.**

### What is shown, and under what conditions

There are $n$ carriers of prime dimension $q\ge n$. The criterion must be installed before a deadline, and only $d=n-e$ carriers are guaranteed timely. There are $k\le d$ priority registers. An external interaction copies the rail labels of $m\le d$ timely carriers into protected registers $W$. The sender does not know in advance which carriers are late or copied. After the late arrivals a common reversible stage gives a final $n$-symbol record. The spare is $s=d-k$. The local arm is given the alphabet ceiling, $(n+k+m)\log_2 q$.

- **Exact shortfall.** For each pattern the best central scheme falls short of the best local scheme by $\Delta H(m)=(m-s)_+\log_2 q$. For a copy-count law it is $E[(M-s)_+]\log_2 q$, and one scheme attains it for all placements at once. The upper bound counts the values of $(W,G)$, at most $q^{\min(d,m+k)}$. Achievability uses a Reed-Solomon code with the priority in the high $k$ coefficients, so $H(G,W)=k+\min(m,s)$.
- **Ten carriers.** With $n=10$, $q=11$, $e=2$, $k=6$ and $d=8$, the spare is $s=2$. Up to two marks cost nothing. A third costs one symbol, a factor of 11. This applies even on runs where nothing arrives late.
- **The law matters.** With probability $p=1/4$ per timely location (mean two marks) the expected shortfall is 0 if exactly two marks always occur, 0.467194 symbols (1.616224 bits) if marks are independent, and 1.5 symbols (5.189147 bits) if all or none occur. Given only the mean, $(pd-s)_+\le E\le p(d-s)=pk$. The shortfalls at $s=2,3,4,5$ are 0.467194, 0.145737, 0.031921 and 0.004623, and more than two marks occur on about 32.15% of blocks.
- **Releasing decisions removes the price.** Releasing $\ell$ of the $k$ slots to local settlement leaves a deficit $(m-s-\ell)_+\log_2 q$. The smallest release that recovers the ceiling is $(m-s)_+$. In the example the mean release is 0.467194, and releasing at most one leaves 0.145737.
- **A hard guarantee.** Against $e$ late carriers and $m_{\max}$ copies the construction needs and suffices that $n\ge k+e+m_{\max}$. Raising $s$ by one saves exactly $\Pr(M>s)\log_2 q$ bits.

**Conditions.** Exact delivery of every one of the $q^k$ priority combinations under any admissible arrival set with the same commitment, no warning to the sender, copies that are Z-basis labels in registers that cannot be overwritten and are counted, no second transmission or uncounted entanglement, and a score by entropy of records. The "full match" with the local arm is measured on the maximum-breadth run, where the command is a uniform coherent superposition.

### Worked example: ten carriers, six priorities

Six priority symbols sit in eight timely positions, leaving two spare. Suppose the environment copies the labels of two timely carriers. The centre can still deliver any of the $11^6$ priority words, and the record is as broad as the local arm's. Let a third carrier be copied. Three copies force the copies to reveal part of the priority, and the record loses one symbol, $\log_2 11=3.459$ bits. With each timely location copied independently with probability $1/4$ the expected loss is 0.467 symbols, or 1.616 bits. If instead a single event copies all of them or none, the loss is $1.5$ symbols, 5.189 bits. The leak is that of a ramp secret-sharing code: more copies than spares make the copies carry part of the secret.

### Limits

**From the note.** The price covers one narrow form of authority: freshly imposing arbitrary combinations from afar, exactly, under uncertain deadlines and leakage. A single permanent end, one global veto, correlated orders or orders predictable from shared history can have much smaller requirements. An organisation can commission a local process whose own priorities settle matters without a new instruction, and then need not pay. If that process can uphold its own revision against every later objection it passes the independence test of note 36. A controller may allow failures, abandon sites or accept disobedience, and its records may even gain entropy on failure. Pre-positioned information, uncounted entanglement, a different recording basis or another route before the deadline need new calculations.

**Interpretation (compiler).** The note's closing sentence says the omnigenerative singleton must face both findings: a reason why replacing many independent revisions can be fragile, and a controller that knows nothing of the disturbance locations yet matches the distributed optimum in a bounded region.

**Later work (14 Dec 2026, compiler).** [Research note 41](2026-12-14-succession-and-the-margin.md) prices the single veto that the first question below asks about, and uses this note's release formula as its starting instance. One all-stop command costs a project with two command bits $\log_2(8/7)=0.193$ bits, much less per project when many projects share it, and nothing for a centre that governs by a permanent charter needing no fresh override. The note says the escape matters for the omnigenerator. In the compiler's reading, the centre's best in the count is then not to keep the last word but to bind itself, and the count cannot tell its chartered processes from independent ones.

### Independent review (14 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (NumPy needed, no network, subprocess or writes), run in a clean folder and matches `checks.txt` exactly. The ten-carrier shortfalls were recomputed in exact fractions. A Reed-Solomon code with other parameters ($n=5$, $d=3$, $k=1$, $q=5$) was checked over all subsets. The upper-bound argument was followed and no gap found, since the conditional states given $w$ are orthogonal for different $G$ and live in dimension $q^{d-m}$.

- The headline omits the model premises: exact delivery of every combination under one commitment, no warning, counted Z-basis copies, and a score by entropy of records. "Match local authorship" means entropy-matching the best local scheme in these records. It says nothing about who wants or settles anything.
- The comparison arm is given the alphabet ceiling for free. The centre's match is measured at the uniform run, and the ability to impose any priority is assumed to coexist in the same code.
- The headline shortfall depends wholly on the copy-count law. A margin set against the mean can fail.
- The script checks achievability (ranks, uniform words, the 11,520 mark patterns) and the arithmetic. The upper bound is proved in prose, and nonlinear encodings are not searched.
- The bound covers a bounded region ($m\le s$ costs nothing); beyond it the cost grows linearly up to $k$ symbols.

### Waiting on the author

1. Is the capacity to freshly select any combination of priorities at a deadline what the thesis means by the last word, or does a permanent charter or a single veto suffice?
2. Does the author accept that a margin of spare carriers is a cost to be set against the singleton, or is the cost properly counted only if it exceeds the margin?
3. If a centre buys the margin by relinquishing separately selectable priorities, has it kept the authority the thesis worries about?

### Sources

Research note 37 by Astra 6.3 (an AI system). These are not the author's words.

- [`Margin-of-Control-r1/Margin_of_control.md`](../../../research/Margin-of-Control-r1/Margin_of_control.md): the setup, the bound, the encoding, the copy laws, the release and the price of margin.
- [`Margin-of-Control-r1/checks.txt`](../../../research/Margin-of-Control-r1/checks.txt): the finite checks.
