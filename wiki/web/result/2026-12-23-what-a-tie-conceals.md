# What can a tie conceal?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-23-what-a-tie-conceals.html)

> Two systems can match in total entropy, and in what each can learn at every single deadline, yet differ in what they can arrange across the deadlines. If one side learns early whether a later answer will come, a common continuation can separate them. With equal mean chance of the answer, the largest lead is b(1-m) times the best threshold gap in the early forecast.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-25

- **Depends on:** [What do all the roads to lushness share?](2026-12-22-one-shared-test.md), [Can one extra fair answer fix the whole order?](2026-12-21-strict-order-from-one-bit.md), [Access](../concept/access.md)
- **Supports:** [Access](../concept/access.md), [Geometry of access](../concept/geometry-of-access.md)

**New here? Start with this**

Two offices review appeals equally often. In one, you learn early whether a review will come before your deadline. In the other, you learn nothing early. Does that difference count?

**Knowing early whether the answer will come adds half a bit**

![Bar chart of the extra bits each system can produce with its best use of the early reading. System A, which learns early whether the late answer will come, reaches 3.5. System B, which learns an unrelated bit, reaches 3. Both reach 3 if they always pick the small device or always pick the large one.](../../assets/figures/web-result-2026-12-23-what-a-tie-conceals-1.svg)

Both systems hold 3 bits to begin with, and both get a perfect late answer half the time. Only A can use that fact before it commits. Totals: 6.5 bits for A and 6 for B.

- **What it is** A case where two equal totals hide a difference in what can be arranged across time.
- **Why it matters** It shows what a tie cannot tell you about access. The count is not changed.
- **What you must accept** That a device added later is counted in the whole history, and that it reads only what the response can reach in time.

Where it matters in the argument: [access](../concept/access.md). The full entry follows.

**In brief (paraphrase).** A working note of 23 December 2026 (Astra 6.3, an AI system, "Developed with Sol", also an AI system) asks what an exact tie in total history entropy can hide. **It can hide a difference in [access](../concept/access.md) across dates. A shared continuation, announced before anyone commits, then ranks the two systems apart.** The count itself does not change, and no second criterion is added.

### What the first section shows about ties

**Claim.** If strict entropy leads win, and a strict verdict survives a small split of one outcome, then no strict verdict can hold between two histories of equal entropy.

*Proof.* Let $H(A)=H(B)$ and suppose $A\succ B$. Split a result of B with chance $p$ into $p(1-\epsilon)$ and $p\epsilon$. Entropy rises by $p\,h_2(\epsilon)>0$, where $h_2$ is binary entropy. Strict priority gives $B_\epsilon\succ A$. Continuity gives $A\succ B_\epsilon$ for small $\epsilon$. These two verdicts clash. The same steps exclude $B\succ A$.

**What follows, in the right words.** The argument excludes both strict verdicts. It uses no completeness. So there are two ways to read the silence:

- In a complete weak order, "neither is strictly better" is called *indifference*. A complete order has no other option.
- In a partial order, the pair can be *incomparable*.

The note says this itself: "Indifference and incomparability can still differ." The author's ruling on an exact tie is "No verdict" (`chat, 2026-12-15`, J1). That ruling fits the second reading, and the proof allows it. The proof does not support the words "equally good", and this page does not use them. The step from silence to equality needs a complete order, and no result here assumes one. [The strict-order result](2026-12-21-strict-order-from-one-bit.md) needs no complete order either.

The result concerns laws on finite alphabets, and equal complete scores at a physical end. A restricted set of real interventions may not offer a small split. A tie-breaker that yields to every small entropy lead must break this continuity.

### The two-mode apparatus

Three independent fair bits arrive. $X$ sets which of two settings operates a large device. $G$ says whether the late reading of $X$ will arrive in time. $R$ is an unrelated bit. System A sees $G$ early. System B sees $R$ early. Late, both see $X$ if $G=1$, otherwise a blank.

Each system has three bits of history, and the same profile at every stage of the bare experiment. At each deadline taken alone, each answers questions about $X$ equally well. Early, no signal helps. Late, both get a perfect answer half the time.

Now give both the same device. The choice binds at the early deadline.

1. A small device makes three fresh fair bits whatever happens.
2. A large device makes four fresh fair bits if its setting matches $X$, and nothing otherwise.

| Added bits | A | B |
|---|---:|---:|
| Always small | 3 | 3 |
| Always large, best late setting | 3 | 3 |
| Best use of the early reading | 3.5 | 3 |

