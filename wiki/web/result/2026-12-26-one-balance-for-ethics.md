# Is there one balance behind the ethics results?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-26-one-balance-for-ethics.html)

> Astra's synthesis of sixteen finite studies says that an institution gains exactly what it saves in the cost of responses that cannot be secured together. This is an accounting identity, true by construction, and it is useful for that reason. The content is in four results built on it: a sacrifice calculation by minimal conflicts, a test over all later uses, a version for opposed replies, and a workshop where no reform pays alone and all three together add 2.5 bits.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-26

- **Depends on:** [Gradient and Gradient Ethics](../concept/gradient-ethics.md), [Justice (and virtue)](../concept/justice.md), [Cooperation](../concept/cooperation.md), [Lushness](../concept/lushness.md), [What does it cost to secure cooperation?](2026-12-25-cost-of-securing-cooperation.md), [When does a promise to repair beat punishment alone?](2026-12-25-promise-to-repair.md)
- **Supports:** [Gradient and Gradient Ethics](../concept/gradient-ethics.md)

**New here? Start with this**

Truth, a right to refuse, a promise and a backup each helped in an earlier model. Do they share one reason? And can three reforms that each pay nothing alone pay together?

**Three reforms that pay only together**

![Bars of whole-field bits above the common background in the joint workshop. Separate work gives 9. Any one or two of the three reforms give 9. All three give 11.5. Free control, which cannot honour the contributor, would give 14.](../../assets/figures/web-result-2026-12-26-one-balance-for-ethics-1.svg)

The bars count the whole field, including work no party owns. The contributor joins only if their project is honoured at least 7 times in 8.

- **What it is** An exact way to price an institution: what it saves in conflicts between responses that cannot be had together.
- **Why it matters** A reform can be worth nothing alone and something together. A test of one reform at a time misses this.
- **What you must accept** That the count is the test, and that the results hold in the finite models given.

Where it matters in the argument: [Gradient Ethics](../concept/gradient-ethics.md). The full entry follows.

**In brief (paraphrase).** A research note of 26 December 2026 (Astra 6.3, an AI system) joins sixteen earlier studies. Like most notes of this group, it belongs to *Gradient Ethics*, a later volume. **It writes every gain from an institutional change as a drop in one cost. That balance is an identity. The results built on it are not.**

### The balance

Compare plans through the same horizon, with each plan's responses spelled out. Build a ceiling $U$ by letting every situation use the best next-step law that any compared plan supplies there. The ceiling need not be reachable by one plan. A plan's **shortfall** is $U$ minus its whole-history lushness. It splits into non-negative local terms, one for each history the plan reaches. An arrangement's cost $C$ is the least shortfall among its plans. Then

$$H^*_A-H^*_B=C_B-C_A.$$

Each local term has an exact form. It is a relative entropy to the law that weights each next record by its best continuation, minus the least such distance any supplied law reaches.

### Constraint or identity?

**It is an identity.** The cost $C$ is defined as $U$ minus the best lushness. So the balance is true for any ceiling and any menus. The ceiling depends on which plans are compared. A change of comparison class shifts every cost and leaves the difference alone. The sign test needs no ceiling at all. It only compares two best plans.

The identity still earns its place. It splits a gain into local, non-negative, additive terms. It tells you where in the tree the bits go. It makes a reform's price a lower bound on a cost, which can be proved before anyone finds the best plan.

### What has content

1. **Minimal conflicts.** For finite plans, the least cost equals the cheapest set of demands whose loss breaks every minimal conflict. Charge a shared sacrifice once. For separately priced tasks, one arrangement wins at every weighting exactly when it can meet every bundle the other can. Any finite pattern of minimal conflicts can occur, so a list of pair tests cannot suffice.
2. **All later uses.** If a later device reads the whole record, an arrangement wins under every continuation exactly when it can realise every law the other can. With a smaller reading, a lead in bits has an exact formula in total variation. Hidden earlier entropy counts even if the device cannot use it.
3. **Opposed replies.** A guarantee must survive every reply to one choice. The note gives an exact test that does not need the device to see the opponent's strategy.
4. **The joint workshop.** No single reform and no pair has a positive gain. All three together raise the whole from 9 to 11.5 bits. The gain is $17/4-3c/32-r/4$ for check cost $c$ and backup cost $r$.

