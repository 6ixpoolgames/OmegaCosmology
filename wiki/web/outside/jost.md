# Effective numbers and diversity (Lou Jost)

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/outside/jost.html)

> Jost (2006) shows that entropies and concentration indices must be converted into effective numbers (Hill numbers) before comparing diversity ratios; Book I v5.2 borrows this conversion to define lushness as two raised to Shannon entropy.

*Entry (generated):* **outside** · status **borrowed** · standing **stated** · updated 2026-12-26

- No typed links yet.

> **Effective numbers of species** (ecology / diversity theory, 2006): converting a raw diversity index or entropy into the number of equally likely types that would yield the same index restores a linear doubling property for comparisons.
> [Wikipedia](https://en.wikipedia.org/wiki/Diversity_index); key paper: [Jost 2006](https://doi.org/10.1111/j.2006.0030-1299.14714.x).

| Facts | |
|---|---|
| Field | Ecology and mathematical diversity theory |
| Originator | Lou Jost (*Oikos* 113(2), 363–375, 2006), building on Hill (1973) |
| Relation to the framework | Borrowed (conversion from bits to effective count $2^H$; cited as Ref [3] in Book I v5.2) |
| First appearance in the sources | 15 Dec 2026 in Book I v5.2 (`manuscript (06_Lushness)` §6.2) |
| Last updated | 16 December 2026 |

### What it is

In "Entropy and diversity" (*Oikos* 113, 363–375, 2006), Lou Jost argued that standard ecological indices such as Shannon entropy and the Gini–Simpson index are not themselves diversities because they fail the replication principle: pooling two equally large, completely distinct communities does not double the index. Converting each index to its numbers equivalent—the number of equally common species that would produce the same value, namely $\exp(H)$ or $2^H$ for Shannon entropy and $1/\sum_i p_i^2$ for the Simpson concentration—yields Hill numbers that double when disjoint equal communities are combined.

### How the framework uses it

Book I v5.2 (drafted by Astra 6.3, an AI system) cites Jost (2006) as Ref [3] (`manuscript (20_References)`). In `manuscript (06_Lushness)` §6.2, the draft compares two effective-number candidates for counting biased railway histories: the collision count $1/\sum_i p_i^2$ and the exponential of average surprise: "Take the average surprise of the results actually drawn. Then convert bits back to an effective count by raising two to that power."

Appendix B (`manuscript (14_Counting)` §B.1) cites Ref [3] alongside Shannon and Baez–Fritz–Leinster when setting up the two effective-number candidates and taking base-two logarithms to test them against the observer requirement.

### Where the framework differs

Jost (2006) addresses biodiversity comparisons across ecological communities and treats the full parametric family of Hill numbers (orders $q \ge 0$) as valid diversities differing in sensitivity to rare species. Book I v5.2 applies effective numbers to probability distributions over physical histories rather than species abundances, and uses the [observer principle](../claim/observer-principle.md) to single out the order-one member ($2^H$) while rejecting the order-two collision count (`manuscript (06_Lushness)` §6.3 and `manuscript (14_Counting)` §B.1) (compiler). Other orders have other jobs: they describe production, transport and capacity ([the order a machine selects](../result/2026-12-26-the-order-a-machine-selects.md), [possibility as a flow](../result/2026-12-26-possibility-as-a-flow.md)). Order one is for whole histories.

### Lineage

| When | How it was used | Source |
|---|---|---|
| 15 Dec 2026 | Book I v5.2 (Astra 6.3) cites Jost (2006) as Ref [3] for converting entropy and collision probability into effective counts | `manuscript (06_Lushness)` §6.2; `manuscript (14_Counting)` §B.1 |

### Sources

| Source | Supports |
|---|---|
| `manuscript (06_Lushness)` §6.2 | Effective-count conversion of collision probability and average surprise; citation [3] |
| `manuscript (14_Counting)` §B.1 | Formal setup of collision count vs. $2^H$ with citation [3] |
| `manuscript (20_References)` | Ref [3] bibliographic entry |