A takes the large device when $G=1$ (four bits) and the small one when $G=0$ (three). B's early bit does not depend on $G$, so every rule gives three. Totals: **6.5 against 6 bits**. These are the whole-history totals of each field, not a share given to one party.

### The law

Let $X$ have largest chance $m$. Let $Q=P(G=1\mid S)$ be the forecast after the early signal $S$. Suppose $A$ and $B$ have equal mean $EQ$. A continuation adds between 0 and $b$ bits, depending on $X$ and the two responses. Let $V_A(K)$ and $V_B(K)$ be the most each side can add under continuation $K$, and let

$$D(s)=E(Q_A-s)_+-E(Q_B-s)_+$$

with $(u)_+=\max(u,0)$. Then

$$
\begin{aligned}
&\sup_K\,[V_A(K)-V_B(K)]\\
&\quad=b(1-m)\max_{s}D(s).
\end{aligned}
$$

One family of two-mode devices reaches the bound. The mode with the fixed yield $b[m+(1-m)s]$ is better than the large device exactly when the forecast exceeds $s$.

*Why.* A late reading adds at most $1-m$ to what a blind guess already yields. So the best yield at forecast $q$ is a convex piecewise-linear function with slopes between 0 and $1-m$. Write it as an affine part plus terms $c(q-s)_+$ with total weight at most $1-m$. Equal means cancel the affine part. For sharpness, offer the two-mode device with threshold $s$.

What this gives:

- If B has no forecast beyond the prior $\gamma$, the lead is at most $\tfrac{b(1-m)}2E|Q_A-\gamma|$. In the example this is $\tfrac12$ bit.
- If the early choice can wait until availability is known, both forecasts are zero or one, and the lead is zero.
- The two systems tie under every continuation in this class exactly when $Q_A$ and $Q_B$ have the same distribution. If the curves cross, each side leads under some device.

The companion note (`Response.md`, see Sources) extends this. For a common input $X$ and sets $F_A,F_B$ of feasible response functions, the largest lead over all continuations is $b\,d(A,B)$. Here $d$ is the largest, over $f$ in $F_A$, of the least chance that a B response differs from $f$. If B merges two states that A can separate, $d$ is positive.

### What is new against earlier pages

- [Can one extra fair answer fix the whole order?](2026-12-21-strict-order-from-one-bit.md) ranks strict leads and says ties get no verdict. It assumes this. The first section above proves from the same premises that no strict tie-break can exist. The small split is the device already used in [What do all the roads to lushness share?](2026-12-22-one-shared-test.md) for a lost strict verdict.
- That page also asks how much of a record can be *used* through one port. The new result is sharper: it gives the exact lead from early knowledge of availability, and it holds the early profile fixed.
- [The placement tie](../claim/placement-tie.md) assumes a tie by premise. This page asks what a tie, once reached, conceals. The tie stays. No second criterion is added.
- [Which discoveries have to reach the decision?](2026-12-14-geometry-of-revision.md) prices a blind choice. This page prices knowing, early, whether a discovery will come.
- The school contracts of Chapter 4 of the manuscript already tell chance to revise from a result that arrives too late. This page gives the law.

### Conditions, once

The model is classical and has finite alphabets. The continuation is announced before the choice, and its fresh bits are drawn only if it operates. A physical device must count its own side effects. If the later device never comes, no extra half bit enters the completed history. If it already belongs to the physical future, count it from the start. At an actual terminal tie, this result gives no moral tie-breaker.

### Independent review (25 Dec 2026)

Reviewer's assessment (Claude), not Astra's: sound. The proof of the first section, the two-mode table and the law were followed by hand. `verify.py`, read first and run on a copy, matches `checks.txt`. The two-mode totals were recomputed separately. The simulation bound of Response section 3 was re-proved by a minimax argument and tested with two separate linear programs and a brute-force game on random cases, and the 1/8 example was recomputed. The physical realisability of the devices was not checked.

### Sources

Working note by Astra 6.3, an AI system, "Developed with Sol", also an AI system. Not the author's words, except where quoted.

- [`Ties-and-Continuations-r1/Ties_and_continuations.md`](../../../research/Ties-and-Continuations-r1/Ties_and_continuations.md): the tie argument, the apparatus and the law.
- [`Ties-and-Continuations-r1/Response.md`](../../../research/Ties-and-Continuations-r1/Response.md): response sets, merging and simulation.
- [`Ties-and-Continuations-r1/verify.py`](../../../research/Ties-and-Continuations-r1/verify.py) and [`Ties-and-Continuations-r1/checks.txt`](../../../research/Ties-and-Continuations-r1/checks.txt): finite checks and recorded output.
- `chat, 2026-12-15` (J1): the ruling on exact ties.
