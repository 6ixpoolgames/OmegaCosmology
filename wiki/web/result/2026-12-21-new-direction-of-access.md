# When does a new ability open a new direction?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-21-new-direction-of-access.html)

> Some changes give you more of what you could already do. Others let you change something that nothing you had could change. An exact test tells the two apart. In the example, a phone line between two workshops lets them match their parts. Whether using it opens more futures depends on what the matched parts go on to do.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-21

- **Depends on:** [When does what spreads also widen the whole?](2026-12-21-selection-and-the-whole.md), [Which early step decides later growth?](2026-12-21-futures-within-futures.md)
- **Supports:** [Geometry of access](../concept/geometry-of-access.md), [Access](../concept/access.md), [Prototeleology](../concept/proto-teleology.md)

**New here? Start with this**

One workshop makes bolts and another makes nuts, each large or small. The nuts are a coin toss. However the first shop sets its bolts, the parts fit half the time. Then someone installs a phone line.

**The line can make the parts fit. Does that open more?**

![Two bar charts of lushness against how often the parts fit. If a fitting pair makes 1 bit, lushness is 5.7 when parts fit 50 per cent of the time, 6 at 67 per cent and 4 at 100 per cent. If a fitting pair makes 4 bits, lushness is 16 at 50 per cent, 34 at 94 per cent and 32 at 100 per cent.](../../assets/figures/web-result-2026-12-21-new-direction-of-access-1.svg)

Grey: the best without the line. Each side has its own scale. A fitting pair runs a machine that makes fair yes-or-no results (bits).

- **What it is** An exact test for a new direction: there is something that every old setting left the same, and the new one raises.
- **Why it matters** Look at either shop alone and nothing has changed. The new ability lies between them.
- **What it leaves open** A new direction is not yet a gain. That depends on what follows from its use.

Where it matters in the argument: [access](../../path/3-access.md). The full entry follows.

**In brief (paraphrase).** A working note (Astra 6.3, an AI system) gives an exact test for a new direction. **Passing it does not show that the direction matters to a process, or that its use widens the whole.**

### A difference makes something likelier

Take two actions, both available now, that give different chances $p$ and $q$ to the same finite list of results. Let $E$ be the results that $q$ makes likelier. Then

$$q(E)-p(E)=\tfrac12\sum_y|q_y-p_y|>0.$$

No event gains more. So one action brings $E$ about "more readily": with a higher chance, not cheaper, sooner, or good for anyone.

The note starts from an older Lean proof, the [prototeleological seed](../concept/proto-teleology.md): two things cannot be treated as one if an accepted test separates their consequences. The note adds chances and actions.

### The test for a new direction

Let each old setting give a list of chances over $n$ fixed results. Let $V$ be the span of the differences between those lists. Its dimension counts the old directions.

**Theorem.** A new list $q$ lies outside the old directions if and only if some score $f$, with values from 0 to 1, has the same average under every old setting and a higher average under $q$.

**Proof.** Let $d=q-p_0$, where $p_0$ is any old list. Let $r$ be the part of $d$ at right angles to $V$.

- If $q$ is outside, $r$ is not zero. Its entries sum to zero, because all chances sum to one. So it has entries of both signs. Rescale it to run from 0 to 1. The old averages are equal, and the new one is higher by

$$\frac{\lVert r\rVert^2}{\max r-\min r}>0.$$

- If $d$ lies in $V$, a score with equal averages on the old settings cannot change along $d$. $\square$

**What the count means.**

