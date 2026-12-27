# Can one agent work at both ends?

*Companion to [the branch-rate question](Branch_rate.md) and [general construction](../Branch-Point-r1/Universality.md).*

**A growing backlog at headquarters can coexist with perfect action everywhere.** The test is where a fresh decision has to make a difference before the opportunity closes.

## 1. What delegation can reproduce

Take a finite network of controllers. Each operation reads local state, observations, any locally revised ends and messages already delivered. It updates state, acts or sends messages. Suppose one organisation can install the same initial states and rules at the same sites, with the same inputs, authority, resources and timing. Include the cost of installation in this premise.

The organisation can reproduce the entire response to every admitted intervention. Use the same external draws and local choices in both systems. At the first operation the inputs agree. At every subsequent operation in causal order the earlier results agree, so the next action agrees too. One deployment works across all the contingencies. There is no need for a central copy of the evolving record.

This matters for the meaning of *one agent*. A common charter can leave the local power to change ends intact. If internalisation requires eliminating that power, the construction has preserved precisely what was meant to disappear. Replaying a familiar choice after disconnecting its setter can pass an observational test. Change the setter's decision with the other inputs fixed and the difference becomes visible.

## 2. When a message is necessary

West makes a fresh choice $u$. East gets a local input $y$ and must commit to an action $f(u,y)$. Every pair of inputs is possible after the common past. West has no access to $y$ before sending one classical message. Count all distinguishable signals by the deadline, including silence and timing. There is no other route. Allow adequate local computation and storage.

With classical controllers, the minimum number of messages for exact performance is

$$
N=\bigl|\{f(u,\cdot)\mid u\text{ possible}\}\bigr|.
$$

If two different rows of the response table share a message, some common $y$ requires two different actions on the same evidence. Conversely West can send the row index. Independent or shared random tapes cannot help exact performance on a finite table. Fix tapes on which all the finitely many tests succeed.

For instance, a thousand choices can all matter through their combined parity. Two messages suffice. At the other extreme, if East learns **which one** of the thousand independent binary choices it must honour only after the message leaves, any two strings can be distinguished by some query. Exact service takes a thousand bits even though East acts on just one choice.

## 3. Three installations

West selects one of two tool heads for each of three future workshops, $u_i$. East independently chooses the drive at each workshop, $v_i$. Each side can revise its selection locally. The heads travel slowly. East must cast the connections before they arrive. Each head or drive of type 1 reverses the coupling. A local routing condition $h_i$ can reverse it again. East can cast either a straight or crossed connection. The line runs exactly when the total number of reversals is even, so the required casting is

$$
a_i=u_i\oplus v_i\oplus h_i.
$$

The test preserves both sides' selections. East can adapt to a route change without overruling either. Standardising the heads in advance would remove a decision from the test.

Suppose the three West choices are independent fair bits conditional on the past and East's information. The free link carries one bit. For fixed local inputs and tapes, East can cast at most two patterns, each matching one of eight possible head vectors. Full success is at most $1/4$. At least six of the eight vectors miss at least one installation. The expected loss is at least $3/4$ of a workshop. **Both bounds are tight.** Send the majority bit. East plans for three copies of that bit, then corrects for its drives and routes. Two vectors match exactly and the other six miss once.

The same two bounds hold even with prearranged assistance independent of the fresh inputs and obeying no signalling, given a single classical bit. For each possible message, run East's decoder with that message forced locally. Its output distribution is independent of West's input. The probability of actually sending that message *and* matching the required pattern is bounded by the forced decoder's probability of that pattern, with West's outcome ignored. Summing over the eight distinct required patterns gives at most one per message. Thus full success is at most $2/8$, and every other outcome misses at least once.

## 4. Does the loss matter to the whole history?

Give each working line four independent fair trials before an irreversible deadline. A failed coupling leaves those slots idle. Before the choices arrive, the operator can divert equipment from another line producing $C$ such trials to widen the link to three bits. These are the only two uses. Keep the same records of choices and routing in either case. Use deterministic controllers and no additional draws. Messages and castings add zero entropy conditional on those records.

The best narrow link delivers $4(3-3/4)+C=9+C$ further bits in expectation. The wide link delivers 12. Its whole-history gain is $3-C$ bits. It wins at $C=2$, ties at 3 and loses at 4. With fresh batches satisfying the same assumptions after every history, the difference over $T$ batches is $T(3-C)$. No amount of learning about earlier batches improves the conditional bound.

If a mismatched line can do equally productive work, the gross three-bit advantage disappears. If both organisations face the same joint decision and link, both face the same limit. A rate advantage for one requires a reason why it can keep the decisive work local while the other must transmit fresh distinctions. General agency alone supplies no such asymmetry.

[Adaptive allocation](Authority.md) · [Verification](verify.py) · [Results](checks.txt)
