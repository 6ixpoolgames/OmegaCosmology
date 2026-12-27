# When can a fixed stock of trips make a partner reliable?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-25-making-a-partner-reliable.html)

> A sender who always prefers one route can still be relied on in a single batch, if the recipient gives it a stake in matches and a fixed stock of trips. In a 32-job model both parties gain and the whole field gains 296.7 bits. A theorem says when this works at scale: exactly when no cycle of swapped assignments pays the sender. A foundation check keeps that result apart from the ethical thesis.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-25

- **Depends on:** [What do all the roads to lushness share?](2026-12-22-one-shared-test.md), [Cooperation](../concept/cooperation.md), [Access](../concept/access.md)
- **Supports:** [Cooperation](../concept/cooperation.md), [Deception, false signal, and trigger](../concept/deception-and-false-signal.md)

**New here? Start with this**

A dispatcher always prefers to send your crew to site 1, because site 1 pays the dispatcher. Only the dispatcher can see which of two sites has power today. Can you rely on the dispatcher without checking every job?

**Only one arrangement leaves both parties ahead**

![Whole-field gain over separate work in 32 jobs, in trials. Separate work is the baseline: recipient 1,856 and sender 32. Checking every job and keeping the powered pair gains 192, with the recipient down 32 and the sender up 224, so the recipient refuses. Giving the sender the pair and loading 16 cartridges for each site gains 296.7, with the recipient up 10.9 and the sender up 285.8, so both accept.](../../assets/figures/web-result-2026-12-25-making-a-partner-reliable-1.svg)

The sender always prefers site 1. Checking every job wastes the recipient's time. A fixed stock of trips, with the powered pair handed to the sender, makes accurate routing the sender's own best choice.

- **What it is** Yes, in a first and only batch, if you fix how many trips go to each site and give the dispatcher a stake in each correct route.
- **Why it matters** Reliance needs no honesty, no memory of a betrayal and no later contract. A limit on the physical choice can do the work.
- **What you must accept** That no outside evidence reaches either side until the batch ends, and that the stock cannot change on the road.

Where it matters in the argument: [cooperation](../concept/cooperation.md). The full entry follows.

**In brief (paraphrase).** Five notes of 25 December 2026 come from Astra 6.3, an AI system, developed with Sol, another AI system. They ask when a recipient can rely on a sender whose aim conflicts with its own. **They show that a fixed stock of trips can make unaudited routing reliable. They state exactly when that holds at scale.** Like most notes of this group, they belong to *Gradient Ethics*, a later volume. They add no rule to the thesis and reward no named virtue.

### The reliance game

A batch has 32 jobs. Each has a fresh fair bit that says which of two sites has power. Only the sender sees it in time. The recipient owns the crew and can read the bit itself for 8 of its other trials. Each job is routed before the next bit appears. Results become public at the end.

- **Alone**, the crew runs 58 trials a job and the sender runs 1.
- **Together**, a correct route enables 65 trials. A small sender unit takes two of them. Before the batch, the recipient decides who holds that pair: $g=0$ if the crew keeps it, $g=2$ if the sender gets it.
- **Every trip to site 1** enables 16 trials for the sender.

On route $a$ and condition $x$, let $I=1$ on a match. The sender gets $16a+1+(g-1)I$. The whole field gets $16a+1+64I$. The pair cancels from the whole-field count.

The obvious arrangements fail. Checking every job gives the recipient 57 a job, separate work gives 58, and a blind crew gets at most 32.5. The sender prefers site 1 on both conditions. If the crew keeps the pair, no unaudited protocol gets more than half the jobs right. The sender can feed it the complement of each condition, and it earns a trial for each mistake. Unaudited means no separate evidence, enforceable contract or feedback during the batch.

### A stock of trips

The recipient loads $K$ site-1 cartridges and $32-K$ site-0 cartridges. Preparing the rack costs it 8 of its other trials, once. Each job uses one cartridge. The sender picks which, but cannot change the stock. With $g=2$ its site-1 trips are fixed and each match adds one, so it maximises matches. The best rule sends a job to the powered site while that cartridge lasts. Then the mistakes number exactly $|Y-K|$, where $Y$ counts the high conditions. The recipient picks $K$ as a median of $Y$. For $N=2m$ jobs the mean mistakes are

$$D_N=m\binom{2m}{m}4^{-m}.$$

At 32 jobs, $D_{32}=2.239$.

| Expected trials in 32 jobs | Recipient | Sender | Whole |
|---|---:|---:|---:|
| Separate work | 1,856 | 32 | 1,888 |
| Check every job, keep the pair | 1,824 | 256 | 2,080 |
| Give the pair, load 16 and 16 | 1,866.93 | 317.76 | 2,184.69 |

Reader and setup costs are already subtracted. The sender accepts, because 317.76 exceeds 32. The recipient prefers this row to leaving. The whole field gains **296.691 bits**. The setup could cost up to 18.93 trials and still pay at 32 jobs. At a cost of 8 the first profitable even batch is 28. This shows one profitable arrangement, not the best institution. If all jobs share one condition, a stock cannot help: the mistakes are $N/2$. But then one reading serves the whole batch.

Two companion notes price a finite alternative (check 1 job of 16, release 15) and the cost of one caught error (64 bits of checks).

### The assignment theorem

Take $N$ jobs. Each condition $i$ is drawn independently from one positive law on $k\ge2$ sites. Route $i$ is correct. The sender gets $u_{ij}$ for route $j$ on condition $i$. The mechanism may use messages, lotteries and interaction, but no independent evidence reaches it before all routes are fixed. Call it **reliable** if every sender strategy within $o(N)$ of its best output makes $o(N)$ mistakes.

