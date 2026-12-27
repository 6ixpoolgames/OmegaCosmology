# Benches and kits

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/examples/benches-and-kits.html)

> Worked example from Book I v5.2 Chapter 9 (section 9.2, Appendix D.4): exhaustive search over a 1-bench, 3-kit, 5-shift workshop gives 8 bits when nobody builds, 11 when only the founder builds, and 12 when successors can build; on the earlier 4-bench, 5-kit, 4-shift board, beating 22 with 23 fails to prove a successor advantage because founders alone reach the optimum 25.

This example carries the opening model of Chapter 9 of Book I v5.2 (written by Astra 6.3, an AI system) in [Book I v5.2, ch. 9 §9.2](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#92-the-first-successor), together with the rival-schedule correction in [Book I v5.2, Appendix D §D.4](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d4-the-rival-schedule). It is the concrete calculation behind [When does making another builder pay?](../web/result/2026-12-14-recursive-production.md).

## The story

A workshop starts with one bench, three kits, and five shifts. Each shift, a bench either runs a job ($1$ fresh fair bit) or spends a kit to build a bench ready next shift. Each unused kit yields $1$ bit at the end.

Compare three build rules: **nobody builds**, **founder only** (at most one build per shift), and **all benches** (successors may build). Letting the first successor build lifts the optimum from $11$ to $12$ bits. Then [Book I v5.2, Appendix D §D.4](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d4-the-rival-schedule) adds a crucial check: on an earlier 4-bench board, a successor plan beats a suboptimal founder schedule ($23$ vs $22$), yet founders alone can rearrange their work to hit the true optimum $25$.

## Set-up

| Parameter | Main workshop (Book I v5.2, Ch. 9: [Generative generativity](../web/concept/compounding-generativity.md)) | Rival-schedule board (Book I v5.2, Appendix D: What can the resources buy?) |
| --- | --- | --- |
| Starting founder benches | $1$ | $4$ |
| Construction kits | $3$ | $5$ |
| Shifts $T$ | $5$ | $4$ |
| Output per job | $1$ fresh fair bit | $1$ fresh fair bit |
| Value of each unused kit | $1$ bit at end | $0$ bits (no alternative output) |
| Net gain of a build in shift $t$ | $(5 - t) - 1 - 1 = 3 - t$ bits | $(4 - t) - 1 = 3 - t$ net jobs |

All optima and schedules below were checked by exhaustive search over every valid build sequence by a script (exact integers).

## Calculation

### 1. The 1-bench, 3-kit, 5-shift workshop

A bench built in shift $t$ works $5 - t$ shifts, costs $1$ lost job and $1$ unused-kit bit, netting $(5 - t) - 1 - 1 = 3 - t$ bits: $+2$ in shift $1$, $+1$ in shift $2$, and $0$ in shift $3$ ([Book I v5.2, ch. 9 §9.2](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#92-the-first-successor)). Baseline with no builds is $5 + 3 = 8$ bits.

| Who can build | Optimal builds by shift | Jobs by shift | Unused kits | Total bits |
| --- | --- | --- | --- | --- |
| Nobody | $0\ 0\ 0\ 0\ 0$ | $1\ 1\ 1\ 1\ 1$ | $3$ | $8$ |
| Founder only | $1\ 1\ 0\ 0\ 0$ | $0\ 1\ 3\ 3\ 3$ | $1$ | $11$ |
| All benches | $1\ 2\ 0\ 0\ 0$ | $0\ 0\ 4\ 4\ 4$ | $0$ | $12$ |

The founder can build once in shift $1$ ($+2$) and once in shift $2$ ($+1$), reaching $11$ bits. Collecting the third kit's $+1$ bit in shift $2$ requires the new bench to build in shift $2$ as well, reaching $12$ bits. Exhaustive search confirms $11$ and $12$ are exact optima.

### 2. The 4-bench, 5-kit, 4-shift correction

Now give $4$ founder benches $5$ kits and $4$ shifts, with unused kits worth $0$ ([Book I v5.2, Appendix D §D.4](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d4-the-rival-schedule)). Baseline with no builds is $4 \times 4 = 16$ jobs. A build in shift $t$ still nets $(4 - t) - 1 = 3 - t$ jobs: $+2$ in shift $1$, $+1$ in shift $2$, and $0$ in shift $3$.

| Schedule | Builds by shift | Jobs by shift | Total |
| --- | --- | --- | --- |
| Two founders build in shifts 1 and 2 | $2\ 2\ 0\ 0$ | $2\ 4\ 8\ 8$ | $22$ |
| New bench helps in shift 2 | $2\ 3\ 0\ 0$ | $2\ 3\ 9\ 9$ | $23$ |
| All $4$ founders in shift 1, $1$ founder in shift 2 | $4\ 1\ 0\ 0$ | $0\ 7\ 9\ 9$ | $25$ |

At most $4$ builds can happen in shift $1$ (earning $4 \times 2 = 8$), leaving only $1$ kit for shift $2$ (earning $1$). The upper bound $16 + 8 + 1 = 25$ is attained by founders alone. Exhaustive search confirms that both founder-only and all-benches have exact optimum $25$.

## What it shows

- **Passing on the ability to build can have a measurable value of its own.** On the 1-bench board, the final bit ($12$ vs $11$) comes solely from letting a successor build in shift $2$, separating the number of workshops from the depth of descent ([Book I v5.2, ch. 9 §9.1](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#91-what-a-seed-can-replace) to 9.2).
- **Beating a non-optimal founder schedule proves nothing.** On the 4-bench board, $23$ beats $22$, yet optimising the founder-only schedule reaches $25$ and erases the apparent gain of recursion ([Book I v5.2, Appendix D §D.4](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d4-the-rival-schedule)).

## What it does not show

- **Compounding over many generations.** A single extra bit in shift $2$ is a one-time gain on a tiny board; v5.2 turns to the 17-station line in [Book I v5.2, ch. 9 §9.3](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#93-when-the-rate-rises) to 9.4 to test rising rates and arbitrary generation caps.
- **That successor building always beats founder-only work.** When unused kits are valuable enough or founders already saturate the profitable early shifts, allowing successors to build adds zero bits.

## Try changing it

1. **Raise the unused-kit value on the 1-bench board from $1$ bit to $2$ bits.** Now a build in shift $t$ nets $(5 - t) - 1 - 2 = 2 - t$ bits: $+1$ in shift $1$ and $0$ in shift $2$. Exhaustive search shows founder-only and all-benches both tie at $12$ bits (building once in shift $1$: $8$ jobs plus $2 \times 2 = 4$ from two unused kits); passing on the ability to build no longer adds anything.
2. **Extend the 1-bench board from $5$ shifts to $6$ shifts (unused kit still $1$ bit).** Now shift $3$ also pays $+1$ bit, so the founder alone can profitably use all three kits across shifts $1, 2, 3$ to reach $15$ bits, while letting the successor build in shift $2$ collects the third kit one shift earlier and reaches $16$ bits (still a $1$-bit margin for recursion).

## Links

- Book I v5.2: [Book I v5.2, ch. 9 §9.2](https://omegacosmology.fyi/book-one-v52/09-generative-generativity.html#92-the-first-successor), [Book I v5.2, Appendix D §D.4](https://omegacosmology.fyi/book-one-v52/16-what-can-the-resources-buy.html#d4-the-rival-schedule)
- Full chapter walkthrough: [Chapter 9: Generative generativity](../argument-v52/09-generative-generativity.md) · [Appendix D: Production](../argument-v52/d-production.md)
- Research note entry: [When does making another builder pay?](../web/result/2026-12-14-recursive-production.md)
- Adjacent examples: [Paying off a deficit](paying-off-a-deficit.md) · [The line of workshops](the-line-of-workshops.md)
