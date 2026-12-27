# Step 8. Thesis

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/argument/08-thesis.html)

> **The footing:** any change in value not yet realized is a change in what can follow, and shows in the lushness profile. **The proposal:** the lushness ordering of options is the ordering of the value they keep within reach.

*This is the v4.3 form of the step (November 2026), kept as a record. For the current draft, see [Chapter 10](../argument-v52/10-the-ethical-step.md).*

This page gives the fullest treatment of step 8 found in the drafts and chats.
It is an LLM-written compilation (December 2026). The author's words appear
only where quoted and dated, in the last sections. Where a draft is meant, the
page says "the v4.3 Chapter 9 draft argues", never "the author argues".

**In short.** The measure says how much can follow; the thesis is the separate
claim that, for options from one present, more whole-field lushness means more
value kept within reach. The page first gives the footing (any change in value
not yet realized is a change in what can follow), then the proposal and its
reasons: why more is better, why noise does not win, and why no catalogue of
goods is added. It then gives the ways the thesis could fail. The drafts call it
argued, not proved, and several points are open (section 4).
Later results derive the ranking of finite records from stated premises
([the current account](../argument-v52/10-the-ethical-step.md)).

### 1. The step

From [The idea](../idea.md), step 8:

> **Thesis.** **The footing:** any change in value not yet realized is a change in what can follow, and shows in the lushness profile. **The proposal:** the lushness ordering of options is the ordering of the value they keep within reach.

The footing is the weaker reading and the ground the stronger one stands on.
The proposal, which the v4.3 chapters now simply call the central thesis, is
the stronger one. The step before it
is [step 7, the phenomenon](07-phenomenon.md); the step after it is
[step 9, the cost](09-cost.md). The object and the measure it compares are
[step 4](04-object.md) and [step 5](05-measure.md); the baseline it must answer
to is [step 6](06-baseline.md).

### 2. The argument in full

**Which drafts this follows.** The spine is the v4.3 Chapter 9 draft d9
(`manuscript (09_THE_CENTRAL_THESIS_d9)`, about 12
November 2026), the newest text, and the one that carries the footing's repaired
two-part form. Where an older draft argues a part more fully, the page says so
and cites it: the v4.2 Chapter 8 r4
(`manuscript (08_THE_CENTRAL_THESIS_r4)`, 27 to 28
October 2026), the Version C chapter 7
(`manuscript (07_THE_CENTRAL_THESIS_c2)`,
early November 2026), the presupposition audit of 2 November
(`manuscript (V42C_PRESUPPOSITION_AUDIT_r3)`)
and the v4.3 Chapter 12 draft
(`manuscript (12_PROOF_AND_FALSIFICATION_d2)`).

#### 2.1 Three things: object, measure, thesis

The chapter opens with a contrast between two rooms. The machine that beat Lee
Sedol in Seoul returned, for any position, an estimate between zero and one of
its chance of winning (Silver et al. 2016). Every branch of the game tree came
with a number, so the machine never had to wonder which futures were worth
having: they were the ones it won in. The builders of the seed vault in
Spitsbergen had no such number. Nobody could say which packet of seed would
matter, and the wild rice of [step 1](01-source.md) suggests nobody could have,
so they kept everything. The chapter argues that the vault builders had it
right, and for a reason that reaches beyond seeds (v4.3 Ch. 9: The central thesis (d9),
opening; the vault and Go plots are set out in the position statement §2a).

Section 9.1 then sets three things side by side, because the commonest misreading
is that the framework defines the good as lushness and congratulates itself on
measuring it (v4.3 Ch. 9: The central thesis (d9) §9.1).

- **The object** is Omega: everything that can follow from every present, with
  its probabilities. It contains no ranking.
- **The measure** is lushness: the effective number of distinguishable histories
  that can follow from a present, read at every horizon so that it forms a
  profile. It was built under the condition that it add no view of its own about
  which kinds of future are worth more, so it contains no ranking either. It
  says how much, never how good.
- **The thesis** is a claim about value, and it could be false while the object
  and the measure stood exactly as they are.

The v4.2 chapter makes the same point and draws two consequences
(`08_THE_CENTRAL_THESIS_r4.md` §8.1). A reader can accept Omega and lushness and
still reject the thesis. A reader can accept the thesis and find that lushness
was computed wrongly in some case, which would be a fault in the measure and not
in the thesis. And the thesis does not make the rest of Omega irrelevant: timing,
arrangement and the relations between histories still explain, predict and test
what happens. It says only that, for the ethical comparison, the measure is
what counts. It is "the only one of the three that is ethical".

#### 2.2 The footing

The d9 text states the footing in two parts (v4.3 Ch. 9: The central thesis (d9) §9.2).

**The core.** Value that is still at stake can change only where what can follow
changes. This rests on the substrate argument of [step 1](01-source.md) and
[step 2](02-two-foundations.md) (v4.3 Chapter 1 §1.5, which concludes that there
is no difference in value not yet realized without a difference in what can
follow). Two options with the same tree of futures, branch for branch and odds
for odds, have nothing left in which a difference of value could be found.

> **The footing.** A change in the value still at stake is a change in what can follow.

**The practical second part.** The lushness profile registers almost every such
change, and the exceptions are instructive. Exact ties exist. The chapter's
example is a lottery over three outcomes with odds $(\tfrac12, \tfrac14,
\tfrac14)$ and a second with odds of about $(0.18, 0.41, 0.41)$. Entropy
compresses a distribution into one number, and for the first

