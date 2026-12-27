# Characterisations of entropy (Faddeev; Baez, Fritz & Leinster)

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/outside/faddeev-and-baez.html)

> Axiomatic uniqueness theorems for Shannon entropy via continuity, symmetry, and the grouping rule; Book I v5.2 cites Baez, Fritz and Leinster (2011) and Faddeev's characterisation alongside its observer-based derivation.

*Entry (generated):* **outside** · status **cited** · standing **stated** · updated 2026-12-16

- No typed links yet.

> **Faddeev and Baez–Fritz–Leinster characterisations** (information theory / category theory, 1956 and 2011): Shannon entropy is uniquely determined up to a positive constant by continuity, symmetry, and a recursive grouping or functorial information-loss rule.
> [Wikipedia](https://en.wikipedia.org/wiki/Entropy_(information_theory)); key paper: [Baez, Fritz & Leinster 2011](https://doi.org/10.3390/e13111945) ([arXiv:1106.1791](https://arxiv.org/abs/1106.1791)).

| Facts | |
|---|---|
| Field | Information theory and category theory |
| Originator | D. K. Faddeev (*Uspekhi Matematicheskikh Nauk* 11(1), 227–231, 1956); J. C. Baez, T. Fritz & T. Leinster (*Entropy* 13, 1945–1957, 2011) |
| Relation to the framework | Cited (Ref [5] in Book I v5.2; background for the uniqueness of Shannon entropy) |
| First appearance in the sources | 15 Dec 2026 in Book I v5.2 (`manuscript (06_Lushness)` §6.4); earlier draft v4.3 also invoked Faddeev (1956) |
| Last updated | 16 December 2026 |

### What it is

In 1956, D. K. Faddeev proved that Shannon entropy is the unique continuous, symmetric function on finite probability distributions that satisfies the recursive grouping rule (up to a positive constant). In 2011, John C. Baez, Tobias Fritz, and Tom Leinster gave a categorical reformulation: viewing entropy change as information loss along measure-preserving maps between finite probability spaces, they showed that functoriality, convex linearity, and continuity uniquely characterise Shannon entropy difference.

### How the framework uses it

Book I v5.2 (drafted by Astra 6.3, an AI system) cites Baez, Fritz, and Leinster (2011) and notes their treatment of Faddeev's characterisation as Ref [5] (`manuscript (20_References)`). In `manuscript (06_Lushness)` §6.4, the draft introduces the recursive decomposition of staged learning: "The rule for learning things in stages is often called the grouping rule." It cites Ref [5] immediately after explaining that, in Book I v5.2's argument, the probability weights in the grouping rule are derived from conditions on observers rather than assumed outright.

Ref [5] also says that the route in Appendix B from restricted observer comparisons to the grouping rule follows an Omega working note, *Can observer relativity explain the grouping rule?* (14 December 2026). Nothing in v5.2 says that it used the proof of Baez, Fritz and Leinster; the reference points the reader to their treatment of Faddeev's characterisation.

In Appendix B (`manuscript (14_Counting)` §B.1 and `manuscript (14_Counting)` §B.4), Ref [5] frames the uniqueness question for finite-simplex breadth functions, and `manuscript (14_Counting)` §B.4 recovers the grouping identity $H(X, Y) = H(X) + \sum_i p_i H(Y \mid X = i)$ from the observer condition.

### Where the framework differs

Faddeev (1956) takes the probability-weighted grouping rule as an axiom, and Baez, Fritz, and Leinster (2011) take convex linearity of information loss as an axiom. Book I v5.2 replaces that direct linearity axiom with the [observer principle](../claim/observer-principle.md) plus a stated bridge premise: "The decision to measure a residual question by the increase in the breadth of a record is a premise." (`manuscript (06_Lushness)` §6.4). Both routes arrive at the same Shannon functional, but Book I v5.2 relocates the substantive commitment to how observers compare nested records (compiler).

### Lineage

| When | How it was used | Source |
|---|---|---|
| 15 Dec 2026 | Book I v5.2 (Astra 6.3) cites Baez, Fritz & Leinster (2011) and Faddeev's characterisation as Ref [5] for the grouping rule and uniqueness | `manuscript (06_Lushness)` §6.4; `manuscript (14_Counting)` §B.1; `manuscript (14_Counting)` §B.4 |

### Sources

| Source | Supports |
|---|---|
| `manuscript (06_Lushness)` §6.4 | Grouping rule, observer premise, and citation [5] |
| `manuscript (14_Counting)` §B.1 | Framing of uniqueness candidates with citation [5] |
| `manuscript (14_Counting)` §B.4 | Derivation of the grouping identity $H(X, Y) = H(X) + \sum p_i H(Y \mid X = i)$ |
| `manuscript (20_References)` | Ref [5] bibliographic entry and note on Faddeev |
