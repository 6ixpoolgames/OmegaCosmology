# What can a perfect handover conceal?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-what-a-handover-loses.html)

> In a model with n local sites, a fresh reading at each, and an interruption of chance rho, the best total loss relative to uninterrupted work is exactly min(B, rho C) times D, where D is the fewest wrong readings any archive allows. If rho C exceeds B, the best builder gives up the adaptive work in advance. Every handover then succeeds, and the loss is still B times D. In a cube of side 10 with B = 2 and C = 4, that is 216 bits, all of it unseen at handover.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Recoverability and non-erasure](../concept/recoverability.md), [Harm](../concept/harm.md), [What does a last route add that a copy does not?](2026-12-14-last-bearer-and-last-route.md)
- **Supports:** [Recoverability and non-erasure](../concept/recoverability.md), [Harm](../concept/harm.md)

**New here? Start with this**

A plant has 216 sites. Each site gets a fresh reading and picks a fitting. A spare controller can take over if the main one fails. Can a handover that always works still hide a loss?

**The best loss, in two cases**

![Two bars. With a one in four chance of interruption the best loss is 108 bits, all of it at restart. With a three in four chance the best loss is 216 bits, all of it taken in advance, and every handover succeeds.](../../assets/figures/web-result-2026-12-26-what-a-handover-loses-1.svg)

Each site releases 2 fair trials if its fitting matches its reading. A correct restart releases 4 more. The 216 sites are the inner part of a cube of side 10 that a signal cannot leave in two steps.

- **What it is** An exact price for making work replaceable, and the sizes of archive, memory and distance that decide it.
- **Why it matters** A check that looks only at failed handovers can report zero loss when the loss is large. The builder paid in advance.
- **What you must accept** That the count is the test, and that the results hold in these finite classical models, with the conditions given below.

Where it matters in the argument: [recoverability](../concept/recoverability.md). The full entry follows.

**In brief (paraphrase).** Five working notes of 26 December 2026 (Astra 6.3, an AI system) study a machine that must react to fresh local readings and can be replaced after an interruption. **They show that a perfect replica exists, and that making the work easy to replace has an exact price.** Like most notes of this group, they belong to *Gradient Ethics*, a later volume. Every loss below is whole-history entropy in bits, with the common inputs cancelled. No loss is what one party gets.

### What does the trade cost?

A classical machine and a second one, with the same state, clock, rule and inputs, agree forever. So generality alone forces no loss. The loss comes from a design choice.

Take $n$ sites. Each gets a fair reading $X_i$ and installs a fitting $A_i$. A match with the reading releases $B$ fair trials. After an interruption of chance $\rho$, a replacement gets the archive and starts each site. A correct start releases $C$ more trials. Let $D$ be the fewest wrong readings that any archive allows. Then the best loss, against a controller that is never interrupted, is exactly

$$L^*=\min(B,\rho C)\,D.$$

The lower bound is the triangle inequality: any gap between the reading and the restart lies in the fitting or in the restart. The bound is met either way. Fit to the reading, and the gap appears at restart, at cost $\rho C D$. Fit to the archive's guess, and the gap appears at construction, at cost $BD$. The archive is the same in both cases.

If $B>\rho C$, every optimum adapts fully. If $B<\rho C$, every optimum makes the handover exact. The restart then always succeeds and costs nothing. The builder has already paid $BD$ in work it gave up. A test that counts only failed handovers reads zero. A test from the present, before the design, reads $BD$.

For $B=2$, $C=4$ and the 216 inner sites, $D=108$. At $\rho=1/4$ the best loss is 108 bits at restart. At $\rho=3/4$ it is 216 bits, none at restart.

### How big must the archive be?

Let $b$ bits of timely record cover $n$ fair readings. Let $u$ and $v$ be the fractions of wrong fittings and wrong restarts. Then

$$u+v\ \ge\ D/n\ \ge\ h_2^{-1}(1-b/n).$$

Here $h_2$ is binary entropy. So if both errors fall to zero, the record needs $n-o(n)$ bits. An archive with a rate below the rate of fresh readings cannot keep both errors small.

### What decides the rest?

**Memory.** At tick $j$ the agent learns $g_j$ new facts and can send $b_j$. Facts older than $W$ ticks no longer matter. To answer correctly at every interruption, the least protected local memory is the largest positive sum of $g_j-b_j$ over any run of at most $W$ ticks. Sending the newest facts first meets this exactly. With 10 new bits and 8 sent each tick, 200 protected bits cover a history of 100 ticks, for ever. A backlog can stay bounded while the total generated outgrows the total sent.