$$H(p) = -\sum_i p_i \log_2 p_i = \tfrac12\cdot 1 + \tfrac14\cdot 2 + \tfrac14\cdot 2 = 1.5 \text{ bits.}$$

The second has the same entropy, to the precision given (Astra's review of 11
November gives $q \approx (0.179935,\ 0.410032,\ 0.410032)$,
`manuscript (ASTRA_REVIEW_2026-11-11)` item 1).
Log lushness is the entropy of histories, so for independent repetitions
$\ell_n = nH$ and both worlds have $\ell_n = 1.5\,n$ at every horizon $n$, that
is the same profile. No symmetry relates the two lotteries.

What keeps such ties out of practice is that they must be exact. Shift either
lottery by any amount and the tie is gone. To hold a tie at every horizon the
probabilities of two different worlds must be tuned against each other and kept
tuned, which takes exact control of the substrate. The world is chaotic and
complex, small differences grow, and nothing in it stays tuned. Exact ties can
be built in principle and are not to be expected in anything real. So the
footing has a second part: outside exactly tuned cases, a change in what can
follow shows in the lushness profile.

Two limits are stated in the chapter. This says nothing yet about which way the
profile ought to move for things to be better, and the size of the movement need
not match the size of what is at stake. Omega keeps the whole structure of what
can follow, and lushness measures its breadth.

The d9 text adds a prediction beyond the footing: any meaningful difference in
structure shows in lushness by a meaningful amount. The chapter calls this "a
claim about the world and not a result", and says chapter 12 states what would
refute it. The Chapter 12 draft puts the same point as a prediction exposed to
refutation, and gives exact ties three possible explanations when one turns up
in a comparison: the description was too coarse or too short, the options are
equivalent in what matters (mirror worlds under mirror-symmetric laws are the
model), or the options differ in value and lushness does not show it
(v4.3 Ch. 12: Proof and falsification (d2) §12.4).

#### 2.3 The thesis stated

> **The central thesis.** Of two options from one present, the one whose futures have the greater lushness, counted for the whole field and over everything that follows, keeps more value within reach.

Three phrases carry weight (v4.3 Ch. 9: The central thesis (d9) §9.3).

- **"From one present."** The thesis compares options, never worlds, so it says
  nothing about whether this universe is better than some other.
- **"For the whole field."** A gain in one part's futures bought with a larger
  loss elsewhere is a loss (the argument of [step 3](03-method.md); chapter 3).
- **"Over everything that follows."** No single moment is the judge. An option
  that costs something early and returns more later is ranked by volume. The v4.3
  Chapter 6 draft sets out volume as the profile taken whole; the position
  statement records the writing lead's reading that volume is the total log
  lushness of everything that follows, which for a regime is rate times expected
  duration plus offset, and marks that reading "To be confirmed"
  (`manuscript (V43_POSITION_r5)` §2b). Astra's review
  adds that ranking by volume is adopted, not derived (§2b).

The thesis is a claim about order. It says which of two options keeps more value
within reach. It does not say that lushness is that value, and "whether the two
are in the end the same thing is a further question that we leave open". The
chapter says: "More is more. That is the whole content of the thesis."

The Version C chapter puts the same limit more formally, as a distinction
between two claims that the v4.3 chapter does not carry forward
(07 THE CENTRAL THESIS c2 §7.3, "Identity is left open"). *Sufficiency*
concerns the ordering of options from one present: one option keeps more
prospective value than another exactly when its whole-field lushness is
greater, and ties go with ties. *Identity* says more: magnitudes, differences
and ratios of lushness carry value, and comparisons can reach beyond options
from one present. Sufficiency is compatible with prospective value being any
increasing function of lushness; identity picks one. Every test compares options
from one present, so sufficiency is all the tests need.

#### 2.4 Why more is better

The d9 argument for direction starts from the second foundation (see
[step 2](02-two-foundations.md)): to care about anything is to care that caring
can continue. Whatever a valuer cares about, and however little it can care, its
caring depends on conditions, and it has a stake in them whether it knows it or
not (v4.3 Ch. 9: The central thesis (d9) §9.4).

Ask what those conditions are, for every valuer at once and for whatever comes
to matter later. The list of future goods is still being written: the wild rice
was worthless until a virus made it priceless. So the conditions of future caring
cannot be protected by protecting a list of things, because nobody has the list.
What can be protected without the list is the room for things to turn out to
matter. If more can still follow, more of whatever comes to be cared about is
still within reach, for more of whatever comes to care. That is the one thing
every valuer has reason to want kept, for itself and for every other. Taken for
the whole field, it is what lushness counts.

The chapter then places the thought in a lineage, and calls that history "some
evidence that it is sound". Rawls (1971) built a theory of justice on primary
goods, the things a person has reason to want whatever else she wants. Sen (1999)
argued that a society should be judged by what its people are able to do and to
be. Kreps (1979) showed that a preference for keeping options open can be
understood as uncertainty about one's own future tastes. Each is the vault's
reasoning applied to a person or a society; the thesis applies it to everything
(see [Rawls](../web/outside/rawls.md), [Sen](../web/outside/sen.md),
[Kreps](../web/outside/kreps.md)).