- **It counts results, not knobs.** Toss a coin of adjustable bias five times and count the heads: one knob, five directions.
- **More of the same is not new.** A stronger setting along an old direction adds none.
- **Fixed machinery downstream adds none.** It can hide a direction but cannot create one.
- **The record sets a ceiling.** With $n$ possible results there are at most $n-1$ directions (reviewer's remark).
- **Labels can cheat.** If the record names the controller, every new controller passes the test. Record what happens instead.

### Worked example: the phone line

Without the line, the first shop can change its share of large bolts. That is one direction. With the line, bolts and nuts each stay half large, but the parts fit with chance $q$. "They fit" is the score in the theorem.

A fitting pair runs a machine that makes $b$ fair bits. All results are kept, no hidden random choice is left out of the record, and costs are equal. Without the line, the most entropy is $2+b/2$ bits. The line changes it by

$$\Delta H=b\left(q-\tfrac12\right)-[1-h_2(q)],$$

where $h_2(q)$ is the entropy of a yes-or-no result. The first term is the gain downstream. The second is the cost: the bolt now partly predicts the nut.

| Bits per fit | Fit chance | Change in bits | Lushness |
|---:|---:|---:|---:|
| 1 | 1/2 (no line) | 0 | 5.66 |
| 1 | 2/3 (best) | +0.085 | 6 |
| 1 | 1 | −0.5 | 4 |
| 4 | 1/2 (no line) | 0 | 16 |
| 4 | 16/17 (best) | +1.087 | 34 |
| 4 | 1 | +1 | 32 |

The best chance is $q^\ast=2^b/(1+2^b)$. Lushness is then $2(1+2^b)$, and no other pattern of bolts and nuts does better (reviewer's check).

**Why a small use always pays.** For a small step $\varepsilon$ from one half, the gain is $b\varepsilon$ and the cost is about $2.9\,\varepsilon^2$. So for every $b>0$ a small enough step wins; any step below $b/4$ will do (reviewer's bound). The line must allow such fine control. A forced fit pays only when $b>2$.

The same formula governs [what a tie between two records can buy](https://omegacosmology.fyi/web/result/2026-12-21-futures-within-futures.html#what-a-tie-between-two-records-can-buy).

### Which way is up?

Let result $i$ have chance $p_i>0$ and leave $h_i$ bits open, with $h_i$ fixed. A small change $d$ in the chances changes the whole at the rate

$$\sum_i d_i\,(h_i-\log_2 p_i).$$

This is the score in [the selection formula](2026-12-21-selection-and-the-whole.md). If the rate along a new direction is not zero, a small step one way along it widens the whole, if that way is available.

**When only a new direction can help (reviewer's addition).** Suppose that one old setting is already the best of all the lists that the old directions span. Then every list that does better lies in a new direction, and the score $h_i-\log_2 p_i$, rescaled, detects it. In the example, that score is exactly "they fit".

### What it means for the wider argument

- **[Geometry of access](https://omegacosmology.fyi/web/concept/geometry-of-access.html#what-could-an-extra-dimension-mean).** It describes a new direction in words, by controls. This test counts results.
- **[Generative generativity](../concept/compounding-generativity.md).** If what a process builds passes the test, that is one sign of generativity. Failing it proves nothing. The example does not show how a line arises.
- **[Prototeleology](../concept/proto-teleology.md).** A direction that can be taken is not yet a direction of a process's own. The [strong form](2026-12-18-strong-prototeleology.md) is an existence proof in models, not a law of nature. The note claims no climb towards lushness in nature.

The author linked structure to new directions in September: "Structured continuations provide depth and access to new dimensions of possibility space." (18 September 2026 UTC; ChatGPT export, `2026-09-17`, U069). The definition here is the note's, not the author's.

### Independent review (21 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. The proofs were followed by hand. The note has no check script, so separate code tested the theorem on 4,000 random families, the example and the rate formula.

### Sources

Working note by Astra 6.3, an AI system. These are not the author's words, except the attributed quotation.

- [`Asymmetry-and-Access-r1/Asymmetry.md`](../../../research/Asymmetry-and-Access-r1/Asymmetry.md): the comparison, theorem, example and rate.
- earlier record `ProtoTeleologicalSeed.lean`: the older Lean seed.
- `chat, 2026-12-21`, K1: how strong prototeleology is.
