# Relation, asymmetry, and orientation

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/concept/relation-and-orientation.html)

> Relation is consequential connectedness (composable unfoldings); asymmetry is non-neutral distinction transport through relation, deriving six distinct levels of orientation—without requiring thermodynamic flow or a moving present.

*Entry (generated):* **concept** · status **defined** · standing **stated** · updated 2026-12-06

- **Depends on:** [Alpha and Logos](alpha-and-logos.md), [Distinction](distinction.md), [Block–Everett completion and habitation](block-everett.md)
- **Needed by:** [Recoverability and non-erasure](recoverability.md), [The ruliad (Wolfram)](../outside/ruliad.md)

> **Relation** is consequential connectedness; **asymmetry** is non-neutral distinction transport through relation; and, in the author's wording of 20 October 2026, **asymmetry derives orientation through relation**. Vol. I (19 Aug 2026, LLM-written) separately unfolds orientation across six structural levels rather than a single arrow of time. (compiler summary of `Omega Primitive Calculus v0`, Vol. I, and standing rulings)

| Facts | |
|---|---|
| Most mature forms | Omega Primitive Calculus v0 (3 Jun 2026) (3 Jun 2026) + Six-volume packet Vol. I §6.2–§6.3 (19 Aug 2026; Six-volume packet: Vol. I Foundations) + standing rulings `[57]` (20 Oct 2026) |
| Latest form / usage | **Deferred from Book One:** the v4.1 outlines used **orientation**, while neither the v4.3 chapters nor Book I v5.2 use **orientation** or **asymmetry**; relational unfoldings remain inside [Alpha](alpha-and-logos.md)'s deferred derivation |
| Formal presentation | Composable relational unfoldings $r : X \to Y$ (category laws as dynamic composability) and local rewrite rules $L \leftarrow K \rightarrow R$ generating law sectors |
| Key negative result | Weak persistence does *not* require thermodynamic asymmetry (reversible periodic orbits persist); internal orientation does *not* require a globally flowing present |
| Related concepts | [Alpha and Logos](alpha-and-logos.md); [Distinction](distinction.md); [Block–Everett completion and habitation](block-everett.md); [Frame](frame.md) |
| Last updated | 6 December 2026 |

### Relation and asymmetry in Alpha

Together with [distinction](distinction.md), **relation** and **asymmetry** complete [Alpha](alpha-and-logos.md)'s three primitive roles (`a source file`):

- **Relation** is *consequential connectedness*: the primitive role by which contexts connect, compose, constrain, transform, mediate, and co-determine one another. It is more general than a graph edge, causal arrow, or stochastic channel, which are particular presentations. Formally, relational unfoldings $r : X \to Y$ satisfy identity ($\mathrm{id}_X$) and associative composition ($s \circ r$)—where category laws are treated as a **dynamic composability requirement**, not merely notational bookkeeping.
- **Asymmetry** is *non-neutral distinction transport through relation*: the directional bias in how distinctions are preserved, transformed, or lost along an unfolding.
- **Orientation** is what asymmetry generates when mediated by relation. In standing ruling `[57]` (export U851, 20 Oct 2026) the author raised a wording question, *"Asymmetry derives orientation through relation but it feels like that argument is lost in the current wording. It's technical and would disrupt the flow of the argument. Thoughts on using orientation instead of asymmetry for this part?"* It concerned the v4.1 chapters, which then used **orientation** in prose while **asymmetry** stayed inside Alpha's derivation (the v4.3 `out/` chapters use neither term) (`manuscript (STANDING_RULINGS)`).

### Six levels of orientation (Vol. I §6.2)

A central refinement of the cosmology—recorded in Vol. I (`a source file` §6.2)—was dismantling the early habit of treating asymmetry as one monolithic arrow. The mature architecture separates **six distinct levels of orientation**, forbidding stronger levels from being smuggled into weaker ones:

| Level | Minimal structural content |
|---|---|
| **Role asymmetry** | Exchanging input/output or other roles changes the relation |
| **Compositional asymmetry** | Order changes whether or how fragments compose ($g \circ f \ne f \circ g$) |
| **Causal asymmetry** | One event enables, records, consumes, or conditions another without the reverse dependency |
| **Regenerative asymmetry** | Organization regenerates in one traversal order and not its reversal |
| **Agentic asymmetry** | Internally carried distinctions influence later continuation choices |
| **Statistical asymmetry** | Forward and reversed histories receive different weights (thermodynamic arrow) |

Two load-bearing consequences follow directly from separating these levels:

