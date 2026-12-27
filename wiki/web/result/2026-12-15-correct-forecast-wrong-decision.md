# A correct forecast and a wrong decision

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-15-correct-forecast-wrong-decision.html)

> In a finite workshop model a controller can predict everything it will ever see, under every policy open to it, and still get the sign of the whole-field comparison wrong: opening its line looks like a loss of three bits, and over the whole record is a gain of 1.0625 bits if the network beyond draws fresh results only where they are used, or a loss of three if it draws them anyway, which nothing the controller sees can tell it.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-15

- **Depends on:** [Manufactured access and thermal dispersal](2026-12-13-manufactured-access.md), [Which discoveries have to reach the decision?](2026-12-14-geometry-of-revision.md)
- **Supports:** [Omega Decision Theory (ODT)](../concept/omega-decision-theory.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)

**In brief (paraphrase).** A worked test accompanying the fifty-note assessment (Astra 6.3, an AI system) asks whether a controller that can predict everything it will ever see can still get the [whole-field](../concept/whole-field.md) comparison backwards. **It can. In a finite workshop model the controller's own records say that meeting an outside order loses three bits. Over the whole record the same choice gains 1.0625 bits if the network beyond the gate draws fresh results only where they are used, and loses three if a bank draws them all regardless. Nothing the controller can observe tells the two machines apart, so no single rule is right in both.** This shows that such mistakes are possible, not that they are common. The test also says when a local view is enough.

**In the book (15 Dec 2026, compiler).** `manuscript (12_The_last_word)` §12.3 and `manuscript (18_Correction)` §F.1 use a smaller pair of the same kind: two school districts with identical school records, where the same choice gains a bit in one and loses a bit in the other.

Worked example: [Two districts](../../examples/two-districts.md).

### What is shown, and under what conditions

**Conditions.** A controller can keep its line closed and make three fresh fair results of its own. Or it can open the line: its equipment then follows an outside order that is already on record, and it commissions a network of 15 sites in four generations (1, 2, 4, 8). A commissioned site fits its left child, and its right child too if its own product took route 1. Every site does one job either way, and normally follows a fair instruction kept in a log upstream. On half of all runs, marked by a recorded flag, commissioned sites settle a fresh question instead. The controller sees the order, its own results and every receipt, but not the log. The score is the Shannon entropy of the whole record.

- **What the controller sees.** The receipts are 15 fair bits under either choice, so opening shows a loss of exactly three bits. "Its forecast is right. Its inference about the whole is wrong."
- **What the whole record holds.** A site that settles a fresh question stops repeating the log. On average 8.125 sites are commissioned, and half the runs let them draw afresh, so opening gains $8.125/2-3=1.0625$ bits. With three generations it would lose 0.625.
- **The adverse control.** Let a bank draw and record all 15 fresh bits whatever the gate does, and keep the routing rule. The order, flag, log, receipts, reading and gate then have exactly the same joint law as before. Only the unused draws differ, and opening now loses three bits.
- **Paying for information.** Reading the flag before choosing costs one bit. In the first machine it repays that with 0.5 bits to spare if the gate is simply open or shut, but only 0.0409 if the gate may itself be set by a recorded draw. In the second it just loses the bit.
- **The price of not knowing.** Any one rule used in both machines falls at least 0.3264 bits short, in one of them, of the best programme for that machine. Better forecasts of the same readings cannot remove this.
- **When a local view is enough.** Suppose the rest of the world responds to any given exchange with the controller in the same way under every policy. If two policies give the same law of exchanges, the local comparison is exact, "however much activity the exterior contains". Otherwise it is wrong by at most the spread in what can follow an exchange, times the total variation between the two laws.

| In bits | Draws made only on use | Draws always made |
|---|---:|---:|
| Opening, as the controller sees it | −3 | −3 |
| Opening, over the whole record | +1.0625 | −3 |
| Reading the flag, with the best recorded gate | +0.0409 | −1 |

### Worked example: one site

Shrink the network to one site on a run where the flag allows fresh work. Its instruction is a fair bit in the log. Left alone, the site follows it, and its receipt repeats the log: one bit in all. Commissioned, it tosses its own coin, and log and receipt are independent: two bits. The receipt alone is a fair coin both times. Now let a bank toss that coin and record it whether or not it is used. Log and bank hold two bits before anyone decides, the receipt follows from them, and commissioning adds nothing. Whoever sees only the receipt sees the same thing in all four cases. Whoever sees log and receipt still cannot tell the bank from the coin tossed on demand.

### Limits

**From the text.** It "establishes possibility. It does not establish how common such mistakes are." The circuit is ideal and constructed: "No laboratory data are claimed." A way to inspect the idle bank would break the tie between the machines; "the relevant new experiment would trace the source **on the unused path**", including whatever the tracing itself disturbs. The boundary rule covers finite, classically recorded exchanges with no hidden common cause; a small message "gives no bound on the amount of future work it can enable".

**Interpretation (compiler).** This does not bear on whether breadth is enough to order value. It takes the whole-field order as given and asks who can read it. Book I v5.2 keeps three questions apart (`manuscript (12_The_last_word)` §12.3): which course is better, "What can this participant establish about the comparison?", and what entitles the participant to act. Here the gap between the first two is exact. The result also answers a question that an earlier draft, v5.1, put to its last channel: "Have we counted the source in both cases?" (`manuscript (14_Reversal)` §14.3) Counting the source can be all that decides the sign. [Research note 1](2026-12-13-manufactured-access.md) had shown one visible machine whose lead vanishes when its random source is recorded; this turns that into a choice. And it sharpens [note 43](2026-12-14-geometry-of-revision.md): information looks worth twelve times more if the uninformed rival is denied a recorded draw.

The text aims at Prediction 19.1 of the v4.2B manuscript, that a controller with a thin model may suppress what the same controller with a fuller model would accommodate. That chapter calls the prediction "an existence claim within declared conditions" (§19.13) and tests it by frequency. This is a constructed case of the mechanism, not that test: closing a line is not suppressing a disturbance.

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. The reviewer rebuilt both machines separately at three generations, recomputed every figure above at 50 digits, searched for a better common rule, and tested the boundary rule on 2,000 random cases. All agree.

- **The first mistake is avoidable.** It belongs to a controller that ranks by its own record. One that knows the design can work out the gain without seeing the log. The two indistinguishable machines are the harder result.
- **The machines differ only in draws that nothing uses.** If a recorded draw to which nothing ever responds did not count as breadth, opening would gain 1.0625 bits in both and the dilemma would vanish.
- **The case is tuned.** The sign turns between three and four generations.
- **A recorded gate softens the price.** With a gate simply open or shut, the least worst shortfall is 1.5625 bits, not 0.3264.

### Answered by the author (15 Dec 2026)

*Does a recorded draw count as breadth if nothing downstream ever responds to it?* Yes. The author: "Consequence is a primitive for a reason. It opens no further future. It adds its bit and that's that." (`chat, 2026-12-15`, H5). So the idle bank's draws count, the two machines do differ, and the controller's dilemma stands (compiler).

### Sources

Worked test accompanying the fifty-note assessment (Astra 6.3, an AI system). These are not the author's words.

- [`After-fifty-notes/Workshop.md`](../../../research/After-fifty-notes/Workshop.md): the two machines, the reading, the price of not knowing, the boundary rule and the limits.
- [`After-fifty-notes/checks.txt`](../../../research/After-fifty-notes/checks.txt): the finite checks.
- `chat, 2026-12-15`: the author's answers of 15 December 2026, quoted above.
