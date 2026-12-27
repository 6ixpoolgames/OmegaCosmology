# Can a single purpose accommodate disagreement?

*Companion to [the argument for plurality](Plurality.md) and [who can change what counts as success](../Revision-of-Ends-r1/Revision_of_ends.md).*

**Two workshops can disagree so consistently that no single ranking of their joint work explains both of them. One fixed charter can still protect their disagreement.** The difference is whether the charter may care who gets to decide.

## Four decisions

A and B each control one setting on a pair of tools. A wants interchangeable tools and seeks matching settings. B wants to cover both jobs and seeks different settings. Test each workshop with the other setting locked. There is one final decision. The holder can leave the pair as it is and keep a useful spare, or spend the spare to switch its own tool. Both know the consequences.

| Starting pair | Holder | Pair after paying |
|---|---|---|
| 00 | B | 01 |
| 01 | A | 11 |
| 11 | B | 10 |
| 10 | A | 00 |

These are separate tests from prepared states. Nobody gets to spend the same spare four times. To check that the response follows the intended result, exchange the controls that deliver the two settings and repeat.

Suppose both workshops maximise the same fixed ranking of **the final pair and the remaining spare**. Holding the pair fixed, a usable spare is strictly preferable to none. This is an assumption about their preferences. Allow arbitrary decisions at ties.

Paying to move from $x$ to $y$ implies

$$
(y,1)\succ (y,0)\succeq (x,1).
$$

Hence paying in all four tests implies $00\prec01\prec11\prec10\prec00$ at equal reserves. This contradicts transitivity. Two rankings suffice. Give A two points for matching, B two points for differing and each one point for keeping the spare.

**A common ranking can pass at most three tests out of four.** This holds on average even if a different common ranking is drawn before each independently uniform test. It is tight. Rank the pairs in the displayed order starting with 00, assign two points per rank and add one for the spare. Only the last move fails. Rotating the starting point uniformly gives each test a $3/4$ chance of passing. A rate above $3/4$ in the underlying law rules out even this mixture. A finite sample can fluctuate.

## The exact test for a common ranking

For any finite collection of such paid changes, draw an arrow from each starting outcome to its proposed replacement. Use the same vertex wherever the stipulated final outcomes coincide. A common ranking permits all the paid changes **if and only if the graph has no directed cycle**.

Necessity follows from the strict comparison above. For sufficiency, give each vertex twice the length of the longest path ending there and add one for a retained spare. Every arrow improves the score even after payment. With weighted tests, the best achievable pass rate is the largest total probability of a cycle-free subset. Randomising independently of the test cannot improve that maximum.

If each decision maker must keep one ranking, the least number of different rankings needed is the least number of groups of decision makers whose arrows within each group are cycle-free. Apply the same test to each group. Stable assignment matters. If an allocator can pick a ranking after seeing each requested change, two opposite orders suffice for any collection of changes between distinct outcomes.

## What a charter can do

Give a common charter one more fact, the identity of the authorised holder. Award two points for matching when A holds the right or for differing when B holds it, plus one for the spare. This one fixed objective passes all four tests. The same finished tools now have different significance depending on whose decision was honoured.

The charter need not anticipate the content of a future project. It can require the installed tool to satisfy the specification later issued by the authorised workshop, whatever feasible specification that workshop settles on. This works even when the workshop changes its mind. If the centre can cheaply rewrite the specification, matching the document can also be achieved by changing it to fit the tool.

There is a general limit to what a behavioural test can settle. Consider any finite deterministic programme with decision slots $t=1,\ldots,T$. Let $f_t(h_t)$ be the response prescribed on the information available at slot $t$, including after interventions. If the objective may score the entire history, one fixed score is

$$
U=\sum_{t=1}^T 3^{-t}\,\mathbf 1\{a_t=f_t(h_t)\}.
$$

At every free decision the current reward exceeds all the remaining rewards combined. Earlier records are fixed. Following the prescription is uniquely optimal even if some future actions will be forced. The same score works across all tests that leave the rule intact and vary its inputs. This construction simply encodes the programme. It supplies no evidence that the machinery computes that score, and saves no work in implementing the responses.

The four tests exclude a common ranking only under a specified account of which consequences matter. A claim about **authority** admits a different test. Let a workshop revise its specification. Change the means of realising it. Then let the centre use its strongest available countermand. If the revised project can still govern the subsequent work, that local power survives even under a common charter. If the centre can replace the choice, matching the ordinary record can conceal the loss.

The tests can establish incompatible rankings on a stated domain and the survival of particular powers. Counting ultimate purposes requires further assumptions about what a purpose may depend on. Neither the disagreement nor the number of descriptions adds a bit of lushness by itself.
