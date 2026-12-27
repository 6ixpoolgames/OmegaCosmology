# Does a last word still need protecting when refusal is impossible?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-when-refusal-is-impossible.html)

> If all the work can be compelled, the earlier reason to protect people's last word vanishes: forcing eight calibrations earns 112 bits against 106 for the best voluntary design. A second reason can remain. When a real correction and a transmission error look alike, an override can cause more misfits than it fixes: at one site with mismatch chance 1/20 and noise 1/10, protection earns 7.6 bits and the best override 7.2. Pooling reverses that again: two sites gain 0.248 bits, and with 65.72 percent of the local inputs connected a large group approaches 8 bits per site. An override that costs nothing and loses no response can never lower the optimum.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [How much control of the ends can one authority keep?](2026-12-25-how-much-one-authority-can-keep.md), [Domination and power](../concept/domination-and-power.md), [What happens to cooperation when power is unequal?](2026-12-25-when-power-is-unequal.md), [Plurality probably keeps more open than monoculture](../claim/plurality-over-monoculture.md)
- **Supports:** [Domination and power](../concept/domination-and-power.md)

**New here? Start with this**

A centre can force every workshop to work. It knows which local choices are wrong and can send a correction. But the line is noisy, and a correction can look like an error. Should a workshop still keep the last word on its own project?

**When protecting the last word wins**

![Three set-ups with forced work. Free override that loses no response: the override rule leads or ties. One site with a noisy override: protection leads, 7.6 bits against 7.2. Many sites with the signals pooled: the override rule leads, and a large group approaches 8 bits per site.](../../assets/figures/web-result-2026-12-26-when-refusal-is-impossible-1.svg)

The same objective and the same forced work each time. Only the cost of the override and the number of sites change. Bits are whole-history log lushness.

- **What it is** Three exact tests for when a centre that can compel the work should still leave a local decision alone.
- **Why it matters** It shows how much of the case for protecting a last word comes from refusal, and how much from the physics of the line.
- **What you must accept** That the count is the test, and that the results hold in these finite models, with the conditions given below.

Where it matters in the argument: [domination and power](../concept/domination-and-power.md). The full entry follows.

**In brief (paraphrase).** Four working notes of 26 December 2026 (Astra 6.3, an AI system) remove the ability to refuse from the apparatus of [the previous page](2026-12-25-how-much-one-authority-can-keep.md). Like most notes of this group, they belong to *Gradient Ethics*, a later volume. **They show that forced work removes the first reason to protect a last word, and that a second reason can remain. Whether it remains depends on the noise and on the number of sites.** This page limits the previous one: its result needs work that can be refused. It does not replace it, since in the voluntary case the reasons still hold.

### The first reason needs refusal

The earlier result rests on a participation inequality. People must keep enough conflicts to prefer joining over working alone. Compel all eight calibrations at no other cost. The centre then runs the better project at every site and earns $8(12+2)=112$ bits. The voluntary best was 106. Forcing can absorb six bits of extra cost before it loses its lead. The note does not search hybrid regimes.

### An override that costs nothing cannot lose

Let a protected policy use only moves that stay available under central discretion, at the same cost. Then the centre's optimum cannot fall when it keeps the extra override. The proof is the recursion $V(h)=\max_p[H(p)+\sum_xp(x)V(hx)]$: every protected policy is feasible in it. If endorsements are only recorded and have no physical role, a fixed table of substitute endorsements does at least as well, so their influence can be cut at no cost. Both results fail if keeping the override changes hardware, risks or the behaviour of others.

### A noisy override can lose

One site has a local end $L$ and a counterpart $T$ that differs from it with chance $p=1/20$. This comes from a shared history in which each side drifts a little. A fit gives eight trials. The centre sees both ends and sends one bit through a channel that flips it with chance $\eta=1/10$. The receiver sees $L$ and the received bit. The best of four responses gives

$$H^*=8\,[1-\min(p,\eta)].$$

| Power left to the command | Bits per site |
|---|---:|
| None: both local ends stand | 7.6 |
| It can change one of the two proposals | 7.4 |
| It can change both | 7.2 |
| A permanent assignment | 4 |

