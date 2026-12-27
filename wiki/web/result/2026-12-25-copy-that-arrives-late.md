# Does a perfect copy that arrives late cost nothing?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-25-copy-that-arrives-late.html)

> A builder that can make every controller can still lose the source it replaces. In a growing plane, a perfect copy one step late loses 2T+1 trials by tick T, and with one trial per tick it loses 0.1887 bits per trial for ever. With a fixed delay and a whole process that can be replayed, no rate is lost. At depth 4, four rehearsals give a replacement a 1/2 chance of the right recipe.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [What happens to cooperation when power is unequal?](2026-12-25-when-power-is-unequal.md), [Singleton futures are structurally fragile (withdrawn)](../claim/singleton-futures-are-fragile.md), [The rate principle (conditional): a guaranteed rate beats every finite head start](../claim/rate-principle.md)
- **Needed by:** [Can fresh choices come faster than separated sites can agree on them?](2026-12-25-faster-than-they-can-agree.md)
- **Supports:** [Stewardship under capability asymmetry](../concept/stewardship-and-asymmetry.md), [Domination and power](../concept/domination-and-power.md)

**New here? Start with this**

Two builders can make the same equipment. One is ready now. A perfect copy of the other can start one step later. Does that step cost anything for ever?

**Extra trials from a start one step early**

![Extra trials by tick T that a start one step early gives over a perfect copy one step late. One space dimension: 1, at every tick. Two dimensions: 2T+1, growing every tick. Three dimensions: 2T squared plus 2T plus 1.](../../assets/figures/web-result-2026-12-25-copy-that-arrives-late-1.svg)

Every site is reached either way. The late copy is one step behind at every new site, and the number of new sites per tick grows with the dimension.

- **What it is** A test for when a perfect, late substitute costs a rate, a growing amount, or only a fixed amount.
- **Why it matters** Building every tool does not make a source replaceable. Replacement also needs the right recipe and the right timing.
- **What you must accept** That the count is the test, and that the results hold in these finite models, with the conditions below.

Where it matters in the argument: [the withdrawn singleton claim](../claim/singleton-futures-are-fragile.md). The full entry follows.

**In brief (paraphrase).** A research note of 25 December 2026 (Astra 6.3, an AI system) asks what separates three things: changing the means of future action, building every possible controller, and replacing one particular source of action. **It shows that they differ, and that a late perfect copy can cost a growing amount or a steady rate.** The note belongs to *Gradient Ethics*, a later volume. It applies the count to finite apparatuses.

### Three abilities

1. **Branch-point agency.** The agent can reliably change what future agents can do.
2. **General construction.** One architecture can realise every policy on a given interface.
3. **Replacement.** From the present, the agent can obtain the recipe, inputs, equipment and time to reproduce another process.

The first can lead to the second. The second does not give the third. A simple spare can replace one broken switch and build nothing else. None of the three fixes what ends the agent pursues.

Let $A\leadsto B$ mean that from $A$ one can establish a working $B$ in finite time. If one builder $U$ can do every task in a family, and establishing $U$ is one task, then $A$ can do every task exactly when $A\leadsto U$. This needs certain success and tasks that compose. A weaker precursor already has the eventual range of $U$ once it can build $U$.

### When a fixed delay cannot cost a rate

Let $P(T)$ and $R(T)$ be the best whole-history lushness, in bits, through time $T$ when the source is kept and when it is replaced. Suppose the replacement can reproduce any kept history law through $T$ by time $T+d$, losing at most $k$ bits, with $d$ and $k$ fixed. The chain rule for entropy gives

$$P(T)-R(T)\le P(T)-P(T-d)+k.$$

If $P(T)/T\to r<\infty$, the right side grows more slowly than $T$. A late perfect copy cannot cost a positive rate. If instead the loss is at least $cT$ for large $T$, then $P(T)\ge\frac{c}{2d}T^2-O(T)$. Only quadratic growth can make a fixed delay cost a linear loss.

### A late copy in a growing field

Take a cubic lattice in $s$ dimensions. Each site holds a blank controller and one fresh fair trial. A working controller commissions its neighbours one tick later. The source sits at the origin. A second start sits one step to its right. If it is removed, the substitute reaches it one tick late.

Both policies reach every site. Starting early reaches the sites in the ball $B_s(T)$ and its shift. The exact advantage is $|B_{s-1}(T)|$, the number of sites within $T$ steps in one dimension fewer.

