# Step 1. Source

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/argument/01-source.html)

> The world branches. That branching, down to thermal motion, is where consequence comes from, and so where value comes from. A present with one continuation has nothing to compare.

*This is the v4.3 form of the step (November 2026), kept as a record. For the current draft, see [Chapter 1](../argument-v52/01-where-value-lies.md).*

*This page is part of [the full argument](index.md). It was compiled in December 2026 from the drafts and chats; the compilation is LLM-written. The author's words appear only where quoted and dated.*

### The step

> **1. Source.** The world branches. That branching, down to thermal motion, is where consequence comes from, and so where value comes from. A present with one continuation has nothing to compare.

(From [The idea](../idea.md), which takes it from the v4.3 position statement, `manuscript (V43_POSITION_r5)`, section 1. The position statement was written by the writing lead, an LLM.)

The step has two halves. The first is a claim about physics and where openness comes from: the world branches, and the branching goes all the way down to thermal motion. The second is a claim about comparison: where nothing can go another way, there is nothing to be better or worse than. Together they say that value is at stake only where a present leaves more than one thing that can follow.

The sources spread the argument over several places. The case that the branching is physical is in v4.3 Chapter 4. The case that one continuation leaves nothing to compare is in v4.3 Chapter 1, and is argued at greater length in the v4.2 draft, Chapter 3. The formal statement is in the Version C appendix. The author's own statements are in the standing rulings and in chat turns of 23 October and 10 November 2026.

### The argument in full

#### 1. What the step rests on

The step is the third rung of a short ladder, and it helps to see the two rungs below it, because the step's second half only makes sense against them.

1. *There is no evaluator outside the world.* v4.3 Chapter 1, section 1.1, accepts that physics describes what can happen and how likely it is, and that its description ranks nothing (it cites Hume on is and ought, and Mackie on objective values). The chapter calls this cosmic indifference and counts it as the first thing the manuscript declines to add (`manuscript (01_VALUE_REQUIRES_VALUERS_d13)`, section 1.1).
2. *Value requires valuers.* Value is a relation between something and what happens to it. A valuer is any physical system that takes part in consequence: what follows depends on its present state and runs through it (same chapter, sections 1.2 and 1.3). That is [step 2](02-two-foundations.md).
3. *Consequence is the bridge, and branching is what makes it a comparison.* This is the step.

#### 2. Consequence on its own is not enough for comparison

v4.3 Chapter 1, section 1.3, defines consequence as the dependence of what comes next on what is here now: "What follows depends on what is here now." A valuer is any system that takes part in it. The chapter then draws the line this step is about: consequence is enough to make a valuer, but not enough to make a comparison. For one outcome to be better than another there have to be two outcomes, and both have to be able to follow from the same present (v4.3 Ch. 1: Value requires valuers (d13), section 1.3).

The v4.2 draft, Chapter 3, argued the same distinction in more explicit form, under the heading "Consequence is not branching" (`manuscript (The_Value_of_What_Follows_v4.2)`, section 3.2). Consequence means that what follows depends on what is present. Branching means that more than one continuation can follow one specified present. A system can take part in consequence without any branching: a completely fixed course still depends on where it starts. That is why being a valuer can be a universal status without demanding that every valuer have options. Being a valuer needs consequence. Telling better from worse needs more, namely alternatives that can physically follow from the comparator's present. The draft adds that confusing the two requirements "would turn determinism into an artificial exception to valuerhood". The same paragraph is in Version C, Chapter 1, section 1.2 (`manuscript (01_VALUE_REQUIRES_VALUERS_c3)`), and in the v4.1 chapter (`manuscript (03_VALUE_REQUIRES_VALUERS_r5)`).

#### 3. One continuation leaves nothing to compare

**The thought experiment (v4.3 Ch. 1, section 1.3).** Imagine a world whose laws fixed everything, described completely, so that exactly one future followed. That future might be crowded with events, but it would have no rival, and *better* would have nothing to be better than. As far as physics can tell us, our world is not like that: atoms jostle, nuclei decay when they decay, and from any present more than one thing can follow, each with its own probability. "It is in that branching, down to the thermal noise in a warm room, that value is at stake." The TL;DR gives the short form: value is at stake wherever more than one future can follow.

