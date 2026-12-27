# Step 9. Cost

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/argument/09-cost.html)

> A structure that compounds is paid for first. Its early deficit is not a verdict against it.

*This is the v4.3 form of the step (November 2026), kept as a record. For the current draft, see [Chapter 8](../argument-v52/08-preparation.md).*

*Part of [the full argument](index.md), compiled in December 2026 from the drafts and chats. This page is LLM-written. The author's words appear only where quoted and dated. Previous step: [8, Thesis](08-thesis.md). Steps it leans on: [5, Measure](05-measure.md), [6, Baseline](06-baseline.md), [7, Phenomenon](07-phenomenon.md).*

**In short.** A structure that has to be built gives up branching while it is
built, so for a while it ranks below the option that simply acts. If what it
builds branches faster afterwards, the two profiles cross, and a comparison cut
short at the wrong horizon gets the order wrong. The step says that the deficit
is the price of building and is no verdict; the drafts rank by the whole profile
(volume), and they say that this ranking is adopted, not derived. The rate and
offset machinery used here is also set out in [step 5](05-measure.md), which
covers the same chapter; this page repeats it only as far as the cost argument
needs.

### 1. The step

From [the idea](../idea.md) (the writing lead's wording of the nine steps):

> **9. Cost.** A structure that compounds is paid for first. Its early deficit is not a verdict against it.

The position statement adds a gloss: the early deficit "is a statement of what the universe requires for compounding generativity" (`manuscript (V43_POSITION_r5)`, step 9, v4.3 position statement, LLM-written, 10 to 12 November 2026).

### 2. The argument in full

The fullest treatments are two. For the argument as it now stands, the v4.3 chapter *6. Every horizon*, draft 5 (`manuscript (06_EVERY_HORIZON_d5)`, §6.1 to §6.6, November 2026, LLM-written, repaired after Astra's review of 11 November). For what the cost is worth when a structure may not last, the v4.2 draft (`manuscript (The_Value_of_What_Follows_v4.2)`, Ch. 6 §6.7 to §6.11 and Ch. 12 §12.3, 28 October 2026, LLM-written). This page follows the first and brings in the second where it goes further.

#### 2.1 Why the step needs a profile

The step is a claim about time. Lushness is read at every horizon, and a reading at one horizon can be reversed at the next. Ch. 6 d5 opens with a seedling that is behind a weed for a season and ahead of it for a century, and with Move 37 in the 2016 Go match, where two readings of one move at two distances disagreed and the longer one was right (§6 opening).

The **lushness profile** of an option is its log lushness at every horizon. The **comparison profile** of two options from one present $x$ is the difference between their profiles, horizon by horizon (§6.1):

$$\Delta_n(a:b)=\ell_n^{a}(x)-\ell_n^{b}(x)$$

A verdict at a stated horizon is the sign of $\Delta_n$ at that horizon. An option that is ahead early and behind late shows as a profile that crosses zero.

#### 2.2 Rate and offset

Every profile under a fixed finite law is a straight line plus a correction that dies away (§6.2). The slope is the **rate** $h$, the long-run growth of log lushness in bits per step (information theory's entropy rate). The height is the **offset** $b$, the lasting excess or deficit against what the rate alone gives. A positive offset is a head start.

$$\ell_n(x)=n\,h(x)+b(x)-\bigl(K^{n}b\bigr)(x)$$

The last term is the part of the offset not yet realized at horizon $n$ (Theorem A.3.3). The rate comes from where the development settles, a closed class of states it cannot leave, and everything that happens before settling goes into the offset (Corollary A.3.4). Two presents that settle into the same closed class share a rate and differ only in offset (Theorem A.3.5).

The chapter's engine example makes the point. An engine with a tank of eight fuel units does one of four equally likely things per step and burns a unit when it has fuel; with an empty tank it waits; a unit arrives each step with probability 0.3 if there is room. Started full or started empty, both branch at 1.481 bits per step in the long run. The full tank leads by exactly 16 bits, eight units at two bits each, and the lead never grows. So a stock buys an offset and a supply sets the rate (§6.2; v4.2 Ch. 6 §6.5 has the same result under the heading "A stock buys an offset; a supply sets the rate").

In a finite world where every state can reach every other, all options share one closed class and so one rate. They can differ in rate only if the laws contain more than one closed class, if what is built lasts indefinitely, or if the set of reachable states keeps growing (§6.2, last paragraph).

#### 2.3 Building costs first

The cost step proper is §6.3, *Building costs first* (in v4.2: §6.3, *The crossover horizon*; in the Version C draft of 1 November 2026: §6.3, "An investment trails before it leads"). The argument has four moves.

1. **A structure that has to be built is behind before it is ahead.** Building uses steps in which the future branches less than it otherwise would, so the builder starts with a negative offset.
2. **If the built structure branches faster afterwards, the profiles cross.** The crossing is at the **crossover horizon**, the deficit divided by the rate advantage:

$$T_\times=-\frac{\Delta b}{\Delta h}$$

   Proposition A.3.7 bounds the error: the actual sign change lies within the offsets not yet realized of this estimate. v4.2 notes that in the models of the manuscript the profile changes sign within a step of $T_\times$ once transients have passed.
3. **A comparison cut short ranks the builder last, and a longer one ranks it first.**
4. **The deficit is the price of building, stated in bits.** It is no evidence against building.

**Worked example (build first or act now).** A workshop has 4 tools and can use them in any of 4 equally likely ways each step: 2 bits per step. *Act now* uses them at every step: rate 2, offset 0. *Build first* tries at each step to double its tools and succeeds with probability one half, each attempt being a one-bit branch; after the fourth success it holds 64 tools and uses them in any of 64 equally likely ways, 6 bits per step. The expected build takes 8 steps, at 1 bit per step instead of 6. So building has rate advantage 4 bits per step and offset $-40$ bits, and $T_\times = 40/4 = 10$ steps. Exact computation agrees: acting leads at every horizon up to 9 steps, by as much as 4.75 bits at step 6, and building leads from step 10 on.

| Horizon (steps) | Act now (bits) | Build first (bits) | Build minus act |
|---|---|---|---|
| 1 | 2.00 | 1.00 | −1.00 |
| 4 | 8.00 | 4.00 | −4.00 |
| 6 | 12.00 | 7.25 | −4.75 |
| 8 | 16.00 | 13.47 | −2.53 |
| 10 | 20.00 | 22.38 | +2.38 |
| 12 | 24.00 | 32.96 | +8.96 |
| 100 | 200.00 | 560.00 | +360.00 |

(Ch. 6 d5 §6.3. The v4.2 table omits the step-6 row.) The chapter's verdict: "Building narrows the future while it lasts and widens it afterwards."

**Two real-world pictures** (Ch. 6 d5 §6.3 only; the v4.2 draft has neither). Farmers call the short-horizon choice eating the seed corn: grain eaten is a meal this winter, grain planted is nothing this winter and a harvest next year. The seed vault in Spitsbergen is the same decision at the scale of a civilization: it was built, cooled and filled for seven years before anyone asked for a seed back, and through all that time a reading at a short horizon would have shown only the cost. (The chapter's own reference list marks the vault's opening date as still to verify.)

**When the options share a rate.** The same shape appears "with a settling level in place of a growing lead. The structure trails, draws level, and then holds a lasting head start" (§6.3, last paragraph). This is the form that fits a finite world, where options usually share a rate.

#### 2.4 The mirror image: collapse leads first

§6.4 (v4.2: Example 6.2, §6.4) gives the converse so that the cost step cannot be read as *early deficit means good*. Two machines start with 16 tools. The sound one never breaks and branches 4 bits per step for ever. The failing one breaks with probability 0.1 per step, in any of 64 distinguishable ways, losing a tool each time, and stops with none left.

| Horizon (steps) | Sound (bits) | Failing (bits) | Failing minus sound |
|---|---|---|---|
| 1 | 4.0 | 4.7 | +0.7 |
| 10 | 40.0 | 46.3 | +6.3 |
| 100 | 400.0 | 408.9 | +8.9 |
| 150 | 600.0 | 524.8 | −75.2 |
| 500 | 2,000.0 | 569.3 | −1,430.7 |

The failing machine is ahead for 109 steps, by as much as 22.8 bits (v4.2 puts the peak at step 62), because every way of breaking is a way for things to go. Its total then approaches a finite limit of 569.3 bits while the sound machine adds 4 bits at every step. Ch. 6 d5 draws the lesson: noisy failure looks like breadth until its consequences arrive, "a penalty for failure would be a catalogue entering by the back door, and none is needed. Reading the whole profile is enough." An early deficit is therefore neither good nor bad evidence in itself. What decides is the whole profile.

#### 2.5 Why the deficit does not decide the ranking

Ch. 6 d5 §6.5 ranks options by **volume**, the lushness profile taken whole. The chapter gives two readings of it: the total, which is the limit of the comparison profile (the difference in total log lushness over everything that follows), and the area under the comparison profile added up over horizons. Where the totals differ the area differs in the same direction, and the two can part where they tie, for example when one option opens the same branch a step later. On 12 December 2026 the author said volume is the total of the profile, not a literal area (see [step 5](05-measure.md)). Rate and offset are the rule of thumb for reading volume.

- If the rates differ, the comparison profile grows without bound in the direction of the rate difference, and a finite early deficit is outweighed. If they are equal it settles to the offset difference (Corollary A.3.9). This is the overtaking criterion of von Weizsäcker (1965) and the gain-then-bias ordering of Veinott (1966).
- For a regime that ends at a random time, volume is rate times expected duration plus offset, less a bounded remainder (Theorem A.4.2). So a higher rate beats a head start if it lasts long enough, and volume says how long is enough: the rate advantage times the expected duration has to exceed the deficit. The workshop that builds first is never more than 4.75 bits behind and gains about 4 bits per step once built, so it is ahead in volume if it can expect to run for more than about ten steps.
- No horizon is discounted. A fixed horizon favours what comes before it, a discount favours the near over the far, and "every other rule has to favour some stretch of time". Later branching counts for less only through the probability of reaching it, which "is physics and not preference".

The chapter is plain that this ranking is **adopted and not derived**: the profile is the object, and a profile does not by itself rank two options whose profiles cross. Its status table lists the claim "that an early deficit is a price and not a verdict" under *Argued*, not under *Theorems*.

#### 2.6 Cost over an uncertain life (the v4.2 material)

The v4.2 draft goes further than v4.3 d5 on what the cost has to buy when the structure may end. Ch. 6 §6.7 to §6.10 and Ch. 12 §12.3 give:

- **Hazard and expected persistence.** A regime ends at a probability per step called the hazard $\lambda$. Under a constant hazard its expected persistence is $(1-\lambda)/\lambda$, about 99 steps at a hazard of 1 per cent. What it adds is $\mathbb E[\ell_N]=h\,\mathbb E[N]+b-\mathbb E[K^N b]$, with the last term bounded by $\lVert b\rVert_\infty$ (Theorem A.4.2).
- **A fragile gain must repay its cost within its expected life.** Ch. 12 §12.3: building gives something up, since the energy and material could have gone elsewhere, "and while it is being built and paid for the world branches less than it otherwise would". The structure repays that through extra branching each step, but only while it lasts. Ch. 6 §6.10 gives the floor: a gain of $\varepsilon$ bits per step that itself ends at hazard $\mu$, bought at a cost of $c$ bits, with residual rate $h_F$, is worth taking only if
$$\varepsilon>\frac{\mu\,(c+h_F)-h_2(\mu)}{1-\mu}$$
  (v4.2 Appendix A, item A.4.6). In the worked example a structure worth 3,538.4 bits over a residual process branching 0.469 bits per step needs a gain of 3.53 bits per step at an expected life of 1,000 steps, 0.352 at 10,000, 0.0352 at 100,000 and 0.00352 at a million. In the same example the crossover horizon is 35,384 steps and the options tie at an expected persistence of 34,384.
- **The generative window.** If the world itself relaxes at hazard $1/T_G$, a gain's expected contribution is that of at most about $T_G$ steps, and a gain bought at cost $c$ is worth taking only if it exceeds about $c/T_G$ per step (Corollary A.5.4). This caps the optimistic tail that dominates the floor when the hazard is uncertain.
- **Three consequences for reading models** (Ch. 12 §12.3): cheap structures can afford to be fragile and costly ones must be robust or quickly rebuilt; the optimistic case dominates when hazards are uncertain; and a model that shows a gain in lushness without showing how long its structures work and what pays for them "has not shown that the gain repays its cost".
- **Short lives lose, long lives can win late.** In the chapter on control, a valuer likely to end soon pays the full cost of sensing and collects little of the return; where it lasts or is rebuilt, a higher rate "eventually overtakes the cost", at the crossover, "and that can be a long way off" (v4.2 Ch. 11, "Information pays through action", where the same test is stated as a repayment horizon).
- **Regeneration changes the stakes.** If the structure is rebuilt at hazard $\gamma$ and the successor adds $s_S$ bits per step against the regime's $s_R$, the cost of ending the regime early is (Proposition A.4.9)
$$C=\frac{s_R-s_S}{\lambda+\gamma}$$
  With $\gamma=0$ nothing can rebuild it and the whole excess over the expected remaining life is lost; that is irreversibility. The v4.2 example: a machine adding 2 bits per step, failing at 1 per cent, with scrap adding 1 bit; breaking it now costs 106.08 bits if never rebuilt, 86.83 if rebuilt at hazard 0.002, and 49.50 at 0.01. If the successor branches more the cost is negative.
- **Lasting has no worth of its own** (v4.2 §6.8 and v4.3 d5 §6.6, Proposition A.4.8). One more step of expected persistence is worth the regime's rate less its successor's, plus two terms that fade. A workshop at 4 bits per step that a 2-bit successor would replace is worth keeping for about 2 bits per step; if a 5-bit successor would follow, each further step costs about 1 bit. So the structure that pays for itself earns its keep by what it keeps open beyond what would replace it.

#### 2.7 What the deficit is a statement of

The step's second sentence, that the deficit is *not a verdict*, is the writing lead's wording. The position statement's gloss quotes the author's 10 November 2026 ruling (section 5 below): the investment's profile is a statement about what the universe requires for compounding generativity. The assistant's summary of that ruling in the same chat reads (the author's next turn, U1747, corrected other points): "An investment's early deficit is not a verdict against it: it shows what the universe charges for compounding" (A1746, 10 November 2026 UTC). The v4.3 chapter puts it as "it says what the universe requires of anything that is to be built."

A physical reason for the charge was proposed on 5 December 2026 in the theory session, by the assistant and not the author: records cost free energy, so compounding structure runs an early deficit, and holding energy in a store delays the jitter, so a plain burner is ahead at short horizons (`a chat transcript`, A012 and A026, UTC). That is a proposal awaiting the author. It is not part of the framework's argument.

#### 2.8 The one computed physical case

The only worked physical-world profile of an investment in the drafts is the helper model of v4.3 Ch. 8 §8.5 (`manuscript (08_LIFE_d6)`; earlier as Version C Ch. 9, 09 A SMALL WORLD c2 §9.5, 1 November 2026). A paid pulse of sixteen units builds a helper pair, builds a competing pair that assists nothing, or is not applied. The model has 7,344 states and is computed exactly. At the longest horizon (4,096 time units) the helper option leads by +108.29 bits over the competing pair and +119.68 over doing nothing (maintained supply, cadence 0.25). At short horizons it trails, "because it has paid for a structure that has not yet returned anything", and Ch. 8 calls this "the shape of section 6.3, produced by a model that contains no concept of investment". The same chapter says the model "does not show compounding" and that "the evidence for compounding is the rest of this chapter", meaning life.

### 3. Objections and replies

The sources give these. None is invented here.

**A finite world saturates, so what does long mean?** The assistant's question 3 of 10 November (A1744): investment loses early by definition, the long run governs, but a finite world saturates. Reply in Ch. 6 d5: rank by the whole profile; in a finite world options usually share a rate, and the profile then settles at a lasting offset ("the structure trails, draws level, and then holds a lasting head start"). The chapter's status table lists among what it does not claim "that options in a finite world differ in rate". (Ch. 6 d5 was repaired after Astra's review.) The v4.3 handoff §8 lists what the manuscript must not say, among it that structure *adds rate* in a finite world under one law, and that recursive organization must outperform every thermal alternative (open).

**The investment result is trivially true.** The 1 November exchange (section 5 below): the assistant had read weight into how the result moved when supply was switched on and off; the author's answer was that an investment losing before its gains accumulate is what an investment is. The Version C draft makes the same reply in its own text, that the count shows an investment *without being told so*.

**Perhaps the deficit is a verdict after all: some deficits never close.** The v4.2 reply is the floor and the window: a gain that does not repay its cost within its expected life is not worth its price (§2.6). Those results mean the step does not say *every deficit pays back*. It says a deficit alone settles nothing.

**The model lead is not the enabling structure.** The 29 November 2026 bench on the §8.5 model found that the helper's lead over building nothing survives removing both enabling links and is carried by extra events at fewer bits per event: *Confound confirmed* ([`web/result/2026-11-29-invested-lead-is-event-count.md`](../web/result/2026-11-29-invested-lead-is-event-count.md), the bench's own reading, flagged as the author's call). The author's ruling of 10 November, which predates the bench, is that the models used so far are "blatantly insufficient in principle to demonstrate the proposed phenomenon" and that "Life is the existence proof" (position statement §2); the web entry says the bench does not touch the evidence from life. The trail-then-lead shape of the profile is not what the bench challenged; the attribution of the lead to the mechanism is.

### 4. Where the versions differ

| Point | v4.2 (28 Oct 2026) | Version C (1 Nov 2026) | v4.3 Ch. 6 d5 (Nov 2026) |
|---|---|---|---|
| Section heading | 6.3 *The crossover horizon* | 6.3 "An investment trails before it leads" | 6.3 *Building costs first* |
| Verdict wording | A head start loses on a schedule | An option that pays first loses on a schedule and then wins | "A structure that has to be built is behind before it is ahead" |
| Treatment of the deficit as a price | Not stated; the table and the formula only | "That is what an investment is" | "The early deficit is the price of building... no evidence against building" |
| Seed corn, Spitsbergen vault | Absent | Absent | Present |
| Repayment floor, generative window, regeneration, cost of an early end | Present (Ch. 6 §6.9 to §6.11, Ch. 12 §12.3) | Hazard, lasting, early-end cost and generative window in c2 §6.6 to §6.8; the repayment floor is not in c2 Ch. 6 | Cut back to a short §6.6 (lasting, hazard, A.4.8, A.4.9); no floor or window in the chapter body |
| Rate and finite world | Says organization cannot raise rate within one closed class | — | Says options usually share a rate; shape is a settling level |
| Glossary entries and the repayment horizon | v4.2b glossary (1 November draft): robustness floor, "the smallest gain in rate that is worth what it costs, given how long the gain is expected to last" (def. 6.8); generative window, "the expected span of time over which the conditions that support a family of regimes last: in the models, the expected time before the whole system relaxes" (def. 6.9); repayment horizon, "A user that does not last that long loses on information, however useful the information is" (def. 11.3) | Version C glossary: generative window only, "the window bounds the expected payoff" (def. 6.6) | v4.3 d5 has no entry for any of the three. The v4.2b window entry ties the window to the models' relaxation time, which the chapter wording of Version C does not |
| Claim of which structure is evidence | Models C.2, C.6 | Helper model, Ch. 9 | Helper model, with life as the evidence |

Which version the newer drafts settle on: v4.3 Ch. 6 d5 is the current text. The 10 November ruling and the 12 November rulings after Astra's review fix the reading: profiles are not judgements, rate beats offset when rate can persist, volume covers the interaction. The repayment floor and the window sit in v4.2 and in Appendix A of Version C (A.4.6, A.4.8, A.4.9); whether v4.3 will carry them in the body is not settled in the sources.

**What the v4.2b files add (compiler).** The v4.2b chapter on information keeps §11.4, "The repayment horizon" (earlier record `(ID omitted).md`, r9, 31 October 2026), and lists among its non-claims "That information always repays its cost. It does so only for users that last past the repayment horizon." The reconciliation log's batch 6 cut "short lives C.4 and the repayment anecdote (11.6)" as flawed by design, horizon lapses or superseded, so the v4.2 example of short lives losing on information is not in v4.2b (earlier record `V42B_RECONCILIATION_LOG.md`). The request to the test-bed assistant (run I) asks for a replacement: repayment is to be defined "physically (the horizon at which the four-arm interaction becomes and stays positive, with its verdict class), never by the desired sign" (earlier record `V42B_CODEX_RUN_REQUESTS_r7.md`). The v4.2b chapter 12 repeats the floor and its worked example (3,500 bits, 3.5 bits a step at 1,000 steps) in §12.3 (earlier record `12_PERSISTENCE_AND_COMPOUNDING_r10.md`).

**Outlines claim more than the chapter does.** V43 OUTLINE r3 (an LLM-written outline; Ch. 6, *How the argument moves*, point 4) says "a finite early deficit is always outweighed by a lasting lead". The chapter itself conditions this on the lead lasting, and on volume being adopted and not derived; the chapter's wording is the narrower one.

### 5. The author's words on this step

All from user turns or the standing rulings.

- **1 November 2026 (UTC), to the assistant, on the Version C result.** "Of course investment loses in the short term before the gains have accumulated. That's literally what it is." In the same turn: "Changing the surrounding situation around an investment to make it not profitable also extends from its definition". (`chat, 2026-10-10`, U1686.)
- **10 November 2026 (UTC), same chat.** "Investments profile isn't a nothing burger, it's a statement about what the universe requires for compounding generativity. Profiles are profiles, not judgements necessarily." And, in the same turn, point 3 continues (nested quotation marks are the author's):

  > Although I do suspect that the "volume" of the lushness profile says something more about the differences between universes. And as usual, more is more.

  On horizons, point 2: "Lushness shouldn't be thought of as a single section. It applies at all horizons and should be considered at all horizons." (U1745, points 2 and 3. The turn was written in reply to the assistant's questions of A1744.)
- **12 November 2026, after Astra's review (standing ruling in the position statement §2b).** "Rate vs offset is a simple rule of thumb comparison. Rate always beats offset as long as rate can persist long enough. Volume covers the interaction of both even in the non simplistic case of either or." The writing lead's reading of it, not the author's wording: volume is the total log lushness of everything that follows, and for a regime rate times expected duration plus offset, marked *to be confirmed* in the statement. (`manuscript (V43_POSITION_r5)`, §2b.)
- **10 November 2026, on the baseline.** "Being above thermal baseline, and especially in a sustainably compounding way is an accomplishment." (Position statement §2, ruling of 10 November.)

The two statements of 1 November (*a nothing burger*, of a result the assistant had read weight into) and 10 November (*isn't a nothing burger*, of the investment profile) need not conflict. On the compiler's reading they answer different questions: the first says the trail-then-lead outcome is true by definition and carries no extra evidential weight; the second says the profile is informative about what compounding requires.

### 6. Open questions

- Whether the two readings of volume, the total and the area under the comparison profile, agree in the periodic case: *awaits a check* (Ch. 6 status table).
- Whether the repayment floor and generative window belong in the v4.3 body or stay in the appendix and a later work. The author was asked on 12 December 2026 whether they return and said (`chat, 2026-12-12`, D6): "I don't remember." The question stays open. The evidence found: the floor and the window were in v4.2 and v4.2b to 31 October; Version C kept the window as §6.8 and moved "Fragile gains, gambles and long shots (current 6.10)" out of Book One "to Gradient Ethics" (earlier record `9023e1c3-V42C_OUTLINE_r6.md`, chapter 6); the v4.3 chapters in earlier record `out` carry neither. That is a recorded move for the floor and no record for the window. See [step 7](07-phenomenon.md), open question "The v4.2 tiers in v4.3", for the full trail.
- Whether the physical reason for the deficit, that records cost free energy, is the author's account (assistant proposal of 5 December 2026, not adopted).
- Whether a model can show the early deficit as more than the definition of an investment: the 29 November bench found the helper's lead carried by event count, awaiting the author ([result entry](../web/result/2026-11-29-invested-lead-is-event-count.md), [activity confound](../web/tension/activity-confound-and-sufficiency.md)).
- Whether bare fluctuation can beat true new futures, how far compounding can go, and what machine would exploit the optimum between them (the open question in [the idea](../idea.md)). The author now regards the objection from heat as answered (21 December 2026; [the answers](../web/tension/furnace-and-forest.md)). What is left is a measurement.

### 7. Related entries

- [Lushness profile](../web/concept/lushness-profile.md): rate, offset, crossover, volume.
- [Persistence](../web/concept/persistence.md): hazard, expected duration, what lasting is worth.
- [Compounding generativity](../web/concept/compounding-generativity.md).
- [Thermal baseline](../web/concept/thermal-baseline.md).
- [Structure rises above the baseline](../web/claim/structure-rises-above-the-baseline.md).
- [The thesis, second reading: the proposal](../web/claim/thesis-proposal.md).
- [The invested lead is event count](../web/result/2026-11-29-invested-lead-is-event-count.md).
- [Activity confound and sufficiency](../web/tension/activity-confound-and-sufficiency.md).
- [The furnace and the forest](../web/tension/furnace-and-forest.md).