1. **Notation cannot manufacture asymmetry:** writing an arrow $X \to Y$ is empty unless exchanging roles changes some downstream compositional or continuation fact.
2. **Persistence does not require thermodynamic asymmetry:** a formal result in Vol. I §6.2 notes that reversible periodic orbits can persist, and directional bias is neither sufficient for controller-like organization nor necessary for finite feedback to produce functional noninvertibility. Cosmologically, a completed [block–Everett](block-everett.md) structure need not "flow" globally for internal perspectives to exhibit oriented processes—and having an oriented process does not by itself establish agency, valuerhood, or consciousness.

### Rewrite rules and law sectors (Vol. I §6.3)

At the local dynamics floor, Vol. I §6.3 models relational change via double-pushout style rewrite rules:

$$L \leftarrow K \rightarrow R$$

where $L$ is matched, $K$ is preserved, and $R$ is produced. Longer histories arise by composing local transports without assuming global object identity across sections. A fixed rule family $\mathcal{R}$ generates a **law sector** $\operatorname{Sector}(\mathcal{R}) = \{\text{histories generated by }\mathcal{R}\}$—an early formal precursor to v4's **Logos**. Lawfulness alone guarantees neither persistence nor progress: a lawful sector may terminate, cycle, branch, erase every pattern, or generate new ones.

### Lineage

| When | How the concepts stood | Source |
|---|---|---|
| 13 May – 4 Jun 2026 | Named primitives of Alpha (`AlphaCore` Lean floor); Primitive Calculus v0 formalizes unfoldings $r: X \to Y$ | Omega Primitive Calculus v0 (3 Jun 2026); [01 §3.5](https://omegacosmology.fyi/lineage/01-origins.html#35-june-july-2026) |
| 25 Jun 2026 | Shortcut "relation + distinction + asymmetry → agency or value" ruled false | [02 §3](https://omegacosmology.fyi/lineage/02-omega-repo.html#3-retained-demoted-and-dead-ends-as-the-repo-classifies-them) |
| 19 Aug 2026 | Vol. I §6.2–§6.3 splits orientation into six levels, separates persistence from statistical asymmetry, and introduces rewrite law sectors | `a source file` |
| 20 Oct 2026 | Author's wording question `[57]` (U851): "Asymmetry derives orientation through relation"; the v4.1 chapters use *orientation* | `manuscript (STANDING_RULINGS)` |

### Excerpts

#### In the author's words

> "Relation at the primitive isn't interagent, it's intra agent with path dependent histories. It's the foundation of identity." (15 May 2026 UTC; ChatGPT export, `2026-05-12`, U213)

> "Time is derived from relation (also maybe asymmetry?) defined by the causal chain." (22 May 2026 UTC; ChatGPT export, `2026-05-12`, U639)

> "Past/future is just one perspectival axis. There can be more exotic ones. That's why I didn't call it time" (16 Aug 2026 UTC; ChatGPT export, `2026-08-16`, U033)

> "Of course none of the alpha primitives act alone. But consequence is mainly mediated by asymmetry which allows the comparison in the first place." (the author, 23 Oct 2026, export U988, UTC; `manuscript (STANDING_RULINGS)`)

> "Asymmetry derives orientation through relation" (the author's wording question, 20 Oct 2026, export U851, UTC; `manuscript (STANDING_RULINGS)`)

#### In Vol. I Foundations (§6.2, LLM-written)

> Weak persistence does not require statistical or thermodynamic asymmetry. A reversible periodic orbit can persist. (`a source file`)

> The global block need not be “flowing” for internal perspectives to exhibit oriented processes, and the presence of an oriented process does not by itself establish agency, valuerhood, or consciousness. (`a source file`)

### Nearest relatives

| Relative | Field | How relation & orientation relate | Source |
|---|---|---|---|
| [Category theory](https://en.wikipedia.org/wiki/Category_theory) | Mathematics | Supplies composable morphisms $r : X \to Y$ and associative composition, adopted here as a dynamic composability constraint rather than pure algebra | `a source file` |
| [Arrow of time](https://en.wikipedia.org/wiki/Arrow_of_time) | Physics / philosophy of time | Vol. I §6.2 decomposes what is often lumped as "the arrow of time" into six distinct asymmetries (role, compositional, causal, regenerative, agentic, statistical) | `a source file` |

### Sources

- `a source file` §1.1, §1.3, §2.2 — relation, asymmetry, and relational unfoldings.
- `a source file` §6.2–§6.3 — six levels of orientation, weak persistence result, rewrite rules and law sectors.
- `manuscript (STANDING_RULINGS)` — author ruling `[57]` and Alpha primitives remark.
- [`lineage/01-origins.md`](../../lineage/01-origins.md) §3.5; [`lineage/02-omega-repo.md`](../../lineage/02-omega-repo.md) §3.
