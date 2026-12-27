# Chapter 5: Counting without caring

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/manuscript/05-counting-without-caring.html) · Earlier draft 4.3

> Draft 5 of chapter 5; LLM-written draft.

> *Draft 5 of this chapter, in the v4.3 manuscript draft. Drafted by an LLM writing lead working with the author; read the [notice for this section](index.md) first.*

> **TL;DR**
>
> **The lushness of futures is the effective number of distinguishable histories
> that can follow from a present, which is two raised to their Shannon entropy.
> It is the one count that meets four requirements, each chosen to keep
> preferences among futures out of the count.**
>
> - **Lushness weights every future by its probability, so ten equally likely
>   futures give ten and one nearly certain future gives about one.** A raw
>   count would call a million futures a million even when one of them is nearly
>   certain.
> - **Physics decides which futures are different: two histories are distinct
>   only if some physical process could register the difference.** Options are
>   always compared at the same level of detail.
> - **Four requirements on a count of futures leave exactly one formula, and
>   this is a theorem.** Three of the requirements are close to definitions. The
>   fourth, that a count made in stages must agree with a count made whole, is a
>   commitment that the chapter defends.
> - **Lushness builds up step by step as the entropy of what can happen next, so
>   structure, resources and randomness all enter through the laws of physics
>   and nothing is added afterwards.**
> - **The log lushness of a whole equals the log lushness of a part plus that of
>   the rest given the part, so a part can gain while the whole loses.** A
>   worked example shows a helper that gives up its own futures and widens the
>   whole.
> - **Lushness says how much can follow and not what shape it has.** The shape
>   stays in Omega, the full structure of what can follow, which is where
>   explanations are found.

Lushness is a number: the effective number of distinguishable histories that can
follow from a present. This chapter defines it, proves that no other count will
do, and shows how it behaves.

The board in Seoul shows why a count needs care. One move before the
thirty-seventh, more than three hundred points were empty, and a stone could
legally have gone on almost any of them. But a strong player considers only a
handful of those moves and would sooner resign than play most of the rest. The
machine made this explicit. It assigned a probability to every legal move before
it chose (Silver et al. 2016), and a player of that strength puts nearly all of
its probability on a few. So the position had three hundred legal continuations
and, in effect, a handful. Lushness is the handful, computed exactly.

Chapter 4 asked whether a tree can be counted without deciding what is good. It
can, and in only one way.

---

### 5.1 Resolution and probability

A count of futures needs two things settled first: which futures are different,
and how their probabilities enter.

Every count in this manuscript is made at a declared **resolution**. A
resolution has a **grain**, which says which states count as different, and a
**cadence**, which says how often the development is read. The resolution has to
be declared because a count depends on the differences it attends to, and an
undeclared level of detail could be chosen to give the wanted answer.

Physics decides which distinctions count. A distinction counts only if a
physical record of it can form, or if it changes what later records show. We
call such a distinction **faithful**. Relabelling histories, splitting one
history into two copies, and inserting a checkpoint at which nothing changes
draw no distinction at all.

Probabilities have to enter the count, because a count that ignores them gives
absurd answers. Take a present with a million distinct futures, one of which has
probability 99.9 per cent while the others share the remaining tenth of a per
cent. A raw count says a million, and that is how freedom of choice has usually
been ranked in economics (Pattanaik and Xu 1990). Anyone asked what will happen
says: that one. Physics supplies the likelihoods as well as the possibilities,
and the count has to use both.

The raw material is therefore fixed. A present, a resolution and a horizon give
a set of histories with a probability on each, and a count may use nothing else.

---

### 5.2 Lushness defined

Lushness is two raised to the entropy of the histories that can follow.

> **Lushness.** For a present *x*, a declared resolution and a horizon of *n*
> steps, the log lushness is the entropy of the histories that can follow,
>
> \[ \ell_n(x)=H(X_1,\dots,X_n\mid X_0=x), \]
>
> and the lushness is \(L_n(x)=2^{\ell_n(x)}\): the effective number of
> distinguishable histories.

The definition rests on the **entropy** of Shannon (1948), which measures how
widely a probability distribution is spread.

> \[ H(p)=-\sum_i p_i\log_2 p_i \]
>
> *In words:* take each outcome's probability, multiply it by its own logarithm,
> add the results and change the sign. The answer is in bits.

A fair coin has an entropy of one bit. A coin that always lands heads has none.
Eight equally likely outcomes have three bits, because three yes-or-no questions
settle which one occurred.

Two raised to the entropy turns the bits back into a count.

> \[ L=2^{H(p)} \]
>
> *In words:* the effective number of outcomes is two raised to the entropy. It
> equals the actual number when the outcomes are equally likely, and it falls
> toward one as a single outcome comes to dominate.