**The limit case (v4.2 Ch. 3, section 3.4; Version C Ch. 1, section 1.4).** The v4.2 text states the determinism case as a limit and not as a problem:

- Specify a present completely under a deterministic law, and exactly one continuation follows.
- The consequences may be extensive, but that present has no competing continuation, so no relative sign can be assigned.
- The systems in such a world are still valuers, because their development still depends on present conditions.
- Two different deterministic outcomes come from different presents, not from a choice between futures open to one. Comparing them as rival continuations "would change the comparator and then conceal the change", so the framework does not make that comparison.

The same section ties this to its theory of sign. Better and worse are differences between continuations of one present, so "nothing has to be worse than nothing", and no absolute negative level is needed. Lushness, the measure of [step 5](05-measure.md), has a floor at exactly this case, a continuation fixed to one outcome, and the draft says the floor is a property of the measure and not a law about value (v4.2, section 3.4; also section 8.5, which lists determinism among the implications of the thesis: nothing is better or worse than anything else from a present with nothing to compare).

**The formal statement (Version C, Appendix A).** In a finite classical model the present is the full state $x$ and the law is a table $K$, where $K(x,y)$ is the probability that the next state is $y$. The branching of one step is the entropy of the next state,

$$g(x) = -\sum_y K(x,y)\log_2 K(x,y),$$

and the log lushness of a horizon of $n$ steps is that branching, expected at each step and summed,

$$\ell_n(x) = \sum_{t=0}^{n-1} (K^t g)(x)$$