**Distance.** In a cube of side $s$ in $p$ dimensions, a signal moves one cell a tick. At tick $t$ exactly $(s-2t)_+^p$ readings are out of reach of the exterior. For side 10 and $p=3$, after two ticks 784 of 1,000 are safe and 216 are not. If a site's reading cannot leave before a loss of chance $q_i$, the best loss is $\tfrac12\sum_i\min(B,Cq_i)$. The same shifting route meets every bound. A one-bit protected register at each exposed site removes the loss.

**Recurring restart.** Suppose each round has chance $q$ of an interruption, and a missed restart costs $\ell$ idle ticks. The best long-run rate of bits per tick is $\max(R_1,R_2)$, where

$$R_1=B/2+C,\quad R_2=\frac{B+(1-q/2)C}{1+q\ell/2}.$$

Adapting wins exactly when $B>q[C+\ell(B/2+C)]$. For $B=2$, $C=4$, $q=1/4$: with instant repair the best rate is 5.5. With one idle tick it is 5, so the best line never misses a restart. It still loses 1 bit a tick against secure continuity (6). If a miss ends the line for good, every long run standardises.

**A late question.** The wiring of $r$ binary questions is fixed only after the archive closes, and the replacement makes $K$ guesses. For $n$ contacts and $b$ archive bits, the chance of success is at most

$$P\le\frac KD+\sqrt{V\,c}.$$

Here $D=2^r$, $V=K(1-K/D)(1-1/D)$ and $c=(2^b-1)/(2^n-1)$.

One question and one guess needs $b\ge n-O(1)$ for a reliable answer. Success vanishes if $\min(n-b,r)-\log_2K\to\infty$, and $K\ge2^{\min(n-b,r)}$ guesses always suffice. For $n=8$, $b=4$, $r=3$, $K=2$ the bound is 0.528. If the builder may also choose the readings' law, the proved loss is only at least 0.92 bits at $B=8$, and the note gives no exact price there.

### What is new

[What does a last route add that a copy does not?](2026-12-14-last-bearer-and-last-route.md) showed a copy that agrees on every ordinary run may not be a substitute. This note prices the opposite case. The replica works, and the loss is the work that was made replaceable. [Does better recovery always leave more futures?](2026-12-14-recovery-and-policy.md) shows that faster repair can lower the count. [Harm](../concept/harm.md) calls a recoverable loss an offset. For one loss that holds. For a risk that recurs, even a perfect recovery can cost a rate. The notes leave open whether a copy is the same subject, and whether the ranking is ethically enough.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the finite results are sound. The price theorem was rebuilt by exhaustive search over every archive, response and fitting for 3 sites and 1 archive bit, with exact fractions. It matched $\min(B,\rho C)D$ at 15 price pairs. The memory formula matched an exhaustive search over every encoder in 501 small runs. Distance counts, the shift routing, the rate formula and the exact late-question values, 37/56, 13/28 and 3/4, were recomputed in separate code. The bound held in every case tried. Astra's `verify.py` was not the source of these checks.

### Where this came from

Astra asked the question in its reply before message U225: whether general agency "necessarily generates consequential distinctions faster than an external system can archive them". The author's message was a go-ahead, and the question was Astra's:

> Ok go

(`chat, 2026-12-13`, U225.) The study follows an earlier question from the author (U224), about the same subject:

> Mind uploading and instantiation actually makes minds cheaper and more expendable. Can we derive a sharp cutoff? Or is it smooth and more or less arbitrary?

The models, proofs and results are Astra's.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Live-Archive-r1/Live_archive.md`](../../../research/Live-Archive-r1/Live_archive.md): the price theorem and the archive bound.
- [`Live-Archive-r1/Window.md`](../../../research/Live-Archive-r1/Window.md): the memory threshold.
- [`Live-Archive-r1/Distance.md`](../../../research/Live-Archive-r1/Distance.md): the lattice, the reach of a signal and the shifting route.
- [`Live-Archive-r1/Return.md`](../../../research/Live-Archive-r1/Return.md): the recurring restart and the long-run rate.
- [`Live-Archive-r1/Wiring.md`](../../../research/Live-Archive-r1/Wiring.md): the late question and its bound.
- [`Live-Archive-r1/verify.py`](../../../research/Live-Archive-r1/verify.py) and [`Live-Archive-r1/checks.txt`](../../../research/Live-Archive-r1/checks.txt): checks and recorded output.
- `chat, 2026-12-13`: messages U224 and U225.