This quantity is standard, and it has been found more than once. Speech
recognition calls it **perplexity** and uses it to say how many words a system
is in effect choosing between (Jelinek et al. 1977). Ecology calls it the
**effective number of species** and uses it to say how diverse a community is
when some species are common and others rare (Hill 1973; Jost 2006). The
framework applies it to the histories that can follow from a present.

A few values show how it behaves. Four equally likely futures have a lushness of
4. The same four with probabilities of 97, 1, 1 and 1 per cent have a lushness
   of 1.18. The million futures of section 5.1, one of them nearly certain, have
   a lushness of 1.02. A position like the one in Seoul, with three hundred
   legal moves and a handful of live ones, has a lushness for its next move much
   nearer to the handful than to the three hundred.

Lushness is not the entropy of thermodynamics, although the mathematics is
shared. Thermodynamic entropy counts the microscopic arrangements consistent
with a system's state at one moment. Lushness counts the histories that a
present can lead to over time, at a declared resolution.

---

### 5.3 One count meets the requirements

Exactly one count of futures meets four requirements, and this is a theorem. The
requirements are the framework's own, and each is there to keep a preference
among futures out of the count.

1. **Only the histories and their probabilities.** Renaming the futures changes
   nothing, and a future that cannot happen adds nothing. No label carries
   weight.
2. **Continuity.** A small change in the probabilities makes a small change in
   the count. The laws are known only to finite precision, and a count that
   jumped under an undetectable change would let the undetectable decide
   verdicts.
3. **Composition by stages.** Divide the future at any intermediate stage. The
   log count of the whole equals the log count of the branches at that stage,
   plus the average log count within the branches, each weighted by the
   probability of reaching it.
4. **Plain counting.** Some number *k* of equally likely futures counts as *k*.

The first, second and fourth requirements ask very little. The first says that
only the physics is counted. The second is forced by measurement. The fourth is
what "a number of futures" means. The third is where the commitment lies. It
says that a count made in stages must agree with a count made whole, and that
each later branch contributes in proportion to the probability of reaching it.
Other rules of composition are coherent, and choosing this one is a decision
that the framework makes and defends. The defence has two parts. Grouping
histories at an intermediate stage is bookkeeping, and bookkeeping should not
change how much follows. And weighting a branch by anything other than its
probability would let something besides the physics into the count.

> **Theorem (uniqueness of the count).** A measure that satisfies the four
> requirements is \(2^{H(p)}\), and no other measure satisfies them (Theorem
> A.2.3).

The result is Faddeev's (1956) sharpening of Shannon's characterization of
entropy. It means that once the four requirements are granted, nothing further
is left to choose.

The nearest rivals fail the third requirement. The Rényi entropies (Rényi 1961)
are coherent on their own terms, but they let likely branches count for more
than their share. Take three futures with probabilities ½, ¼ and ¼, which is a
fair first choice followed, on one branch, by a second fair choice. Counted by
stages that is one bit, plus one more bit half the time, which makes 1.5 bits,
and Shannon's entropy agrees. The Rényi entropy of order two gives 1.415 bits.

Measures that treat similar futures as partly the same fail the first
requirement. They need a table of similarities (Leinster and Cobbold 2012), and
a table of similarities is not among the histories and their probabilities. It
is a small catalogue of what matters, supplied from outside.

So the measure is neutral in a definite and limited sense. Given the
requirements, the formula follows. The requirements themselves are argued for
and not proved, and a reader who rejects the third will want a different count.

---

### 5.4 How lushness accumulates

Log lushness is the branching at each step, added up along the way.

In a model with finitely many states, the laws can be written as a table *K*,
where *K*(*x*, *y*) is the probability that state *x* is followed by state *y*.
The branching of a single step from *x* is the entropy of row *x* of the table.
We write it *g*(*x*) and call it the **step entropy**. The chain rule for
entropy then gives the result.

> \[ \ell_n(x)=\sum_{t=0}^{n-1}\mathbb{E}_x\bigl[g(X_t)\bigr] \]
>
> *In words:* the log lushness over *n* steps is the step entropy expected at
> each step, summed over the steps (Theorem A.2.1).

Three consequences are immediate. Independent processes add, so two systems that
do not affect one another have a log lushness equal to the sum of their own. A
state that cannot change contributes nothing. And a step cannot branch more than
the logarithm of the number of states it can reach, so that ceiling rises only
when more states become reachable (Proposition A.2.4).

