# Origins and handoffs: the pre-repository lineage of Omega

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/lineage/01-origins.html)

Draft for [Omega Nexus](../index.md). Compiled 2026-12-05 from loose files only (no repository history was consulted).
Official attribution of the papers is "S. Poole"; this page says "the author" throughout.

Conventions used here:

- **Source says** = stated in the file. **Inference** = my reading, marked as such.
- Dates printed inside a document are given as "dated". Dates taken only from the file system are given as "file timestamp" (ts). Many files in `Echo\Omega\` share the timestamp 2026-05-10 00:01, which is a bulk copy time, not a writing date.
- File names are relative to the local working folder unless a full location is given in the source table.

---

## 1. The pre-Omega lineage (Nov 2025 to Apr 2026)

### 1.1 ECHO (21 Nov to 7 Dec 2025)

ECHO went through three forms in about two weeks, and the acronym was re-expanded each time. This is a contradiction in the record, not a single theory.

- **ECHO as ontology, dated 21 Nov 2025** ("Emergent Coherence Hologram Ontology"; `ECHO - claude ver.docx`, Echo - claude2, Echo - claude3, screenshot `echo p1 - progenitor.PNG`). Source says: reality is a computational trace inside a timeless "rule-universal" substrate containing all possible rules; value, meaning and morality exist only inside high-coherence subsystems (observers); systems that fail to maximize "Persistent Value" (P x C x V: persistence, coherence, value complexity) while minimizing entropic friction are "self-terminating". The docx lists six theorems and admits the "black hole problem" (maximal persistence may favor minimal complexity) is unresolved; `claude2` adds a "Black Hole Repeller" theorem; `claude3` lists nine theorems. Theorems include value localization, moral convergence, instability of "monolithic tyranny at scale", and substrate portability. *Added 7 Dec 2026 from the Claude export:* the conversation opens on 20 Nov 2025, 03:03 UTC, with a text the author found online (not used here). Late that day (UTC) the author pastes a rewrite from Gemini that already uses the name ECHO (23:49, U021) and a dialogue with Gemini shown to Grok (23:51, U023); at 23:54 they attach ECHO.pdf as "an early version courtesy of GPT-5" and ask Claude for a rewrite (U025). They claim one idea as their own: "The irreducibility insight was mine by the way." (21 Nov, 00:00 UTC, U027). Who wrote the first ECHO text is not stated (`chat, 2025-11-20` U001, U021, U023, U025, U027).
- **ECHO as measurement framework, dated 22 Nov 2025** ("Entropy Constrained Homeostatic Optimization"; `Echo p1.PNG`). Source says: four measurable quantities (viability P, coherence C, [empowerment](../web/outside/empowerment.md) V, dissipation F) characterize autonomous-system persistence; claims are sorted into theorems, proto-theorems and conjectures; the stated motivation is that ethical intuitions about cooperation, informational limits on agency and thermodynamic requirements for persistence "share a common structure". `ECHO abstract.PNG` (ts 2025-11-23) gives a "substrate-relative thermodynamic functional" L_ECHO. `updated_ECHO_outline.pdf` (dated 25 Nov 2025) states the functional L = w_P r_P + w_C c + w_V v - w_F f and five theorems (A: architectural scaling bound; B: distributed scalability; C: "horizon repeller"; D: empowerment-dissipation inequality; E: stationary optimality); its sections 4-7 and appendices are empty headings.
- **ECHO as "Rosetta stone", dated 7 Dec 2025** ("Entropy-Constrained Hierarchical Organization"; ECHO Rosetta Stone (7 Dec 2025), title "The Thermodynamic Price of Information"). Source says: sustained information is physically expensive; real architectures run far above the Landauer limit, giving architecture-dependent ceilings on integrated information ([IIT](../web/outside/iit.md)), inference complexity (FEP) and constructive depth (Assembly Theory). It explicitly "does not answer normative questions" (conclusion, p. 15).

**Passed forward (inference unless noted):** value exists only where observers/[valuers](../web/concept/valuer.md) are; persistence as the filter; the pairing of coherence with recoverable structure; empowerment as causal influence on future states (a precursor of [reachability](../web/concept/reachability.md)); the "horizon" image (later "agentic event horizon" in Project [Omega](../web/concept/omega.md) multifield recap (May 2026) s.7, which itself says redemption/horizons connect to "older [TELOS](../web/concept/echo-telos-agape.md) concepts"); and the symbol Omega, which in Nov 2025 denotes an observer subsystem (Omega, Omega_sigma "scale-bound observers"), not the later theory. The retreat from ontology (21 Nov) to constraint-only claims (7 Dec) is the first instance of a pattern that recurs throughout: ambition stated, then claim boundary tightened.

### 1.2 TELOS (23 Nov and 9 Dec 2025)

- `TELOS.pdf`, dated 23 Nov 2025, "Draft v1.2", anonymous. Source says: "Thermodynamic Emergence of Localized Observer Systems"; observerhood (coherence C and empowerment V maintained against dissipation F) is a filter, a rare stable attractor; persistence constraints force survivors onto a trajectory, "a thermodynamic channel carved from below"; systems on it reach "Escape Velocity" (substrate migration). It calls ECHO its companion ("ECHO provides the empirical tools; TELOS offers the interpretive vision") and offers a Fermi-paradox reading (s.5.3). It says it is descriptive, not prescriptive.
- TELOS 2 0, dated 9 Dec 2025. Source says: separates what is physically feasible (ECHO) from what is dynamically persistent (TELOS); L is "not postulated as a universal objective"; value is "strictly localized" to self-modeling observers; sustained deception is structurally unstable; superlinear coordination overhead makes centralized coercive regimes metastable; "functional [caring](../web/concept/caring.md)" and a "thermodynamic ethics of persistence" follow, with preserving observerhood in others as a condition of sustained viability. Sections 10-13 are headings only.

**Contradiction recorded:** v1.2 frames persistence as "an optimization problem"; 2.0 denies L is an objective.

**Passed forward:** the landscape vocabulary of repellers, metastable traps and attractors; the channel/trajectory picture (inference: ancestor of "[corridor](../web/concept/corridor.md)"; the word "corridor" does not occur in any pre-Omega PDF I extracted); deception-as-cost (returns in Omega first final draft s.14 as "deception fails under horizon extension"); preservation of other observers as structural, not moral.

A sibling one-pager, `Agape p1.PNG` (dated 23 Nov 2025, "AGAPE: Asymptotic Gradient Attractor for Persistent Emergence"), restates the inversion ("Reality exists inside observers") and claims to address the value, is-ought and hard problems. It is the earliest use of "gradient" in a title that I saw.

### 1.3 Scaling papers (Nov 2025)

- `scaling abstract.PNG` ("Thermodynamic Scaling Bounds for Centralized and Distributed Autonomous Systems", dated "November 2025"; ts 2025-11-28) and Scaling Paper V2 ("A Thermodynamic Theory of Scalable AI Systems", undated, anonymous; ts 2026-05-10 is copy time). Source says: if architectural overhead grows as N^gamma and resources as N^lambda with gamma &gt; lambda, a finite critical size N_crit exists regardless of training or objective; distributed/modular designs escape it; environmental correlation raises the effective exponent. `Centralization scaling bound.png` (ts 2025-11-24) is the figure for "Theorem A".
- **Passed forward:** the anti-centralization result (TELOS 2.0, then the "no unilateral control" argument in [gradient ethics](../web/concept/gradient-ethics.md)); cost as a primitive in Omega Theory v11 (P3) and `v13` (dissipative cost floor).

### 1.4 Side papers on mind (28 Nov 2025)

`Geometry of Intelligence.PNG`, `the shape of thought.PNG`, `Shape of Thought v2.PNG` (not opened) and `Metacognitive layers.PNG` (title on page: "Charting the Landscape of Thoughts, Concepts, and Meaning"), all dated 28 Nov 2025 and anonymous. Source says: general intelligence as representational efficiency (free energy plus an effective-dimension penalty); mind as "tuning" into abstract realms. I found no explicit line from these papers into Omega (stated as absence of evidence, not a finding). *Added 7 Dec 2026:* the author later used "spaces of meaning" as an analogy within Omega, on consciousness and [lushness](../web/concept/lushness.md): "like k is analogically a wormhole into the ""spaces of meaning""" (24 Sep 2026; `chat, 2026-09-23` U036). See [Related works](08-related-works.md).

### 1.5 Gradient ethics / Gradient Field Theory of Value (Dec 2025 to May 2026)

- **`gradient_ethics.pdf`, dated 5 Jan 2026** (title: "Value Preservation Under Uncertainty"; `Gradient P1.PNG` is its first page). Source says: value is "the preservation and expansion of probability-weighted future reachability for coherent agentic systems"; irreversibility plus uncertainty mean robust agents must not eliminate future options or other agents; rights, justice, cooperation and corrigibility are heuristics constraining dangerous actions; even dominant agents cannot safely converge on unilateral control. No decision procedure or utility function is offered. The name "gradient ethics" is in the file name, not in the paper title.
- **Gradient Field Theory of Value-v51, dated 5 May 2026** (title: "Dynamics, Coherence, and Value ... (v5.1)"). Source says: value and alignment are reframed as "persistence of action-relevant distinctions under dynamics"; coherence functional C_info = I-dot x rho x (1 - sigma) (persistence, [recoverability](../web/concept/recoverability.md), degradation); "Value exists where distinctions persist"; a spectral proxy is offered as diagnostic only, "not a substitute" (App. A.12).

**Passed forward (source says):** [Single Omega](../web/concept/single-omega.md) evidence artifact (May 2026) s.7 names C_info as the "older coherence formulation" that Single Omega "compresses" into entropy of viable trajectory classes. Project Omega multifield recap (May 2026) (opening) lists Gradient Ethics, Scaling v2, Echo and TELOS as the older documents a new collaborator will be given. `Behavioural Insights X Omega.txt` (ts 2026-05-19) calls the gradient papers "progenitor drafts".

### 1.6 The irreducibility / constrained-reachability paper (26 Mar 2026)

intelligent agency under computational irreducibility; the title inside is "Robust Agency via Constrained Reachability" (file name and title disagree). Source says: a control law a_t = argmax of log(E[R Pi] - lambda Var(R Pi)) times Theta, built by removing failure modes of plain reachability maximization: recoverability weighting against irreversible traps, variance penalty against risk, epistemic grounding against corrupted estimates, adaptive trust against manipulation. Appendices are empty headings.

**Passed forward:** the four primitives of Omega Theory v11 (reachability R, recoverability Pi, cost F, epistemic alignment Theta) reuse this paper's symbols and its "one term per failure mode" method (inference from matching notation).

### 1.7 GUM

GUM TOY paper1 (dated 2025-12-25; ts 2026-01-22) is **not the author's work**: it is a third-party physics paper from the "GUM AI Foundation" proposing a hyper-elastic continuum model of quantum mechanics. I found no reference to it in any Omega text I read; its role in the lineage is unestablished. It should be filed as collected reading unless other evidence appears.

---

## 2. The birth of Omega (early May 2026)

**Dating.** All seven theory texts carry copy timestamps (2026-05-10 00:01, or 11:47 for "Single"). Internal anchors: gradient v5.1 is dated 5 May 2026; Old report 20 hour oass (ts 2026-05-10) cites a Codex workspace folder dated 2026-05-07 and a completed 20-hour two-agent sweep. From these files alone the inference was 5 to 9 May 2026. *Added 7 Dec 2026 from the Claude export:* the theory exists by 5 May 2026, 19:26 UTC, when a conversation opens on an attached text, `Omega theory of value.txt` (U001); the author's first definition follows at 19:35: "The structure is all the futures of all the [valuers](../web/concept/valuer.md) and [omega](../web/concept/omega.md) is the set of all structures that persisted in value" (U009) (`chat, 2026-05-05`). The attached text is ChatGPT's turn of 19:21 UTC that day (ChatGPT export, 2026-05-05, A092), written after the author's turn of 17:34 made Omega the object (U031). So the birth can be dated to that conversation.

**Ordering.** The file names "v11, v13, v2, v21" are versions 1.1, 1.3, 2 and 2.1 (their headers say so). The ChatGPT export confirms the order below and dates it: first draft 6 May 10:35 UTC (2026-05-05_ai-value-and-dynamics, A128), v1.1 (A150), then v1.3, v2 and v2.1 (2026-05-06_branch--omega-theory-overview, A062, A114, A134); by title and timing, the multifield recap on 8 May (2026-05-07_research-program-coherence, A144) and "Single" on 10 May (2026-05-09_project-theory-validation-strategy, A045). "first final draft" is not numbered in that series. Claude omega comments calls the robust-reachability text "the v2 formal refinement" inside a separate "memetic payload" numbering, so two numbering schemes coexist.

| Text | Core idea (source says) | Change from predecessor |
| --- | --- | --- |
| Omega first final draft | "Value = preservation of structured, robust reachable futures". Primitive: robust reachable set R*_T(s). Omega = the set of states whose reachable-future structure is invariant under coarse-graining and coherent across horizons (s.7). Agents are finite-horizon systems; lineage is the infinite-horizon limit. A second half embeds this in thermodynamics and RG. | Starting point (inference). Explicitly about value. |
| Claude omega comments ("Memetic Payload v3") | Restates the above; says scale and horizon were "a direct intervention by the human author" that made the physics embedding work. | Commentary layer by an AI interlocutor. |
| Omega Theory v11 (v1.1) | "Not a moral theory": a viability constraint theory with four primitives (R, Pi, cost, epistemic alignment) and scale consistency (C5). | Value moved to a separate "interpretation layer" (s.13). |
| Omega theory v13 (v1.3) | Robust persistence = staying in a set closed under all admissible dynamics, observations and disturbances; state and belief viability kernels. | Formalized in viability-theory/POMDP terms; worst-case; admits it is stronger than empirical persistence (s.7, s.14). |
| Omega theory v2 (v2) | One object: the viable trajectory set F_T(s); functional W = log of viable measure. "Irreversibility is the absence of viable futures, not a penalty." | Four primitives collapsed into one. |
| Omega theory v21 (v2.1) | "Persistence is the entropy of distinguishable viable futures": I_T(s) = H(F_T(s)/~). | Says v2 "measures quantity only" and fails on degenerate systems (s.9); adds quotient by coarse-graining. Cites tests "7", "V2.2", "V2.3". |
| [Single Omega](../web/concept/single-omega.md) evidence artifact (May 2026) | "Single Omega is the richness of distinguishable viable futures", reported as a tuple (viable mass, conditional entropy, product, [recoverability](../web/concept/recoverability.md), T, C). Evidence: a 1D stochastic potential with regions D, T, F and a sink. | Scope cut to single systems; "no ethics claims"; names feature-map admissibility as the weak point. |
| Project Omega multifield recap (May 2026) | Onboarding recap. Original object is "Alpha-Omega": the totality of agentic trajectory from emergence to asymptotic persistence. "Viability is the gate. The prize is maximal ... richness". Introduces [lushness](../web/concept/lushness.md), [corridor](../web/concept/corridor.md), redemption/re-entry, agentic event horizon, pseudo-Omega/metaparasites, kappa (macro-map), fibers, realization robustness, certified fibered macro-modes, "Fork B". | Value returns as the motivation; multi-agent composition becomes the frontier. |
| Omega theory onboarding - codex | Brief for a parallel many-agent "Corridor World" to see whether kappa emerges from dynamics. | Says two-agent results were unstable at scale (s.8). |

**Contradictions recorded.** (a) v1.1, v1.3 and Single say Omega is not a theory of value; the first final draft and the multifield recap say value is the point, and the recap adds "Viability was not the original motivation". (b) v2 claims "no optimization objective" (s.15) yet states a dynamics principle with an argmax (s.11). (c) `Single` s.9 treats multifield as exploratory while the multifield recap treats it as the frontier; both carry the same day's timestamp.

---

## 3. The Codex handoff series

**What the files are (inference from their voice).** "Codex handoff N" files are probe specifications addressed to Codex, apparently drafted by a GPT instance acting as coordinator ("Here is the next batch I would give Codex", handoff 3). "GPT report N" files are mostly Codex's run reports ("Ran the batch...", GPT report), though at least one (GPT report 14) is a spec. Handoff numbers do not match probe numbers. The folder holds roughly 190 files, not about 60. All handoff dates below are file timestamps.

### 3.1 Handoffs 2-10 (10 May 2026): Single Omega and the coarse-graining problem

- Codex - initial test pass: a 5-minute test of I = H(F/C) on a 9x9 grid with labelled regions (trap, swamp, "resource [corridor](../web/concept/corridor.md)", ...).
- Handoffs 2, 2b, 3, 4: admissibility audits. Found: random coarse-grainings "can inflate entropy" (2b); the identity map passed the first certificate (3); an adversarial hash partition beat the hand-made maps (4; GPT report).
- Handoffs 5, 6: an invariant-preservation suite and a "minimal admissible quotient gate" on 200 worlds. codex reassessment of current work wrt [single omega](../web/concept/single-omega.md) records the outcome: learned behavioral quotients now beat adversarial controls on held-out data, but a trap-mixing partition still passed, an irreversibility metric was "broken or mis-specified", and the 1D toy remained "our strongest evidence".
- Handoffs 7, 8: stop gate-repair; decompose [Omega](../web/concept/omega.md) into a profile "not a verdict"; Monte Carlo for longer horizons.
- Handoffs 9, 10: back to multifield. In the F,T attractive pair with center-of-mass (COM) kappa, joint entropy change was negative but certified transport was positive (handoff 10).
- **Abandoned:** raw entropy as the measure; a single certified scalar.

### 3.2 Handoffs 11-20 (10-13 May): the COM witness and the failed trajectory-space branch

- Handoff 11 and addendum: "Omega is not entropy. Omega is viable propagation." Entropy becomes a secondary breadth diagnostic. The author had said it to ChatGPT on 10 May: "omega is about viable propagation. Entropy is automatically disqualified" (ChatGPT export, 2026-05-09, U092); the name "omega signature" is theirs the same day (U108).
- Handoff 12 (Probe 10): COM propagation survived perturbations. Handoffs 13, 14 (Probes 11, 12): a learned quotient did not recover COM (fragmentation, lost component preservation).
- `Project_Omega.pdf` ("Omega Signature v0.1", dated 12 May 2026) freezes this as a claim ladder: C2-C3 supported in the toy substrate, C4 (learned quotients recover COM) not supported, C5 (generalization) open, C6 (alignment/value implications) "speculative".
- Handoffs 15-18 and 20 (T0, T1, T1F, I0, I0b): the trajectory-space branch. Found: unordered geometry admitted noise and time-shuffle fakes (handoff 17); ordered structure still admitted endpoint and component fakes (18); the invariant stack rejected the fakes "but also rejected the coupled target" (19). Handoff 20 is written to "close the trajectory-native invariant branch cleanly".
- Handoff 19 (Probe 13): return to fiber transport.

### 3.3 Handoffs 21-30 (13-14 May): primitives

- Handoff 21 (Probe 13b): the formal COM object was too permissive (a one-component control and a time-shuffled control passed); instruction: refine or "close COM/fiber as not yet formal enough".
- Handoff 22 (DA0): a new first-principles branch on distinction, asymmetry, relation. promising connections - theory update (13 May) says this replaces an earlier "distinction + adjudication" framing and defines relation as "persistent causal-history dependence". The author announces the triad on 13 May (ChatGPT export, 2026-05-12, U089).
- Handoffs 23-27 (DA0b, DA1, DA1b, DA1c, DA2): relation was the weak link; the "viable slack" middle-regime hypothesis was not validated (best point was an extreme corner, handoff 25); non-commutative history could be faked without relation, and "the current DAR world family is exhausted" (27).
- DAX theory note + next spec (14 May): proposes that a coarse-graining is admissible only if it preserves "connection-like transport of distinction-history".
- Handoffs 28-30 (DAX-G0, G1, G2): enumerate all 256 elementary cellular automata instead of choosing a world. Found robust persistence motifs (rules 169, 225, 73, 109 confirmed in G1) with [recoverability](../web/concept/recoverability.md) supported, relation weak, asymmetry "not demonstrated", composition absent.

### 3.4 Handoffs 31-38 (14-26 May): guardrails, a restart, and measurement limits

- Handoffs 31-34 (G2b-G5): in the three-symbol, radius-1 rule space, control leaks were repaired and a reproducible "motif ecology" was found; composition stayed sparse; G5 is a detector "freeze line" and explicitly "not an Omega validation probe".
- Gap 15-22 May: `GPT report 32-40` show a different line (VAL0-CT, VAL1-MF: policies that preserve reachable futures versus lookahead baselines, pseudo-Omega lock-in flags). I read only the openings of these.
- Handoff 35 (22 May): "Start from zero. Substrate is most important." A layered stack is proposed (viability/[reachability](../web/concept/reachability.md) theory, [constructor theory](../web/outside/constructor-theory.md), process theory, percolation, assembly theory). The author's own audit in that file: viable continuation probably appears in any substrate with the three primitives, but whether it contains an "Omega compatible subobject" is open, and prior substrates were "trivially simple and thus low resolution". The file also proposes plainer public terms (for example "compatibility-preserving viable propagation").
  The words "Start from zero. Substrate is most important." are the author's, typed to ChatGPT on 21 May (ChatGPT export, 2026-05-12, U571).
- Handoffs 36, 36a, 37, 38 (23-26 May): the MB0 substrate. Found: existential within-horizon reachability routes around asymmetry (36); path metrics are too permissive as gates (37); remaining candidates sat at saturation and probe-resolution boundaries (38), with a "measurement-limits note" as the fallback.
- **Abandoned or parked by end of May:** trajectory-native invariants; COM as trunk; the DAR toy family; scaling the MB0 detector.

### 3.5 June-July 2026

- **External audit and the [Alpha](../web/concept/alpha-and-logos.md) conversion (3-5 June).** Convo re critique w GPT coordinator (3 June) opens "We got audited by grok and failed": weak definitions, ad hoc admissibility, trivial theorem scaffolds, no null models, isolation from automata/coalgebra literature. The instrument is by then called the "Future Field Atlas". Responses: Omega Primitive Calculus v0 (3 Jun 2026) (3 June; relation, distinction, asymmetry as roles; Lean-checkable; "no Omega validation"); several `lean handoff ...` and `Formalism handoff ...` files (3 June, not read); Codex handoff spec - alphacore lean (4 June), the "Alpha reset", with six layers from Alpha Primitive Core up to Alignment/Gradient-Ethics Application and a long list of words banned from the Alpha layer (value, agent, life, viability, [lushness](../web/concept/lushness.md), ...); Codex handoff alpha omega ingestion synthesis (4 June) dissolving the old OmegaCore into ProtoOmega, OmegaAdapters, OmegaProper and archive; Codex handoff alpha conversion and Codex handoff expanded native (5 June) replacing facades with Alpha-native transport and then recoverability modules.
- **Mid-June.** Codex next steps (7 June): a registry-first stochastic probe on a 3-bit carrier passed an adversarial audit. [Layer A](../web/concept/layer-a.md) checkpoint (16 Jun 2026) (16 June): a finite calculus of recurrently carried consequence distinctions; "Endpoint viability is not enough".
- **Trajectory-space pivot.** The two notes that announce it are dated 11 and 12 May, not June-July (see section 4). In June-July the trajectory theme returns in other forms ([deformer](../web/concept/deformer.md) profiles, corridor persistence), per Fable returns.
- **Early July.** Fable returns (3 July) reports 599 commits and 185 Lean files and names three pivots: the "effective-layer" tower (Alpha, Continuation, Agent, [Valuer](../web/concept/valuer.md); forgetful downward, non-canonical upward), a decoupled recovery paper, and a deformer-profile instrument. GPT post comment convo + ODT + repo update (3 July) defines [Omega Decision Theory](../web/concept/omega-decision-theory.md) as a constraint-first "decision floor". Fable ODT etc (3 July) records a closure sweep (136 cases; surplus facts reduce to the seed) and a spectral pilot that demoted spectral phase to a detector coordinate.
- **Recovery generalization (6 July).** Codex requesting theory assistance scopes a sprint (valuer profile, "self-lobotomy witness", irreversibility/recovery weld). Codex recovery generalization issues says a full resolution lacks three things: one generic reach/repair interface, a typed taxonomy of profile facts (prefix, state, epistemic, lineage), and a claim-bounded "value-contact / mattering register".
- **Refactor (7 July).** Fable omega refactor and repo migration: the finite toys are the theory's "laboratory bench", not its scope; a "de-finitization pass" should show most spine theorems are lattice/coalgebra facts; certification is "conditionalization" with one unpaid debt.
- **New theory discussion (11 July).** Codex new theory discussion: a "quarantine triage" for speculative material, with a dictionary mapping surfaces to established mathematics (idempotent future composition, effective-number diversity, bisimulation, Conley decomposition, graph curvature) and a list kept "frozen" (Hopf/contact geometry, quantum resource theory, "criticality is where value lives").

---

## 4. The pivots

| Date | Document | Dropped or demoted | Replacement | Stated reason |
| --- | --- | --- | --- | --- |
| 21 Nov to 7 Dec 2025 | ECHO drafts to ECHO Rosetta Stone (7 Dec 2025) | Rule-universal ontology, moral theorems | Thermodynamic constraint ceilings only | Not stated in one place; the Rosetta version says it does not unify or prescribe (inference: retreat to defensible claims) |
| ts 10 May 2026 | [Omega](../web/concept/omega.md) theory v21 s.9 | log viable measure | Entropy of distinguishable viable futures | v2 "measures quantity only" |
| 10 May 2026 | Codex handoff 11 addendum | Entropy as primary object | Viable propagation through certified fibers | High entropy without propagation is not Omega |
| dated 11-12 May 2026 | OmegaT - proxy pathways 2; Omega trajectory space pivot | Nothing yet: both say the note "does not replace the COM witness" | A parallel quotient-light trajectory profile | The "quotient problem": the witness depends on a hand-chosen macro-map |
| 13 May 2026 | Handoffs 19, 20 | The trajectory-native branch | Return to fiber transport | Every readout admitted fakes or rejected the target |
| 13 May 2026 | Handoff 22; promising connections - theory update | Rescuing COM/fibers; "distinction + adjudication" | Distinction, asymmetry, relation | First-principles worlds where primitives "generate ... or fail" |
| ts 10 May 2026 | Project Omega multifield recap (May 2026) | "One perfect kappa"; single-system scope | Certified fibered macro-modes; many-agent branch | Two-agent kappa measures unstable |
| 22 May 2026 | Codex handoff 35 | Trivially simple substrates | Layered substrate on mature theories | Low resolution cannot resolve Omega compatibility |
| 3-5 June 2026 | Grok critique convo; alphacore lean; [alpha](../web/concept/alpha-and-logos.md) conversion | Omega Core as trunk; COM route "is not the trunk" | Alpha primitive floor with layers above it | Failed external audit; avoid smuggling value terms into primitives |
| by 3 July 2026 | Fable returns | Direct Alpha-to-value derivation | Effective-layer tower | "Alpha was never too weak; the expectation of a canonical lift was wrong" |
| 11 July 2026 | Codex new theory discussion | Promotion of physics metaphors | Quarantined dictionary plus preregistered pilots | Risk of metaphors becoming claims |
| 30 July 2026 | Fable Restructuring comments; Sol restructured theory compression | [Valuerhood](../web/concept/valuer.md) as a compatibility test | Ambient valuer space versus joint realizability; "Capital Omega" as the whole compatibility complex | The paperclipper dilemma |
| 9 Oct 2026 | [effective breadth](https://omegacosmology.fyi/concepts.html#effective-breadth) pivot 2026-10-09 | The requirement to build a volume measure, base measure or reference trace first | Effective weighted breadth, profile or partial order directly on the continuation process; calibration L_cl = exp H | Three levels of ambition had been conflated; only comparison and effective size are motivated |
| 9 Oct 2026 | qft foundation pivot 2026-10-09 | Circuits of designated readers as the foundational picture (kept as calibration fixtures) | Local quantum field dynamics as preferred physical carrier | Field laws constrain evolution independently of the desired ranking; the note lists what it does not assert |
| 12 Nov 2026 | Rewrite review notes (12 Nov 2026) | A rewrite in progress | "Returning to basics" | The link from the mathematics to physical [generativity](../web/concept/compounding-generativity.md) and to value "needs rebuilding" |

**The author on the [QFT pivot](../web/concept/quantum-turn.md) (6 December 2026):** "The QFT pivot was a pivot away because the formalization for quantum omega was difficulty, and classical omega seemed like it would be able to prove what we needed for [gradient ethics](../web/concept/gradient-ethics.md), which was the goal at the time. It later became a (projected to be) 3 book project." (`chat, 2026-12-05`). The pivot note of that day makes local quantum field dynamics "the preferred physical foundation for the quantum Omega programme"; the v4 draft of the same day says "Complete classical history perplexity is the present calibration" ([04 §1](04-omegacosmology-repo.md)). The row above gives the note's own account; the author's account is that the project turned to classical Omega.

Note: "alpha" has two senses in the record. In May 2026 alpha is a coupling-strength parameter (handoffs 9-14) and "Alpha-Omega" is the whole trajectory object; from 4 June "Alpha" is the primitive formal layer.

---

## 5. Concept genealogy

- **[Omega](../web/concept/omega.md).** Symbol for an observer subsystem in ECHO (21 Nov 2025). As a theory name: the May 2026 texts, first as a set of states (`first final draft` s.7), then a scalar field (v2.1), then a "signature" of viable propagation (`Project_Omega.pdf`), then a layer above [Alpha](../web/concept/alpha-and-logos.md) (June), then "Capital Omega" as a compatibility complex (30 July), then "the complete native physical development from a sufficient present" (9 Oct pivot). Whether the theory name was taken from the ECHO symbol is not stated anywhere I read.
- **[Valuer](../web/concept/valuer.md).** "Observer" is the bearer of value in ECHO/[TELOS](../web/concept/echo-telos-agape.md) (Nov 2025). *Added 6 Dec 2026 from the Claude export:* the author asks on 26 Dec 2025 whether "value exists only when valuers exists to value them" (ChatGPT export, 2025-12-25, U015); the author writes "all types of valuers" on 1 Jan 2026 (`chat, 2026-01-01` U003) "Value only exists where there are valuers" on 5 May 2026 (`chat, 2026-05-05` U007), and "[Value requires valuers](../web/claim/value-requires-valuers.md)" on 25 May 2026 (`chat, 2026-05-25` U013). *Added 7 Dec 2026:* the word is earlier in the export, in Claude's words: on 1 Jan 2026, 20:38 UTC, "no valuers, no value" (`chat, 2026-01-01` A002), 18 minutes before the author's "all types of valuers" (U003). This is Claude's reading, not the author's words. The word "valuer" occurs in `gradient_ethics.pdf` (text search; context not read) and in Project Omega multifield recap (May 2026) s.1 ("Value can only exist where there are valuers"). By July it is graded ("valuer-profile") and kept apart from moral standing.
- **Futures / [reachability](../web/concept/reachability.md) / future field.** [Empowerment](../web/outside/empowerment.md) (Nov 2025); "future reachability" (4 Jan 2026 UTC, in a pasted outline of the paper from a chat with GPT, `chat, 2026-01-04` U001; the author's own use there is not established; 5 Jan for the paper); reachability R (26 Mar 2026); robust reachable futures and viable trajectory sets (May 2026); "future field" and "Future Field Atlas" first in files of 3 June 2026.
- **Conditional normativity.** *Added 7 Dec 2026 from the Claude export:* the author's first use found, 4 Jan 2026: "Optionality is indeed only valuable if the agent is operating under the conditional normativity of the framework." (`chat, 2026-01-04` U007).
- **Distinction.** ECHO Rosetta speaks of excluding alternative states; `Gradient ... v51.pdf` (5 May 2026) makes persistence of distinctions the definition of value-relevant structure; v2.1 quotients futures by distinguishability; from 13 May distinction is one of three primitives; on 3 June distinction is separated from distinguishability ("evidence under an instrument").
- **Gradient.** AGAPE subtitle (23 Nov 2025); "value gradients" (TELOS 2.0); thereafter a label ("[gradient ethics](../web/concept/gradient-ethics.md)") more than a formal object. By October "Gradient Ethics" is the planned second manuscript, on how bounded participants should act (Sol three parter, 27 Oct).
- **Telos.** Acronym and paper (Nov-Dec 2025). The Omega texts avoid teleology ("no intrinsic goals", v2 s.15); asymmetry is defined as "not ... teleology" (3 June).
- **[Corridor](../web/concept/corridor.md).** A grid region label ("resource corridor") on 10 May; defined in Project Omega multifield recap (May 2026) s.8 as "a temporally extended region of mutually compatible reachability", "not a destination"; the "F,T attractive corridor" is the empirical case in May; "viability corridor" as the alignment image in Corridor & alignment notes (13 Jun 2026) (13 June).
- **Compatibility.** "Omega-compatible" versus local viability (`multifield` s.5); "Omega compatible subobject" as the open question (22 May); joint realizability of families (30 July).
- **Proxy / "proxy pathways".** Proxies are consistently demoted: spectral proxy (5 May), entropy as proxy (`Project_Omega.pdf` s.1.2). The phrase "proxy pathways" appears only in a file name; the word "proxy" does not occur in that PDF's extracted text.
- **[Lushness](../web/concept/lushness.md).** *Added 6 Dec 2026 from the Claude export:* the author writes of the "lushness" of reachability volumes on 24 Apr 2026 (ChatGPT export, 2026-04-24, U029). The author's "meant to be maximally lush" follows on 4 May 2026 (`chat, 2026-05-04` U007). *Added 7 Dec 2026:* in the Claude export the noun is first Claude's, on 17 May 2026: "lushness of value-bearing trajectory space" (`chat, 2026-05-17` A002); the author's first there is on 12 Jun 2026, 15:00 UTC: "The intuition is that this is the maximal lushness of all compatible futures, the richest value bearing substrate possible." (`chat, 2026-06-12` U014). The adjective comes earlier (4 May, above). First defined in a document in Project Omega multifield recap (May 2026) s.2 (ts 10 May 2026): volume, richness and diversity of viable agentic trajectory space, with the caveat that the universe need not maximize it. Absent from every pre-Omega PDF. Banned from the Alpha layer (4 June). Reaffirmed on 9 Oct as "effective weighted possibility", "not redefined as complexity"; "gas/noise may win".
- **[Effective breadth](https://omegacosmology.fyi/concepts.html#effective-breadth).** Named in the 9 Oct 2026 pivot. Inference: its ancestor is v2.1's entropy of distinguishable viable futures; the pivot's calibration exp H is the effective-number form of that quantity.
- **[Universal admission](../web/claim/universal-admission.md).** *Added 7 Dec 2026 from the Claude export:* first, as far as found, in a ChatGPT (Sol) turn of 22 Oct 2026, 23:47 UTC (ChatGPT export, 2026-10-14, A259), one minute after the author asks about criteria for admission; then as a heading in a pasted text of 23 Oct, 00:21 UTC (U982). Claude's turn of 00:22 states it: "Universal admission: every physical system is a valuer." (A983). The author, at 00:36, the first use in their own words: "The chapter or maybe the surrounding ones need to be reorganized around the universal admission and [whole field](../web/concept/whole-field.md) principles." (U984) (`chat, 2026-10-10`).
- **Whole field.** *Added 7 Dec 2026 from the Claude export:* earliest in Claude's words, 12 Jun 2026, 15:02 UTC: "the whole field of valuers" (`chat, 2026-06-12` A015), a reading, not the author's. The author names it a principle on 23 Oct 2026 (U984, under Universal admission); the user turns of 13 Oct that contain "whole-field" (U355, U359 of the conversation cited under Universal admission) carry pasted texts.
- **Alpha.** See the note under section 4.

---

## 6. Collaborators and roles (as these documents show them)

- **The author.** Supplies the intuitions and overrules formalisms: scale and horizon (Claude [omega](../web/concept/omega.md) comments s.2), "viability is the gate", the [corridor](../web/concept/corridor.md)/cooperation correction (`multifield` s.8), the audit in handoff 35, and each restart. Signs papers "S. Poole"; early drafts are anonymous or pseudonymous.
- **Claude (Nov 2025; May 2026).** Named in the ECHO draft file names. In May, "an AI interlocutor with standing in the project" writes Payload v3. `claude bug report*.txt` and claude comments (27 May) are code and method reviews (one finds that every viable metric had a negative effect direction).
- **GPT coordinator.** Writes probe specs and theory notes for Codex (inference from voice), absorbs the Grok audit ("do not argue with the audit"), and later appears in variants named in file titles ("GPT pro", "GPT xhigh", "GPTh"), which I take to be model or mode labels (inference).
- **Codex.** Implements and runs probes, reports results, pushes to two repositories (a public one named Omega and a private lab repository; CODEX GITHUB SSH HANDOFF, ts 11 May 2026), and sometimes reassesses the science itself.
- **Grok.** External-style auditor (3 June 2026).
- **Fable.** From 13 June 2026: reviewer of commits and Lean content, proposer of theory moves (fixed-point layer, de-finitization, Conley theory), and keeper of probability estimates on outcomes. The 12 Nov file reports a Fable rewrite "not going well".
- **Opus.** From 23 June 2026: critiques and comparisons; by 27 Oct, manuscript planning (Opus 3 manuscripts lists remaining chapters).
- **Sol.** From July 2026: theory compression and restructuring; in October, the three-manuscript split (Book One: Omega; [Gradient Ethics](../web/concept/gradient-ethics.md); The View from Without). Which system "Sol" is, I could not establish.
- **Astra.** Appears only in a file name (12 Nov 2026); the assistant in that file gives a critical assessment and separates physical activity, history entropy and entropy production. The name does not occur in the text.

---

## Not covered

- `Bonus convo - psychoanalysis.txt` was not opened or read. Disclosure: one automated term-count search I ran over the folder included it as a matter of globbing; no content from it was displayed or used, and later searches excluded it.
- Of roughly 190 files in `Handoff files`, I read the opening portion (about 1.5 to 4.5 KB) of those cited here and nothing of the rest. Not read at all: most "GPT report" files, all "GPT pro / xhigh / GPTh" files except the openings noted, Grok project critique, [Omega](../web/concept/omega.md) audit and conversational provenance, the `lean handoff` and `Formalism` files, most "Fable", "Opus" and "Sol" files, Grok nihilism completion hilbert. Claims about handoffs 2-38 rest on each file's purpose section, which usually restates the previous probe's result; I did not verify results against run outputs.
- PDFs were read as extracted text: first pages and endings only. Not read: the middle of `Project_Omega.pdf` (56 pp.), `gradient_ethics.pdf`, the v5.1 paper, Scaling Paper V2, both [TELOS](../web/concept/echo-telos-agape.md) papers, and the GUM paper. Formulas lost symbols in extraction.
- Screenshots not opened: `Echo p2-p11`, `echo og p1-p4`, `echo p2-p10 - progenitor`, `Note p1-p3`, `Telos p1-p3`, `TELOS abstract`, `TELOS 2.0 p1-p2`, `ECHO rosetta abstract v01/v02`, `ECHO updated abstract`, `Echo updated`, `Shape of Thought v2`, `sim results`, `sweep sims`, `Fig 1`, and others. `Moral realism.PNG` (ts 2026-01-18) was viewed but its authorship is not shown, so it is not placed in the lineage.
- The `EGO` image folder is not used: by the author's rule, the Nexus draws on no social media.
- Folders `omegacosmology`, `bench_runs`, `VIQT_data`, `Omega\Random images` and the repositories themselves were out of scope.
- Open questions for other historians: the true writing order of the May theory texts; whether the theory name derives from the ECHO symbol; what happened between 15 and 22 May (VAL0/VAL1); the content of the Grok critique; August-September 2026, which these files barely cover.

## Sources used

Dates are file timestamps unless marked "dated" (printed in the document).

| File | Date | Description |
| --- | --- | --- |
| `ECHO - claude ver.docx` | 2025-11-21 | ECHO ontology draft, six theorems |
| Echo - claude2, Echo - claude3 | dated 2025-11-21 | LaTeX drafts, eight and nine theorems |
| `echo p1 - progenitor.PNG` | dated 2025-11-21 | First page of the ontology version |
| `Echo p1.PNG` | dated 2025-11-22 | ECHO as measurement framework |
| `ECHO abstract.PNG` | 2025-11-23 | ECHO functional abstract |
| `Agape p1.PNG` | dated 2025-11-23 | [AGAPE](../web/concept/echo-telos-agape.md) one-page introduction |
| `Centralization scaling bound.png` | 2025-11-24 | Figure for Theorem A |
| `Omega\updated_ECHO_outline.pdf` | dated 2025-11-25 | ECHO functional and five theorems (outline) |
| `Omega\TELOS.pdf` | dated 2025-11-23 | TELOS draft v1.2 |
| `scaling abstract.PNG` | dated Nov 2025 | Scaling bounds abstract |
| `Omega\Scaling Paper V2.pdf` | undated | Thermodynamic theory of scalable AI systems |
| `Geometry of Intelligence.PNG`, `the shape of thought.PNG`, `Metacognitive layers.PNG` | dated 2025-11-28 | Side papers on intelligence and mind |
| `Omega\ECHO_rosetta_ver.pdf` | dated 2025-12-07 | ECHO as thermodynamic constraint framework |
| `Omega\TELOS_2_0(1).pdf` | dated 2025-12-09 | TELOS 2.0 |
| GUM TOY paper1 | dated 2025-12-25 | Third-party physics paper |
| `Omega\gradient_ethics.pdf`, `Gradient P1.PNG` | dated 2026-01-05 | Value Preservation Under Uncertainty |
| `Moral realism.PNG` | 2026-01-18 | Essay page, authorship not shown |
| `Omega\intelligent_agency_under_computational_irreducibility.pdf` | dated 2026-03-26 | Robust Agency via Constrained [Reachability](../web/concept/reachability.md) |
| `Omega\Gradient_Field_Theory_of_Value-v51.pdf` | dated 2026-05-05 | Dynamics, Coherence, and Value v5.1 |
| `Omega\Omega first final draft.txt` | 2026-05-10 (copy) | Robust reachable futures plus physics embedding |
| `Omega\Claude omega comments.txt` | 2026-05-10 (copy) | Memetic Payload v3 commentary |
| `Omega\Omega Theory v11.txt`, `v13`, `v2`, `v21` | 2026-05-10 (copy) | Versions 1.1, 1.3, 2, 2.1 |
| `Omega\Omega Theory (Single).txt` | 2026-05-10 | [Single Omega](../web/concept/single-omega.md) evidence artifact |
| `Omega\Project Omega multifield.txt` | 2026-05-10 (copy) | Multi-Omega recap for a fresh collaborator |
| `Omega\Omega theory onboarding - codex.txt` | 2026-05-10 (copy) | Many-agent onboarding brief |
| `Omega\CODEX_GITHUB_SSH_HANDOFF.md` | 2026-05-11 | Two-repository setup note (opening only) |
| `Omega\OmegaT - proxy pathways 2.pdf` | dated 2026-05-11 | Trajectory-space triage note |
| `Omega\Omega___trajectory_space_pivot.pdf` | dated 2026-05-12 | Trajectory-space research note |
| `Omega\Project_Omega.pdf` | dated 2026-05-12 | [Omega](../web/concept/omega.md) Signature v0.1 |
| `Handoff files\Codex - initial test pass.txt` | 2026-05-10 | First 5-minute validation prompt |
| `Handoff files\Codex handoff 2` to `38` (incl. 2b, 11 addendum, 29 addendum, 36a) | 2026-05-10 to 05-26 | Probe specifications (openings) |
| `Handoff files\single omega best evidence.txt`, `codex reassessment ...txt`, Old report 20 hour oass | 2026-05-10 | Single Omega recap, reassessment, earlier sweep report |
| `Handoff files\GPT report.txt`, `GPT report 14, 32, 33, 36, 40, 43` | 2026-05-10 to 05-23 | Run reports (openings) |
| `Handoff files\promising connections - theory update.txt` | 2026-05-13 | Three-primitives theory update |
| `Handoff files\DAX theory note + next spec.txt` | 2026-05-14 | Connection-like relation as admissibility |
| `Handoff files\Behavioural Insights X Omega.txt` | 2026-05-19 | Outreach summary of the project |
| `Handoff files\spec discussion.txt`, substrate discussion w codex, probe resolution diagnostics, claude comments | 2026-05-20 to 05-31 | Working discussions and review (openings) |
| `Handoff files\Convo re critique w GPT coordinator.txt` | 2026-06-03 | Response to the Grok audit |
| `Handoff files\Omega Primitive Calculus v0 final.txt` | 2026-06-03 | Root formalism draft |
| `Handoff files\Codex handoff spec - alphacore lean.txt`, `... alpha omega ingestion synthesis.txt` | 2026-06-04 | [Alpha](../web/concept/alpha-and-logos.md) reset and layer map |
| `Handoff files\Codex handoff alpha conversion.txt`, `... expanded native.txt` | 2026-06-05 | Alpha-native transport and [recoverability](../web/concept/recoverability.md) |
| `Handoff files\Codex next steps.txt`, [Layer A](../web/concept/layer-a.md) checkpoint (16 Jun 2026) | 2026-06-07, 06-16 | Stochastic probe status; consolidation note |
| `Handoff files\GPT pro audit.txt`, [Corridor](../web/concept/corridor.md) & alignment notes (13 Jun 2026) | 2026-06-11, 06-13 | External-style audit; first Fable review (openings) |
| `Handoff files\Fable returns.txt`, Fable [ODT](../web/concept/omega-decision-theory.md) etc, GPT post comment convo + ODT + repo update | 2026-07-03 | Three pivots; closure and spectral results; ODT |
| `Handoff files\Codex requesting theory assistance.txt`, Codex recovery generalization issues, Fable post self-lobotomy push | 2026-07-06 | Sprint scope; recovery interface gaps |
| `Handoff files\Fable omega refactor and repo migration.txt`, Fable future directions + COT | 2026-07-07 | De-finitization; future directions (openings) |
| `Handoff files\Codex new theory discussion.txt` | 2026-07-11 | Quarantine triage of new theory surface |
| `Handoff files\Fable Restructuring comments.txt`, Sol restructured theory compression, Sol constitution | 2026-07-30 | [Valuer](../web/concept/valuer.md) space versus joint realizability (openings) |
| `a local folder` | dated 2026-10-09 | [Effective breadth](https://omegacosmology.fyi/concepts.html#effective-breadth) pivot (read in full) |
| `a local folder` | dated 2026-10-09 | QFT foundation pivot (read in full) |
| `Handoff files\Sol compression problem GE.txt`, Sol three parter, Opus 3 manuscripts | 2026-10-24 to 10-27 | Manuscript restructuring (openings, one search) |
| `Handoff files\Astra fable crashout.txt` | 2026-11-12 | Return-to-basics assessment (opening) |