The 2 November presupposition audit stated this argument as three numbered steps,
for the author, Sol and Astra (Presupposition audit (r3) §3).
The wording below is the audit's, in order, shortened.

1. Caring that caring can continue is caring about the conditions under which
   valuing, by any bearer and in any relation, can go on and arise.
2. Under universal admission, every distinguishable continuation contains valuers
   and relations among them; under contextuality, none of them can be ranked in
   advance by kind.
3. So the only option-relative quantity the foundations leave to care about is
   how much distinguishable continuation an option keeps within reach, each
   weighted by how likely it is: the all-purpose condition of future valuing.

The audit calls this "an argument, not a theorem". Its weakest step is the
second, since it treats every distinguishable continuation as a site of valuing,
which is what universal admission says; so much of the thesis rests on that step
([step 3](03-method.md)).

Astra's review of 11 November made a related point about the caring premise:
caring about an end establishes dependence on the conditions needed for that end,
but it does not deductively establish indefinite continuation of caring, or
maximizing everyone's continuation breadth; Chapter 1 should defend that
extension as the programme's substantive commitment, not say that every reader
already accepts it (Astra review (11 Nov 2026), "A few further corrections").
The Chapter 12 draft accordingly lists this step first among the four that carry
the most weight (§12.2).

#### 2.5 Why the thesis is an identification: context and the whole continuation

The v4.2 chapter gives a fuller argument than v4.3 Chapter 9 for why the thesis
takes the form it does (`08_THE_CENTRAL_THESIS_r4.md` §8.3). It runs in three
parts and then a step that the earlier parts do not force.

**Where value lies.** Value requires valuers, and consequence connects them to
what follows. From one present only what follows can differ between options, so
whatever value can still be gained or lost lies in the futures open from that
present. This settles the place to look, not how to compare two sets of futures.

**How far the comparison reaches.** Every physical system is a valuer, valuers
overlap, and no boundary around one decides what matters, so the comparison is
made for the whole field, counted once. This settles whose futures, not which of
two sets holds more value.

**Value depends on context.** A natural next step would be to give each future a
value and add them up. The draft rejects the step, and "the reason is not that we
lack the information": a development considered on its own has no fixed value to
be found. The example is a store of information. Whether it matters depends on
what can read it, what actions it can affect, what resources are at hand and what
those actions go on to make possible. It can be vital in one setting and idle in
another. A stored resource may make recovery possible in one environment and do
nothing in another; an organism's survival may keep much open in one setting and
block a more generative successor in another; a restriction can protect in one
context and stifle in another. The context includes developments and valuers that
do not yet exist. So prospective value belongs to the joint continuation and
changes as the rest of the field changes. The context is physical, not an
observer's: "relational does not mean subjective".

The measure has the same shape. In the count of the whole field's futures, what
any part adds is conditional on the rest: the part's own branching minus whatever
the rest already carries (Propositions A.7.2 and A.7.6 of the formal appendix). A
record that duplicates something already in the field adds nothing; the same
record where nothing else carries it can add a great deal. The draft adds a note
that this resembles contextuality in quantum theory (Budroni et al. 2022) and
marks the resemblance as conceptual, with no theorem carried over.

**The identification.** The draft then says plainly what the earlier steps do not
give. Context shows that the comparison cannot begin with fixed values for parts
of the field. It does not show which property of the joint continuation carries
value; "another relational property, such as some measure of causal dependence,
would be just as contextual". The thesis chooses effective breadth. Given that
choice, physically distinguishable futures are counted alike and weighted by how
likely they are, and with a requirement on how counts combine by stages, those
leave one measure, lushness (Faddeev's characterization of Shannon entropy;
[step 5](05-measure.md)). Two commitments are substantive and the draft says so:
the identification itself and the combination requirement. It matters that the
measure is entropy and not an average, because giving every future the same value
and weighting by probability would give the same total for every distribution and
rank nothing.

The v4.2 chapter then states where the argument stops: the identification can be
wrong, some differences between futures might matter to value without showing up
in how open the whole field is, and the thesis would then miss them. The draft
does not claim to rule this out by argument, only that the thesis makes definite
predictions that later chapters test.

#### 2.6 Why thermal noise does not win

There is an obvious objection to "more is more", and the chapter on who counts
invited it (v4.3 Ch. 9: The central thesis (d9) §9.5). If every physical system counts,
the jostling of molecules counts, and nothing has more ways to go on than a hot
gas. Does the thesis say the best thing to do with a seed is to burn it?

The d9 answer rests on [step 6](06-baseline.md). The thermal baseline is in both
options under the same law, and what tells them apart is what each does over and
above it, and for how long. A fire adds a great deal, briefly, and where nothing
is built with it has bought a head start and left ash. A seed that is planted
starts a lineage that goes on turning sunlight into structure, and structure into
more structure, for as long as there is room. The thesis ranks by volume, and
life is the exemplar of structure that outlasts and outgrows a blaze
([step 7](07-phenomenon.md)). The chapter adds: "The comparison still has to be
made in each case, and nothing guarantees how it comes out." On this reading the
measure rises with the things we already call flourishing, and the thesis says
this is no coincidence: flourishing is what structure that builds structure looks
like to the things that are part of it.