| Dimensions | Trials of the replacement | Extra trials from the early start |
|---:|---:|---:|
| 1 | $2T+1$ | $1$ |
| 2 | $2T^2+2T+1$ | $2T+1$ |
| 3 | $(4T^3+6T^2+8T+3)/3$ | $2T^2+2T+1$ |

In the plane the loss grows by two bits each tick. It needs no veto and no lost recipe. The substitute can have a general interpreter and the same result holds, since computation cannot light a site outside causal reach. The fixed-delay bound still holds here, with $d=1$ and $k=0$. On one finite board both policies fill the board and the advantage ends.

### One trial a tick can still lose a rate

Stations stand on a line. A pulse reaches one station each tick and triggers one trial there. A station that was commissioned in time can give an equal split. Otherwise its bits have probabilities $1/4$ and $3/4$. The early source commissions each station in time. The copy is one tick late at every station. For $N$ stations the best difference in whole-history entropy is

$$\Delta H_N=N\,[1-h_2(1/4)]=0.1887\,N.$$

Both policies can produce every one of the $2^N$ output words. Only the laws differ. A copy that cannot replay the whole process at a fixed delay can lose a rate. If the pulse is slower than commissioning, the copy catches up and the loss stops. A one-tick buffer, or a copy in place at tick zero, removes it.

### The recipe

A station sets a switch left or right after each of $n$ input bits. A workshop can build every such controller, using $L=2^{n+1}-2$ binary settings, and no fewer suffice. It cannot read the resident's hidden settings. With $m$ rehearsals the best chance that a replacement sets all $n$ switches right is

$$P_{n,m}=2^{-n}\Big[1+\tfrac12\sum_{j=1}^{n}\min(m,2^j)\Big].$$

Certainty needs $2^n$ rehearsals. At $n=4$, three rehearsals give $13/32$, four give $1/2$ and eight give $3/4$. If a correct line opens sixteen fresh trials, the loss is $16(1-P_{4,m})$ bits.

### What a late start costs the centre

In the [plant of the unequal-power note](2026-12-25-when-power-is-unequal.md), an operator must finish preparation before the second site starts. The centre can wait for a perfect copy, or hand over switches. Two switches and nine fixed jobs secure the operator's work for a whole cost of 4.5 bits. In the plane that pays from tick two. The cheapest lottery costs $25/6$ and also pays from tick two. If the centre counts only its own trials, the cost is $5.25$ deterministically, paid back from tick three, and $4.9$ by lottery, paid back from tick two. At an exact tie the count gives no verdict.

### What is new

The January 2026 claim that preserving many agents is necessary was [withdrawn as a necessity](../claim/singleton-futures-are-fragile.md). This note replaces a claim of indispensability with a test. Can the substitute establish the process, with its inputs and timing, at a cost below the gain? General construction answers part of that. It is an existence result in these models. It does not show that every useful controller needs independent ends.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's: the finite results are sound. The recipe probability was rebuilt by search over every set of rehearsed paths for depths 1 to 4. The lattice counts were rebuilt by search to tick 8 in three dimensions. The offer prices, including $25/6$ and $4.9$, were rebuilt from the description. Astra's `verify.py` matches `checks.txt`. The meaning of the plant's units comes from the earlier note and was not rechecked.

### Where this came from

The author's message U216 (`chat, 2026-12-13`) gave a direction and a guess. It said: "I think the intuition beneath branch point agency will be the threshold. Once agency becomes "generally intelligent" (generally agentic?) it becomes capable of reaching "all" futures eventually. Like Turing completeness for agency and consequence". Astra had proposed functional independence as the next question in the reply above it. The author said "Ok, do it." The model, the proofs and the examples are Astra's.

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Branch-Point-r1/Branch_point.md`](../../../research/Branch-Point-r1/Branch_point.md): the three abilities, the fixed-delay bound, the lattice and the offer.
- [`Branch-Point-r1/Universality.md`](../../../research/Branch-Point-r1/Universality.md): the workshop and the rehearsal probability.
- [`Branch-Point-r1/Moving_front.md`](../../../research/Branch-Point-r1/Moving_front.md): the pulse line.
- [`Branch-Point-r1/verify.py`](../../../research/Branch-Point-r1/verify.py) and [`Branch-Point-r1/checks.txt`](../../../research/Branch-Point-r1/checks.txt): checks and recorded output.