Because $p<\eta$, the unique best response keeps the local end against every command. Using the command costs bits, since an accidental flip looks like a correction.

The general test is exact. A command signal passes only if its likelihood ratio exceeds $(1-p)/p$. Let $\lambda$ be the smallest ratio of false to true reversal chances over the signals. If $\lambda>p/(1-p)$, retaining a reversal chance $r$ costs at least $(B-D)\,r\,[(1-p)\lambda-p]$ bits. Here the cost is $8r/18$. A button that always fires when pressed, and rarely by accident, has $\lambda$ near zero, and then the override pays.

### Pooling reverses it

The same channel carries more when sites share it. For $n$ signals the largest ratio is $((1-\eta)/\eta)^n$. Some correction pays exactly when that exceeds $(1-p)/p$. One signal gives 9 and the bar is 19. Two give 81. The two-site gain is 0.248 bits, found by exhaustive search of 65,536 policies. In a large group, vanishing error needs the fraction of connected local inputs to be at least $h(\eta)/(1-h(p))=0.6572$. With all connected the group approaches 8 bits per site. The centre still cannot dictate a free programme: with no local input it keeps 7.2.

A substitute for the source can do the same job. A copy with independent error up to 7.84 percent attains the same limit.

### What decides the sign

- **Whether the work can be refused.** If not, the entry rule of the previous page is gone.
- **Whether the override costs nothing and loses no response.** Then it cannot hurt.
- **Whether a real correction and an error look alike**, that is, $\lambda>p/(1-p)$. At one site with these numbers they do.
- **How many signals can be pooled.** With these numbers one signal is not enough and two are. The limit depends on time and contact between sites, which the note grants.
- **Whether a substitute source exists** with error below 7.84 percent.

### What it does not show

It gives no percentage of people who must keep unconditional authority. The 65.72 percent counts preselected input lines, not people. It adds no premium for a source that cares. A cheap second sensor with the same information removes the need to keep that source in control. The one-site protection result needs a deadline that prevents pooling. The large-group result needs enough time to pool.

### What is new

[The previous page](2026-12-25-how-much-one-authority-can-keep.md) gives a reason for protection that comes from refusal. This page tests it when refusal is gone, and finds a different reason that is not tied to refusal. [What happens to cooperation when power is unequal?](2026-12-25-when-power-is-unequal.md) says compulsion can impose a bad relationship. In the previous apparatus compulsion gains for the whole, by 112 against 106. The sign depends on whether the compelled work serves the count.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the finite results are sound. I enumerated every one-site encoder and decoder pair with exact fractions, and every two-site pair: the best gain is 0.031 fits, from eight encoders. I checked the lottery cost $8r/18$ on a grid, and the 0.6572 and 7.84 percent thresholds. I followed the likelihood-ratio bound, the entropy bound and the inclusion proof by hand. I did not rederive the random-coding limit in detail. One phrase in `Compulsion.md` is loose: "one otherwise fitting assembly in ten" counts only the fitting cases.

### Where this came from

The message that came before the study is U219 in `chat, 2026-12-13`. Astra's reply above it ended by proposing to remove the bargaining-power assumption. The author wrote:

> Conditional? What conditions?

and then "Go next". So the author asked for the conditions and sent Astra on. Astra chose to test the condition that work can be refused. The author did not pick the question or the model.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Compulsion-r1/Compulsion.md`](../../../research/Compulsion-r1/Compulsion.md): the forced apparatus, the four responses and the three claims.
- [`Compulsion-r1/Free_control.md`](../../../research/Compulsion-r1/Free_control.md): the larger-menu and substitute-endorsement results.
- [`Compulsion-r1/Leaks.md`](../../../research/Compulsion-r1/Leaks.md): the signal test and the price of a retained override.
- [`Compulsion-r1/Scaling.md`](../../../research/Compulsion-r1/Scaling.md): pooling, the connected fraction and the substitute source.
- [`Compulsion-r1/verify.py`](../../../research/Compulsion-r1/verify.py) and [`Compulsion-r1/checks.txt`](../../../research/Compulsion-r1/checks.txt): checks and recorded output.
- `chat, 2026-12-13`, U219.