Structure, resources and cost enter lushness through the laws and nowhere else.
Machinery, stores of fuel, records, walls and repairs do not appear in the
formula. They change the table *K*, and through it which states are visited and
how much each step branches. A resource that is spent can narrow what follows,
or it can pay for a construction that widens it, and which of these happens is
computed from the laws and never assumed. Nothing multiplies or adjusts the
count afterwards. This is what it means for the measure to add nothing.

Randomness enters the same way. The thermal baseline of chapter 2 contributes
its step entropy at every step, in every option, and the formula counts it with
everything else. A measure that counts everything appears bound to prefer noise
to structure. That objection is owed a full answer, and Part III gives it.

Two further results complete the picture. A transformation adds to lushness only
if some route can reach it, since a probability of zero leaves the table
unchanged; a reachable one adds even when it is rarely used. From two equally
likely futures, a route to a third that is taken one time in a hundred adds
0.071 bits (Proposition A.2.7). And the count does not depend on who
or what implements the laws. Two arrangements that put the same probabilities on
the same histories have the same lushness, so a difference between consent and
coercion, for example, can matter to lushness only through a difference in what
can happen (Proposition A.2.5).

---

### 5.5 Parts and wholes

The log lushness of a whole equals the log lushness of a part plus the log
lushness of the rest given that part. Chapter 3 argued that the whole-field
comparison and a part's own comparison answer different questions, and this
identity makes the difference exact.

Split the world into a part *D* and the rest *E*. The chain rule gives the log
lushness of the whole as the part's plus that of the rest given the part's
history. The same quantity is the part's plus the rest's, less the **mutual
information** between their two histories, which is the amount by which knowing
one history reduces the uncertainty of the other (Proposition A.7.2).
The mutual information is zero when the part and the rest go their own ways and
large when either fixes the other.

Two consequences follow. No part has more lushness than the whole. And nested or
overlapping parts need no rule for sharing out the total, because the whole is
computed from the joint probabilities, which already contain whatever the parts
share.

A part and the whole can rank two options differently, and the difference is one
term.

> \[ \Delta\ell^{\text{whole}}=\Delta\ell^{D}+\Delta\ell^{E\mid D} \]
>
> *In words:* the change in the whole's log lushness between two options is the
> change in the part's, plus the change in the rest's given what the part does
> (Proposition A.7.6).

A part can gain while the whole loses. Go is the pure case. Each player wants
many good moves for itself and few for its opponent, and a strong move does both
at once, so the part's gain is the rest's loss by design.

A part can also lose while the whole gains, and a small example shows it. A
**helper** is a molecule that, left to itself, hops between two sites and lands
on each with equal probability at every step. A **recipient** is a particle in a
chamber with two positions, each visited with equal probability at every step. A
gate connects that chamber to a second one with four more positions, and the
gate stays shut unless the helper sits in it. Compare two options from one
present. In the first the helper wanders, the gate stays shut and the recipient
has two positions. In the second the helper binds in the gate and stays, and the
recipient moves among all six.

| One step, in bits | Helper | Recipient, given the helper | Whole |
|---|---|---|---|
| The helper wanders | 1 | 1 | 2 |
| The helper holds the gate | 0 | log₂ 6 ≈ 2.585 | 2.585 |
| Holding minus wandering | −1 | +1.585 | +0.585 |

The helper loses one bit a step by holding the gate. The recipient gains more
than the helper loses, and the whole gains 0.585 bits a step, which over a
hundred steps is the difference between 4¹⁰⁰ effective histories and 6¹⁰⁰. The
helper's own count says it should wander, and the whole's count says it should
hold the gate. Both counts are correct, and the identity gives the relation
between them: +0.585 = −1 + 1.585.

The measure finds this without any concept of helping. Nothing in the
calculation labels the helper's act as cooperation or sacrifice; the gain
appears because holding the gate changes what can happen. The sign is not built
in either. With one extra position in the second chamber where there were four,
the whole would lose 0.415 bits a step. The example is a toy, with a gate that
costs nothing to hold. Appendix B computes a costed version with the thermal
baseline running throughout.

---

### 5.6 Shared chance and copies

Spreading one accident widely adds nothing to lushness, and neither does the act
of copying. Two limiting cases show why.

In the first, everything that happens later is fixed by a single random event.
One coin is tossed, and every subsequent development follows from the result
with certainty, however elaborate it is and however far it spreads. The entropy
of the whole history then equals the entropy of the coin, which is one bit. The
two possible histories can be vast and visibly different, and the lushness is
still two. Lushness counts how much could have gone otherwise, and here only one
thing could.

In the second, a receiver copies a source. The receiver, considered alone,
acquires the entropy of the source. The entropy of the two together is unchanged
at the moment of copying, because a faithful copy adds no new way for things to
go. What the copies do afterwards is a separate matter. Two copies that go on to
meet different conditions can develop differently, and that later divergence is
counted like any other branching.

