# Recoverability and non-erasure

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/concept/recoverability.html)

> Derived from asymmetric distinction transport in the primitive calculus ('identity by recoverability, not recoverability by identity'); in v4.3, recoverability operates through rebuild hazard and the geometry of harm—separating recoverable offsets from permanent rate losses.

*Entry (generated):* **concept** · status **defined** · standing **stated** · updated 2026-12-26

- **Depends on:** [Distinction](distinction.md), [Relation, asymmetry, and orientation](relation-and-orientation.md), [The lushness profile, and volume](lushness-profile.md)
- **Needed by:** [Justice (and virtue)](justice.md), [Narrowing, widening, and foreclosure](narrowing-and-foreclosure.md), [Robust recovery](robust-recovery.md), [When does a promise to repair beat punishment alone?](../result/2026-12-25-promise-to-repair.md), [When does a second chance beat exclusion?](../result/2026-12-25-second-chance.md), [Can losing one missed correction cost the power to correct again?](../result/2026-12-26-one-missed-correction.md), [What can a perfect handover conceal?](../result/2026-12-26-what-a-handover-loses.md), [When does work create a dependence on its maker?](../result/2026-12-26-work-that-needs-its-maker.md), [Chesterton's fence](../outside/chestertons-fence.md)
- **Supported by:** [The action needed to undo a distinction: 2 hbar arccos beta, and why a rare difference can cost a full half-turn](../result/2026-12-14-action-to-undo.md), [When better recovery earns fewer bits](../result/2026-12-14-recovery-and-policy.md), [How much can a repair still buy?](../result/2026-12-14-remaining-access.md), [What does excision cost if everything can come back?](../result/2026-12-14-return-and-excision.md), [Undoing a distinction: which groups of carriers can make two futures agree, and what that costs](../result/2026-12-14-undoing-a-distinction.md), [When does a promise to repair beat punishment alone?](../result/2026-12-25-promise-to-repair.md), [When does a second chance beat exclusion?](../result/2026-12-25-second-chance.md), [Can losing one missed correction cost the power to correct again?](../result/2026-12-26-one-missed-correction.md), [What can a perfect handover conceal?](../result/2026-12-26-what-a-handover-loses.md), [When does work create a dependence on its maker?](../result/2026-12-26-work-that-needs-its-maker.md)
- **Mentioned on:** [Origins and handoffs: the pre-repository lineage of Omega](../../lineage/01-origins.md) (7), [Constructor theory (Deutsch & Marletto)](../outside/constructor-theory.md) (6), [Harm](harm.md) (6), [Access, recovery and consequence](../../access-glossary.md) (5), [Chesterton's fence](../outside/chestertons-fence.md) (5), [Justice (and virtue)](justice.md) (5), [Can losing one missed correction cost the power to correct again?](../result/2026-12-26-one-missed-correction.md) (4), [Chapter 5: What makes a future accessible?](../../argument-v52/05-access.md) (4), [Distinction](distinction.md) (4), [Narrowing, widening, and foreclosure](narrowing-and-foreclosure.md) (4), [The action needed to undo a distinction: 2 hbar arccos beta, and why a rare difference can cost a full half-turn](../result/2026-12-14-action-to-undo.md) (4), [Undoing a distinction: which groups of carriers can make two futures agree, and what that costs](../result/2026-12-14-undoing-a-distinction.md) (4), [Omega lab-notebook repository: lineage draft](../../lineage/02-omega-repo.md) (3), [Robust recovery](robust-recovery.md) (3), [The 3P method (principled, parsimonious, predictive)](the-3p-method.md) (3), [Alpha and Logos](alpha-and-logos.md) (2), [Cooperation](cooperation.md) (2), [Two depots](../../examples/two-depots.md) (2), [What can a perfect handover conceal?](../result/2026-12-26-what-a-handover-loses.md) (2), [When better recovery earns fewer bits](../result/2026-12-14-recovery-and-policy.md) (2), [When does work create a dependence on its maker?](../result/2026-12-26-work-that-needs-its-maker.md) (2), [Geometry of access](geometry-of-access.md) (1), [Gradient Ethics and the rise and dial-back of the cosmology](../../lineage/06-gradient-ethics-and-cosmology.md) (1), [How the terms changed](../../lineage/07-term-histories.md) (1), [Latest entries](../latest.md) (1), [What changed from v4.3 to v5.1](../../lineage/v43-to-v51.md) (1)

> **Recoverability** asks whether a distinction in an earlier context can still be reconstructed downstream through an unfolding—defining identity by recoverability rather than assuming identity first; in Book One, it separates a recoverable loss (an offset) from an irreversible foreclosure (a lasting rate loss). (compiler summary of `Omega Primitive Calculus v0` and v4.3 Ch. 6 & Ch. 10)

| Facts | |
|---|---|
| Most mature form | Omega Primitive Calculus v0 (3 Jun 2026) §6–§9 (3 Jun 2026): transport relation $A_r(d,e)$, compositional recoverability, non-erasure, and recurrent recoverability; plus `Layer A` recovery profiles |
| Latest form / usage | **Operationalized via hazard and geometry in v4.3:** rebuild hazard in Ch. 6 §6.6 (Proposition A.4.9) and "the way back" in Ch. 10 §10.1 (Aleppo seed vault duplicates; draft d6, which the author rejected, HANDOFF §5); not a standalone primitive in Book One v4.3. Book I v5.2 has *recovery* as a term with three meanings (`manuscript (05_Access)` §5.2): to get an answer back, to get a capability back, or to restore the earlier physical condition |
| Core slogan | *"identity by recoverability, not recoverability by identity"* (`Omega Primitive Calculus v0`) |
| Related concepts | [Distinction](distinction.md); [Relation, asymmetry, and orientation](relation-and-orientation.md); [Layer A](layer-a.md); [Narrowing, widening, and foreclosure](narrowing-and-foreclosure.md); [Persistence and the persistence filter](persistence.md) |
| Last updated | 15 December 2026 |

### Formal recoverability and non-erasure (Primitive Calculus v0)

In the root primitive calculus (`a source file` §6–§9), **recoverability** is derived directly from asymmetric distinction transport without presupposing identity, self, agent, valuer, or boundary labels:

Given a relational unfolding $r : X \to Y$ and distinctions $d \in D(X)$, $e \in D(Y)$, we say **$e$ recovers $d$ through $r$** iff $A_r(d, e)$. Three derived theorems immediately govern it (§7):

- **Weakening:** if $A_r(d, e)$ and $d' \le d$, then $A_r(d', e)$.
- **Strengthening:** if $A_r(d, e)$ and $e \le e'$, then $A_r(d, e')$.
- **Compositional recoverability:** if $A_r(d, e)$ and $A_s(e, z)$, then $A_{s \circ r}(d, z)$ by lax functoriality ($A_s \circ A_r \subseteq A_{s \circ r}$).

