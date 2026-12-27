# Step 5. Measure

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/argument/05-measure.html)

> Lushness is the shape and volume of the tree of what can follow: its effective width at every horizon. It is a profile, never one number. It compares options; it does not explain them, and it is not value itself.

*This is the v4.3 form of the step (November 2026), kept as a record. For the current draft, see [Chapter 6](../argument-v52/06-lushness.md).*

Step 5 says what is counted when options are compared: the effective number of distinguishable histories that can follow a present, taken at every horizon, so that the thing compared is a profile and not one number. The count is unique given four requirements, it adds no view of what is good, and it says how much can follow, not why. This page compiles the fullest treatment found across the drafts and chats, in December 2026. The compilation is LLM-written. The argument itself
comes from the v4.3 chapters 5 and 6 (the writing lead's drafts, also
LLM-written) and from the v4.2 chapters they replaced. The author's own words
appear only where quoted, dated and marked. The step before it is
[Object](04-object.md); the step after it is [Baseline](06-baseline.md).

### 1. The step

As [the idea](../idea.md) states it:

> **5. Measure.** Lushness is the shape and volume of the tree of what can
> follow: its effective width at every horizon. It is a profile, never one
> number. It compares options; it does not explain them, and it is not value
> itself.

Two chapters carry this step. Chapter 5 of v4.3, "Counting without caring",
defines the count at one horizon and shows that, given the four requirements, no other count will do.
Chapter 6, "Every horizon", reads the count across all horizons and says how
two options are ranked. Where v4.2 said more than v4.3, the page says so.

### 2. The argument in full

#### 2.1 What has to be settled before anything is counted

Source: `manuscript (05_COUNTING_WITHOUT_CARING_d5)` §5.1, with
`manuscript (05_COUNTING_FUTURES_r5)` §5.1, §5.2.

The chapter opens on the board in Seoul, one move before the thirty-seventh in
the 2016 Go match. More than three hundred points were empty and a stone could
legally have gone on almost any of them. A strong player considers a handful.
The machine made this explicit by assigning a probability to every legal move
before it chose (Silver et al. 2016). The position had three hundred legal
continuations and, in effect, a handful. Lushness is the handful, computed
exactly. Chapter 4 asked whether a tree can be counted without deciding what is
good. Chapter 5 answers that it can, and in only one way.

A count of futures needs two things fixed first: which futures are different,
and how their probabilities enter. The v4.2 chapter names these the problem of
**grain** and the problem of **weighting**.

