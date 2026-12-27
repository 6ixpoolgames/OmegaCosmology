# Local detailed balance (Christian Maes)

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/outside/maes.html)

> Maes (2021) explains how local detailed balance fixes the ratio of forward to reverse transition rates via entropy flux while leaving symmetric kinetic factors free; Book I v5.2 cites it in its reversible gate model of manufactured access.

*Entry (generated):* **outside** · status **cited** · standing **stated** · updated 2026-12-16

- No typed links yet.

> **Local detailed balance** (nonequilibrium statistical mechanics, 2021): in an open Markovian system coupled to equilibrium reservoirs, the log-ratio of forward to reverse transition rates equals the entropy flux into the environment, while symmetric kinetic (frenetic) prefactors remain independent of that ratio.
> [Wikipedia](https://en.wikipedia.org/wiki/Detailed_balance); key paper: [Maes 2021](https://doi.org/10.21468/SciPostPhysLectNotes.32) ([arXiv:2011.09200](https://arxiv.org/abs/2011.09200)).

| Facts | |
|---|---|
| Field | Nonequilibrium statistical mechanics |
| Originator | Christian Maes (*SciPost Physics Lecture Notes* 32, 2021; arXiv:2011.09200) |
| Relation to the framework | Cited (Ref [7] in Book I v5.2; the reference note says Maes bears on the distinction between ratios of transition rates and kinetic factors) |
| First appearance in the sources | 15 Dec 2026 in Book I v5.2 (`manuscript (08_Preparation)` §8.2 and `manuscript (20_References)`) |
| Last updated | 16 December 2026 |

### What it is

In *Local detailed balance* (*SciPost Physics Lecture Notes* 32, 2021; arXiv:2011.09200), Christian Maes reviews the dynamical principle linking microscopic time-reversibility to macroscopic dissipation. Local detailed balance constrains the antisymmetric part of transition rates—fixing the ratio $k(x, y)/k(y, x)$ through the entropy change in the baths—while leaving the symmetric kinetic prefactors (which govern barrier heights, jump frequencies, and dynamical activity) free to vary with state.

### How the framework uses it

Book I v5.2 (drafted by Astra 6.3, an AI system) cites Maes as Ref [7] (`manuscript (20_References)`), noting its relevance "on the distinction between ratios of transition rates and kinetic factors". In `manuscript (08_Preparation)` §8.2, the draft constructs a three-switch gate model where all eight configurations have equal energy and "Every move has an equally probable reverse." Because forward and reverse rates are equal, uniform occupancy is an equilibrium, yet the gate switch alters the relative kinetic rates of the other two switches (97.02% vs. 0.98% when off; 49% vs. 49% when on).

Appendix D (`manuscript (16_Production)` §D.1) computes the resulting cumulative history-entropy advantage (+8.2603 bits in the limit against uniform dispersal after a 3-bit launch deficit).

### Where the framework differs

Maes (2021) develops local detailed balance as a foundation for nonequilibrium thermodynamics, fluctuation theorems, and frenetic response across driven systems. Book I v5.2 uses only the equilibrium special case (equal forward and reverse rates, zero energy differences) to show that kinetic structure alone can produce a lasting path-entropy offset without violating detailed balance, while leaving a full thermodynamic work budget for building the gate outside the model (compiler).

### Lineage

| When | How it was used | Source |
|---|---|---|
| 15 Dec 2026 | Book I v5.2 (Astra 6.3) cites Maes (arXiv:2011.09200) in Ref [7] alongside the three-switch manufactured-access calculation | `manuscript (08_Preparation)` §8.2; `manuscript (16_Production)` §D.1; `manuscript (20_References)` |

### Sources

| Source | Supports |
|---|---|
| `manuscript (08_Preparation)` §8.2 | Reversible three-switch gate model and citation [7] |
| `manuscript (16_Production)` §D.1 | Exact calculation of the 8.2603-bit limiting lead |
| `manuscript (20_References)` | Ref [7] citation of Maes on rate ratios vs. kinetic factors |