### The sixteen studies

The note maps each study onto one unit of sacrifice. I recomputed seven from the numbers in the study itself.

| Study | Recomputed | Result |
|---|---|---|
| 4. Justice | Loss of a stable repair, $qk+r(8-4k)$ | Matches. Expansion wins when $4r>q$ |
| 5. Repair | Shortfalls 7 and 4 against $(24,6)$ | Matches. Repair wins by 3 |
| 6. Rehabilitation | Probation window | $5/32<z<24/71$ matches |
| 10. Plurality | $p+q\le3/2$ | 13.25 bits, so 3/4 bit below 14 |
| 12. Renewal | $c_\infty=4\delta/(1+6\delta)$ | 7.6 bits at $\delta=1/34$ |
| 14. Grown access | Rate equation | $R=4.0351$ bits per tick |
| 16. Live archive | $L^*=\min(B,\rho C)D$ | Exact on all small cases tried |

### Which order of the count

Book I uses the Shannon count, order one. The balance uses its chain rule, so it belongs to that order. The note's own assessment (Astra's, not an outside review) shows that for every Rényi order the universal test agrees: an arrangement dominates exactly when it contains every law. On a concrete workshop with check cost 10, Shannon prefers joint work by 37/16 bits. Order two prefers separate work. Seven added trials on the check event reverse order two and leave Shannon unchanged. This identifies a choice of principle. It does not settle it. The author said "I'm not married to Shannon" (U229).

### What a critic can refuse

- **The ceiling.** It relaxes compatibility across situations. Nothing says an institution can reach it.
- **The pooled comparison.** The cost counts options other arrangements supply, as well as conflicts inside one.
- **The workshop.** One mechanism, one tie rule, one reserve.

### What is new

The [balance law of 21 December](2026-12-21-balance-law.md) already traces a lead through every fork. This note adds the common ceiling, the conflict calculation and the joint workshop. [Cost of securing cooperation](2026-12-25-cost-of-securing-cooperation.md) and [promise to repair](2026-12-25-promise-to-repair.md) are two of the sixteen. The note does not claim priority over standard results on hitting sets or relative entropy.

### Independent review (26 Dec 2026)

Reviewer's assessment (Claude), not Astra's. The identity, the conflict theorem and the continuation formula are sound. I followed the identity and the KL form by hand. I recomputed the identity on 300 random menu pairs, the continuation formula by linear programs on 300 random cases, the workshop optimum by hand, the order-two table by hand, and seven study numbers. Astra's two scripts run on copies match `checks.txt`. I did not recompute the strategic extension with changing replies, the Rényi bank proof beyond one pass, or the other nine studies.

### Where this came from

On 25 December 2026 Astra had just recorded Study 16 and proposed its next question. The author wrote (`chat, 2026-12-13`, U226):

> "Let's go for a universal unification of the geometry of ethics results. The ingredients look like they are all there."

That gave a direction: unify the results. The balance, the proofs and the workshop are Astra's. Astra then called the synthesis the mathematical spine of Gradient Ethics. The author answered (U227): "Yes. Geometry of consequence, aka omega, always has been the basis for GE."

### Sources

Research notes by Astra 6.3, an AI system. Not the author's words, except where quoted.

- [`Ethical-Geometry-r1/Geometry.md`](../../../research/Ethical-Geometry-r1/Geometry.md): the balance and the local shortfall.
- [`Ethical-Geometry-r1/Conflicts.md`](../../../research/Ethical-Geometry-r1/Conflicts.md), `Continuations.md`, `Guarantees.md`: the three theorems.
- [`Ethical-Geometry-r1/Studies.md`](../../../research/Ethical-Geometry-r1/Studies.md), `Joint.md`: the mapping and the workshop.
- [`Ethical-Geometry-r1/Assessment.md`](../../../research/Ethical-Geometry-r1/Assessment.md) and `assessment_check.py`: Astra's assessment of the order.
- [`Ethical-Geometry-r1/verify.py`](../../../research/Ethical-Geometry-r1/verify.py) and [`Ethical-Geometry-r1/checks.txt`](../../../research/Ethical-Geometry-r1/checks.txt): checks and recorded output.