(v4.2, section 5.4, citing Theorem A.2.1). Applied to the determinism case, the formulas give the limit directly: if each row of $K$ puts all its probability on one next state, then $g(x)=0$ for every $x$, so $\ell_n(x)=0$ and the lushness $L = 2^{\ell}$ is $1$. (That reading of the notation is this page's. The appendix itself states the all-ones result for the hidden-configuration case described next, in `manuscript (A_FORMAL_CORE_c1)`, the section on what fixes the present.) The author's ruling reads the same fact as the right answer and not as a failure of the measure (see "The author's words" below).

**The quantum and hidden-variable caveat (Version C, Appendix A).** The appendix keeps the deterministic result apart from the quantum record construction. The record construction assesses the law of the records a physical system makes through its couplings. A separate construction conditions additionally on a hidden configuration that no record can fix, as in Bohmian mechanics. Under a deterministic law that leaves one continuation from every present, every log lushness is 0, every lushness 1 and every comparison by lushness a tie, though other structural comparisons remain possible. It is "a different construction from the record construction", and is named wherever it is meant. The appendix marks it open whether a whole-field comparison should ever take the other construction (A.15).

#### 4. The branching is physical

This half is argued in v4.3 Chapter 4, section 4.3, "Where branching comes from" (`manuscript (04_OMEGA_d6)`). The chapter has just built the tree of histories that grows from a present, using a game of Go as its model, and now asks where the tree's branches come from.

1. **On a board, the branching comes from the players.** Remove their freedom to do otherwise and the tree collapses. The chapter's example is checkers, solved in 2007: perfect play by both sides ends in a draw, so between two perfect players the result is settled before the first move, and nothing in the game is at stake any longer.
2. **Chapter 1 said the same about the world.** If a fully described present had exactly one continuation, there would be no rival futures and nothing to compare. So the question of where the world's branching comes from is the question of where anything to care about comes from.
3. **As far as physics can tell us, the branching is real.** Quantum events have no hidden schedule that physics knows of: a nucleus may decay in the next second or it may not, and the theory gives the odds and nothing more. Thermal motion carries that openness up into the world of ordinary things: the jostling of molecules in a cell, the timing of a nerve impulse, the air of a room.
4. **Thermal motion is the source and has to be counted in full.** Chapter 2 called this motion the thermal baseline. The chapter says it "is also the source": everything that can go one way or another does so because, somewhere underneath, something physical could.
5. **Two kinds of uncertainty are kept apart.** Sometimes odds are given because the world branches, and sometimes because a description leaves something out. A model that gives a seed a seven in ten chance of sprouting states a law for seeds at that level of detail, and can be tested as one, but does not show how much of the chance lies in the physics. The framework is built on the first kind. Ignorance is a fact about an observer, and adds no branch to the tree. The v4.2 text makes the same point (section 2.6): a stochastic model at the level of description does not by itself show that the underlying physics branches, and uncertainty from a description that leaves something out is a different kind from branching under the law.
6. **The ask of physics is small.** It asks for the probabilities of outcomes that can be told apart. It does not ask what the probabilities are underneath, which interpretation of quantum theory is correct, or whether the tree pictures one world or many. In quantum theory the outcomes that carry ordinary probabilities are those that physical systems record, and the tree is made of those recorded histories. The deeper questions are left to the physics volume that follows.

The chapter's TL;DR condenses this: the branching is physical, thermal and quantum events produce it, and the framework adds no branch of its own.

#### 5. Why it is "down to thermal motion", and why that matters

The phrase *down to thermal motion* carries a consequence that v4.3 Chapter 2, section 2.6, draws out. The step does not allow the theorist to count only the branching that looks like life or thought. A gas is nothing but molecules in random motion, so to admit the gas is to admit the randomness. "Every collision that could have gone the other way is a future that could have followed", and by the argument of Chapter 1 that is where value is at stake. The motion runs through every liquid, solid and living cell at every temperature above absolute zero. It is present in every option anyone will compare. That is the origin of the thermal baseline of [step 6](06-baseline.md), and of the standing challenge that a measure which counts all branching might prefer a furnace to a forest ([step 7](07-phenomenon.md) and [step 8](08-thesis.md)). v4.2, section 5.4 ("Randomness counts"), draws the same line: lushness decides nothing in advance about which variations matter, and the random motion of molecules is counted with the rest.

#### 6. Reachability and likelihood

The step also carries a rule about which branches count. The author's ruling [91, 93] gives it: futures count only if they can be reached, and their likelihood has bearing on their weight (quoted below). v4.3 Chapter 1 and v4.2 section 3.5 apply it: only futures that can actually be reached belong to what is compared, and they count in proportion to how likely they are, with probabilities that are physics's and not anybody's hopes.

#### 7. Where the step stops

v4.3 Chapter 1's status table lists what the chapter does not claim: that value can be deduced from physics, that intrinsic value is impossible, that negative value cannot exist, that the world is known to be indeterministic at every level, and that the measure of Chapter 5 is enough to compare options. v4.3 Chapter 4's status table adds that it does not claim one probability law over histories is established for every physical description (it is established for finite classical models and wherever physics defines the probabilities), nor that any interpretation of quantum theory is correct.

### Objections and replies

These are the objections the sources record. No others are added here.

**1. A deterministic case where everything cared about differs.** In a chat of 10 November 2026 (UTC) the assistant relayed Astra's observation that two worlds driven by the same randomness can differ in everything anyone cares about and tie exactly on entropy of histories (`chat, 2026-10-10`, A1723; Astra is an LLM reviewer). The assistant first treated this as a counterexample. After the author's reply of that day (quoted below) it withdrew that reading: if everything downstream of the random bits is fixed, the distress in Astra's construction is a determined consequence, and the tie is the framework's answer, not a gap in it. The assistant added that the book should say so plainly, and not argue the case is unfaithful (A1725; an assistant turn, not the author's words).

**2. Lushness 1 as a failure of the measure; ranking different deterministic outcomes.** In the exchange the author pasted on 23 October 2026 (U990 and U992, UTC), Sol, an LLM, had objected that deterministic lushness 1 shows the measure failing, and had kept a qualification: two different deterministic initial conditions can lead to very different outcomes while each has lushness one, so Omega needs a rule for counterfactual comparisons across presents. The reply the standing rulings record from the author is that there are no same-present frames from which two different deterministic outcomes can arise, so comparing two deterministic outcomes is invalid by definition. Sol then withdrew the objection: the qualification was inconsistent with the comparison rule; an intervention in a deterministic universe is itself part of the determined history, so imagining a different intervention changes the antecedent present and does not uncover another continuation of the original one (`a source file`; the same text sits in the chat above). Sol's withdrawal is an LLM's concession, not a proof.

**3. "Consequence is not branching" against "noise is the only source of consequence".** The assistant noted on 10 November 2026 that Chapter 1 as it then stood said a fixed course still has consequence, and that the author's statement of that day contradicted it, so "one of the two has to give" (A1725). What the v4.3 Chapter 1 drafts do is keep the two requirements apart in different words: consequence connects a valuer to what can matter for it, and it takes branching to make a comparison. The author's wording that noise is the only source of consequence in a near deterministic world is carried into the position statement. On 12 December 2026 the author said that line was about one particular experimental setup, not a general definition (see "Open questions"). See "Where the versions differ".

**4. Odds from ignorance.** A reader may take a stated probability as a fact about the observer. v4.3 Chapter 4, section 4.3, replies that the framework is built on branching in the law, and that ignorance adds no branch. v4.2 section 2.6 adds that a stochastic model does not by itself show the underlying physics branches.

**5. Does the book commit to physical chance?** The assistant asked the author on 10 November 2026 (A1744, question 4) whether Book One commits to physical chance or stays neutral and says the comparison exists wherever physics supplies probabilities, noting that the second is safer but makes the framework conditional. The author's reply to that question is quoted below; it states that noise is where everything comes from and does not say which of the two readings is meant. v4.3 Chapter 4 goes for the neutral reading (probabilities of recorded outcomes, no interpretation chosen). See "Open questions".

### Where the versions differ

| Version | What it says on the step | Status |
|---|---|---|
| v4.1 Ch. 3, r4 and r5 (October 2026) | "Consequence is not branching"; determinism as the limit case; one continuation means nothing to compare | Superseded by v4.2 |
| v4.2 Ch. 3, sections 3.2 and 3.4 (27 to 28 Oct 2026) | Same, with the fullest wording of the cross-present point and of the sign argument. Branching and noise appear under the thermal baseline (3.6) and in 5.4 | Superseded in structure; its argument is carried into v4.3 |
| Version C Ch. 1, c2 and c3, and Appendix A c1 (early November 2026) | Reworded v4.2 text; the appendix adds the formal determinism case and the hidden-variable caveat | A rewrite stage. Not the book's latest chapter text |
| v4.3 Ch. 1, drafts d1 to d13 | The "consequence is not branching" paragraph is not in any of these drafts. Consequence is enough for a valuer, not for a comparison; the branching "down to the thermal noise in a warm room" is where value is at stake | Current. The handoff lists Chapters 1 to 9 as good drafts, not finished |
| v4.3 Ch. 4 d6, section 4.3 | New: the source of the branching in quantum events and thermal motion; checkers; branching versus ignorance; interpretation-neutral | Current |
| Position statement r5 (10 to 12 Nov 2026) | "Branching ... is where consequence comes from, and so where value comes from" | Current. Written by the writing lead (LLM) from the author's rulings |
| Assistant proposal of 5 December 2026 (theory session log, A012) | Noise is the only source of novelty; consequence is noise that something has caught | A proposal. The next author turn takes up a different question; no ruling on it is in the sources |

**Two readings of the word "consequence".** The v4.1 and v4.2 drafts define consequence so that it holds without branching. The position statement and the author's 10 November statement say noise or branching is where consequence comes from. The sources never reconcile the wording in one sentence. The v4.3 chapter text resolves the substance: a fixed course still depends on its starting conditions, so a valuer exists without branching, and value is at stake only where more than one thing can follow. Whether the book's definition of consequence will be reworded to match the author's phrase is open.

**Reachability and sign.** The reachability rule and the sign argument (value has a sign only against an alternative continuation of the same present) are in the standing rulings of October 2026 and in v4.2. v4.3 Chapter 1 keeps the first and moves most of the second to later chapters.

### The author's words on this step

Dates are the dates of the sources; chat dates are the UTC time of the export heading.

**10 November 2026, 11:29 UTC** (chat turn U1724, `chat, 2026-10-10`). The author, replying to the assistant's opinion of the framework (A1723), wrote:

> "Noise is the only source of consequence in the near deterministic world. So that's what produces value. Deterministic setups can't distinguish value realized from prospective value so there is no difference and valuing doesn't matter."

The first two sentences are repeated in the position statement's rulings table (`manuscript (V43_POSITION_r5)`, section 2). On 12 December 2026 the author scoped this line (`chat, 2026-12-12`, D2): "I was saying for that particular experimental setup." Read it as a statement about that setup, not as a general claim about consequence.

**10 November 2026, 13:31 UTC** (chat turn U1745, same file), answering the assistant's question "Is the noise real?":

> "This "noise" is where everything comes from. Once generativity exists we can start shortcutting away the lushness contribution of the baseline for our convenience. But universal admission is there for a reason."

**23 October 2026, 01:33 UTC** (chat turn U990, same file):

> "Value enters when relative futures can have a (relative) positive or a negative sign. So determinism being lushness 1 is a precise answer because there is no consequential difference to the comparator."

The standing rulings record the second sentence as part of ruling [92, 93] (`manuscript (STANDING_RULINGS)`; the file was purged and regrouped on 23 October 2026). The same ruling records:

> "There are no same present frames from which two different deterministic outcomes can arise. Comparing two deterministic outcomes are by definition invalid comparisons"

This line also appears in a turn of 23 October 2026 (U992, UTC) inside a pasted exchange with Sol, so the date it was first said may be earlier.

**October 2026, ruling [91, 93]** (same file), on the asymmetry and reachability:

> "The past and the present are already value consumed. There is no comparison to be made because its perplexity is 1."

> "Futures only have consequence if they are reachable. Therefore its likelihood has bearing on its consequence."

### Open questions

- **Wording of consequence (settled, 12 December 2026).** The question was whether to redefine consequence as "noise is the only source of consequence". The author said (`chat, 2026-12-12`, D2): "No, don't redefine consequence. That's taken out of context I think." The line was about one experimental setup. So consequence keeps the definition it has in the drafts. See [Consequence](../web/concept/consequence.md).
- **Chance or neutrality.** Book One uses the probabilities of recorded outcomes and takes no side on interpretations. Whether it should say more, and whether the hidden-variable construction of Appendix A.15 ever has a role in a whole-field comparison, is open.
- **What "near deterministic" means.** The author's wording says *near deterministic*, which suggests that the ordinary macroscopic world is nearly fixed and that noise is what opens it. The sources do not define the phrase further.
- **Noise as novelty or as consequence.** The assistant's proposal of 5 December 2026 that noise supplies novelty and consequence is noise that something has caught has not been ruled on. See [The thermal baseline](../web/concept/thermal-baseline.md) and [Furnace and forest](../web/tension/furnace-and-forest.md).
- **Does counting all branching favour disorder?** That is the standing tension the source step creates. The author now regards the objection from heat as answered (21 December 2026; [the answers](../web/tension/furnace-and-forest.md)). What is left is a measurement. See [Activity confound and sufficiency](../web/tension/activity-confound-and-sufficiency.md).

### Related entries

- [Consequence](../web/concept/consequence.md)
- [The thermal baseline](../web/concept/thermal-baseline.md)
- [Value requires valuers](../web/claim/value-requires-valuers.md)
- [The substrate argument](../web/claim/substrate-argument.md)
- [Universal admission](../web/claim/universal-admission.md)
- [Reachability](../web/concept/reachability.md)
- [Omega](../web/concept/omega.md)
- [Valuer](../web/concept/valuer.md)

Next: [step 2, the two foundations](02-two-foundations.md).