Two limits on this section come from the review record. The handoff flags that
the heading "Why noise does not win" promises more than is established
(`manuscript (HANDOFF)`, Ch. 9). And Astra's review, and the
handoff's list of what the manuscript must not say, require that "burning buys an
offset, never a rate" is conditional: the offset theorem applies when the
alternatives eventually enter the same recurrent class of the same finite law, and
a destructive event can change which regime is reached. Whether bare fluctuation
can beat a structure that keeps making new structure was the open question of
the d9 draft. The author now regards the objection from heat as answered (21 December 2026),
and a measurement is what is left ([The furnace and the forest](../web/tension/furnace-and-forest.md)).

#### 2.7 Neutrality, and the objection to it

The machine in Seoul had a number for every position. That number is what a
catalogue of goods looks like when one exists. Given it, breadth is beside the
point: a single narrow path to a win is better than a wide field of losses. The
thesis claims that the world is unlike the game in this respect: there is no
number, and without it nothing but the profile separates two options. The d9 text
calls this neutrality and says it is "the step the whole thesis turns on, and so it is the one to examine hardest" (v4.3 Ch. 9: The central thesis (d9) §9.6).

The objection: surely some futures are worse than others even at equal breadth.
A world with many ways of going badly is not as good as one with fewer ways of
going well. If so, lushness is at best part of the story, and some weighting by
kind must be added.

Three replies are given.

1. **The weighting has to come from somewhere, and the foundations do not supply
   it.** Whoever adds a catalogue takes on the task of defending one list against
   all the others, and inherits the difficulty of the wild rice: the items on any
   list change their worth as the world changes around them. (The Version C
   chapter states the same ground as context: if no development has a fixed value
   apart from its context, no kind of future can be weighted before the whole
   field is counted. It adds that uncertainty alone would not give neutrality,
   because not knowing which goods will arise is compatible with their having
   fixed values that are merely unknown, 07 THE CENTRAL THESIS c2 §7.3.)
2. **A catalogue is less secure than it looks.** In the fourth game Lee Sedol
   played his seventy-eighth move, which the machine had not foreseen; for
   several moves afterwards its own estimate still said it was comfortably ahead,
   and only later did the estimate collapse (Ormerod 2016). The strongest
   evaluator ever built, in a closed game with one fixed goal, was confidently
   wrong about which futures were good. The chapter's reference list marks both
   the second-hand account of the machine's estimate and the names given to move
   78 as "to verify".
3. **A prediction, where the thesis can be checked.** The futures people are most
   sure are bad, full of injury, coercion, deceit and despair, are not wide
   futures that happen to be unpleasant. They are narrow. Harm closes things. If
   that is right, cases that seem to call for a catalogue will turn out one at a
   time to be cases the profile already ranks correctly, and chapters 10 and 11
   go through them. If there are secure cases of wide and terrible futures that
   the profile prefers, neutrality fails and a weighting is needed.

The chapter ends the section: neutrality is "argued and not assumed", and it is
the place where a careful reader should push. The handoff flags the summary line
"The futures that people are sure are bad turn out to be narrow ones" as
something whose sign must be computed and not read off a word
(v4.3 Handoff (12 Nov 2026), Ch. 9).

#### 2.8 Four misreadings, and what the thesis implies

Section 9.7 rules out four misreadings (v4.3 Ch. 9: The central thesis (d9) §9.7).

- **Not a rule for deciding.** It says which of two options keeps more value
  within reach, a fact about the options fixed by physics. It does not say how a
  person or machine with a partial view should act, and no one has the whole view.
  The next volume takes that up.
- **Not a licence.** Anyone who claims to be widening the future can be asked
  whose; the thesis answers only for the whole field. Options kept for oneself at
  a larger cost to everything else are a loss by its own standard. The machine in
  Seoul played to narrow its opponent's choices, which is exactly the kind of
  gain the thesis does not count.
- **Not a promise that organization wins.** Whether a structure opens more than
  the disorder around it is answered by its profile, and plenty of structures do
  not. The thesis says how to compare, not how the comparison comes out.
- **Not the claim that "more things, or more people, are better".** Lushness counts what can
  follow, and a crowded world can be a narrow one.

The v4.2 chapter lists further things the thesis is not and a longer list of what
it implies, "stated here once" (`08_THE_CENTRAL_THESIS_r4.md` §8.4 and §8.5).
These are hard consequences of the v4.2 wording; the Version C chapter keeps most
of them (07 THE CENTRAL THESIS c2 §7.5). The v4.3 Chapter 9 draft does not
repeat them. As the v4.2 chapter states them:

- Different continuations can have equal prospective value. If two options leave
  the whole field equally open at every horizon, the thesis counts them equal,
  however different their structures. The chapter calls this what the thesis
  predicts and adds that "a challenge must show that they differ in value, on
  grounds that do not quietly assume a rival account". (Superseded on ties: on
  15 December 2026 the author ruled that an exact tie gives no verdict; see
  section 4.)
- Transfers between valuers can count as equal: one valuer gains what another
  loses while the complete joint continuations have equal lushness. Whether such a
  pair can be built is open. The draft names the objection from the separateness
  of persons (Rawls 1971; Nozick 1974) and says it stays hard.
- Numerical identity may not be what matters. The teleporter case (Parfit 1984)
  challenges the weight given to identity within one life; the draft says it does
  not settle whether distribution between lives matters.
