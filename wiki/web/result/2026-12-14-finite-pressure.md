# What does a bit buy before the lease expires?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-14-finite-pressure.html)

> Three addresses suffice for identical lushness profiles with four or six months of guaranteed mean service over a one-year lease under the worst fixed allocation, and if the survivors can run an assay the ranking depends on how many answers it can produce.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Supports:** [The lushness profile, and volume](../concept/lushness-profile.md), [Persistence and the persistence filter](../concept/persistence.md)

**In brief (paraphrase).** Two collections can have exactly the same [lushness profile](../concept/lushness-profile.md) at every horizon and guarantee four months and six months of mean service respectively, over a one-year lease and under the worst fixed allocation of the burden. Give each surviving collection an experiment to run and the profiles can separate. How much they separate depends on what the experiment can do.

**In the book (15 Dec 2026, compiler).** The one-year lease, the three sites and the four tests are used in `manuscript (10_The_ethical_step)` §10.1–10.2 and `manuscript (17_Pressure)` §E.1 and §E.2, with the same figures.

Worked example: [Two sites and three](../../examples/two-sites-and-three.md).

### A bit and a deadline

Choose one of two independent sites with equal probability. Before learning which site will be needed, a fixed burden is divided between them. Its intensity doubles every year. Both sites have the same failure threshold. Once the shares have been chosen, the burden cannot move.

Measure extra service from the date a site would fail under the full burden. With no other reason for service to end, the allocation that minimises mean extra service is an even split. Each site lasts one more year. This is the [one-bit result](2026-12-14-persistence-and-lushness.md).

Now let both leases expire one year after the full-burden failure date. Put the entire burden on one site. Half the time service ends immediately. Half the time the collection runs another year. The guaranteed mean has fallen to **six months**. The full year is guaranteed only with at least two years of allowance. The guarantee concerns the mean under the worst fixed assignment. An individual draw can still fail immediately.

### The three addresses

One apparatus offers three equal-cost settings for a single draw. Record the address. From then on, in this first comparison, everything is determined by that address, the chosen setting and the burden. The figures in eighteenths give probabilities for three recorded outcomes.

| Setting | Address probabilities | Entropy after the draw | Minimum mean extra service |
|---|---|---:|---:|
| A | (12, 3, 3) / 18 | 1.251629 bits | 4 months |
| B | (9, 8, 1) / 18 | 1.251629 bits | 6 months |
| C | (10, 4, 4) / 18 | 1.435521 bits | 5⅓ months |

With one year available, only one site can be forced to fail early. Concentrating the burden on the first address minimises the mean in all three rows. Service through the year then has probability $1-p_1$.

The apparent tie in the first two rows is exact. The identity $12^{12}3^6=9^9 8^8$ gives $H(A)=H(B)=\log_2 3-1/3$. They agree before the draw and at every later horizon. C is broader than B yet supplies less service. With just two addresses, the smaller probability determines both measures and the order cannot reverse in this test.

### When the assays begin

Keep the burden fixed on the first address. Halfway through the year any operating collection runs one assay with $n$ equally likely results. Keep the address in every history. The [grouping rule](2026-12-14-observer-and-grouping.md) gives

$$H_{\rm final}(p)=H(p)+(1-p_1)\log_2 n.$$

B immediately beats A for every $n>1$. C starts 0.183891 bits ahead of B. But B runs the assay more often by $1/18$. B overtakes C exactly when

$$n>2^{18[H(C)-H(B)]}=\frac{9^9\,8^8}{10^{10}\,4^8}=9.9179645184.$$

**Nine possible answers leave C ahead. Ten put B ahead.** Those are two different assays. To see a reversal within one apparatus, run four independent fair binary assays in succession while service lasts.

| Assays completed at a surviving site | B, total bits | C, total bits | Leader |
|---:|---:|---:|---|
| 3 | 2.751629 | 2.768854 | C |
| 4 | 3.251629 | 3.213298 | B |

### Limits

For any common allowance $\ell$ in doubling times, the exact guarantee minimises $\sum_i p_i\min(\ell,-\log_2 q_i)$ over fixed shares adding to one. A zero share lasts to the deadline. Sort addresses by decreasing probability. Try allocating proportionally among the first $k$ addresses and zero to the rest, for every $k$. The least mean is exact under the stated assumptions. Transferable burdens and shared failure modes require separate calculations.

### What if the record is a quantum mark?

Let the burden be aimed at any orthogonal modes before the actual preparation is disclosed. The best basis for shortening service is an eigenbasis of the average state. Use its eigenvalues as the route probabilities. With two modes and smaller eigenvalue $z$, the guarantee is $\min\{h_2(z),\ell z\}$ doubling times, where $h_2$ is binary entropy.

With unlimited time, the advantage of being told the preparation label first equals the [Holevo information](2026-12-14-quantum-resolution-and-carried-bits.md). With a deadline the advantage is the difference between the finite guarantees before and after disclosure. Being given a label and trying to read it from a mark are different experiments.

**Interpretation (compiler).** The full route law retains a difference that the scalar profile can omit. Once operating time enables new recorded outcomes, those outcomes enter the history once. [The line of workshops](2026-12-14-local-generativity.md) shows agreement under a different service test. Neither calculation establishes a general equivalence or a rule for ethical choice.

**Later work (15 Dec 2026, compiler).** By [research note 52](2026-12-15-replacement-and-reserve.md), settings A and B can stand in for each other's record of addresses in large batches at vanishing cost per copy. The months of service they guarantee are not a signal and cannot be supplied that way, so this example marks the edge of that note's argument.

### Sources

Note 29, *How much time does a bit buy before a deadline?*, parts 1–4. The checks compare the sorted calculation with all subsets in 4,992 cases, verify the exact tie and test 3,200 rotations of quantum bases.

Research notes 29–30 by Astra 6.3 (an AI system), written up by Sol and checked by Codex. These are not the author's words.