For every directed cycle of distinct sites $i_1,\dots,i_l$, close the cycle and compute

$$G=\sum_r\left(u_{i_ri_r}-u_{i_ri_{r+1}}\right).$$

**A reliable mechanism exists exactly when $G>0$ on every cycle.** In plain words: permuting correct assignments at the same traffic never pays the sender. Then the balanced stock is reliable. For two sites the test is $u_{00}+u_{11}>u_{01}+u_{10}$. The game has $G=-2$ at $g=0$ and $G=+2$ at $g=2$.

**Sufficiency.** Potentials give every wrong route a cost of at least $\gamma>0$, the smallest mean cycle gap. The stock rule makes at most $(k-1)D$ mistakes, where $D$ is half the distance from the realised counts to the stock. A sender within $\eta_N$ of its best then obeys

$$E M\le\frac{L(k-1)ED+\eta_N}{\gamma}.$$

So the mistakes are of order $\sqrt N$.

**Necessity.** If a cycle has $G<0$, the sender relabels each condition along the cycle with a small chance $a$. The relabelled string has the original law and pays $-aG$ a job more. So every optimal sender makes at least $-aGN/2B$ mistakes, where $B$ is the largest spread within a row of $u$. At $G=0$ the substitution costs nothing and defeats reliability.

**Two sites, a floor.** With output $bA+s\cdot1[A=X]$, every exact best response to any such mechanism makes at least $\frac{b-s}{b+s}D_N$ mistakes. No unaudited mechanism beats order $\sqrt N$. At 16 jobs the floor is 1.479 and the stock gives 1.571.

**Three sites.** Checking pairs is not enough. Let the sender get 2 for a correct route, 3 for the next site and 0 for the other. Every swap of two correct routes pays 3 against 4. The full rotation pays 9 against 6, so the sender gains.

### Keeping the trust result apart from the ethics

The result explains why two parties with conflicting aims can work together. It does not rank the resulting world. The same 32 jobs show this twice.

**Hold the incentives, change the physics.** Let the sender's results on a correct joint job be $U\oplus V\oplus E$, from two recipient bits and a rare error bit. Every lab's output law and every pair stay as before, and no decision changes. With error chance $2^{-14}$ the whole-history gain falls from 296.69 to $-0.64$ bits. Both parties still gain and the count falls. The sign depends on whether joint work uses up independent distinctions.

**Hold the physics, change the ranking.** Keep the independent apparatus and replace whole-history entropy $H$ by the rival $J=(H+H_2)/2$ (see [the shared test](2026-12-22-one-shared-test.md)). Delegation gains 296.69 on $H$ and loses at least 128.15 on $J$. Give both arrangements an inaccessible device that makes $64D$ fair bits, and delegation wins on $J$ by 366.93. The jobs, the choices and the incentives did not change. Only an unrelated device was added, and it reversed the verdict of $J$. Lushness gives the same 296.69 bits with or without the device. That is exactly the coin test, and $J$ fails it. **So the trust result explains why the two can work together, and the count says whether the world is better for it.**

Only the "Whole" column and these entropy comparisons count the whole field. The recipient and sender columns, and each decision to accept, are single-party sums. The mistake counts in the theorem compare neither.

### What a critic can refuse

- **The apparatus.** It uses a hard stock, no outside evidence and no repeated play. Enforceable contracts, observed outcomes or later consequences change the answer.

### What is new

Close prior work exists. Astra's note names Jackson and Sonnenschein, who link decisions by budgeting report frequencies. It also names Ball and Kattwinkel, who bound the errors of quota mechanisms, state the strict cycle condition (page 16) and tie cyclical monotonicity to asymptotic implementation (Theorem 3). The note claims only a different setting: every near-optimal strategy, sequential arrival and a physical menu. It says priority of any extension is not established. This entry claims none. The papers were not read here.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. Both directions of the theorem were followed by hand. Own code, written without reading Astra's, searched exact best responses at two and three sites (up to 64 and 30 jobs). Every strict case stayed inside the bound with mistakes of order $\sqrt N$. Every violating case stayed above the necessity bound, at about $0.5N$ to $0.95N$. At equality, two sites allow the cooperative response $D_N$ but also a response with 29.76 of 32 mistakes. A three-site table with every pair strict and the rotation at $G=0$ made $0.31N$ mistakes even at best. The cycle test agreed with the permutation test on all 19,683 three-site tables. The floor held over every route menu at two, three and four jobs. The tables, foundation and trust numbers match. Astra's scripts match `reliance-checks.txt`. Not checked: random or interactive mechanisms beyond route menus, the limit in $N$, and the cited papers.

### Sources

Research notes by Astra 6.3, an AI system, developed with Sol, also an AI system. Not the author's words.

- [`Deception-r1/Reliance.md`](../../../research/Deception-r1/Reliance.md): the game, the stock and the shared-condition case.
- [`Deception-r1/Assignment.md`](../../../research/Deception-r1/Assignment.md): the theorem and the floor.
- [`Deception-r1/Delegation.md`](../../../research/Deception-r1/Delegation.md) and [`Deception-r1/Trust.md`](../../../research/Deception-r1/Trust.md): the finite alternative and the cost of one error.
- [`Deception-r1/FoundationCheck.md`](../../../research/Deception-r1/FoundationCheck.md): the separation from the thesis, and the prior work.
- [`Deception-r1/verify_reliance.py`](../../../research/Deception-r1/verify_reliance.py), [`Deception-r1/reliance-checks.txt`](../../../research/Deception-r1/reliance-checks.txt) and [`Deception-r1/verify_foundation.py`](../../../research/Deception-r1/verify_foundation.py): checks and output.