- Tradeoffs are real: a local loss can be outweighed by gains elsewhere.
- A ranking does not by itself give authority to act. The agent's errors, the
  choices it overrides and the corrections it cuts off are consequences and count;
  its uncertainty adds no branching to the field. The v4.1 Chapter 10 r5 draft
  argued this in four points: the compensating gain is the least knowable part;
  imposition is itself a consequence; imposition cuts the record that would show
  the error; errors are not symmetric. It says the argument does not show that
  the burden always outweighs the projected gain
  (`manuscript (10_THE_CENTRAL_THESIS_r5)`, drafting
  note r5).
- A hard case of ends and means is allowed: if terrible means leave the whole
  field wider, with every consequence counted, the thesis ranks that option
  better. The means are part of the same continuation, and the ranking appoints no
  one to carry it out.
- Special protection, not special standing: the irreversible loss of a particular
  person, whose full physical state nothing now records, widens the margin an
  agent must clear, so the result behaves like a right without giving anyone extra
  weight in the comparison.
- Under determinism there is nothing to compare, and realized value is common to
  every option. Endings are judged by what they close and open, even deaths.

#### 2.9 How the thesis could fail, and what stands either way

The Chapter 12 draft gives three ways to fail (v4.3 Ch. 12: Proof and falsification (d2)
§12.2). A step may not follow: four steps carry the most weight (that caring
about one's own ends extends to caring that caring as such can continue;
universal admission; composition by stages as the rule for the count; and
neutrality). The foundations may demand more: if caring that caring can
continue requires a distinction among futures that lushness cannot make, the
thesis is too thin by its own lights. Or the verdicts may be wrong. A case that
counts against the thesis must meet five requirements: the two options are ways
of going on from one present under the same laws; each is described faithfully,
at a resolution physics supports, over everything affected and everything that
follows; lushness ranks them one way or ties them; independent grounds rank them
the other way, and the grounds must be more than the fact that the verdict is
unwelcome; and the result survives small changes to the case.

The v4.2 chapter lists five places to look (a contrary verdict in a well-understood
case; a value-bearing difference lost in compression; unproductive activity
defeating generative organization; constraint or domination ranking higher;
suffering without whole-field contraction) and three grades of objection:
lushness loses structural distinctions (accepted), some lost distinctions matter
to experienced goods or local outcomes (accepted), and only the third counts
against the thesis, that a lost distinction establishes a different total value
where the whole-field comparison ties or reverses, on grounds independent of the
measure (`08_THE_CENTRAL_THESIS_r4.md` §8.6).

*v4.2b, 29 to 31 October 2026 (compiler).* The v4.2b chapter 8 r8 keeps the five places and the three grades under "8.6 What failure would look like" (earlier record `08_THE_CENTRAL_THESIS_r8.md`). It adds these:

- **A burden of proof for the objector.** The grounds for a value difference "need not be a complete rival theory of value": one can show that a measure of health misses an illness without a full theory of health. The program "will try to refute any such case" and predicts that it succeeds: "If one survives, the thesis gives way." The reconciliation log files this under batch 5, as the author's direction (earlier record `V42B_RECONCILIATION_LOG.md`).
- **Suffering, the fifth place, with an obstruction.** Suffering whose response is blocked "is still a flow of consequence, held back by something physical". While the obstruction holds, its effects on lushness can be damped or fall below the resolution of the comparison. The obstruction can lie in the sufferer's own model of its future, as in major depressive disorder (the draft's example). The comparison must hold the physical conditions fixed.
- **No relabelling.** "It is permitted to revise a model or a judgement. It is not permitted to make the thesis true by relabelling the case." A model or calculation fault counts against that construction, and a conflict that survives faithful comparison and independent examination counts against the thesis.
- **Three kinds of pressure and three kinds of evidential claim.** Pressure falls on lushness or the model, on the argument, or on the correspondence. The evidential claims are representability, differentiation and model demonstration; "none establishes the others".
- **Four questions.** Access, persistence and building, scope, and sufficiency, each with the place where the thesis could fail. For persistence and building the failure is "Built structure that never repays its cost, or that lasts only by blocking something that would open more". This ties the failure list to steps 7 and 9.

