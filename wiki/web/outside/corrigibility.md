# Corrigibility (Soares, Fallenstein, Yudkowsky and Armstrong)

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/outside/corrigibility.html)

> Soares, Fallenstein, Yudkowsky, and Armstrong's 2015 AI-safety formulation of an agent that cooperates with shutdown and modification; uncited in Book I v5.2 and linked here (compiler) to Chapter 12 and research note 51.

*Entry (generated):* **outside** · status **compared** · standing **stated** · updated 2026-12-16

- No typed links yet.

> **Corrigibility** (AI safety, 2015): the property of an artificial agent that cooperates with its creators' attempts to shut it down, inspect it, or modify its goals, rather than resisting or manipulating oversight.
> [Wikipedia](https://en.wikipedia.org/wiki/AI_alignment); key paper: [Soares et al. 2015](https://intelligence.org/files/Corrigibility.pdf).

| Facts | |
|---|---|
| Field | AI safety and alignment theory |
| Originator | Nate Soares, Benja Fallenstein, Eliezer Yudkowsky, and Stuart Armstrong (2015, AAAI Workshop on AI and Ethics) |
| Relation to the framework | Compared (uncited in v5.2; compiler's link) |
| First appearance in the sources | Not cited in v5.2; linked to Book I v5.2 Chapter 12 and research note 51 (15 December 2026) by the compiler |
| Last updated | 16 December 2026 |

### What it is

Nate Soares, Benja Fallenstein, Eliezer Yudkowsky, and Stuart Armstrong (2015, "Corrigibility", *Workshops at the Twenty-Ninth AAAI Conference on Artificial Intelligence*, WS-15-02) introduced corrigibility as a design problem for capable agents. Because most utility maximisers have an instrumental incentive to prevent shutdown or goal modification, a corrigible agent must tolerate intervention without either resisting the shutdown button or trying to trigger it, and must preserve that disposition in any subagents or successors it creates. The paper shows that naive utility-function modifications, such as adding a shutdown reward or indifference term, tend to fail under strategic planning.

### How the framework uses it

Book I v5.2 does **not** cite Soares et al. (2015); this link is the **compiler's**. In `manuscript (12_The_last_word)` §12.2 and `manuscript (12_The_last_word)` §12.3, the draft asks when an institution should leave a decision open to correction or handover, noting that a formal promise of succession can be hollowed out by timing and that "One of the consequences of closing a route to correction is that it becomes much harder to observe occasions on which it would have been used." Research note 51 ([`Corrigibility-and-Succession-r1/Corrigibility_and_succession.md`](../../../research/Corrigibility-and-Succession-r1/Corrigibility_and_succession.md), cited in v5.2 Ref [11]) studies the same question in a finite seed-bank model where an incumbent may dissolve itself after a fallible trial.

### Where the framework differs

The compiler notes two sharp differences between the AI-safety paper and the v5.2 / note 51 treatment (compiler):

- **Design of utility vs. whole-field comparison:** Soares et al. ask how to specify an agent's utility function so that it does not resist human overseers. Chapter 12 asks who could discover a mistake, what evidence would survive its adoption and who would still have the power to correct it, and notes that an agent can understand these reasons and have very little incentive to act on them. It does not set out a design for an agent's utility function (`manuscript (12_The_last_word)` §12.3).
- **Sealed rules vs. open ends:** note 51 proves that an incumbent's conduct must follow a fallible trial when the better operator's work settles fresh questions, but also shows that a rule sealed in advance by the incumbent matches an outside corrector at equal cost; whether ends themselves must stay open to external revision remains unproved.

### Lineage

| When | How it was used | Source |
|---|---|---|
| 15 Dec 2026 | Seed-bank model of handover, timing of transfer, and outside evidence (research note 51; uncited link to Soares et al., compiler) | [`Corrigibility-and-Succession-r1/Corrigibility_and_succession.md`](../../../research/Corrigibility-and-Succession-r1/Corrigibility_and_succession.md) |
| 15 Dec 2026 | Chapter 12 discussion of handover timing, limits on authority, and routes to correction (uncited; compiler link) | `manuscript (12_The_last_word)` §12.2, `manuscript (12_The_last_word)` §12.3 |

### Sources

| Source | Supports |
|---|---|
| `manuscript (12_The_last_word)` §12.2, `manuscript (12_The_last_word)` §12.3 | Handover timing, authority limits, and observability of closed correction routes |
| [`Corrigibility-and-Succession-r1/Corrigibility_and_succession.md`](../../../research/Corrigibility-and-Succession-r1/Corrigibility_and_succession.md) | Research note 51 model of self-dissolution, outside checks, and sealed-rule equivalence |