**Grain.** Every count is made at a declared **resolution**. A resolution has a
**grain**, which says which states count as different, and a **cadence**, which
says how often the development is read. It has to be declared, because an
undeclared level of detail could be chosen to give the wanted answer. The v4.2
chapter gives three illustrations of the dependence: economists who rank
freedom by counting options must decide whether two nearly identical options
are one or two; the entropy of a gas depends on which microscopic differences
are counted (Gibbs's paradox, Jaynes 1992); and how often a process is read
changes the count, since a process read often enough shows a new branch at
every small event.

The rule is that **physics decides which distinctions count**. A distinction
counts only if a physical record of it can form, or if it changes what later
records show. The sources call such a distinction **faithful**. Relabelling
histories, splitting one history into two copies, and inserting a checkpoint at
which nothing changes draw no distinction at all. The same applies to time: a
timing difference that no record can register does not count, so no process
wins merely by being read more often (v4.2 §5.2).

**Weighting.** Counting the distinct futures is the obvious next step, and it
is how freedom of choice has been ranked (Pattanaik and Xu 1990 showed that
three plausible axioms force a ranking by the number of options). For futures
it fails. Take a present with a million distinct futures, one with probability
99.9 per cent and the rest sharing the remaining 0.1 per cent. A raw count says
a million. Anyone asked what will happen says: that one. Physics supplies the
likelihoods as well as the possibilities, and a count that ignores them
discards half of what physics gives.

So the raw material is fixed. A present, a resolution and a horizon give a set
of histories with a probability on each, which v4.2 calls the **continuation
structure**, and a count may use nothing else. Two continuation structures
whose histories can be matched one to one with equal probabilities give the
same count, whatever the histories are called, and adding a history that cannot
happen changes nothing (v4.2 §5.2, Definition A.1.1, Proposition A.1.2).

#### 2.2 Lushness defined

Source: v4.3 ch. 5 §5.2; v4.2 ch. 5 §5.3.

For a present $x$, a declared resolution and a horizon of $n$ steps, the log
lushness is the entropy of the histories that can follow,

$$\ell_n(x)=H(X_1,\dots,X_n\mid X_0=x),$$

and the **lushness** is $L_n(x)=2^{\ell_n(x)}$: the effective number of
distinguishable histories. The entropy is Shannon's (1948),

$$H(p)=-\sum_i p_i\log_2 p_i .$$

In words: take each outcome's probability, multiply it by its own logarithm,
add the results and change the sign. The answer is in bits. A fair coin has one
bit, a coin that always lands heads has none, and eight equally likely outcomes
have three bits, because three yes-or-no questions settle which one occurred.
Raising two to the entropy turns bits back into a count:

$$L=2^{H(p)} .$$

This equals the actual number of outcomes when they are equally likely and
falls toward one as a single outcome comes to dominate. The quantity is
standard and has been found more than once. Speech recognition calls it
**perplexity** (Jelinek et al. 1977). Ecology calls it the **effective number
of species**, the Hill number of order one (Hill 1973; Jost 2006). The
framework applies it to the histories that can follow from a present.

The worked values: four equally likely futures give 4. The same four with
probabilities of 97, 1, 1 and 1 per cent give 1.18, which is 0.24 bits. The
million futures of the last section, one of them nearly certain, give 1.02.
(v4.2 adds 90, 5 and 5 per cent, which gives 1.48.) A position like the one in
Seoul has a lushness for its next move much nearer the handful than the three
hundred.

Two notes from v4.2 prevent misreading. First, lushness is not the entropy of
heat. Thermodynamic entropy counts the microscopic arrangements consistent with
a system's state at one moment; lushness counts the histories a present can
lead to over time, at a declared resolution, weighted by probability. The two
need not move together. Second, language modelling reports perplexity per
token. The counterpart here is per step, two raised to the *rate* of section
2.10, and is never called lushness: one fair binary choice at each of 100 steps
has a per-step perplexity of 2 and a lushness of $2^{100}$ (v4.2 §5.3, "other
names, and one usage to avoid"). The same note records that log lushness is the
path entropy of the futures, also called causal path entropy (Wissner-Gross and
Freer 2013).

#### 2.3 One count meets four requirements

Source: v4.3 ch. 5 §5.3; v4.2 ch. 5 §5.3; `manuscript (A_FORMAL_CORE_c1)`
Theorem A.2.3.

Exactly one count of futures meets four requirements, and this is a theorem.
Each requirement is there to keep a preference among futures out of the count.

1. **Only the histories and their probabilities.** Renaming the futures changes
   nothing and a future that cannot happen adds nothing. No label carries
   weight.
2. **Continuity.** A small change in the probabilities makes a small change in
   the count. The laws are known to finite precision, and a count that jumped
   under an undetectable change would let the undetectable decide verdicts.
3. **Composition by stages.** Divide the future at any intermediate stage. The
   log count of the whole equals the log count of the branches at that stage,
   plus the average log count within the branches, each weighted by the
   probability of reaching it:
   $$\log_2 L(\text{whole})=\log_2 L(\text{branches})+\sum_i q_i\log_2 L(\text{within branch } i).$$
4. **Plain counting.** $k$ equally likely futures count as $k$.

**Theorem (uniqueness of the count).** A measure that satisfies the four
requirements is $2^{H(p)}$, and no other measure satisfies them. The result is
Faddeev's (1956) sharpening of Shannon's characterization of entropy. In the
appendix, the four requirements map one for one onto Faddeev's premises:
symmetry, continuity, grouping and normalization. The converse is the chain
rule.

The first, second and fourth requirements ask very little. The first says only
the physics is counted, the second is forced by measurement, and the fourth is
what "a number of futures" means. **The third is where the commitment lies.**
Other rules of composition are coherent, and choosing this one is a decision
the framework makes and defends. The defence has two parts in v4.3: grouping
histories at an intermediate stage is bookkeeping, and bookkeeping should not
change how much follows (two equally likely branches each followed by four
equally likely continuations are eight futures whether counted whole or as two
times four); and weighting a branch by anything other than its probability
would let something besides the physics into the count. The appendix and v4.2
add a third reason: stage-by-stage assessment, as the decision recursion of
the v4.2 appendix's section on the decision recursion needs, takes this form.

A later result sharpens the first part. A count of a fixed order is also
consistent when histories are grouped. What selects order one is that stages
combine by the plain chances of the branches. Order one is also the only order
in which a branch keeps its share of the count whatever is recorded later
([the present surface and the count](../web/result/2026-12-26-the-present-surface-and-the-count.md)).
An independent deadline can select another order, for a cost
([which order measures lushness?](../web/result/2026-12-26-which-order-measures-lushness.md)).

**The rivals fail the third requirement or the first.**

- The **Renyi entropies** (Renyi 1961) are coherent and additive for
  independent systems, but each composes by stages under its own rule, with
  later stages entering through powers of the probabilities of reaching them,
  so at orders above one likely branches count for more than their share. Take probabilities
  $\tfrac12,\tfrac14,\tfrac14$: a fair first choice followed, on one branch, by
  a second fair choice. Counted by stages that is 1 bit plus one more bit half
  the time, which is 1.5 bits, and Shannon entropy agrees. The Renyi entropy of
  order two gives $-\log_2 0.375=1.415$ bits.
- **Similarity-sensitive measures** (Leinster and Cobbold 2012) treat similar
  futures as partly the same and need a table of similarities. That table is
  not among the histories and their probabilities. It is, in the words of v4.3,
  "a small catalogue of what matters, supplied from outside". The appendix
  argues in two cases. If a similarity has physical consequences (different
  recoveries, capacities or interactions), then at a faithful resolution those
  consequences already appear as different histories with different
  probabilities and the count registers them as far as entropy separates them.
  If it has none, weighting by it adds a separate criterion and measures
  diversity under a chosen geometry, not how many futures the present
  supports. "Physics determines what counts as the same and what counts as
  different. That is the resolution. Probability then determines the effective
  count. There is no third stage at which distinct resolved histories are
  counted as partly the same" (Theorem A.2.3, remarks, the appendix's wording).

So the measure is neutral in a definite and limited sense. Given the
requirements, the formula follows. The requirements themselves are argued for
and not proved, and a reader who rejects the third will want a different count.
(Later results reach the same count from [other premises](https://omegacosmology.fyi/web/concept/lushness.html#why-this-count-and-not-another), without the third.)
The appendix names the remaining commitments: the third requirement, whether
the resolution and horizon are fine and long enough for every consequential
distinction to appear, and the central thesis (steps 8 and following).

#### 2.4 How lushness accumulates

Source: v4.3 ch. 5 §5.4; v4.2 ch. 5 §5.4, §5.5.

In a model with finitely many states the laws can be written as a table $K$,
where $K(x,y)$ is the probability that state $x$ is followed by $y$. The
branching of one step from $x$ is the entropy of row $x$. Write it $g(x)$ and
call it the **step entropy**. The chain rule gives

$$\ell_n(x)=\sum_{t=0}^{n-1}\mathbb{E}_x\bigl[g(X_t)\bigr],\qquad g(x)=-\sum_y K(x,y)\log_2K(x,y)$$

In words: the log lushness over $n$ steps is the step entropy expected at each
step, summed over the steps (Theorem A.2.1). Three consequences are immediate.
Independent processes add, so log lushness adds and lushness multiplies;
coupled processes have the sum less the information their histories share. A
state that cannot change contributes nothing. And a step cannot branch more
than the logarithm of the number of states it can reach, so that ceiling rises
only when more states become reachable (Proposition A.2.4).

v4.2 adds the **branch form**: group the futures by how they stand at some
stage, and then lushness is the effective number of groups times the geometric
mean of the lushness within the groups, each weighted by its probability,

$$L=2^{H(E)}\prod_e L_{\mid e}^{\,P(E=e)} .$$

A worked case: a present has two equally likely first steps, one leading to
eight equally likely continuations and the other to two. There are ten
histories, and the lushness is $2\times\sqrt{8\times2}=8$, or 3 bits: one bit for
the first choice, plus the average of three bits and one bit for what follows.

**Structure, resources and cost enter through the laws and nowhere else.**
Machinery, stores of fuel, records, walls and repairs do not appear in the
formula. They change the table $K$, and through it which states are visited and
how much each step branches. A resource that is spent can narrow what follows,
or can pay for a construction that widens it, and which of these happens is
computed from the laws and never assumed. Nothing multiplies or adjusts the
count afterwards. "This is what it means for the measure to add nothing"
(v4.3 §5.4). v4.2 states the corollary that who implements the law makes no
difference: two arrangements that put the same probabilities on the same
histories have the same lushness, so a difference between consent and
coercion, for instance, can matter to lushness only through a difference in
what can happen (Proposition A.2.5).

**Randomness enters the same way.** The thermal baseline contributes its step
entropy at every step in every option, and the formula counts it with
everything else. A measure that counts everything appears bound to prefer noise
to structure. v4.3 says that objection is owed a full answer and that Part III
gives it; see [Baseline](06-baseline.md) and
[Phenomenon](07-phenomenon.md).

**Accessible and inaccessible possibility** (v4.3 §5.4, v4.2 §5.4). A
transformation adds to lushness only if some route can reach it, since a
probability of zero leaves the table unchanged. A reachable one adds even when
rarely used: from two equally likely futures, a route to a third taken one time
in a hundred adds 0.071 bits (Proposition A.2.7). v4.2 adds that if what
follows its taking has at least as much lushness as what follows without it, it
adds at every probability, because the entropy of a mixture is at least the
average of the entropies mixed; a route that only redirects among futures
already possible can add or subtract.

**Horizon.** v4.2 §5.5 sets out what the later chapter relies on. Lushness is
cumulative, since by the chain rule the count to a later horizon contains all
the branching of every earlier one. A horizon is a truncation, not a discount:
counting to a horizon weights everything before it fully and everything after
it not at all, and no future step is worth less for being later. Where the
field has no end, the sequence of values over successive horizons is the
object.

#### 2.5 Parts and wholes

Source: v4.3 ch. 5 §5.5.

The log lushness of a whole equals the log lushness of a part plus that of the
rest given the part. Split the world into a part $D$ and the rest $E$. The chain
rule gives the whole as the part's plus the rest's given the part's history. The
same quantity is the part's plus the rest's, less the **mutual information**
between their histories (Proposition A.7.2). Two consequences: no part has more
lushness than the whole, and nested or overlapping parts need no rule for
sharing out the total, because the whole is computed from the joint
probabilities, which already contain whatever the parts share. A part and the
whole can rank two options differently, and the difference is one term:

$$\Delta\ell^{\text{whole}}=\Delta\ell^{D}+\Delta\ell^{E\mid D}$$

In words: the change in the whole's log lushness between two options is the
change in the part's, plus the change in the rest's given what the part does
(Proposition A.7.6).

A part can gain while the whole loses. Go is the pure case: each player wants
many good moves for itself and few for its opponent. A part can also lose while
the whole gains, and the chapter gives a toy. A **helper** is a molecule that,
left to itself, hops between two sites with equal probability at every step. A
**recipient** is a particle in a chamber with two positions, each visited with
equal probability. A gate connects that chamber to a second one with four more
positions, and it stays shut unless the helper sits in it. In the first option
the helper wanders, the gate stays shut and the recipient has two positions. In
the second the helper binds in the gate and stays, and the recipient moves among
all six.

| One step, in bits | Helper | Recipient, given the helper | Whole |
|---|---|---|---|
| The helper wanders | 1 | 1 | 2 |
| The helper holds the gate | 0 | $\log_2 6\approx 2.585$ | 2.585 |
| Holding minus wandering | -1 | +1.585 | +0.585 |

The helper's own count says wander, the whole's count says hold the gate, and
both are correct: $+0.585=-1+1.585$. Over a hundred steps the whole gains the
difference between $4^{100}$ and $6^{100}$ effective histories. The measure
finds this without any concept of helping. The sign is not built in: with one
extra position where there were four, the whole would lose 0.415 bits a step.
The example is a toy with a gate that costs nothing to hold. The chapter says a
costed version with the thermal baseline running is computed in Appendix B.

#### 2.6 Shared chance and copies

Source: v4.3 ch. 5 §5.6.

Spreading one accident widely adds nothing to lushness, and neither does the
act of copying. If everything that happens later is fixed by one coin toss, the
entropy of the whole history is the entropy of the coin, one bit, however vast
and visibly different the two histories are: lushness counts how much could
have gone otherwise, and here only one thing could. If a receiver copies a
source, the receiver alone acquires the source's entropy, but the entropy of the
two together is unchanged at the moment of copying, because a faithful copy adds
no new way for things to go. What the copies do afterwards is a separate matter;
later divergence is counted like any other branching. A register that
fluctuates independently and influences nothing does add, because its
fluctuations are ways for things to go. What adds nothing is a redundant record,
one fixed by something already counted. The chapter says these cases return in
the last chapter, where the hardest objection to the thesis is built from them.

#### 2.7 Which level of detail governs

Source: v4.3 ch. 5 §5.7; v4.2 ch. 5 §5.6 to §5.8.

Two options are compared at one declared resolution: the same grain, cadence and
horizon, from the same present. Of two faithful resolutions, one refining the
other, the finer governs (Definition A.6.5). A rule is needed because the same
two options can trade places when the resolution changes. Coarsening a
description can only hide branching and never create it, since the entropy of a
function of a random quantity never exceeds that of the quantity (Proposition
A.6.2), but it can hide more of one option's branching than another's.

The box with a pocket shows it. A box has four chambers and a small pocket
opens off the fourth. One option opens the partitions and seals the pocket, so a
molecule wanders among four chambers. The other closes the partitions and opens
the pocket, so the molecule moves between the fourth chamber and the pocket.
Over ten steps, read chamber by chamber, the first option has 20 bits and the
second has 10. Read only as "box" or "pocket", the first has none and the second
has 10. The chamber reading governs, because which chamber the molecule is in
leaves a record and decides where it can go next.

The finer reading governs because the coarser treats as the same two histories
that physics tells apart. The sources call this a commitment of the framework
and not a theorem of physics, and say that greater detail alone decides
nothing: every added distinction has to be faithful. v4.2 explains why the test
is needed: a finer passive clock adds bits without limit and would hand every
verdict to the busiest process. The coarse verdict is "corrected" and kept on
record, because it says where the pocket option's lead came from.

**Checking a coarse verdict** (v4.2 §5.8, not carried into v4.3 d5 except as
the reference to Proposition A.6.6). Computing the governing description is
often out of reach. A coarse ranking can still be relied on, because refining a
description adds to each option exactly the uncertainty of the new detail given
the old:

$$\ell'=\ell+H(W\mid V,X_0=x),\qquad \Delta'\ \ge\ \Delta-H_b(W\mid V,X_0=x).$$

A coarse lead survives refinement whenever it exceeds the most the extra detail
could add to the option behind. v4.2 turns this into four statuses that every
ranking carries: **certified** (a bound on what the finer level could add to the
trailing option is smaller than the coarse lead), **corrected** (a finer level
shown faithful reverses the ranking, and the finer level decides),
**resolution-dependent** (a finer level reverses the ranking but its
faithfulness is open, so both rankings are reported) and **provisional** (the
ranking holds at the finest level computed and is neither certified nor
corrected). In the box example, add a third option that shuts every door. The
pocket option leads it by 10 bits at the coarse level. The counting bound allows
20 bits of extra detail and so does not certify the lead, but the law gives a
tighter bound: with every door shut the molecule is always in one chamber, so
the extra detail adds nothing to the shut option, and the lead is certified.
v4.2 also reports that in 2,000 random pairs of small laws the counting bound
certified 60 coarse rankings and none reversed at the finer grain (Appendix A,
verification V47). It treats two faithful grains that neither refines the other
by drawing a state distinction whenever either does; that joint grain refines
both and governs both (Corollary A.6.7).

#### 2.8 What lushness leaves out

Source: v4.3 ch. 5 §5.8; v4.2 ch. 5 §5.9.

Lushness says how much can follow and nothing about its shape. It is one number
for each present, resolution and horizon, while Omega is a structure, so
different structures can give the same number. This is the division of labour
announced in [Object](04-object.md): the measure reports that two options differ
and by how much; why they differ, what the futures are like and what an
arrangement is doing to produce them are read from the structure of Omega.

v4.2 names the line between what the count registers and what it leaves out the
**compression boundary**, and gives four kinds of omission. Four equally likely
futures and five futures (one with probability $\tfrac12$ and four with
$\tfrac18$ each) both have 2 bits, and built in two steps they tie at every
horizon. The omissions are: timing and arrangement (one fair choice at the first
step and the same choice at the last tie at the last step and differ before it);
access (machinery, records and repair change which histories occur, and a
multiplier for access "would count the same effect twice, and would break the
uniqueness of the count"); relations between histories (microscopic rearrangements
against large-scale changes of structure with the same probabilities); and where
the branching sits (two options can give the whole the same count while the
branching sits in different parts of it). All of these are in Omega. Whether
ethics needs anything on the far side of the boundary is part of the central
thesis. The count cannot be repaired "by a weight chosen after the result",
because it is the only count that meets the four requirements.

#### 2.9 Every horizon: the profile

Source: `manuscript (06_EVERY_HORIZON_d5)` §6.1.

Every number above was taken at one horizon: one move ahead, ten steps, a
hundred. A position open for one move can be closed in ten, and an option that
looks poor at ten steps can be far ahead at a thousand. Chapter 6 opens with the
seedling that is behind a weed for a season and ahead of it for a century. It
gives Move 37 as a case of two horizons disagreeing: the professionals who would
not have considered the move judged as players do, by what a stone secures in the
fighting around it, while the machine estimated its chance of winning the whole
game (Silver et al. 2016). The two readings were of one move at two distances,
and the longer one was right. The chapter marks its account of why the
professionals would not have played the move as the writer's reading, to be
checked against commentary.

The **lushness profile** of an option is its log lushness at every horizon. The
**comparison profile** of two options from one present is the difference
between their profiles, horizon by horizon:

$$\Delta_n(a:b)=\ell_n^{a}(x)-\ell_n^{b}(x).$$

In words: at each horizon $n$, the comparison profile is the log lushness of
option $a$ less that of option $b$, both taken from the same present $x$. The
comparison profile is the object of every comparison in the manuscript. A
verdict at a stated horizon is its sign at that horizon. An option that is ahead
early and behind late shows as a profile that crosses zero.

(The v4.2 chapter has a single term, "profile", for the comparison. A proposal
of 30 October 2026, `a source file`, asked that
"profile" appear only with its qualifier, that lushness at a horizon be
described as "the tree's width at that height", and that the three quantities,
$L_n$ in effective futures, $\ell_n$ in bits and $\Delta_n$ in bits of log
lushness, be kept apart. v4.3 d5 follows the two-term vocabulary. The proposal
itself changed no chapter file.)

#### 2.10 Rate and offset

Source: v4.3 ch. 6 §6.2; v4.2 ch. 6 §6.2, §6.5; Appendix A §A.3.

Every profile under a fixed finite law is a straight line plus a correction
that dies away. The slope is the **rate** $h$, the long-run growth of log
lushness in bits per step (information theory's entropy rate). The height is
the **offset** $b$, the lasting excess or deficit against what the rate alone
would give; a positive offset is a head start.

$$\ell_n(x)=n\,h(x)+b(x)-\bigl(K^{n}b\bigr)(x)$$

In words: the log lushness at horizon $n$ is the rate times the horizon, plus
the offset, less the part of the offset not yet realized by then (Theorem
A.3.3). The appendix's proof: by the chain rule $\ell_n-nh=\sum_{t<n}K^t(g-h)$;
since $g-h=(I-K)b$, the sum telescopes to $b-K^nb$. The identity needs neither
irreducibility nor aperiodicity; where the development cycles, the unrealized
part oscillates and averages to zero.

The rate comes from where the development settles. A finite process eventually
enters a set of states it cannot leave, a closed class (Kemeny and Snell 1960),
and its rate is the average step entropy of the closed classes it can reach,
weighted by the chance of settling in each (Corollary A.3.4). Everything before
settling goes into the offset. Two presents that settle into the same closed
class have the same rate and differ only in offset (Theorem A.3.5). v4.2 adds a
plain primer on Markov processes and the sentence that a better start "buys a
lasting lead and never a faster rate".

**A stock buys an offset; a supply sets the rate.** An engine has a tank that
holds eight units of fuel. With fuel the engine does one of four equally likely
things at each step and burns a unit; with the tank empty it waits; after every
step a unit arrives with probability 0.3 if there is room. Start it full and
start it empty. Both branch at 1.481 bits a step in the long run (v4.2: the
engine runs 30 per cent of the time, giving $0.3\times2=0.6$ bits, and the
arrival of fuel adds $h_2(0.3)=0.881$ bits). The full tank leads by exactly 16
bits, which is eight units at two bits each, and the lead never grows. A larger
tank on the same supply would buy a larger head start and nothing more.

In a finite world where every state can eventually reach every other, all
options share one closed class and so share a rate. They can differ in rate in
only three ways: if the laws contain more than one closed class (a seed that
sprouts and a seed that rots end in different regions of the same physics); if
what is built lasts indefinitely; or if the set of reachable states keeps
growing. v4.2 spells the second out: construction changes the state, and with
it the dynamics of everything the apparatus acts on, although the native law
does not change; where what is built can break down and be rebuilt within one
communicating class, the starts share the long-run rate. This result sets the
terms for [Phenomenon](07-phenomenon.md).

v4.2 §6.6 adds a distinction that v4.3 d5 does not carry. Two developments can
differ in their **preparation** (the present, under one law: the full and empty
tanks), their **process** (the policy, in one controlled model: act now or build
first) or their **mechanism** (the law: a robust machine and a fragile one).
Only a process comparison is a choice from one present. A preparation
comparison shows what a starting state is worth under one law; a mechanism
comparison "is a contrast between laws, not evidence that one start under a
single law is better than another" (v4.2 §6.6; v4.2 appendix, definition of the three kinds).

#### 2.11 Building costs first

Source: v4.3 ch. 6 §6.3.

A structure that has to be built is behind before it is ahead. When one option
has a higher rate and a lower offset, their profiles cross at the **crossover
horizon**, the deficit divided by the rate advantage:

$$T_\times=-\frac{\Delta b}{\Delta h}$$

In words: the option that starts behind and branches faster draws level when the
horizon reaches its starting deficit divided by its advantage in rate
(Proposition A.3.7, which bounds the error by the offsets not yet realized).

A workshop has 4 tools usable in any of 4 equally likely ways at each step, 2
bits a step. One option acts now and goes on doing that. The other builds first:
at each step it tries to double its tools and succeeds with probability one
half, each attempt a 1-bit branch, and after the fourth success it holds 64
tools and uses them in any of 64 ways, 6 bits a step. Building has a rate
advantage of 4 bits a step and an offset of -40 bits, so the crossover is at 10
steps (v4.2: the expected build takes 8 steps at 1 bit instead of 6).

| Horizon (steps) | Act now (bits) | Build first (bits) | Build minus act |
|---|---|---|---|
| 1 | 2.00 | 1.00 | -1.00 |
| 4 | 8.00 | 4.00 | -4.00 |
| 6 | 12.00 | 7.25 | -4.75 |
| 8 | 16.00 | 13.47 | -2.53 |
| 10 | 20.00 | 22.38 | +2.38 |
| 12 | 24.00 | 32.96 | +8.96 |
| 100 | 200.00 | 560.00 | +360.00 |

Building narrows the future while it lasts and widens it afterwards. A
comparison that stops before step 10 ranks building below acting, and one that
runs past step 10 ranks it above. "The early deficit is the price of building,
stated in bits. It is no evidence against building, and it says what the
universe requires of anything that is to be built." Farmers call the
short-horizon choice eating the seed corn. The vault in Spitsbergen is the same
decision at the scale of a civilization: it was built, cooled and filled for
seven years before anyone asked for a seed back. Where two options eventually
share a rate, the same shape appears with a settling level in place of a
growing lead (see [Cost](09-cost.md)).

#### 2.12 Collapse leads at first

Source: v4.3 ch. 6 §6.4.

A process that is breaking down can lead a sound one at first, because
breakdowns are real branches and the count includes them. Two machines each
start with 16 tools. The sound machine never breaks and uses its tools in any of
16 ways at every step, 4 bits a step indefinitely. The failing machine breaks
with probability 0.1 at each step, in any of 64 distinguishable ways, loses a
tool each time, and stops with none left.

| Horizon (steps) | Sound (bits) | Failing (bits) | Failing minus sound |
|---|---|---|---|
| 1 | 4.0 | 4.7 | +0.7 |
| 10 | 40.0 | 46.3 | +6.3 |
| 100 | 400.0 | 408.9 | +8.9 |
| 150 | 600.0 | 524.8 | -75.2 |
| 500 | 2,000.0 | 569.3 | -1,430.7 |

The failing machine is ahead for 109 steps, by as much as 22.8 bits, then its
losses catch up. Its total approaches a finite limit of 569.3 bits while the
sound machine adds 4 bits at every step without end. "Noisy failure looks like
breadth until its consequences arrive. A penalty for failure would be a
catalogue entering by the back door, and none is needed. Reading the whole
profile is enough." (v4.3 §6.4.) v4.2 gives the same example with a robust and a
fragile machine and notes that a comparison cut off before step 110 ranks the
collapsing machine first.

#### 2.13 Ranking by volume

Source: v4.3 ch. 6 §6.5.

Two options are ranked by **volume**, which is the lushness profile taken whole.
Rate and offset are the rule of thumb for reading it. The chapter's definition:
the volume of an option is its lushness profile taken whole, and the difference
in volume between two options from one present is read from their comparison
profile, most simply as its limit: the difference in total log lushness over
everything that follows.

Volume combines rate and offset with how long each lasts. A regime that ends at
a random time contributes its rate times its expected duration, plus its offset,
less a bounded remainder (Theorem A.4.2). So a higher rate beats a head start if
it persists long enough, and volume says how long is enough: the advantage in
rate, times the expected duration, has to exceed the deficit. The workshop that
builds first is never more than 4.75 bits behind and then gains about 4 bits a
step, so it is ahead in volume if it can expect to run for more than about ten
steps.

When an advantage in rate never ends the rule of thumb is exact:

*Rate first, then offset.* For options $a$ and $b$ from one present, with rate
difference $\Delta h$ and offset difference $\Delta b$: if $\Delta h\neq0$ the
comparison profile grows without bound in the direction of $\Delta h$; if
$\Delta h=0$ it settles to $\Delta b$ (Corollary A.3.9).

This is an established ordering: the overtaking criterion for comparing
programmes of growth that never end (von Weizsacker 1965), and the ordering by
gain and then bias in average-reward dynamic programming (Veinott 1966).

**Ranking by volume is adopted and not derived.** The profile is the object, and
a profile does not by itself rank two options whose profiles cross. The
framework ranks by the whole profile because the substrate argument located
value in everything that can follow, with each branch at its probability, and
every other rule has to favour some stretch of time: a fixed horizon favours
what comes before it and a discount favours the near over the far. The rule is
stated for the finite models of Appendix A; where a profile oscillates without
settling the limit is taken as a long-run average.

**Two readings of volume.** One is the total, the limit of the comparison
profile. The other is the area under it, the comparison profile added up over
horizons. On 12 December 2026 the author settled which one volume means (see
section 4): the total of the profile, not a literal area. Whenever the totals differ, the area differs in the same direction,
because a lasting lead is counted again at every later horizon. They part only
when two totals are exactly equal, as when one option opens a branch now and
another opens the same branch a step later: the area favours the earlier branch
and the total calls it a tie. Exact equality of that kind is not expected in
anything real, so the manuscript does not choose between the readings; the
profile is the object and both are summaries of it. The chapter's status table
marks that the agreement in the periodic case "awaits a check".

**No horizon is discounted.** A finite horizon is a truncation. Later branching
counts for less than earlier branching in one respect only: it is weighted by
the probability of reaching it, and that weight is physics and not preference.

v4.2's wording is stronger, and later drafts moved off it (section 4 below). v4.2
§6.4 heads the rule "The long-run verdict orders options by rate, then by
offset. A short horizon can reverse it." and says the profile "weights no
horizon above another".

#### 2.14 What lasting is worth

Source: v4.3 ch. 6 §6.6; v4.2 ch. 6 §6.7 to §6.11.

Regimes end, and the way they end belongs to the tree. A machine wears out, a
population dies off, an institution dissolves; each ending is a physical event
with a probability at every step, the **hazard**. In symbols (the result is first stated in section 2.13),
$\mathbb E[\ell_N]=h\,\mathbb E[N]+b-\mathbb E[K^N b]$, with
$|\mathbb E[K^N b]|\le\lVert b\rVert_\infty$. v4.2 reads this as the Laurent
expansion of discounted value in dynamic programming (Blackwell 1962; Veinott
1969; Puterman 1994), summed exactly and read for lushness. Under constant
hazard $\lambda$ the expected persistence is $(1-\lambda)/\lambda$, about 99
steps at a hazard of 1 per cent.

**Lasting has no worth of its own.** Each further step a regime is expected to
last is worth its rate less the rate of whatever would replace it (Proposition
A.4.8). A workshop that adds 4 bits a step is worth keeping for about 2 bits a
step if a poorer successor at 2 bits follows it. If a richer successor at 5 bits
follows, each further step of the old workshop costs about 1 bit, and "it
narrows the whole by surviving". v4.2 supplies the formula and numbers:

$$\frac{d}{dm}\Bigl[\lim_{T\to\infty}\bigl(\ell_T-h'T\bigr)\Bigr]=h-h'+\log_2\!\Bigl(1+\frac1m\Bigr)+\bigl[Z(mI+Z)^{-2}b\bigr]=h-h'+O(1/m).$$

With a poorer successor (2 bits) each extra step of expected persistence is
worth 2.14 bits at an expected persistence of 10, 2.01 at 100, 2.001 at 1,000;
with a richer successor (5 bits) it is -0.86, -0.99 and -0.999. v4.2 draws three
points: persistence has no worth of its own; ending is itself a branch (a regime
expected to last 1,000 steps carries 11.4 bits in the timing of its end, which
grows only with the logarithm of the expected persistence); and the policy is to
keep channels open, not to preserve stock. "Persistence is valuable for what it
keeps open and for nothing else" (v4.3).

**The cost of ending early** (v4.3 states it in one paragraph, v4.2 §6.9 works
it). The cost is the regime's excess over its successor, per step, divided by
the hazard of its ending plus the hazard of its being rebuilt:

$$C=\frac{s_R-s_S}{\lambda+\gamma}$$

(Proposition A.4.9). Irreversibility is the case $\gamma=0$, where the whole
excess over the expected remaining life is lost. v4.2's example is a machine
using 4 tools (2 bits a step) that fails at hazard 0.01, its scrap settling into
1 bit a step: breaking it now costs 106.08 bits if never rebuilt, 86.83 bits if
rebuilt at hazard 0.002 (mean 500 steps) and 49.50 bits at hazard 0.01. If the
broken machine's parts instead feed a process branching 3 bits a step, breaking
it widens the future and the cost is -93.92 bits: the sign is the sign of the
excess. Regeneration shrinks the stakes, whichever their sign.

**What v4.2 has that v4.3 d5 does not.**

- *Fragile gains.* A faster rate that may itself end, at a hazard $\mu$, must
  repay the finite branching it gives up within its expected life of about
  $1/\mu$ steps: $\varepsilon>\frac{\mu(c+h_F)-h_2(\mu)}{1-\mu}$ (v4.2 appendix, section A.4).
  For a 3,538-bit structure against a 0.469-bit residual, the gain needed is
  3.53 bits a step at $\mu=10^{-3}$, 0.352 at $10^{-4}$, 0.0352 at $10^{-5}$.
- *Gambles.* The measure is neutral to risk in rate: in the long run a gamble
  branches at the probability-weighted average of its outcomes' rates, $h=\sum_i
  p_ih_i$ (v4.2 appendix, section A.5). Ruin counts by its size, since a loss that lowers
  the rate grows without bound with the horizon. A policy mixed at random gains
  at most one bit over the better of two policies (1.000 bit when the gap is 0,
  0.322 at 2 bits, 0.044 at 5, 0.001 at 10).
- *Long shots.* Under three premises (a finite repertoire, a residual floor
  after ruin, a common relaxation) a gamble whose chance of success falls below a
  threshold loses to doing nothing once the regimes last long enough: 0.189 for a
  system branching 1 bit a step with a ruined floor of 0.3 bits and a repertoire
  of 16 (v4.2 appendix, section A.5). v4.2 says that every faithful level of detail of a
  finite physical system being finite is conjectured, with the Margolus-Levitin
  and Bekenstein bounds as the proposed justification, and that turning those into
  a bound on the histories counted here "needs an argument still to be made".
- *The generative window.* If the world itself relaxes at hazard $1/T_G$, a
  gain's expected contribution is that of about $T_G$ steps at most, so a gain
  bought at finite cost $c$ is worth taking only if it exceeds about $c/T_G$ a
  step (Corollary A.5.4). With a cost of 3,538 bits and a gain equally likely to
  end at $10^{-4}$ or $10^{-6}$, the floor is 0.007 bits a step with no window and
  0.071 within a window of 100,000 steps.
- *A finite regime still counts.* "Transience does not zero worth: what a regime
  adds before it ends stays added." Two finite histories still differ in total
  lushness and the verdict between them is finite and definite. Whether that
  ordering is value is the central thesis.

#### 2.15 What the step claims and does not claim

Source: v4.3 ch. 5 and ch. 6, status tables; v4.2 ch. 5 §5.11, ch. 6 §6.13.

v4.3 sorts each chapter's claims. Chapter 5. *Refused:* a catalogue of goods
inside the measure. *Definitions:* resolution, faithful distinction, entropy,
lushness, step entropy, mutual information. *Theorems (Appendix A):* the chain
rule, uniqueness of the count, the repertoire ceiling, same laws same count,
reachable and unreachable possibility, coarsening hides branching, certifying a
coarse ranking, the whole and its parts. *Computed:* the worked values, the
helper and the gate, the box and the pocket. *Argued:* physics decides which
distinctions count, the four requirements (above all the third, "a commitment
and not a theorem"), and that the finer faithful resolution governs. *Not
claimed:* that more lushness is better, that lushness is thermodynamic entropy,
that lushness describes the structure of what follows, any figure for the
lushness of the position in Seoul.

Chapter 6. *Definitions:* lushness profile, comparison profile, rate, offset,
crossover horizon, hazard. *Theorems:* the rate and offset identity, where the
rate comes from, the offset theorem, the crossover horizon, the verdict over
everything that follows, regimes that end at random times, what lasting is worth,
the cost of an early end. *Computed:* the engine and its tank, build first or act
now, the sound and the failing machine. *Adopted, not derived:* ranking by
volume. *Argued:* that the whole profile, and no single horizon, is the object of
comparison, and that an early deficit is a price and not a verdict. *Not
claimed:* that organization leads at every horizon, or at any; that options in a
finite world differ in rate (they usually share one); that lasting is good in
itself. v4.2 adds: that every profile has a slope and a level (where the state
space grows or the law changes, the profile itself is the object); that a finite
horizon gives the verdict; that a faster rate is good; that everything that
exists should be preserved; and that a single number can be estimated for
realistic systems (estimators with error bounds are open).

The handoff lists three quantities that stay apart: physical activity, history
entropy and thermodynamic entropy production. "Lushness is the second"
(`manuscript (HANDOFF)` §8).

### 3. Objections and replies

All of these are as the sources give them.

**Different structures can share a profile.** In the review of 11 November 2026
(`manuscript (ASTRA_REVIEW_2026-11-11)`, point 1; Astra is an LLM reviewer),
Astra took independent draws from $p=(0.5,0.25,0.25)$ and
$q\approx(0.179935,0.410032,0.410032)$. Both have entropy 1.5 bits, so both have
$\ell_n=1.5n$ at every horizon, yet their branch probabilities differ and no
permutation maps one onto the other. Exact profile ties therefore need no
physical symmetry. Reply, from the chapters: the measure never claimed to keep
structure. v4.3 §5.8 says "Lushness says how much can follow and nothing about
its shape", and v4.2's compression boundary lists the omissions. The author's
ruling of 11 November (section 5 below) is that exact ties are not something
the author expects the more complex Omega becomes, and that "Maybe chaos allows
us to make the strong narrow claim that covers anything real." The hedge in
"maybe" is kept.

**A profile is not an ordering.** Astra's point 3: chapter 6 conflated the
profile with an ordering imposed on profiles. Rate and offset are valid
long-horizon descriptors, but "the whole profile gives one answer" needs an
additional rule when profiles cross, and summing the profile does not give the
same ordering in the tied-rate, tied-offset case. The example: A generates one
random bit immediately; B generates its bit a step later. The comparison profile
is $\Delta_n=(1,0,0,\dots)$, with equal limiting rate and offset but a sum of 1.
Astra's assessment of 12 November adds that summing cumulative entropies,
comparing eventual differences, and comparing rate then offset are distinct
operations that need no discount to disagree, and that crossing profiles still
need a dominance result or an explicit rule. Reply: the position statement (LLM-written) records Astra's review as "accepted as a focused repair", in its section on the 12 November rulings. Chapter 6 d5 says ranking by volume is
"adopted and not derived", names the one-bit-now case as the place where the
total and the area part, and does not choose between them. The handoff asks for
Astra to confirm the wording.

**The third requirement is a commitment.** Astra's point 5: the uniqueness
theorem is substantially sound, but "neutrality alone uniquely determines these
requirements" is not what it shows; taking a probability-weighted arithmetic
average of log counts is an explicit composition requirement, and (assessment of 12 November, §5) calling
composition mere bookkeeping understates the commitment. Reply: accepted. v4.3 §5.3 rewrote
the passage and the status table lists the third requirement under "argued".

**The sum of widths is the wrong volume.** On 30 October 2026 UTC, in a ChatGPT
chat, the author asked for "the volume (area?)" the shape of lushness traces
across time (U029) and answered the assistant's question about what was meant
with "Cumulative space. The trunk of the world tree not the canopy" (U032). The assistant proposed the area under the lushness
curve, $V(T)=\int_0^T L(t)\,dt$, or $\sum_t 2^{H_t}$. A pasted reply labelled
"Opus" (U034, not the author's words) objected that the manuscript already
measures the whole tree, because Theorem A.4.2 gives the tree a single total,
and that the sum of lushness itself is not the perplexity of any distribution,
leans on the last horizons, and can side with a late wide layer (widths 1, 4, 4
give a Shannon volume of 7.56 against 6.24 for widths 1, 1, 9, but the plain
sums are 9 and 11). The assistant then checked Theorem A.4.2 directly (A036) and
replied that it gives $\mathbb E[\ell_N]$, which for a fixed horizon is just
$\ell_T$, so two trees with the same terminal entropy tie under it even if one
branched early. It agreed the sum of widths was not selected by the counting
requirements and recommended no change to the thesis. Where this went: v4.3 d5
takes neither form. It takes the profile whole, with the total and the area as
two readings (section 2.13).

The v4.2b reconciliation log records the same exchange from the drafting side (batch 10, 30 October 2026; earlier record `V42B_RECONCILIATION_LOG.md`). It says the thesis did not change, because the profile and the random-horizon identity "already carry the whole tree". It gives two corrections. The sum of layer perplexities "is a Shannon perplexity (time slices sampled in proportion to their perplexity), but no physical rule selects that sampling". And one quantity, the expected log lushness at a random ending, can be written either by ending size or by horizon, so the fixed-horizon tie is the case where the ending is a point mass. Batch 12 adds that the ending law "must not depend on how the development goes" (Theorem A.4.2), and that state-dependent endings follow Corollary A.4.7. The log's wording for the lifetime total is "rate × expected duration + offset − bounded remainder". The gloss went into v4.2b §6.7, "The tree, layer by layer".

**A measure that counts everything must prefer noise.** Raised in v4.3 §5.4 and
v4.2 §5.4; not answered here. See [Baseline](06-baseline.md).

### 4. Where the versions differ

| Point | v4.2 (27 to 28 Oct 2026) | v4.3 d5 (10 to 12 Nov 2026) | Settled? |
|---|---|---|---|
| The count | The measure is derived from four requirements; the requirement that selects it is the rule for composing stages | Exactly one count meets four requirements, a theorem; the third requirement is a commitment that the chapter defends | v4.3: yes (accepted after Astra, rulings of 12 Nov) |
| Chapter length and scope | Ch. 5 about 8,100 words, with the four verdicts, joint grain, compression boundary, branch form, quantum-records caution | Ch. 5 about 3,800 words; the helper-and-gate toy and shared chance and copies are new | Whether the dropped v4.2 material returns is not ruled |
| Resolution | Certified, corrected, resolution-dependent, provisional | One paragraph; Proposition A.6.6 cited | The standing rulings [79, 52, 51] approved matched resolution first on 23 Oct |
| "Profile" | One word: the difference in log lushness between two options | Lushness profile (one option) and comparison profile (two) | v4.3 vocabulary used from d5 |
| Ranking rule | "Rate decides first, offset second"; "Over everything that follows, the option that branches faster wins" | "Ranking by volume ... adopted and not derived"; rate-then-offset is the exact special case where a rate advantage never ends | v4.3, after Astra's review; wording awaits the author's confirmation |
| Volume (d1 to d3) | Not used in v4.2 ch. 6 | The sum of the comparison profile over horizons is "the sense in which the profile has a volume" | Superseded |
| Volume (d4) | | The limit of the comparison profile, "the total of what follows" | Superseded by d5 |
| Volume (d5) | | "The lushness profile taken whole"; the total and the area are two readings, agreeing wherever totals differ | Current; the periodic case "awaits a check" |
| Preparation, process, mechanism | Section 6.6 | Dropped | Open |
| Early end, fragile gains, gambles, long shots, window | Sections 6.9 to 6.11 | Early-end cost in one paragraph; the rest dropped | Open |
| Examples | Robust and fragile machines (Example 6.2) | Sound and failing machines (6.4); Move 37 and the seed vault as the chapter's plots | Same numbers |

The position statement lists "Volume" among the rulings "to be confirmed": the
writing lead reads the author's ruling of 12 November as "volume is the total
log lushness of everything that follows (the limit of the comparison profile),
which for a regime is rate times expected duration plus offset". d5 then
widened the wording to the profile taken whole, with the total and the area as
two readings. On 12 December 2026 the author answered the question of whether
volume is the total or an area (`chat, 2026-12-12`, D5):

> "I think this was established to be total of the profile rather than a literal area."

So volume means the total of the profile, and the area is not the definition.

### 5. The author's words on this step

Each is the author's position on its date. Times for chat turns are UTC, as in
the export headings.

On what lushness is, 10 November 2026 (13:45 UTC), in the Claude chat, U1749:

> It's the shape and volume of the world tree of possibility.

On lushness as a profile and on volume, 10 November 2026 (13:31 UTC), U1745:

> Lushness isn't just a single value, at least practically. It's a profile.

> It applies at all horizons and should be considered at all horizons.

> Profiles are profiles, not judgements necessarily. Although I do suspect that the "volume" of the lushness profile says something more about the differences between universes. And as usual, more is more.

On rate, offset and volume, 11 November 2026 (17:46 UTC), U1865 (the position statement files it among the rulings of 12 November):

> Rate vs offset is a simple rule of thumb comparison. Rate always beats offset as long as rate can persist long enough. Volume covers the interaction of both even in the non simplistic case of either or.

> Exact ties aren't something we expect the more complex omega becomes.

On the volume across time, 30 October 2026 (UTC), ChatGPT chat:

> I think the shape of lushness needs to factor in. The volume (area?) it traces across time. What's that in perplexity terms?

> Cumulative space. The trunk of the world tree not the canopy

From the standing rulings (file last purged 23 October 2026), quoted there as the author's:

> I agree lushness isn't value in itself. It's something how much possible value there is in a given continuation structure.

> Determinism being lushness 1 is a precise answer because there is no consequential difference to the comparator.

> Flexibility that can never be used (i.e. physically inaccessible possibility space) doesn't add lushness. But any flexibility that is available even in principle adds possibility volume, however vanishingly small.

> We need just rate not total universal energy comparison to prove the principle.

On the resolution rule, in the same file: the version approved on 23 October 2026 ("This version is reasonable. Approved.") ranks options at one declared resolution, and where the finer level is shown faithful it governs:

> The judgement from the gods eye view. The judgment of more limited beings is an approximation of that ultimate frame.

From the author's statements of 5 to 6 December 2026:

> Generativity that builds more generativity isn't represented. Futures reaching more futures is the point of lushness futures reaching stasis (or the opposite but equivalent extreme of senseless noise) is not proving or disproving what you think it does

> Access is just the probability weighting of the continuation structure.

### 6. Open questions

- **The periodic case.** The agreement of the two readings of volume when the
  profile oscillates "awaits a check" (chapter 6 status table; the handoff asks
  Astra to confirm the wording).
- **The third requirement.** Whether a different composition rule would be
  better motivated. The sources call it a commitment and invite objection.
  Later results reach the same count from [other premises](https://omegacosmology.fyi/web/concept/lushness.html#why-this-count-and-not-another).
- **What the dropped v4.2 material becomes.** Gambles, long shots, the
  generative window and the three kinds of comparison are absent from v4.3 d5.
  No source says they are rejected.
- **Access to generativity.** "Access is just the probability weighting", and
  how to formalize "access to possibility spaces that open up more possibility
  spaces", is unsettled; see [lushness](../web/concept/lushness.md), "Waiting on
  the author".
- **Estimators for real systems.** Every number in the chapters is computed
  exactly in a small model; estimators with error bounds are open (v4.2 §5.11).
- **Quantum records.** What the count applies to for the whole field when the
  relevant records are incompatible is open (v4.2 §5.2).
- **The footing.** Whether "shows in the lushness profile" is the claim or only
  "is a change in what can follow" (position statement, points for the author to
  check, item 1); see [Thesis](08-thesis.md).

### 7. Related entries

[Lushness](../web/concept/lushness.md) ·
[The lushness profile, and volume](../web/concept/lushness-profile.md) ·
[Omega](../web/concept/omega.md) ·
[The whole field](../web/concept/whole-field.md) ·
[Reachability](../web/concept/reachability.md) ·
[Thermal baseline](../web/concept/thermal-baseline.md) ·
[Persistence](../web/concept/persistence.md) ·
[Narrowing and foreclosure](../web/concept/narrowing-and-foreclosure.md) ·
[Compounding generativity](../web/concept/compounding-generativity.md) ·
[The substrate argument](../web/claim/substrate-argument.md) ·
[The thesis, first reading: the footing](../web/claim/thesis-footing.md) ·
[Activity confound and sufficiency](../web/tension/activity-confound-and-sufficiency.md)

The neighbouring steps are [Object](04-object.md), [Baseline](06-baseline.md),
[Thesis](08-thesis.md) and [Cost](09-cost.md).