By the 1 November 2026 draft these sections had been moved into their own chapter, "How the thesis could fail" (earlier record `09_HOW_THE_THESIS_COULD_FAIL_r1.md`). Its drafting note says that sections 8.6 and 8.7 of chapter 8 r8 "become chapter 9", at the author's direction (the note's words). Its summary calls the chapter "the one full statement of how the thesis can fail, and of how it is tested". It adds a section on equal value across different structures, which says that equal lushness across different structures "is what an account should predict if no structure has a fixed value apart from its context", and gives three possibilities behind an equal count. Only the third counts against the thesis: "The structures stay distinct, the count ties or misranks them, and independent grounds establish a difference in total prospective value." It also says an equivalence guarantees a tie at every horizon, and that "Equal lushness does not require an equivalence": two different distributions of equal entropy, repeated independently, tie at every horizon, so such a tie is a test case for a finer faithful level. It lists seven planned compression pairs (Moore's two worlds, two inert records, the accepted and the coerced constraint, the benevolent controller, a loss that does not narrow, agony without further consequence, and matched budgets).

*What the chapter does not claim.* The v4.2b chapter 8 r8 ends with a list of non-claims (§8.8), and the 1 November draft keeps part of it in the failure chapter (§9.6). The main items: that the thesis follows from physics, "It is a claim of sufficiency, argued and tested"; that "lushness is prospective value. That stronger claim is left open"; that "good" means high lushness; that the thesis is proved; that judgements are infallible or can veto it ("They are evidence"); that the thesis "can simply declare a contrary judgement mistaken"; that lushness records every physical difference; that more noise, activity or survival is always better; that the predicted correspondence has been confirmed; that "an equal-lushness counterexample cannot exist" ("The program predicts that one will be very hard to build, and accepts it if one is"); that a part's gain is the whole field's gain; that a ranking gives anyone authority to act; and that "exploratory results test the thesis".

The draft also says what survives if the thesis falls (v4.3 Ch. 12: Proof and falsification (d2)
§12.3). Value not yet realized would still lie in what can follow. Omega would
still be the object that holds it. Lushness would still measure the breadth of
what can follow, and would still be the one count that meets its requirements.
What would go is the claim about direction. A failure of neutrality would mean
futures have to be weighted by kind after all, and the work would be to find and
justify the weighting, on the same object and with the same measure.

### 3. Objections and replies

As the sources give them; none is added here.

**Astra, 11 November 2026: the footing as first written is false.** The d1 draft
said "Change the tree, and the profile changes with it", and that two trees could
share a profile only by an exact symmetry. Astra's review answered with the two
lotteries of section 2.2: both have entropy exactly 1.5 bits, their branch
probabilities differ, and no permutation turns one into the other. "Exact profile
ties do not require physical symmetry." The review adds that this "does not
establish that the tied processes differ ethically", only that the mathematics
cannot guarantee that every ethically relevant structural difference changes
lushness, and that "Chapter 9's thesis can still be stated strongly". The reply in
d9 (the position statement records Astra's review as "Accepted as a focused repair", §2b): split the footing, put the substrate
argument as the core, and make sensitivity a practical second part that holds
outside exactly tuned ties because holding a tie needs exact control of a
chaotic substrate.

**Is lushness a detector, or an ordering?** In the chat of 10 November UTC the
assistant separated two claims: "any change in value shows up as some change in
lushness" (a detector, which it thought very likely true) and "more lushness
means more value kept" (an ordering, which it doubted). It said the author's
baseline argument could turn the detector into an ordering only if the difference
between options is above-baseline structure and not extra dissipation
(`chat, 2026-10-10`,
A1723 and A1725). That is the direction argument that d9 builds in §9.5 (see
section 2.6). The assistant's own earlier assessment that sufficiency was "well
under one in ten" is an LLM's estimate, not a result.

**Equal lushness, different value (the hard case).** The Chapter 12 draft's
strongest case against the thesis is agony that changes nothing: two options in
which a creature is or is not in severe pain while nothing that follows differs.
Lushness ties them, and almost everyone judges the first worse (§12.5). The draft
gives four replies and says they "do not add up to a refutation": the measure is
right about what it measures, and the two options remain physically different; the
construction needs exact isolation of the pain from every one of its effects,
which the world does not supply; the whole view finds a structure (a false
signal, a trigger and an obstruction) that the judgement of "worse" responds to;
and this changes the comparison without settling the original pair, for which the
thesis ranks the options equal. So the case "stands as a test". Someone who holds
that agony is bad in itself, apart from what it reports, causes or leads to,
places a weight that the two foundations do not supply, and the draft calls that a
disagreement in philosophy that mathematics cannot decide. The same chapter treats
Moore's unseen world as the same test with the sign reversed.

**The separateness of persons.** See section 2.8. The v4.2 and Version C chapters
state it and keep it open.

**Neutrality.** Section 2.7 gives the objection and the three replies.

**Burn the seed.** Section 2.6.

**Is the thesis proved?** No draft says so. The d9 status table says "Argued, not
proved". The Chapter 12 draft puts the thesis in the "Argued" row (and its
correspondence claims in "Argued as correspondence") and says it is "an argument
and not a theorem" (§12.1). The handoff's list of what the manuscript must not
say includes "That surviving objections so far is strong evidence for the thesis".

### 4. Where the versions differ

| Version | Date | What the thesis says | What changed |
|---|---|---|---|
| v4.1 Ch. 10 r3 to r5, v4.2 Ch. 8 r4 (10 THE CENTRAL THESIS r3, `r5.md`, `08_THE_CENTRAL_THESIS_r4.md`) | 24 to 28 Oct 2026 | An identification: expansion of whole-field lushness from an admissible present is expansion of accessible value. Equal lushness is equal prospective value. | No footing and proposal split. Rebuilt around contextuality after review (r2 to r4); "a ranking is not a licence" argued (r5). The v4.2 TL;DR was rewritten on 28 October, in the drafting note's words at the "author's request for more courage". |
| v4.2b Ch. 8 r8 and Appendix F (earlier record `V42B_ORIENTATION_NOTE.md`; earlier record `F_GLOSSARY_r1.md`) | 29 to 31 Oct 2026 | Sufficiency: "widening the futures open to the whole field keeps more value accessible, and narrowing them keeps less, so that lushness is enough to compare options. It is not a definition, and it can be false" (glossary). Identity with prospective value left open. Contextuality grounds neutrality but does not force it; neutrality is part of what the thesis claims and tests. The log lists "Sufficiency (revised in v4.2b)" among the governing rulings | The orientation note puts sufficiency in as a v4.2b revision of v4.2a's wording on 29 October, so Version C's "sufficiency" is not new in November. The log records that the thesis box was reworded so that an arrangement counts "only through what it does to the futures: which it opens or closes, and how likely each becomes" (batch 8) |
| Version C Ch. 7 (07 THE CENTRAL THESIS c2) | early Nov 2026 | Sufficiency: lushness is enough to compare options from one present; identity (lushness is value) left open and distinguished formally. | Presupposition audit of 2 Nov: direction from caring that caring can continue, neutrality as the absence of a catalogue. |
| v4.3 Ch. 9 d1 (09 THE CENTRAL THESIS d1) | 10 Nov 2026 | Footing: a change in value shows in the profile, with the only natural tie an exact symmetry. "The proposal": more lushness keeps more value; neutrality "the step most likely to be wrong". | First draft after the author's "footing" and "strong version" rulings (section 5). |
| d2 to d7 | 10 to 12 Nov | Same claims; the word "proposal" removed after the ruling "Don't caveat it as a proposal"; headings renamed; "the weakest step" becomes "carries the thesis" and then a plainer heading. | Confidence of voice; no change to the argument. |
| d8, d9 (v4.3 Ch. 9: The central thesis (d9)) | 12 Nov 2026 | Footing: substrate argument, plus sensitivity outside exactly tuned ties; thesis "over everything that follows". | Astra's repair applied: the tie example, fragility, exact control of the substrate; a prediction about meaningful differences added. |

**Which version the later drafts and the author's rulings settle on.** The rulings
record the thesis as stated "with confidence", and the footing as the substrate
argument with sensitivity outside exactly tuned ties as a practical second part
(position statement §2a and §2b). The framework does not say the thesis is proved.

**What is open.**

- **Whether the footing includes the measure.** The position statement lists
  "Not ruled" for the footing on 11 November, says d1 took it to include the
  measure, and asks the author to confirm; the handoff's table of terms words the
  footing without the measure ("Value still at stake can change only where what
  can follow changes"), and the idea page words it with the measure
  (v4.3 Position statement (r5) §2a, §4 item 1; v4.3 Handoff (12 Nov 2026) §15). The page
  [The thesis, first reading: the footing](../web/claim/thesis-footing.md) holds
  this question.
- **A weaker directional claim between the footing and the proposal.** The
  handoff raises whether 9.2 and 12.3 should name one (§12 item 4; §6, Ch. 9).
  Not answered.
- **"Identification" against "isn't value in itself".** Position §4 item 2 reads
  the two together as "the ordering is identified, the quantities are not".
- **Tie as equal value, or as silence.** The v4.2 and Version C chapters count
  equal lushness as equal prospective value. The v4.3 Chapter 12 draft says "A tie
  by itself is silence" in §12.4 and "ranks the options equal" for the hard case
  in §12.5. The assistant asked on 10 November which was meant (A1744 item 2); the
  author's reply did not address it directly. On 12 December 2026 the author
  answered (`chat, 2026-12-12`, D4). The default:
  "A tie should say nothing by default to be safe I think." The author's view:
  "But my gut is that its equal. It should be for this to work." So the safe
  reading was that a tie says nothing, while the author's view was that it should
  mean equal value. **Settled on 15 December 2026:** asked which it is, the author
  answered "No verdict" (`chat, 2026-12-15`,
  J1). See [the thesis](https://omegacosmology.fyi/web/claim/thesis-proposal.html#does-a-tie-mean-equal-value).
- **Sufficiency against order.** The Version C wording ("sufficient") is not in
  d9; d9 states an order and leaves open whether lushness is value.
- **The source of direction.** d9 argues it from caring that caring can continue
  (§9.4) and from the baseline (§9.5). Which carries more weight is not ruled.

### 5. The author's words on this step

Every quotation below is a user turn or a quoted ruling, dated, and listed in
quotation register. Export headings are UTC, so a date can fall a day
before the author's local date; the position statement files some of these turns
under the next day.

**3 January 2026 (UTC; ChatGPT export, U015).** The earliest form: more futures
as more value potential.

> "a diverse set of futures is more branchial volume in possibility space and therefore contains more value potential."

**16 October 2026 (standing rulings [94, 95, 32]).** The thesis as a mapping,
to be shown case by case.

> "what we consider to be good or ethical maps to expansion of breadth and harms it's contraction. That remains the thesis and needs to be proved one at a time using omega."

**23 October 2026 (standing rulings [94, 95, 32]).**

> "I know its an identification, but we have to demonstrate it by correspondence."

**October 2026 (standing rulings [91, 56]).** Lushness and value.

> "I agree lushness isn't value in itself. It's something how much possible value there is in a given continuation structure."

**24 October 2026 (UTC; ChatGPT export, U365).** Where value lies.

> "It's not just it may be impossible to predict where value lies, it's that value is relative to the rest of the field."

**28 October 2026 (UTC; ChatGPT export, U650).** The wager, in the author's word
at the time.

> "the actual wager is that lushness will sort them according to our intuitions."

**Undated (standing rulings [24], the name).**

> "Central thesis", not conjecture or wager.

**1 November 2026 (UTC; ChatGPT export, U093 and U108).**

> "Value isn't predefined and is relational/situational. Any particular consequences value is uncertain so maximizing possible substrate is maximizing possible value."

> "It doesn't preserve every relevant difference. That lives in omega. It says that the consequence of that difference manifests itself in lushness."

**2 November 2026 (UTC; export U1714).** On suffering and signal.

> "Suffering that doesn't affect lushness is a false signal, and whatever is triggering it is the actual object of moral interest, not the signal it produces"

**10 November 2026 (UTC; export U1724).**

> "The argument is that it's the smallest projection capable of reflecting changes in valuation hence as a comparative tool. It isn't value itself"

**10 November 2026 (UTC; export U1745).** The two strengths, and ties.

> "I'm arguing the strong one on the basis of the substrate + neutrality/uncertainty arguments. The weaker reading is the safe fallback that is easier to establish, but we propose the stronger reading as a matter of further consideration for the reader."

> "It's difficult to conceive of a setup outside the mirror universe assuming full symmetry that can have equal lushness profiles."

> "Lushness shouldn't be thought of as a single section. It applies at all horizons and should be considered at all horizons."

> "Although I do suspect that the "volume" of the lushness profile says something more about the differences between universes. And as usual, more is more."

**10 November 2026 (UTC; export U1747).** The footing.

> "Fallback might be the wrong term. It's the solid footing of the argument, we propose the stronger interpretation and welcome the reader their objections."

**10 November 2026 (UTC; export U1813; the position statement records it among
the rulings of 11 November).**

> "Don't caveat it as a proposal. We already say it's the thesis. Confidence"

**11 November 2026 (UTC; export U1865; the position statement files it under 12
November).** Ties and chaos.

> "Exact ties aren't something we expect the more complex omega becomes. I think it's something that can be achieved in principle (likely needing excisive control of the substrate), but it's not something that we expect in practice, especially especially for chaotic systems. Maybe chaos allows us to make the strong narrow claim that covers anything real."

> "A lot of the constructed counterexamples seem weak to chaos and complexity, which the universe is both."

**11 November 2026 (UTC; export U1869).**

> "Any meaningful structural discrepancy I anticipate to show up in lushness meaningfully. A true counterexample might be hard to produce in practice could be the objection, but that's evidence in and of itself."

> "We aren't looking for more easily defensible, we are looking for closer to the true principle."

**11 November 2026 (UTC; export U1888).** Testability, and weak and strong forms.

> "The claim is hard to test. That it doesn't fail naively is the signal. You're right that needing omniscience to resolve it is a bad defense to hide behind."

> "The weak form of lushness is all gradient ethics needs. The strong form seems like it can be a principle that can be reached for someone smarter than us."

### 6. Open questions

- Is "shows in the lushness profile" part of the footing, or is the footing the
  substrate argument alone? ([The thesis, first reading: the footing](../web/claim/thesis-footing.md))
- Should a weaker directional claim be named between the footing and the proposal?
- How do "identification, demonstrated by correspondence" and "isn't value
  itself" fit, and is the relation between lushness and value one of order only?
  ([The thesis, second reading: the proposal](../web/claim/thesis-proposal.md))
- Does a tie mean equal value or silence? Settled on 15 December 2026: no verdict. See above.
- Can bare fluctuation beat structure that keeps making structure, and what is the
  limit of compounding? The author now regards the objection from heat as answered (21 December 2026; [the answers](../web/tension/furnace-and-forest.md)). What is left is a measurement. ([The furnace and the forest](../web/tension/furnace-and-forest.md),
  [The activity confound and sufficiency](../web/tension/activity-confound-and-sufficiency.md))
- Is it true that the futures people are surest are bad are narrow ones, case by
  case? ([Proof, falsification, and open challenges](../web/concept/proof-and-falsification.md))
- Does a plurality keep more open than a monoculture? In small models it depends on
  whether work can be refused. When people can refuse, the best plan gives up part of
  the last word (106 bits); when work is compelled, central command wins (112 bits).
  ([Plurality probably keeps more open than monoculture](../web/claim/plurality-over-monoculture.md),
  [how much one authority can keep](../web/result/2026-12-25-how-much-one-authority-can-keep.md),
  [when refusal is impossible](../web/result/2026-12-26-when-refusal-is-impossible.md))

### 7. Related entries in the web of ideas

- [The thesis, first reading: the footing](../web/claim/thesis-footing.md)
- [The thesis, second reading: the proposal](../web/claim/thesis-proposal.md)
- [The substrate argument](../web/claim/substrate-argument.md)
- [Caring that caring can continue](../web/claim/caring-that-caring-can-continue.md)
- [Universal admission](../web/claim/universal-admission.md)
- [Structure rises above the baseline, and life is the existence proof](../web/claim/structure-rises-above-the-baseline.md)
- [Value uncertainty principle (and veil of consequence)](../web/concept/value-uncertainty-principle.md)
- [Lushness consequentialism](../web/concept/lushness-consequentialism.md)
- [The lushness profile, and volume](../web/concept/lushness-profile.md)
- [Omega](../web/concept/omega.md)
- [Proof, falsification, and open challenges](../web/concept/proof-and-falsification.md)
- [The thermal baseline](../web/concept/thermal-baseline.md)
- [Rawls](../web/outside/rawls.md), [Sen](../web/outside/sen.md), [Kreps](../web/outside/kreps.md)

Neighbouring steps: [7, the phenomenon](07-phenomenon.md) and
[9, the cost](09-cost.md).
