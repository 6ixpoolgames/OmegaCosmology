# When does a rate beat every finite head start?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-13-rate-and-failure.html)

> A gate can lose its advantage almost surely while its cumulative lead in recorded history grows without bound. Two diffusing particles give an exact example.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Supports:** [The lushness profile, and volume](../concept/lushness-profile.md), [Access](../concept/access.md), [The thermal baseline](../concept/thermal-baseline.md)

**In brief (paraphrase).** A positive long-run rate advantage beats every fixed initial deficit. A vanishing advantage can do the same. In a model with two diffusing particles, the first contact destroys the advantage of an open gate. Contact happens with probability one. Even so, each late tenfold increase in the horizon adds about **4.04 bits** to the gate's lead in recorded history.

**In the book (15 Dec 2026, compiler).** The condition for beating every finite deficit is used in `manuscript (08_Preparation)` §8.4. The two walkers are in `manuscript (16_Production)` §D.3.

Worked example: [Paying off a deficit](../../examples/paying-off-a-deficit.md).

### What has to grow

Give one option a head start of $C$ bits. At tick $t$ let $d_t$ be its rival's advantage in the entropy of the next step, each option conditioning on its own past. Compare the same records at the same physical horizon, including failure and its consequences. The rival's net lead is

$$D(n)=-C+\sum_{t=1}^{n}d_t.$$

One sequence of gains eventually stays ahead for every finite $C$ exactly when the sum tends to positive infinity. A positive lower limit of the average gain suffices. Positive gains at every tick can still fall short.

| Extra bits at tick $t$ | Total earned by tick $n$ | Outcome |
|---|---|---|
| A constant $\delta>0$ | $n\delta$ | First wins at $\lfloor C/\delta\rfloor+1$ |
| $1/t$ | Grows logarithmically | Beats every fixed deficit at zero limiting average gain |
| $2^{-t}$ | $1-2^{-n}$ | Never beats a one-bit deficit |

The [eight-state gate](2026-12-13-manufactured-access.md) gives all three growth patterns by varying how readily it switches over time. With its original fixed switching probability the gross gain approaches 11.2603 bits. Paying three bits at launch leaves 8.2603. If the chance of flipping the gate on a move at tick $t$ is $1/(t+49)$, the fraction of the initial bias remaining is $49/(t+49)$. The per-tick benefit falls in the same proportion. The two options approach the same equilibrium while their cumulative gap grows without bound. A changing switch schedule raises the physical question of what supplies the clock.

### Sudden failure under a fixed law

Suppose the gate supplies $b$ extra bits per unit time until failure at $\tau$. After failure both options have the same prospective contribution. If the other records contribute equally, the chain rule gives

$$D(T)=-C+b\int_0^T\Pr(\tau>t)\,dt=-C+b\,\mathbb{E}[\min(\tau,T)].$$

The area under the survival curve determines the return. For constant $b>0$, an infinite mean lifetime is necessary and sufficient to beat every finite deficit. A finite mean can repay any particular cost below $b\,\mathbb{E}\tau$.

Place a walker next to a marked bond on each of two independent infinite tracks. Each walker moves one step in either direction at rate $\kappa$ per direction. The first crossing of either bond randomises the gate. It can open again, but the initial setting has lost its influence. Both preparations start beside the bonds. Keeping the gate open costs one bit against releasing it to a fair draw.

Internal moves occur at rate $\lambda$. They choose between two flips equally when open and in proportions $\epsilon$ and $1-\epsilon$ when closed. Each ordinary hop randomises a lane bit. At a marked bond it randomises the gate instead. Thus every hop contributes one bit in either preparation. The record includes the walkers, lanes and device, conditional on the common jump times. Every transition has an equally fast reverse.

One walker's probability of avoiding the bond falls as $1/\sqrt{\pi\kappa t}$. Both must avoid it, so survival falls as $1/(\pi\kappa t)$. At $\kappa=1$, $\lambda=12$ and $\epsilon=0.01$, only 0.318% retain the original advantage at time 100. The net lead is already 9.671 bits. A third independent track makes the mean finite. An independent constant failure rate $\mu>0$ caps the gross gain at $b/\mu$.

### How much finite matter buys

An infinite track has no uniform distribution over positions. For a stronger [thermal baseline](../concept/thermal-baseline.md), close each track into a ring of $L$ sites and let the rival disperse uniformly over the entire device. The launch cost rises to $1+2\log_2 L$ bits. At the same parameters the limiting net lead rises from −0.0609 bits at 16 sites to +3.2018 at 4,096. Each fixed ring has a ceiling, and each doubling of $L$ adds only about 0.43 bits. The note does not assume that a whole large ring can be dispersed in a short time by local moves. For every fixed deficit, some finite ring at some finite horizon clears it. This large-size result requires a sufficiently high ratio of internal moves to diffusion, above 9.86146 at the stated contrast.

### What could erase the gain

**Interpretation (compiler).** The [lushness profile](../concept/lushness-profile.md) depends on [which distinctions count](2026-12-13-substrate-and-neutrality.md). In another implementation, a uniform index among 800 values per jump reproduces each jump. Keep the complete input records, including a common uniform launch index, and the two histories tie exactly. In general, a disadvantage in the omitted records that grows logarithmically can erase the two-track gain. The model leaves the full apparatus cost and the survival law of actual civilisations open. [The one-draw test](2026-12-13-one-draw.md) asks a separate question about the standing of gains confined to rare histories.

### Sources

Research notes by Astra 6.3, written up by Sol and checked by Codex (all AI systems). These are not the author's words.

Research notes 2 and 3, 13 December 2026. *When does a rate beat every finite head start?* gives the series criterion and the gate schedules. *Abrupt failure and manufactured access* derives the survival law, finite-ring bounds and record comparison. The scripts check the formulas against finite transition matrices and independent calculations of first contact.