A related case needs the same care. A register that fluctuates independently and
influences nothing does add to the count, because its fluctuations are ways for
things to go. What adds nothing is a redundant record, one that is fixed by
something already counted.

These cases return in the last chapter, where the hardest objection to the
thesis is built from exactly these materials.

---

### 5.7 Which level of detail governs

Two options are compared at one declared resolution, and of two faithful
resolutions, one refining the other, the finer governs (Definition
A.6.5).

A rule is needed because the same two options can trade places when the
resolution changes. Coarsening a description can only hide branching and never
create it, since the entropy of a coarser reading never exceeds that of a finer
one (Proposition A.6.2). But it can hide more of one option's
branching than of another's.

A box of four chambers, with a small pocket opening off the last, shows the
effect. One option opens the partitions and seals the pocket, so that a molecule
wanders among four chambers. The other closes the partitions and opens the
pocket, so that the molecule moves between the fourth chamber and the pocket.
Over ten steps, read chamber by chamber, the first option has 20 bits and the
second has 10. Read only as "box" or "pocket", the first has none and the second
has 10. The chamber reading governs, because which chamber the molecule is in
leaves a record and decides where it can go next.

The finer reading governs because the coarser one treats as the same two
histories that physics tells apart. This is a commitment of the framework and
not a theorem of physics, and greater detail alone decides nothing: every added
distinction has to be faithful in the sense of section 5.1. A coarser ranking
can still be relied on when the governing description is out of reach, provided
its lead is larger than the most the omitted detail could add to the option
behind (Proposition A.6.6).

---

### 5.8 What lushness leaves out

Lushness says how much can follow and nothing about its shape. It is one number
for each present, resolution and horizon, while Omega is a structure, so
different structures can give the same number. A world whose histories differ by
microscopic rearrangements and a world whose histories differ by large changes
of form can in principle share every probability, and then they share their
lushness.

This is the division of labour that chapter 4 announced. The measure reports
that two options differ and by how much. Why they differ, what the futures are
like and what an arrangement is doing to produce them are read from the
structure of Omega.

Every number in this chapter was taken at a single horizon: one move ahead, ten
steps, a hundred. A position that is open for one move can be closed in ten, and
an option that looks poor at ten steps can be far ahead at a thousand. So which
horizon?

---

### Status of chapter 5

| Status | Claims |
|---|---|
| **Refused** | a catalogue of goods inside the measure (5.3) |
| **Definitions** | resolution, grain and cadence; a faithful distinction; entropy; lushness and log lushness; step entropy; mutual information |
| **Theorems, in Appendix A** | the chain rule (A.2.1); the uniqueness of the count (A.2.3); the ceiling set by the reachable states (A.2.4); the same laws give the same count (A.2.5); reachable and unreachable possibility (A.2.7); coarsening hides branching (A.6.2); certifying a coarse ranking (A.6.6); the whole and its parts (A.7.2); the gap between a part and the whole (A.7.6) |
| **Computed** | the examples of 5.2 and 5.3; the helper and the gate (5.5); the box and the pocket (5.7) |
| **Argued** | physics decides which distinctions count (5.1); the four requirements, and the third above all, which is a commitment and not a theorem (5.3); the finer faithful resolution governs, which is a commitment and not a theorem (5.7) |
| **Not claimed** | that more lushness is better (that is the thesis of chapter 9); that lushness is thermodynamic entropy; that lushness describes the structure of what follows; any figure for the lushness of the position in Seoul |

### References cited in chapter 5

- Faddeev, D. K. (1956). On the concept of entropy of a finite probabilistic scheme. *Uspekhi Matematicheskikh Nauk* 11(1), 227–231.
- Hill, M. O. (1973). Diversity and evenness: a unifying notation and its consequences. *Ecology* 54(2), 427–432.
- Jelinek, F., Mercer, R. L., Bahl, L. R., and Baker, J. K. (1977). Perplexity: a measure of the difficulty of speech recognition tasks. *Journal of the Acoustical Society of America* 62(S1), S63.
- Jost, L. (2006). Entropy and diversity. *Oikos* 113(2), 363–375.
- Leinster, T., and Cobbold, C. A. (2012). Measuring diversity: the importance of species similarity. *Ecology* 93(3), 477–489.
- Pattanaik, P. K., and Xu, Y. (1990). On ranking opportunity sets in terms of freedom of choice. *Recherches Économiques de Louvain* 56, 383–390.
- Rényi, A. (1961). On measures of entropy and information. *Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability* 1, 547–561.
- Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal* 27, 379–423 and 623–656.
- Silver, D., et al. (2016). Mastering the game of Go with deep neural networks and tree search. *Nature* 529, 484–489.
