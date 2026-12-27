# Omega Decision Theory (ODT)

[Wiki index](../../README.md) · [Live page](https://omegacosmology.fyi/web/concept/omega-decision-theory.html)

> A decision theory that treats a decision as a physical process inside the world and asks which physical changes amount to choosing differently. Unfinished, and deferred from Book One.

*Entry (generated):* **concept** · status **defined** · standing **historical** · updated 2026-12-15

- **Depends on:** [Layer A](layer-a.md), [Corridor](corridor.md), [Lushness](lushness.md)
- **Needed by:** [Gradient and Gradient Ethics](gradient-ethics.md)
- **Supported by:** [When does restraint earn its keep?](../result/2026-12-14-when-control-pays.md), [A correct forecast and a wrong decision](../result/2026-12-15-correct-forecast-wrong-decision.md), [When the applicants know the rule](../result/2026-12-15-rulings-and-adaptation.md)
- **Mentioned on:** [Omega lab-notebook repository: lineage draft](../../lineage/02-omega-repo.md) (7), [Concepts](../../concepts.md) (4), [Drive catalogue and manuscript version history (Omega Cosmology)](../../lineage/03-manuscript-versions.md) (4), [Gradient Ethics and the rise and dial-back of the cosmology](../../lineage/06-gradient-ethics-and-cosmology.md) (3), [Gradient and Gradient Ethics](gradient-ethics.md) (3), [How the terms changed](../../lineage/07-term-histories.md) (3), [Corridor](corridor.md) (2), [Origins and handoffs: the pre-repository lineage of Omega](../../lineage/01-origins.md) (2), [Primary goods and the veil of ignorance (Rawls)](../outside/rawls.md) (2), [The planned series](../../series.md) (2), [Timeline, November 2025 to December 2026](../../lineage/index.md) (2), [Access, recovery and consequence](../../access-glossary.md) (1), [External references](../../references.md) (1), [Frame](frame.md) (1), [Layer A](layer-a.md) (1), [Lucifer (archetype)](lucifer.md) (1), [Omega Nexus](../../index.md) (1), [People and roles](../../people.md) (1), [Preference for flexibility (Kreps)](../outside/kreps.md) (1), [Recoverability and non-erasure](recoverability.md) (1), [The omegacosmology repository: history as recorded in the repo](../../lineage/04-omegacosmology-repo.md) (1), [The quantum turn and QFT pivot](quantum-turn.md) (1), [Value uncertainty principle (and veil of consequence)](value-uncertainty-principle.md) (1)

**New here? Start with this**

If the chooser is part of the world, what does it mean to choose differently? This theory tries to say, and it is unfinished.

**Seeing an action is not the same as doing it**

![A picture of one worked case. Z is a hidden fair coin, Y copies Z, and the action C usually matches Z. On the left, you see that C is 1: Y is 1 in 90 per cent of those cases, because C points to Z. On the right, you set C to 1 yourself, which cuts the link from Z to C: Y is 1 in 50 per cent of cases.](../../assets/figures/web-concept-omega-decision-theory-1.svg)

Y copies a hidden coin Z. The action C usually matches Z. Picking the cases where C is 1 picks out Z, but setting C yourself does not move Z.

- **What it is** A decision theory that treats a decision as a physical process inside the world. It asks which physical changes count as choosing differently.
- **Why it matters** The thesis compares options by what follows from them. This theory would say what an option is for a chooser who lives inside the world.
- **Where it stands** Unfinished: its own draft says the counterfactual part remains open. It is deferred from Book One, and no document names where it goes.

Step by step: [Value](../../path/1-value.md). For the world it works in: [Omega](omega.md). The full entry follows.

**In brief (paraphrase).** Omega Decision Theory (ODT) starts from the idea that the physical field of futures, [Omega](omega.md), comes first, and that agents, plans and evaluators are structures inside it. It asks which physically realizable variations of a decision process count as choosing differently, and how their complete consequences should be compared. Its most mature form is v4 chapter 6. It is deferred from Book One; no document names its destination, and the series page infers [Gradient Ethics](gradient-ethics.md).

> Omega Decision Theory (ODT) asks which physically realizable variations of an embedded decision process correspond to choosing differently, and how their complete consequences should be compared. (`a source file`)

| Facts | |
|---|---|
| Most mature form | v4 Chapter 06 ("Omega Decision Theory: physically situated choice", 9 Oct 2026; a later v4 text, Omega Cosmology v4 (10 Oct 2026) of 10 Oct 2026, was not compared) + ODT skeleton v0 (9 Oct 2026) / ODT rebuild draft v1.1 (9 Oct 2026) |
| Latest form / usage | **Deferred from Book One** (destination not named by any document; [series](../../series.md) infers a later volume, [Gradient Ethics](gradient-ethics.md)); ODT0 decision floor and corridor theorems retained in Lean in earlier record `omega` |
| Two layers | **Generic ODT** (physical implementation, counterfactual matching, complete-continuation comparison) + **GE-ODT** (applying Gradient Ethics commitments) |
| Related terms | [Layer A](layer-a.md); [Corridor](corridor.md); [Deformer](deformer.md); [The quantum turn and QFT pivot](quantum-turn.md) |
| Last updated | 15 December 2026 |

### What it says (most mature formulation, v4 ch. 06)

ODT starts from the premise that the physical futuresfield ([Omega](omega.md)) is prior to any decision problem: agents, plans, and evaluators are structures *inside* native physical development, so an action menu describes a situated slice of physical possibility rather than defining it (`a source file`).

#### 1. Decision lineages, information, and plans
- A **decision lineage** $J$ is the physically persisting organization carrying the choice through the relevant interval (a motor-selection process, learned disposition, planning architecture, or institutional rule). Persistence is not constancy: $J$ may learn, repair itself, replace components, or modify its own architecture.
- **Available information** spans classical records, analog variables, and coherent quantum degrees of freedom; generic ODT does not equate information with an already-classical record.
- A **plan** $\pi$ is a physically implementable organization of response to available information—including waiting, investigating, committing, delegating, and self-modification, with all energy, time, memory, and opportunity costs kept inside the resulting continuation.

#### 2. Three distinct objects & counterfactual matching
ODT separates (1) **native continuation** (actual development from root + law), (2) **implementable variations** (alternative operations with a physical witness retaining native law, locality, and resource accounting), and (3) **counterfactual matching** ($m$: the rule specifying which surrounding conditions and shared causes vary or stay fixed).

Crucially, **conditioning is not implementation**. In v4's confounding example, an unobserved condition $Z \in \{0,1\}$ (fair coin) determines outcome $Y=Z$, while action $C$ correlates with $Z$ at $0.9$: conditioning gives $P(Y=1 \mid C=1) = 0.9$, whereas an actuator setting $C=1$ without altering $Z$ leaves $P(Y=1) = 0.5$. To locate the physical anchor without arbitrary final-act edits or remote cosmic rewrites, v4 proposes **latest history-consistent divergence** as a candidate matching rule (while keeping anchor ambiguities explicit).

#### 3. Complete-continuation comparison & bounded judgment (ODT0–ODT2)
For each justified matching rule $m$ and plan $\pi$, ODT evaluates the complete continuation $\Omega_\pi^m$ under a (possibly partial) relation $\succeq$—comparing plans by relative profiles rather than hidden scalars. **GE-ODT** applies Gradient Ethics to these continuations, keeping [lushness](lushness.md) (weighted breadth) distinct from [access](access.md), first arrival $\tau$, sustained maintenance, and regeneration.

For bounded agents, the practical three-stage architecture remains:
1. **ODT0 — License:** check whether implementation, matching, and consequence models support the declared [corridor](corridor.md) requirements ([Layer A](layer-a.md)), keeping *demonstrated violation* distinct from *insufficient justification*.
2. **ODT1 — Compare:** retain supported partial comparisons without forcing incomparable trade-offs onto one unit.
3. **ODT2 — Arbitrate:** where action is still required on an incomparable frontier, apply an explicit, recorded rule (negotiated priority, fairness criterion, lottery, or registered score).

Under stable preferences—where every voluntary plan revision strictly improves the complete plan and pure resource loss is strictly worse—a finite sequence of offers cannot money-pump a persisting organization (conditional preference theorem in v4 §06; Theorem 1 in ODT skeleton v0 (9 Oct 2026)).

**Later work (15 Dec 2026, compiler).** A [worked test](../result/2026-12-15-correct-forecast-wrong-decision.md) by Astra 6.3 (an AI system) gives ODT0's "insufficient justification" an exact case: two machines that no available observation separates, with opposite whole-field verdicts, where any one rule falls at least 0.3264 bits short in one of them. It also gives a condition under which a participant can know one comparison without knowing the rest of the field.

### What it is not

| Not | Why | Source |
|---|---|---|
| A completed counterfactual theorem | v4 §06 states explicitly: "The counterfactual construction needed to complete that theory remains open." | `a source file` |
| A drop-in replacement for EUT or CDT | Recovers act-level CDT only under a specified causal intervention model and expected utility | `a source file` |
| An automatic verdict on Newcomb or Pascal | Newcomb, lesion, and correlated-agent cases test the matching rule; answers are not baked into lineage definitions | `a source file` |

### Lineage

| When | How ODT stood | Source |
|---|---|---|
| 2 Jul 2026 | The author asks: "Are we able to formalize (omega) ODT (working title)?" | ChatGPT export, 2026-06-21, U069 |
| 3 Jul 2026 | Introduced in earlier record `omega` as a constraint-first "decision floor" (ODT0–ODT2); ODT0 theorems retained in Lean at closeout | [01 §3.5](https://omegacosmology.fyi/lineage/01-origins.html#35-june-july-2026); [02 §2–§3](https://omegacosmology.fyi/lineage/02-omega-repo.html#2-concept-genealogy) |
| 15 Sep – 3 Oct 2026 | Staged ODT in v2 and v3.2 Part 08 (licensing, partial order, arbitration) | `a source file` |
| 9 Oct 2026 | Mature physical formulation in v4 Chapter 06 (ODT skeleton v0 (9 Oct 2026), ODT rebuild draft v1.1 (9 Oct 2026)) | `a source file` |
| Late Oct 2026 | Deferred from Book One in v4.2 to later volumes (*Gradient Ethics*) | [`concepts.md`](../../concepts.md) (`#omega-decision-theory`) |

### Objections and reviews

| Date | Who | Objection / Finding | Where it stands |
|---|---|---|---|
| 3 Oct 2026 | v3.2 self-check | "Existential reachability is weaker than robust recovery." Optimistic models fabricate repair routes | Core proof obligation of ODT0 via [Layer A](layer-a.md) witnesses |
| 9 Oct 2026 | v4 §06 | Earlier finite decision prototype scored 5/6 vs. 35/36 for direct optimization under the same guards | Recorded as evidence against the earlier prototype; no new probe run for the v4 rebuild |
| 9 Oct 2026 | v4 §06 | Latest history-consistent divergence may have multiple incomparable qualifying sections or none in continuous time | Kept visible as an open construction problem |

### Excerpts

#### In the author's words

> "Framework doesn't speak of accountability so far. Only future." (15 Sep 2026 UTC; ChatGPT export, `2026-09-15`, U009)

> "Lushness decides. But no omniscience biases bounded decision making." (15 Dec 2026; `chat, 2026-12-15`, H1)

#### In v4 Chapter 06 (most mature manuscript draft, LLM-written)

> The futuresfield is prior to the decision problem. Organisms, controllers, institutions, plans and evaluators are structures within native development. (`a source file`)

> Restricting native histories to those in which a plan occurs generally gives a conditional distribution. It need not describe the effects of implementing the plan. (`a source file`)

> Choices are compared, never scored. This is the only form that survives in QFT, where relative entropies are finite but regional entropies are not. (`a source file`)

### Worked examples and intuition pumps

| Case | What it shows | Source |
|---|---|---|
| Shared water system repair | Compares a fast proprietary controller, a slower distributed repair, and further investigation across supply, health, knowledge, and dependency—neither speed nor plurality gets an automatic bonus | `a source file` |
| Confounded actuator ($Z \to C, Y$) | Selecting native histories where $C=1$ selects the common cause $Z$ ($0.9$), whereas physically actuating $C=1$ leaves $P(Y=1)=0.5$ | `a source file` |
| Newcomb under persistence interval $I_V$ | If the scan reads the persisting organization $\theta_V$ inside $I_V$, the agent one-boxes; if the organization turned over, it two-boxes | `a source file` |

### Nearest relatives

| Relative | Field | How ODT differs | Source |
|---|---|---|---|
| [Causal decision theory](https://en.wikipedia.org/wiki/Causal_decision_theory) (CDT) | Decision theory | Recovered under act-level causal intervention + expected utility, but ODT grounds the intervention scope in physical organization | `a source file` |
| [Newcomb's paradox](https://en.wikipedia.org/wiki/Newcomb%27s_paradox) / resolute choice | Decision theory | Tests counterfactual matching against physical persistence rather than stipulating logical counterfactuals | `a source file` |
| [Kreps (1979)](https://doi.org/10.2307/1910406) preference for flexibility | Economics | Axiomatizes option value; ODT derives it from "value requires valuers" and continuation structure | `a source file` |

### Questions

#### How likely is each option?

Omega gives no number until you say how the choice is made. It holds what would follow from each operation, and this needs no chance that anyone performs it. Book I v5.2 gives the case of a pupil who can wait for a finding before she picks a course (`manuscript (04_Omega)` §4.2, §4.3). She has four possible plans. That does not give each plan a chance of one quarter: the plans "have no entitlement to a quarter of the future apiece". If an analyst thinks of one more plan, the pupil does not become more likely to succeed. An earlier draft, v5.1, made the point with a council and its proposals: "Only the decision procedure can tell us which." (`manuscript (04_Omega)` §4.1). A comparison does not need the number. It starts from one present and asks what follows from each option.

**What stays open.** How a chooser that is itself part of the world turns possible operations into one act, and what to hold fixed when it "chooses differently". v4 has a candidate rule, latest history-consistent divergence, and calls the construction unfinished (above). Book I goes only one step: whatever sets the choice is also part of Omega, and it "must come back into a claim about the whole field" (v5.2 §4.1). **What would settle it (compiler):** a physical rule that gives one clear answer in the test cases above, the confounded actuator and Newcomb's problem included.

#### What should a chooser do who cannot know everything?

The framework has no finished answer. The author keeps two things apart: "Lushness decides. But no omniscience biases bounded decision making." (15 December 2026, H1). Lushness ranks the courses. It does not tell a chooser with limited knowledge how to act. The author had said on 26 October 2026: "Omega becomes an ethics from a description when omniscience is taken away, yes." (quoted on [Omega](https://omegacosmology.fyi/web/concept/omega.html#in-the-authors-words)). So the missing knowledge is not a detail to add later. It is where the ethics starts (compiler).

Which way does it bias a choice? The author does not say. One case has been worked out (compiler). In [a game where the course with the most lushness probably ends play](https://omegacosmology.fyi/web/result/2026-12-15-when-play-ends.html#what-if-you-are-not-sure-of-the-rules), suppose the chooser gives a small chance to rules under which that course loses a little in every round. Over enough rounds, the safe course then has the better average. A doubt of 1 in 100 is enough from round 966. Two warnings go with it. The chooser must accept the average over the worlds they think possible as their guide, and other doubts can favour the gamble.

Book I v5.2 adds a safe rule and a limit (`manuscript (12_The_last_word)` §12.3). The rule: if the largest loss that you could have missed is smaller than the gain you have established, you know which course is better. The limit: two situations can give you the same records and call for opposite actions, and then "More computation on the records cannot supply the missing fact."

**What stays open.** A general rule for choosing under such doubts. The three stages above license, compare and arbitrate, but they do not say how to weigh doubts about the rules themselves.

### Sources

- `chat, 2026-12-15` (H1): the author on bounded choice.
- `manuscript (04_Omega)` §4.1 to §4.3; `manuscript (12_The_last_word)` §12.3 (Book I v5.2, LLM-written draft) — the pupil's four plans; what a participant can know.
- `manuscript (04_Omega)` §4.1 (v5.1, an earlier LLM-written draft) — the council's three proposals.
- `a source file` (Chapter 06) — most mature manuscript formulation.
- `a source file`; ODT rebuild draft v1.1 (9 Oct 2026) — 9 October 2026 formal rebuilds.
- `a source file` (Part 08) — staged ODT0–ODT2 architecture.
- [`concepts.md`](../../concepts.md) (`#omega-decision-theory`); [`lineage/01-origins.md`](../../lineage/01-origins.md) §3.5; [`lineage/02-omega-repo.md`](../../lineage/02-omega-repo.md) §2–§3; [`series.md`](../../series.md).
