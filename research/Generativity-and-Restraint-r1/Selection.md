# Can the signal acquire its meaning without agreement?

*Companion to [When making another generator creates a reason to yield](Restraint.md)*

**In this game a rule for situations that never occur can change freely while everyone's current income stays fixed. A later change can make that rule worth using.** This is one route from silent competition to a stable signalling convention.

## 1. Specify the adaptation

Use the one-way channel. At each revision the first operator observes the current second rule and chooses a pure rule that maximises its own expected one-round return. The second observes the resulting first rule and does the same. Neither is told what the mark means. Allow all eight deterministic first rules (mark or silence for each readiness state, send or abstain if ready) and all four second rules (send or abstain if ready, separately on mark and silence).

One cycle updates each rule once. To make ties explicit, first suppose every equally good rule is equally likely. These are myopic best responses to **observable rules** with known inputs and payoffs. Observing a rule is a stronger premise than seeing the moves that happened. A demonstration register or a programme inspection could supply it. If these revisions occur during live production, charge for the time, the readout and all real draws. Alternatively analyse revisions as a planning process with a specified number of evaluations before an entry decision.

## 2. Reduce all 32 starting pairs

After the first operator revises there are only two possible rules.

* It never marks while idle. That would cost one for no private return.
* When ready it sends a load regardless of the message it chooses. Even if the second always sends when ready, the private expected margin before marking costs is twelve.
* Marking saves 24 in expected collision loss exactly when the second sends on silence and yields on a mark. That exceeds the cost of one. In every other case the mark makes things worse or changes nothing before its cost.

Thus the first operator marks exactly when ready if the second currently reacts in the useful direction. Otherwise it remains silent. The role of the mark has been derived from the payoffs.

Against a first operator who marks when ready, a ready second operator strictly prefers sending on silence and yielding on a mark. The pair is now stable. Against a silent first operator, the second strictly prefers to send after silence, earning twelve in expectation. Its action after a mark has **no effect**. Exactly two response rules are optimal. One of them would allow the first operator to gain by marking on the next revision.

## 3. Selection and its limits

From any initial pair, after $n$ full cycles the probability of still missing the productive convention is at most

$$
\boxed{2^{-(n-1)},\qquad n\ge1.}
$$

If the initial second rule already makes marking profitable, the first cycle suffices. Otherwise each silent cycle independently leaves a probability one half that the next cycle will lock in useful signalling. The upper bound is exact for those starting rules. From them the mean time is three cycles. After eleven cycles the failure probability is at most $1/1024$.

Uniformity and independence can be weakened. A conditional probability at least $\epsilon>0$ of adopting the unused helpful response on every silent revision gives the bound $(1-\epsilon)^{n-1}$. No one has to accept a privately worse rule. A nonzero probability of trying an equally good unused response does the selection work.

If unused instructions never change, the silent pair can persist forever. If maintaining an unused contingency costs even a small amount, it need no longer be a best response. The same issue arises if operators learn only from observed messages. Funding a live learning period, learning to read opaque controllers and deciding to enter before the learning takes place are distinct problems. This proof gives an explicit sufficient selection process. It does not grant the founder knowledge of the eventual convention at no cost.

## 4. Would both operators finance the attempt?

Allow a finite rehearsal before the first installation is used. The first operator can pay to manufacture a second station and sell the second operator the access described in [the main note](Restraint.md). In the private comparison each pays for its own installation and the second pays the first $2/3$ for access. Charge for each operator's entire rehearsal separately. The operators know the revision process and pay before learning its outcome. Use the resulting rules for the first run. This is a participation test under a fixed learning procedure. It assumes people can evaluate the other programme in rehearsal and use the final settings, with no foreknowledge of the random draws.

At a successful conclusion their private returns above solo work and inactivity are $1/3$ each. After an unsuccessful full cycle the first is silent and both send whenever ready. Each earns $p[B(1-p)-d]-7=-3$ before the transfer. The first thus gets $-7/3$ instead of five, the second $-11/3$ instead of zero. With failure probability $e$ the gains before rehearsal expense are

$$
\tfrac13-\tfrac{23}{3}e,\qquad \tfrac13-4e.
$$

Six cycles suffice from every starting pair. Even at $e=1/32$ the two margins are $3/32$ and $5/24$. Both operators strictly prefer to finance a trial if their respective **total** rehearsal costs, including delay, fall below those margins. At five cycles the first operator can still lose at that fee even with free rehearsal. This is an ex ante private calculation for the first run. It does not imply that bounded agents can always inspect each other's rules this cheaply. It supplies prices against which a proposed implementation can be tested.

## 5. The connection to generativity

The additional site creates a conflict. That conflict gives an initially unused response a possible future use. A change to that response changes the return on making a truthful signal. Once the signal is used, preserving the response becomes strictly profitable. A power with zero current effect can thus precede the behaviour that makes it worth maintaining.