Two further notions sit directly on top of this floor:
1. **Non-erasure (§8):** an unfolding $r : X \to Y$ is non-erasing for a declared required set $D_{\text{req}} \subseteq D(X)$ iff every $d \in D_{\text{req}}$ has a witness $e \in D(Y)$ with $A_r(d, e)$.
2. **Recurrent recoverability (§9):** repeated reconstruction of a distinction pattern across a sequence, cycle, or perturbation family—the formalization of the project's early *vortex* intuition of organized persistence through throughput.

In the June 2026 lab-notebook repository, this machinery became [Layer A](layer-a.md)'s recoverability and theorem-transfer audit discipline ([02 §1, phase 6](https://omegacosmology.fyi/lineage/02-omega-repo.html#phase-6-formal-arm-lean-distinction-channels-and-alpha-2026-06-02-to-2026-06-07)) and later supplied the *recovery frame* vocabulary in [ODT](omega-decision-theory.md).

### How recoverability works in Book One (v4.3)

Book One drops the primitive-calculus notation and reads recoverability directly off the [lushness profile](lushness-profile.md):

- **Rebuild hazard (Ch. 6 §6.6, Proposition A.4.9):** the cost of ending a regime early is its rate excess over its successor divided by the hazard of its ending *plus the hazard of its being rebuilt*. **Irreversibility** is the limiting case where nothing can rebuild it (rebuild hazard $= 0$), forfeiting the entire excess over its expected remaining life (`manuscript (06_EVERY_HORIZON_d5)` §6.6).
- **The geometry of harm (Ch. 10 §10.1, draft d6, rejected by the author; HANDOFF §5):** a loss with a way back (such as the Aleppo gene bank backed up in Svalbard) costs an **offset**—the world falls behind and then runs level. An unrecoverable loss costs a **rate** for as long as anything lasts, and, d6 said, destroying the capacity to recover is the gravest harm of all (HANDOFF §9 item 4 lists such rankings among d6's mistakes, since the framework refuses a list of goods and evils) (`manuscript (10_HARM_SUFFERING_AND_DECEPTION_d6)` §10.1).

**Note, 14 Dec 2026 (compiler).** Research note 21 by Astra 6.3 (an AI system) gives a finite, exact account of when a difference between two pure records can be undone: by a unitary on a set S exactly when S meets every minimal group of carriers that reveals the difference, with arbitrary joint control on S ([result](../result/2026-12-14-undoing-a-distinction.md)). Its companion prices the correction in action, $2\hbar\arccos\beta$, and shows that with part of the world protected a rare sign difference costs $\pi\hbar$ for every probability up to one half ([result](../result/2026-12-14-action-to-undo.md)). **Interpretation (compiler):** this is a physical analogue of the question this concept asks of loss that can or cannot be rebuilt; the note does not make that link and does not say whether the price of reversal belongs in the count. It holds for pure records, a declared factorisation and a charged-control convention. None of it is the author's position. **Note, 26 Dec 2026 (compiler).** Getting the fact back is not getting the power to act back ([one missed correction](../result/2026-12-26-one-missed-correction.md)).

### The archetype: redemption

Redemption is the story of a way back after a fall. The author uses it from January 2026 for what the framework allows when an agent has left the viable path: "This implies the possibility of redemption" (7 May 2026). The table is the compiler's mapping from the author's lines; the right-hand column separates them from the manuscript drafts.

| In the story | What it stands for | Formal content in the framework |
|---|---|---|
| The fall | An agent leaves Omega, loses viability on the large scale | "Agents exit omega temporarily and rejoin" (author, 7 May 2026, U028). Exit need not end local viability (6 May, U139) |
| Being brought back | Help from the rest of the field | "the individual past the horizon relying on energy (redemption) from the rest of the agentic field to pull it back onto a stable trajectory?" (author, 5 May 2026, U013, a question) |
| The way is open | Connectivity kept with Omega | "Possibility of redemption is maintaining past and future connectivity with omega, even sparsely/improbably?" (author, 7 May 2026, U044, a question). This is this entry's recoverability, read on a trajectory |
| Mercy, forgiveness | Repair applied to a shared world | "forgiveness as mercy ... allowing for something like redemption" (author, 22 Jan 2026); "a spectrum of repair applied to a multiagent system" (author, 26 Oct 2026, U454). See [cooperation](cooperation.md). For a worked case of graded return, see [a second chance](../result/2026-12-25-second-chance.md) (Astra 6.3) |
| The point of no return | A limit on the way back | "the sort of destabilization that makes you even exit Omega will make it ever more difficult to recover" (author, 5 May 2026); the edges may be event horizons. See [terminal solitude](terminal-solitude.md) |

The author left the limit open: "So I guess I'm not sure." On 28 September 2026 Claude asked, of a valuer trapped past a horizon, whether isolation is self-sealing or others can break it open. The author answered: "This is the point of the christian redemption doctrine right? Not sure how a human dying makes that deformation that allows for recovery, but it is the correct shape for what you are asking for". Later in the same chat, after another turn (U181): "QI makes the identity invariant something more like an immortal soul. I'm not sure how but that feels like its the ultimate tie into redemption" (U181; "QI" read as quantum immortality, the compiler's reading, since the assistant turn just before had introduced it). On 10 October 2026 the author asked that "Recovery and redemption" feature in the structural isomorphism discussion, and called the theology analogs "speculative extensions" that "aren't ungrounded".

Where the word stands in the manuscript. The v4.3 chapters do not use "redemption". Earlier drafts (LLM-written) define it: "a trajectory whose effect on the access of others changes sign" (a chapter draft on harm and recovery, §6.6), and "the restoration of generative capability after damaging contraction" (the theology draft, §9). An assistant's handoff advised keeping the word "only in philosophical notes" and using re-entry in technical documents. None of these is the author's wording.

*Interpretation (compiler).* The archetype compresses a claim about when recoverability still holds for a trajectory that has contracted: while a route back exists, harm is an offset; past it, a rate. It also gives a reason, in the draft's own terms, to keep the route open for others, which is the entry's point about [harm](harm.md) and recovery.

*Interpretation (compiler).* Getting the fact back is not getting the power to act back. In one model, a replacement that learns the missing bit one tick later still has over a 10% chance of never regaining contact, and that costs a rate ([one missed correction](../result/2026-12-26-one-missed-correction.md)). In a finite workshop that can always be repaired, one cut costs only an offset ([work that needs its maker](../result/2026-12-26-work-that-needs-its-maker.md)). A risk that recurs can cost a rate even when every recovery works, because the builder gives up work to make recovery easy ([what a handover loses](../result/2026-12-26-what-a-handover-loses.md)).

**Note, 14 Dec 2026 (compiler).** Two research notes by Astra 6.3 (an AI system) bear on the cost of a lost route when it can be recovered. In a finite model the same release of supply raises or lowers breadth by $b\Pr(X=1,R=0)-c$ according to whether a second route can answer the call directly, so a copy that agrees with the primary on every ordinary run is not thereby a substitute ([last bearer and last route](../result/2026-12-14-last-bearer-and-last-route.md)). With every configuration recurring almost surely, a delay of $D$ rounds still costs $\sum_t \Pr(D>t)\,g_{T-t}$ and a permanently restricted access costs a positive rate ([return and excision](../result/2026-12-14-return-and-excision.md)). Possible return and recovery in time are different questions.

### Lineage

| When | How the concept stood | Source |
|---|---|---|
| May–Jun 2026 | Formalized in Primitive Calculus v0 (non-erasure and recoverability; author's *"answer to the ship of thesus"*) | `## Excerpts` (below) |
| Nov 2026 | Operationalized in Book One v4.3 as the core of cautious, reversible action and institutional error-correction | `manuscript (11_COOPERATION_POWER_AND_JUSTICE_d2)` |
| 22 Jan to 28 Sep 2026 | The author's redemption lines: forgiveness as mercy (22 Jan); the possibility of redemption as exiting and rejoining Omega (5 to 7 May); the Christian doctrine as the shape of the deformation that allows recovery (28 Sep); a request that recovery and redemption feature in the isomorphism discussion (10 Oct). Not in the v4.3 chapters | ChatGPT export, 2026-01-22, U015; Claude export, 2026-05-05, U013; ChatGPT export, 2026-05-07, U028, U044; Claude export, 2026-09-23, U177, U181; chat, 2026-10-10, U023 |

### Excerpts

#### In the author's words

> "Irreversibility was actually a key component of the older (more philosophical) version of this framework. We need to fix the theory in a way where it falls out, not patch it in ad hoc" (6 May 2026 UTC; ChatGPT export, `2026-05-06`, U105)

> "recoverability is basically identity because of no self evidencing. The true Markov blanket is like a vortex. The pattern is primary, not it's constituents that churn." (1 Jun 2026 UTC; ChatGPT export, `2026-05-31`, U153)

> "recoverability is our answer to the ship of thesus. Poetically, it's pretty close to describing what a thing's essence is." (4 Jun 2026 UTC; ChatGPT export, `2026-06-03`, U027)

> "My intuition is that there is redemption. But the sort of destabilization that makes you even exit Omega will make it ever more difficult to recover. I guess maybe the edges that define omega could be event horizons by that logic though. So I guess I'm not sure." (5 May 2026 UTC; Claude export, `2026-05-05`, U013)

> "This implies the possibility of redemption. Agents exit omega temporarily and rejoin, being pulled away from the agentic event horizon by deformations from the rest of the agentic field (and couplers)." (7 May 2026 UTC; ChatGPT export, `2026-05-07`, U028)

> "Possibility of redemption is maintaining past and future connectivity with omega, even sparsely/improbably?" (7 May 2026 UTC; same chat, U044)

> "This is the point of the christian redemption doctrine right? Not sure how a human dying makes that deformation that allows for recovery, but it is the correct shape for what you are asking for" (28 Sep 2026 UTC; Claude export, `2026-09-23`, U177)

> "Recovery and redemption should also feature in the structural isomorphism discussion. Very consequential to the ethical/moral discussion." (10 Oct 2026 UTC; Claude export, `2026-10-10`, U023)

> "Forgiveness and reconciliation is just degrees of the same thing no? Its a spectrum of repair applied to a multiagent system." (26 Oct 2026 UTC; ChatGPT export, `2026-10-23`, U454)

#### In the primitive calculus (3 Jun 2026, LLM-written)

> Recoverability is derived from asymmetric distinction transport. It does not use identity, self, agent, valuer, boundary, or object labels as evidence. (`a source file`)

> The informal vortex intuition is formalized as **recurrent recoverability**. (`a source file`)

#### In v4.3 Chapters 6 & 10 (LLM-written drafts)

> Irreversibility is the case in which nothing can rebuild it, and then the whole excess over its expected remaining life is lost. (`manuscript (06_EVERY_HORIZON_d5)`)

> A loss that is recovered from costs an offset: the world falls behind and then runs level. A loss that cannot be recovered from costs a rate, for as long as anything lasts. (`manuscript (10_HARM_SUFFERING_AND_DECEPTION_d6)`)

### Sources

- Claude export `chat, 2026-05-05`, `chat, 2026-09-23`, `chat, 2026-10-10`; ChatGPT export `chat, 2026-05-07`, `chat, 2026-10-23`, `chat, 2026-01-22`; `a source file` §6.6, `manuscript (06_THEOLOGY_AND_DIVINE_COMPLETION)` §9, `a source file` — the redemption archetype section.
- `a source file` §6–§9 — recoverability, derived theorems, non-erasure, recurrent recoverability.
- `manuscript (06_EVERY_HORIZON_d5)` §6.6 — rebuild hazard and irreversibility (Proposition A.4.9).
- `manuscript (10_HARM_SUFFERING_AND_DECEPTION_d6)` §10.1 — recoverable offsets vs. unrecoverable rate losses.
- [`lineage/02-omega-repo.md`](../../lineage/02-omega-repo.md) §1–§2.
