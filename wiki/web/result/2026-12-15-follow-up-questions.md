# What if the customer can ask a second question?

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/result/2026-12-15-follow-up-questions.html)

> When a customer's later requests can depend on earlier answers, the outside help a supply needs per copy is set by the most demanding line of questions at each deadline, and one converter can serve every line; a supply that can meet either order placed in advance can fall one bit per specimen short once the order waits for the first answer.

*Entry (generated):* **result** · status **shown** · standing **draft** · updated 2026-12-23

- **Depends on:** [What would it take to do the other workshop's job?](2026-12-15-replacement-and-reserve.md)
- **Supports:** [The lushness profile, and volume](../concept/lushness-profile.md), [Access](../concept/access.md), [Proof, falsification, and open challenges](../concept/proof-and-falsification.md)

**In brief (paraphrase).** Research note 53 (Astra 6.3, an AI system) is a supplement to [note 52](2026-12-15-replacement-and-reserve.md), which priced what one supply needs in order to do a rival's job when customers only receive. Here they can ask, and a later request can depend on an earlier answer. **The outside help needed, per copy in large batches, is then set by the most demanding line of questions at each deadline. One converter can serve every line of questions without being told in advance which will be asked.** A laboratory can be able to meet either order placed in advance and still fall one bit per specimen short once the order can wait for the first result.

**In the book (15 Dec 2026, compiler).** This example and the general case are in `manuscript (07_Replacement)` §7.4 and `manuscript (15_Delivery)` §C.5. The book also draws the line that matters for the count: to count what happened, "we have to use the enquiry actually made".

Worked example: [The second question](../../examples/the-second-question.md).

### What is shown, and under what conditions

**Conditions.** A finite calendar and finite alphabets. At each date a customer picks a request $u$ from a menu, knowing the whole public history $h$ of requests and answers. The contract fixes a known reply law $P_t(\cdot\mid h,u)$ for every request. The supplier may draw on a passive source $X$, unaffected by requests, and on a private supply $Q_t(\cdot\mid h,u)$ that can respond to them. As in note 52, storage, routing, computing and time are free, each outside binary choice costs one operation, and the replies must have exactly the contracted law. Customers may coordinate across many copies. They cannot see the private sources or the converter.

- **What a line of questions demands.** For each deadline $d$, let $V_d$ be the largest expected total, over all admissible ways of asking, of the entropy of the replies less the entropy of the private supply. It is found by working backwards from the deadline.
- **The theorem.** As the number of copies grows, the least worst-case outside cost per copy tends to the largest value of $V_d-H(X^d)$ over the deadlines, counting zero at the start. $H(X^d)$ is the entropy of the passive source through $d$.
- **One converter for all.** The construction uses the requests as they arrive. It needs no forecast of them and no odds over what customers will want.
- **Exactness.** The delivered law is exact for any number of copies. Only the cost is a limit, with an excess that grows at most like the square root of the number of copies.

With no private supply and a single possible request at each date, this is note 52's theorem again.

### Worked example: the breeder's second test

A first test puts a specimen in one of two equally likely classes. The next day the breeder orders one of two further tests. If the test matches the class it returns two fresh fair bits. Otherwise it returns a fixed blank. A supplier with one fair draw per specimen each morning wants to provide the whole service.

- **Order fixed today.** Half the specimens match on average, so the replies need one bit on each morning. In large batches the supplier copes.
- **Order placed after the first result.** The breeder always orders the matching test. Two new bits are due on the second morning and the supplier has one. One extra fair answer per specimen is both needed and enough.

| Specimens | Order fixed in advance: outside choices per specimen | Order follows the first answer |
|---:|---:|---:|
| 1 | 0.5000 | 1 |
| 4 | 0.1875 | 1 |
| 100 | 0.0398 | 1 |
| 1,000 | 0.0126 | 1 |

"The test changes no probability of the first result. It changes which response is physically available after that result."

### Limits

**From the note.** The result reproduces replies at a specified interface. "A customer who can inspect a separate correlated world, test private machinery, impose unprovided computational deadlines or change an unobserved substrate expands the contract." It claims no physical equivalence beyond the interface. An ethical comparison must include the customer, any lottery over requests and the implementation, each counted once. And "A laboratory reporting its actual production must use the policy that actually ran."

**Interpretation (compiler).** Lushness is counted on the law of what actually happens. The capacity in this note is a maximum over what customers could ask. The two can part at an exact tie.

Suppose the breeder in fact always orders the first test. The laboratory's record then grows by one bit and one bit. So does the record of a plain source with one fair draw each morning. The [profiles](../concept/lushness-profile.md) are identical, and on note 52's terms each can do the other's job. Yet only the laboratory could serve a breeder who waits for the first answer. The plain source would fall a bit short per specimen, and no loan could be repaid. Note 52 asks us to rank higher a supply that can honour every undertaking of the other and more besides. If that judgement is carried over to services that can be asked, it prefers the laboratory at an exact tie. That goes against the equality clause of an earlier draft (`manuscript (13_Thesis)` §13.1), which v5.2 has dropped. It does not go against the thesis, which gives no verdict at a tie (the author, 15 December 2026, J1).

So note 52's positive argument is an argument about services that customers only receive. For services they can question, standing in for a rival requires meeting every line of questions, and that need not rank every pair. Two replies are open to the thesis. If anyone's order will in fact depend on the answer, the count already shows the difference: three bits against two by the second morning. If nobody's ever will, what remains is an ability never used. ([Note 31](2026-12-14-ability-and-lushness.md) tests a harder case: there the ability is used, and the count still does not change.) It is also near the v5.1 draft's traveller who can refuse: "A destination table can miss the entire contribution of control." (`manuscript (14_Reversal)` §14.2) Nothing here refutes the thesis: it says nothing at a tie, and no independent reason is given for valuing the unused ability. [A later example](https://omegacosmology.fyi/web/result/2026-12-22-one-shared-test.html#count-and-use) has a related limit: through one port that is chosen in advance, a supply of 5 bits can give less than a supply of 4.

### Independent review (15 Dec 2026)

Reviewer's assessment, not Astra's: sound with caveats. `verify.py` was read first (standard library only; a fixed random seed; no network, subprocess or writes), run in a clean folder, and matches `checks.txt` exactly. Both directions of the proof were followed and hold, including the step that makes the bound uniform over customers who coordinate across copies. A separately written converter, run against every coordinated way of asking, confirmed the breeder example for one to three specimens and the lower bound in 160 runs on randomly chosen tables with one or two copies.

- **The headline is a statement about batches.** "Can meet either order placed in advance" holds at a vanishing cost per specimen. For one specimen a fixed order still needs half an outside choice on average, as the note says further down.
- **Everything else is carried over from note 52**: known laws, free conversion, pooled copies, costs per copy. The caveats there apply here.
- **The laws must be known for every possible request**, including those never made. That is a strong condition for a real laboratory.
- **The script checks the finite parts.** It does not test the limit for general tables; that rests on the proof.
- **The method is standard.** The backward calculation is dynamic programming with entropy as the reward. The note cites no prior work.

### Answered by the author (15 Dec 2026)

*Two supplies have the same lushness at every horizon as things will in fact run. Only one could also answer requests that wait on its first reply, and nobody will make such a request. Do they keep equal value?*

> "If a universe never allows a choice to be utilized, was it really a choice?" (`chat, 2026-12-15`, H3)

**Reading (compiler).** The tie stands. An option that can never be used, and that nobody responds to, is not part of what can follow. So it adds nothing. The thesis's verdict on the pair is silence, not equality: an exact tie gets "No verdict" (the author, `chat, 2026-12-15`, J1). If there is any chance that a breeder will wait for the first answer, the option is already in the count. In the example, the laboratory then leads by one bit times that chance by the second morning: three bits against two if the breeder always waits. So no unused ability is left over for the count to miss.

Two limits remain.

- The reading takes "nobody will ever ask" to mean that the universe gives the request no chance. Someone who values what a supply *would* do if asked, even at no chance, still sees a difference. At a tie the thesis does not contradict them.
- It does not reach ties in which something different does happen. [Note 31](https://omegacosmology.fyi/web/result/2026-12-14-ability-and-lushness.html#waiting-on-the-author)'s device is one: its ability is used, and the count still does not change. There too the thesis gives [no verdict](https://omegacosmology.fyi/web/claim/thesis-proposal.html#does-a-tie-mean-equal-value).

### Sources

Research note 53 (Astra 6.3, an AI system). These are not the author's words.

- [`Follow-up-Questions-r1/Follow_up_questions.md`](../../../research/Follow-up-Questions-r1/Follow_up_questions.md): the breeder example, the theorem, its proof and the scope.
- [`Follow-up-Questions-r1/checks.txt`](../../../research/Follow-up-Questions-r1/checks.txt): the finite checks.
- `chat, 2026-12-15` (H3) and `chat, 2026-12-15` (J1): the author's answers of 15 December 2026, quoted above.
