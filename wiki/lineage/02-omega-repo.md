# Omega lab-notebook repository: lineage draft

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/lineage/02-omega-repo.html)

Status: reference draft for [Omega Nexus](../index.md), compiled 2026-12-05 from the closed `omega` repository (read-only inspection of `origin/master` and eight remote side branches). Official attribution of the project: S. Poole ("the author" below; the later cosmology documents say "the originator").

Conventions used here:

- "Source:" introduces what a repo document or commit says. "Inference:" marks my own reading.
- Paths are repo-relative. Commits are short hash plus commit date. Paths that exist only on a side branch are marked "(side)"; they are on `origin/codex/operational-continuation-comparison` unless another branch is named.
- earlier record `OMEGA_RUNNING_LOG.md` on master is in reverse chronological order and its newest dated entry is 2026-06-25, so the last twelve days of master (2026-07-02 to 2026-07-07) are dated from commits and from theory notes, not from the log.
- Running-log entry dates do not always match commit dates (for example the "Trajectory Quotient Scaffold Branch" entry sits under "2026-06-06" while the commits are 2026-06-07 and 2026-06-08). Where they differ I use commit dates.

---

## 1. Timeline of phases

Master has 643 commits from 2026-05-10 (`cd0fe04`) to 2026-07-07 (`cc4c89c`). The phase boundaries below are mine (inference), drawn at commits whose subject line says "Reorient…", "pivot" or "Close…", and at the corresponding running-log entries.

### Phase 0 — Pre-repo probes and the COM fiber witness (before 2026-05-10 to 2026-05-13)

- Central object. "[Single Omega](../web/concept/single-omega.md)": Shannon entropy over distinguishable classes of viable trajectories under a coarse-graining, `I_T^C(s) = H(F_T(s)/C)`; then a "multifield / fiber" object in which a macro map `kappa` (center of mass, "COM") carries viable micro-trajectories through certified fibers. Source: earlier record `OMEGA_PROJECT_MANUAL.md` as first committed, "Working Definitions" (`32dea8d`, 2026-05-11).
- Built. Probes 06a to 12 (admissible quotient gate, profile decomposition, multifield reconciliation, robust fiber [reachability](../web/concept/reachability.md), COM robustness, learned kappa); Probe 13/13b fiber transport audits; trajectory-space probes T0, T1, T1F; invariant-stack audits I0/I0b (`88d0fa3` to `086c46b`, 2026-05-11 to 2026-05-13). Six "progenitor" PDFs and a status draft (`omega_signature_v0_1.pdf`) were archived (`2e18357`, `b0bf843`; running log "2026-05-11").
- Reasoning recorded. The manual's stated lesson of the single-object phase is "Entropy is diagnostic. It is not the object", because random or hash labels could look entropy-rich; the multifield result was read as transport persistence, not entropy expansion (manual, "Legacy Probe Line Summary", Probes 07 to 09).
- What ended it. Inference: nothing failed outright; the theory side recentred (Phase 2) and reclassified COM/fiber work as "historical evidence … not the current validation center" (running log, "Public Reorientation Around VAL0-CT", 2026-05-17).

### Phase 1 — Primitive branch: DA / DAX rule-space probes (2026-05-13 to 2026-05-15)

- Central object. A primitive floor of distinction, asymmetry and relation, probed in minimal rule spaces.
- Built. DA0, DA0b, DA1, DA1b, DA1c, DA2 (`a553b8a` to `03b2850`, 2026-05-13); DAX-R, DAX-G0 to G5 (`2902627` to `77e827d`, 2026-05-14 to 2026-05-15).
- What ended it. Source: DAX-G5's held-out detector prediction failed, and the log names this as "one of the reasons the project moved to task-space validation" (running log, 2026-05-16 and 2026-05-17 entries). These probes were reclassified as "primitive-floor calibration".

### Phase 2 — Formal-stack recentre: valuers and value-bearing trajectory space (2026-05-16 to 2026-05-17)

- Central idea. The chain distinction → asymmetry → relation/causal continuity → identity → [recoverability](../web/concept/recoverability.md) → [valuerhood](../web/concept/valuer.md) → viability → Omega-compatible viability → "[lushness](../web/concept/lushness.md) of value-bearing trajectory space", with the thesis that [Omega](../web/concept/omega.md) is the asymptotic compatibility structure of value-bearing trajectory space (running log, "Formal-Stack Recenter", 2026-05-16).
- Built. Theory notes only: relation as historical binding / causal continuity, the FEP hand-off note, the valuerhood bridge, the theory-centre note, the glossary and `formal_stack_v0.md` (`07fa7d3` to `a80b21e`, 2026-05-15 to 2026-05-16); derivation-from-primitives and [Constructor Theory](../web/outside/constructor-theory.md) notes (`4ce2e8e`, `3eadda7`, 2026-05-17).
- What ended it. It did not end; it set the roadmap decision that the next validation family should be a minimal valuer-world benchmark (same log entry). Inference: that benchmark ("Probe V0") was never built under that name; VAL0-CT took its place.

### Phase 3 — VAL probes: VAL0-CT, VAL0-G, VAL1-MF (2026-05-17 to 2026-05-21)

- Central object. Constructor-style task algebras; the test was whether persistence-conditioned reachability `R1` predicts long-horizon reachability retention better than raw reachability `R0` and an equal-budget lookahead control (running log, 2026-05-17).
- Built. VAL0-CT spec, smoke harness, overnight and safe-breadth runs, held-out and geometry batteries (`e422f10` to `c1df3d7`, 2026-05-17 to 2026-05-21); VAL0-G neutral grammar atlas (`8bfa7c6` to `e35e873`, 2026-05-21); VAL1-MF two-field smoke and interference audit (`230e456` to `00a5f0b`, 2026-05-21).
- What ended it. Source: R1 advantages reproduced in designed anchors and dense controls stayed clean, but broad held-out or unlabeled generalization was not established; "[corridor](../web/concept/corridor.md) d8 did not survive scale as a robust predictor" (running log, "Public Reorientation Around VAL0-G", 2026-05-21). VAL1-MF found that naive joint enumeration worsened cap-censoring (manual, "Context From The Theory/Paper Side").

### Phase 4 — Reachable futures: RFS0 and RFS-MB0 (2026-05-22 to 2026-06-01)

- Central object. Exact finite reachable-future sets and, in RFS-MB0, horizon-indexed reachable-future profiles of minimal neutral transition substrates compared against matched nulls without semantic labels (`b8b3d2e` "Reorient repo around reachable futures", 2026-05-22; manual, same section).
- Built. RFS0 strict batch (`e605db2`, 2026-05-22); MB0 pairwise smoke, neutral-transform reset, future-landscape detector v1/v1.1 and long-horizon audit (2026-05-23); action-generated relation atlas and repairs (2026-05-23 to 2026-05-25); support/distribution deformation taxonomy and medium-breadth atlas (2026-05-25 to 2026-05-26); boundary recurrence, detector repair, the "instrumentation branch pivot" and frontier-transform phases A/B (2026-05-27); syndrome audit and Stage B2 spectral work (2026-05-28 to 2026-05-30); horizon transport up to H128 (2026-05-30 to 2026-05-31); transition-energy and asymmetry-ladder substrates, MaxEnt local-transition preflight, top-m geometry and mechanism sweeps (2026-05-31 to 2026-06-01).
- Reasoning recorded. Detector v1.1 "implementation passed / scientific gate not passed … zero aggregate structured families" (manual). On 2026-05-27 the read was that the substrate might be fertile but the instrumentation was "flawed or underpowered", so the branch stopped broadening search and turned to measurement-basis construction (running log, "RFS-MB0 Instrumentation Branch Pivot").
- What ended it. The instrument reset of 2026-06-01 (next phase).

### Phase 5 — Future Field Atlas as instrument (2026-06-01 to 2026-06-03)

- Central object. The Future Field Atlas (FFA): a clean package separating substrate generation, frontier scanning, geometry mapping, transport-matrix construction and operator geometry, recording raw topology without classifying responses (running log, "Future Field Atlas Phase 0/1 Publication-Schema Audit Smoke", 2026-06-01; first spec `ec9b35c`).
- Built. Single-field atlas through H128 calibration; coupled atlas, sharding, worker spooling, H64 broad sweep and ladder, mechanism resolution, morphology atlas, shared-capacity and rank-order boundary selectors (`ee7cc79` to `764ad7d`, 2026-06-01 to 2026-06-02).
- What ended it. Source: `future_field_atlas_phase_ladder_and_terminal_object_update.md` (2026-06-02) splits an "empirical arm" from a "formalism arm" and says the empirical arm "should not be asked to carry ontological ambition by itself". On 2026-06-07 the FFA was "explicitly demoted" to a "preformal reachable-frontier morphology instrument" (running log, "Valuer-Trajectory Reorientation Docs"; commit `a8bb4fc`).

### Phase 6 — Formal arm, Lean, distinction channels and Alpha (2026-06-02 to 2026-06-07)

- Central object. Finite formal statements about future-distinction dynamics: proto-valuer completions, finite Omega completion theorems, then stochastic [distinction channels](../web/concept/distinction.md) and a standalone primitive layer.
- Built. Proto-valuer compatibility completions, admissibility enrichment, identity-decay null taxonomy, finite separation theorems, tiny transition-system witnesses (`856eb34` to `0bf2955`, 2026-06-02); first Lean smoke and primitive witness calculus (`a31c024`, `76099ac`, 2026-06-03); FFA formal adapter conformance package (`8331dec`); stochastic distinction channel probe and probabilistic channel presentation (`ab60e8b` to `be8ac5c`, 2026-06-03 to 2026-06-04); `AlphaCore` (`8235c15`, 2026-06-04) and the AlphaOmega/ProtoOmega/OmegaAdapters/OmegaProper/OmegaArchive facade (`b457ac4`); Alpha-native conversions and registry-first probes up to X3 (2026-06-05 to 2026-06-07).
- What ended it. Source: on 2026-06-07 the project target was restated as "no longer framed as distinction preservation itself"; distinction transport became "recoverability and theorem-transfer audit machinery" (running log, same entry).

### Phase 7 — Valuer trajectories, consequence relation, proto-teleology (2026-06-07 to 2026-06-12)

- Central object. Trajectory windows with declared signatures/quotients (`e2cd491`, `9ef7eea`); then a consequence relation replacing a "future response" hook (`c347b37`, 2026-06-09) with guardrails against collapse and over-separation; then the "continuation, not time" reorientation in which [Alpha](../web/concept/alpha-and-logos.md) and Omega are "two faces of one theoretical object" (running log, "AlphaOmega Continuation Reorientation"; `f2ab532`, 2026-06-10); proto-teleological seeds and deformation-profile bridges (2026-06-10 to 2026-06-11).
- Built alongside. Lean CI, MIT licence, external validation guide, X3 reproducibility smoke, the public claims ledger (`0e27390`) and the reductions-and-baselines map (`b7b2708`), then about thirty baseline-witness commits on 2026-06-11 and Lean versions on 2026-06-12; two paper drafts on [proto-teleology](../web/concept/proto-teleology.md) (`72bfca3`).
- What ended it. Source: earlier record `PROJECT_OVERVIEW.md` ("Current Formal Center") says proto-teleology "is no longer the current roadmap banner" but remains a foundation. Inference: the baseline-witness batch and the standard compression (next phase) displaced it.

### Phase 8 — Standard-core compression and "Layer A" (2026-06-12 to 2026-06-17)

- Central object. Translation into standard mathematics: sound quotients, clique soundness, non-factorization, exact recovery as support disjointness, fixed-point reachability/viability, reflection and loss-aware presentation contracts (earlier record `PROJECT_OVERVIEW.md`, "The Standard Mathematical Compression").
- Built. `8d1e167` to `c8e5776` (2026-06-12); presentation-invariant layers, phantom reachability/viability counterexamples, sustaining/recurrent viable classes, carried distinction and support (2026-06-13); trajectory semantics and safe/loss-aware presentation contracts (2026-06-14); recurrent-support loss, transfer, restoration, integrity (2026-06-15 to 2026-06-17), consolidated as [Layer A](../web/concept/layer-a.md) (`8be2f12`).
- What ended it. An external audit (next phase).

### Phase 9 — Audit response, adapters, recovery calculus, papers (2026-06-18 to 2026-06-25)

- Central idea. Source: the audit diagnosis is that the project has "a serious finite formal spine" whose weaknesses are scale, adapter provenance, legibility and the gap to value/alignment claims; the contribution is restated as "Layer A is a continuation-map integrity discipline" (`audit_response_roadmap_v0.md`; `16ef604`, 2026-06-18).
- Built. Finite relational adapter and audits (2026-06-18); deterministic, stochastic, graded, robust, prior-relative, randomized and joint recovery layers (2026-06-18 to 2026-06-23); presentation fact closure pilots and audits, viable trajectory/word count audits (2026-06-23 to 2026-06-24); Lean spine compression (`062be62`); the paper "Recovery Profiles for Finite Observation Channels" (`bd612be`, `a65ca31`) and a finite recovery draft (`4cc8cd5`).
- Turn on 2026-06-25. `36050fe` "Document effective layer reorientation": the project should no longer be read as deriving value or agency directly from Alpha primitives; the tower is Valuer → Agent → Continuation → Alpha, each "forgetting" to the one below (`effective_layers_realization_forgetting_emergence_v0.md`). The same day: Alpha agency underdetermination witness, the operational causal-diamond agency pilots, and the finite deformer-profile checkpoint (`f960893` to `84cd267`).
- What ended it. Inference: a week's pause (no commits 2026-06-26 to 2026-07-01), then the decision stack.

### Phase 10 — Decision/corridor stack (ODT) and closeout sprint (2026-07-02 to 2026-07-07)

- Central object. [Omega Decision Theory](../web/concept/omega-decision-theory.md) layers: ODT0 licensing floor, robust continuation corridors (B2), adaptive fixed-world corridor (B2.1), ODT1 dominance, Blackwell-shaped bridges, ODT2 registered arbitration (`omega_decision_stack_checkpoint_v0.md`; commits `353f2e3` to `29bb94e`, 2026-07-03 to 2026-07-04).
- Built. Closure v2/v2.1/v2.1.5/v2.2 attribution pilots and adaptive corridor lemmas (2026-07-05); recovery-irreversibility weld, recovery-aware corridor gate, [phantom recoverability](../web/concept/robust-recovery.md) gate, loss dominance (2026-07-06); colonization-axis protocol, audit and report (`bc505d3` to `f2578ff`); future-field declaration culling (`aaa488c`); expansion dominance (`2928999`); ensemble span, relational composability, joint recovery compatibility, joint-tier reduction audit, order sampling and CompensationClaim harness (2026-07-07).
- What ended it. `cc4c89c` "Close Omega lab notebook state" (2026-07-07). Source: `MANIFEST_FREEZE.md` calls Omega "the lab notebook: the unrewritten record" and directs a successor repository to migrate retained results with provenance links; `omega_closeout_v0.md` says the repo "is not the polished formal spine".

### Phase 11 — Post-freeze work on side branches (2026-07-30 to 2026-10-16)

Covered in section 4. There are no commits anywhere in the repository between 2026-07-07 and 2026-07-30.

---

## 2. Concept genealogy

First-appearance dates come from `git log -S<term>` over `origin/master` (pickaxe on text; PDFs and code can produce false hits, noted where relevant).

| Term | First appearance | How it changed | Final status and stated reason |
| --- | --- | --- | --- |
| [Single Omega](../web/concept/single-omega.md) (entropy of viable trajectory classes) | Pre-repo; documented `32dea8d` (2026-05-11) | Replaced by profile tuples, then by fiber transport | Historical. "Entropy is diagnostic. It is not the object" (manual, first version). |
| `kappa`, fibers, COM, "viable propagation" | Initial commit `cd0fe04` (2026-05-10) | Strongest toy witness through Probe 12 | Kept as historical evidence, not validation centre (running log 2026-05-17). |
| "[alpha](../web/concept/alpha-and-logos.md)" as a coupling parameter | Initial commit; manual "alpha = 0.45, 0.50, 0.525" | Unrelated to the later Alpha layer | Inference: a naming collision worth flagging in the wiki; the sources never connect the two. |
| Valuer / [valuerhood](../web/concept/valuer.md) | Valuerhood bridge note `1a176e8` (2026-05-16); "valuer" also hits the progenitor PDFs commit `2e18357` | Defined 2026-05-16 as a bounded historical identity whose continuations asymmetrically affect its recoverable continuability; restated 2026-06-07 as a trajectory-level target (earlier record `VALUER_FORMAL_TARGET_V0.md`); placed as the top effective layer on 2026-06-25 | Retained as motivation only. Every claim boundary on master says valuerhood is not proved; patienthood and cross-valuer compensation are frozen (`frozen_surface_area_v0.md`). |
| Proto-valuer | `1a176e8` (2026-05-16); developed in `omega_proto_valuer_compatibility_completions.md` (`856eb34`, 2026-06-02) | A filtered pattern that self-conditions its transition environment toward continued distinction-maintaining capacity, measured against an "identity-decay null" | Inference: superseded in vocabulary by proto-teleological seeds (2026-06-10) and then by [deformer](../web/concept/deformer.md) profiles (2026-06-25); I found no explicit retirement statement. |
| Compatible futures; [corridor](../web/concept/corridor.md) | "compatible futures" `0b7aadb` (2026-05-16); "viable corridor" `b0bf843` (2026-05-12); "corridor d8" as a VAL0-CT predictor (2026-05-21); the exact phrase "corridor of compatible…" only from `d494b7b` (2026-06-14), in two files | Became a formal object on 2026-07-03 as the robust continuation corridor, then adaptive (B2.1) and recovery-aware | Retained: robust, adaptive and recovery-aware corridor families are "retained Lean theorem family" (`retained_results_manifest_v0.md`). The early corridor predictor did not survive scale. |
| [Lushness](../web/concept/lushness.md) | See section 5 |  |  |
| Pseudo-Omega | `07fa7d3` (2026-05-15) | Control arm in VAL0-CT | Historical probe term (`historical_probe_terms.md`). |
| R0 / R1 [reachability](../web/concept/reachability.md) | VAL0-CT, `e422f10` (2026-05-17) |  | Demoted to reconnaissance (running log 2026-05-21). |
| Reachable futures; RFS | `b8b3d2e` (2026-05-22) | RFS0 exact sets, then RFS-MB0 landscapes, deformation taxonomy, frontier transform, horizon transport | Archive-only: "older exploratory Future Field / RFS notes" (`retained_results_manifest_v0.md`, "Archive-Only"). |
| Future field | `0e4a958` gauge-coherent shadow note (2026-05-28) | Language for horizon-indexed reachable structure; grew into field-measure and "value-substrate field theory" talk by early July | Demoted: "interpretation layer, not foundation" (`omega_closeout_v0.md`, "What Was Demoted"); scalar field-measure "quarantined or deprecated". |
| Future Field Atlas | `ec9b35c` (2026-06-01) | Instrument reset; coupled scans; formal adapter package (2026-06-03) | Demoted 2026-06-07 to a preformal morphology instrument; kept as provenance. |
| Deformer / deformation | "deformer" `ece5347` (2026-05-29); deformation taxonomy 2026-05-25 | Deformation profiles in Lean (2026-06-11); finite deformer-profile instrument (2026-06-25) | Instrument retained in the claims ledger as an "instrument audit"; "large-deformer" ethics and instruments frozen. |
| [Distinction channel](../web/concept/distinction.md) | `ab60e8b` (2026-06-03) | Stochastic channel probe, probabilistic channel presentation in Lean, registry-first provenance | Reframed 2026-06-07 as audit machinery; survives inside the recovery calculus and the recovery-profiles paper. |
| Alpha / AlphaCore | `8235c15` (2026-06-04) | Primitive floor of relation, distinction, asymmetry; 2026-06-10 "two faces of one object"; 2026-06-25 the basement of an effective-layer tower; 2026-07-07 the name of the planned successor monograph repo | Retained as Lean theorems (claims ledger, first rows). The successor-repo meaning was later withdrawn (section 4). |
| Trajectory quotient; continuation profiles | `e2cd491` (2026-06-07) | Window quotient scaffold; replaced as bedrock by the consequence relation on 2026-06-09 | Inference: absorbed; the phrase "continuation profile" returns in the deformer-profile instrument and in the post-freeze "dynamic continuation profiles" pilot. |
| Consequence-bearing distinction | `c347b37` (2026-06-09) | Core of [Layer A](../web/concept/layer-a.md) | Retained; it is the vocabulary of earlier record `PROJECT_OVERVIEW.md`. |
| [Proto-teleology](../web/concept/proto-teleology.md) | `f2ab532` (2026-06-10) | Seeds, wrappers, profile bridge; paper draft | Demoted from roadmap banner to foundation (earlier record `PROJECT_OVERVIEW.md`). |
| Baseline witnesses | `0e27390` / `b7b2708` (2026-06-11) | Same-baseline, different-target witnesses against reachability, entropy, mutual information, bisimulation, viability kernels and others | Retained as the non-reduction evidence (earlier record `KNOWN_REDUCTIONS_AND_BASELINES.md`; earlier record `BASELINE_WITNESS_SUITE_V0.md`). |
| Non-factorization; phantom reachability/viability; loss-aware presentation | `8d1e167` (2026-06-12); `3c6d9ec` (2026-06-13); `cef9996` (2026-06-14) |  | Retained Lean layers; described as the "constraint-based alignment floor". |
| Layer A | Phrase present from `f023b7e` (2026-05-18) in the progenitor-pipeline sense; current meaning from 2026-06-17/18 | "Continuation-map integrity discipline" | Retained as the floor beneath the decision stack (`current_theory_posture_v0.md`). |
| ODT ([Omega Decision Theory](../web/concept/omega-decision-theory.md)) | `353f2e3` (2026-07-03) (the pickaxe hit on the initial commit is a false positive) | ODT0 to ODT2 | Retained; rebuilt again in the cosmology editions (section 4). |
| Colonization axis | `bc505d3` (2026-07-06) | Preregistered, audited, reported in one day | "Retained finite discovery signal", promotion awaiting a guard theorem (`migration_to_alpha_v0.md`). |
| Generator signatures (REACH, LIFT, LENS, ORBIT, GATE, LEDGER) | `cc4c89c` (2026-07-07) |  | Plan for the Alpha successor; Inference: not visibly used by the later side-branch work. |
| [Omega](../web/concept/omega.md) v2 process interface | Side branch, `84d3ddd`/`690e6a8` (2026-08-03) | See section 4 | Retained finite instruments on the side branch; not on master. |

---

## 3. Retained, demoted and dead ends (as the repo classifies them)

### Retained at closeout

Source: `omega_closeout_v0.md` ("What [Omega](../web/concept/omega.md) Established") and `retained_results_manifest_v0.md`.

- Lean theorem families under `formal/lean/OmegaProper/Decision/`: ODT0 decision floor; robust [corridor](../web/concept/corridor.md); ambiguity-family reduction; containment, memorylessness and trajectory bridges; adaptive fixed-world corridor B2.1; recovery frame and recovery-aware corridor; nonrecoverable-loss dominance; expansion dominance; termination supremum; certificate staleness (a "narrow" fixed-domain coverage theorem); answerable scope.
- Finite instruments and witnesses: ensemble span, relational composability, joint-tier reduction audit, order-sampling harness, CompensationClaim / NOLP v0 (same-frame only).
- Bridges: the public "does the loop close soundly" note and its internal companion.
- The claims ledger additionally lists as Lean theorems the AlphaCore nondegeneracy results, consequence-separation guardrails, proto-teleological seed bundle and profile-abstraction contracts (earlier record `CLAIMS_LEDGER.md`, "Current Ledger").

### Demoted

Source: `omega_closeout_v0.md` ("What Was Demoted"); `future_field_reorientation_and_declaration_culling_v0.md`; claims ledger row on declaration culling.

- Joint recovery compatibility: a recovery-grounded bridge, not an independent axis.
- Scalar field-measure and population optimum: quarantined or deprecated. The culling note deletes "weight = volume x [lushness](../web/concept/lushness.md)" as a foundational premise and argues that aggregation "monsters" are artifacts of scalarization.
- Fraction-of-field [foreclosure](../web/concept/narrowing-and-foreclosure.md), strong vacancy, "richer is better": replaced by scoped per-valuer theorem targets (termination supremum, expansion dominance).
- Future-field language: interpretation layer.
- Joint-tier widening: frozen after planted-null and reduction-audit calibration.
- Future Field Atlas: preformal instrument (2026-06-07).
- [Proto-teleology](../web/concept/proto-teleology.md): no longer the roadmap banner.

### Frozen (not refuted)

Source: `frozen_surface_area_v0.md`: patienthood; cross-valuer compensation; AuthorityRecord implementation; valuer-frame transformation law; quantum rungs; large-deformer instruments; Hopf / H2 obstruction hunt; "thermodynamic dictionary implementation"; new joint-tier coordinates; public manifesto. The note says freezing "does not refute" a surface.

### Dead ends and negative results recorded as such

- DAX-G5 held-out detector prediction failed (running log 2026-05-16/17).
- VAL0-CT: no broad held-out or unlabeled generalization; corridor d8 not robust (running log 2026-05-21).
- RFS-MB0 future-landscape detector v1.1: scientific gate not passed, zero aggregate structured families, and the long-horizon audit showed the failure was not just a horizon cutoff (manual).
- RFS-MB0 boundary recurrence: "clean quotient-level deformation was not established" (running log, 2026-05-27).
- The shortcut "relation + distinction + asymmetry → agency or value" is called false (`effective_layers_realization_forgetting_emergence_v0.md`, 2026-06-25).
- A workflow-level negative result: AI assistance had not "reliably generated the central conceptual advances" (README text added in `7286e27`, 2026-05-27).

### Never established

Source: `omega_closeout_v0.md` ("What Omega Did Not Establish"): final value, standing, patienthood, agency, identity, cross-valuer compensation, authority, large-deformer ethics, quantum relevance, Omega validation. The finite lens guard theorem and an intrinsic continuation structure theorem are named as "[Alpha](../web/concept/alpha-and-logos.md) founding debt", not landed in Omega.

---

## 4. Side branches

`git branch -r` lists eight non-master branches. They are not eight parallel lines.

| Branch | Fork point | Commits beyond master | Tip |
| --- | --- | --- | --- |
| `codex-trajectory-quotient-scaffold` | — | 0 (an ancestor of master) | `1c8cf8f`, 2026-06-09 |
| `codex/standard-core-compression` | — | 0 (an ancestor of master) | `68a12ba`, 2026-06-12 |
| `instrument/future-field-atlas` | `ec9b35c` (2026-06-01) | 1 | `b0135ee`, 2026-06-01 |
| `omega-v2/dynamic-continuation-profiles-v0` | `cc4c89c` (2026-07-07) | 15 | `9bd235c`, 2026-08-01 |
| `codex/omega-v2-robust-omega-v0` | same | 17 | `b4257d6`, 2026-08-03 |
| `codex/omega-v2-process-interface-v0` | same | 19 | `690e6a8`, 2026-08-03 |
| `codex/omega-v2-process-interface-transport-v0` | same | 28 | `506ef36`, 2026-09-15 |
| `codex/operational-continuation-comparison` | same | 89 | `4ec30ca`, 2026-10-16 |

The last five form one linear chain: each is a prefix of the next, all starting with `7290567` (2026-07-30). Only the last runs to 2026-10-16.

- `codex-trajectory-quotient-scaffold`: fully merged; its content is the trajectory-window quotient scaffold and the consequence-relation guardrails of 2026-06-07 to 2026-06-09 (running log, "Trajectory Quotient Scaffold Branch").
- `codex/standard-core-compression`: fully merged; standard-compression guardrails up to the coordinate-split baseline (2026-06-12).
- `instrument/future-field-atlas`: one unmerged commit, a README rewrite "Document future field atlas instrument reset" (README only). Inference: master's README was rewritten independently on 2026-06-02 (`2814072`), so this commit was simply left behind.
- `omega-v2/dynamic-continuation-profiles-v0` (2026-07-30 to 2026-08-01): each step is a preregistration commit followed by an implementation commit. It adds the finite [lushness](../web/concept/lushness.md) diversity pilot, dynamic continuation profiles, bounded logic and process monitors (with a commit "Reprice process monitor evidence after audit", `5c51533`), a generated continuation dynamics audit, the Alpha-Omega theory proposal handoff (`a75b0d1`) and foundation v0 with new Lean files under `OmegaProper/Foundation/` (`34fe13e`), controlled Markov abstraction, and a directional capability experiment.
- `codex/omega-v2-robust-omega-v0` adds the "[Omega](../web/concept/omega.md) v2 realization core" (`b4257d6`, 2026-08-03): a clean `omega_v2` Python package and `OmegaV2` Lean namespace with two finite objects, `May(G)` (some witness realizes every candidate) and `Robust_E(G)` (one policy realizes across every declared environment) (earlier record `robust_omega_report_v0.md`, side).
- `codex/omega-v2-process-interface-v0` adds process interface identifiability (`690e6a8`): a finite synchronous causal model, intervention witnesses, observational versus interventional interface profiles, a set-valued identification fiber and an exhaustive 256-system census.

### What `codex/omega-v2-process-interface-transport-v0` hands on (tip 2026-09-15)

Beyond the previous branch it adds four finite results and one document set:

1. Process interface transport audit (`34042b2`, 2026-08-03): component partitions, block-intervention decomposition, explicit failed-transport witnesses, a small Lean transport spine.
2. Robust joint separation witness (`da77494`, 2026-08-04) and generated-controller robust separation (`d83a380`, 2026-08-05).
3. Projected sector foundation floor (`7bb8797`, 2026-08-06), described as a "retained finite exact support-level foundation fragment", with a theory ledger `alpha_omega_fundamental_theory_ledger_v0.md` (side).
4. After a gap of about forty days, `506ef36` (2026-09-15) adds earlier record `v2`: [Omega Cosmology](../series.md) v2, "first complete working edition", in ten chapters plus a single-file edition (orientation; reality, completion and perspective; awareness, identity and time; gradient, filter and agency; [valuers](../web/concept/valuer.md), futures and lushness; [Gradient Ethics](../web/concept/gradient-ethics.md), decision and power; theology; formal appendices; glossary and claim ledger; references and provenance).

What the packet itself says about the hand-off (side, earlier record `v2`):

- It is a conceptual edition imported from an external document folder; the commit message says to keep it "distinct from the checked omega_v2 and OmegaV2 implementation", and its README says it "does not modify the checked implementation or the historical result ledgers".
- 00 ORIENTATION, "Edition policy": v2 "does not inherit a blanket rejection of scalar lushness, a blanket condemnation of singletons, or a privileged moving locus of awareness". This reverses the direction of the 2026-07-06 declaration culling on master, which demoted scalar measures.
- v2 References and provenance, section 4, gives the project's own lineage in one paragraph: early intuitions, then Gradient Ethics, then Omega as "a laboratory for finite examples", then [Alpha](../web/concept/alpha-and-logos.md) generalizing the language of continuation, then a theological branch returning to larger questions "when narrower formal work ceased to capture enough of the motivating object". It cites master's closing commit as the reference revision for proof-bearing artifacts. It also admits that the AI systems "produced overclaims and definitions that sometimes made a thin result appear to answer a larger question".
- 08 GLOSSARY AND CLAIM LEDGER fixes the vocabulary the successor uses: futures field, lushness ("a target concept, not an established metric"), [deformer](../web/concept/deformer.md), vorticality, [excision](../web/concept/excision.md), [terminal solitude](../web/concept/terminal-solitude.md), [viable corridor](../web/concept/corridor.md), GE, [ODT](../web/concept/omega-decision-theory.md), and a claim ledger in which "Lushness has a useful scalar or comparative measure" is "Open".

Inference: this branch hands Omega Cosmology (a) the name and chaptered structure, (b) a glossary and claim ledger, (c) the provenance statement linking back to the frozen notebook, and (d) the `omega_v2` finite instruments as optional formal backing. The phrase "Omega Cosmology" does not occur anywhere on master.

### What `codex/operational-continuation-comparison` hands on (2026-09-28 to 2026-10-16)

It contains all of the above plus 61 further commits. In order:

- 2026-09-28 to 2026-09-29: operational continuation comparison protocol and finite implementation; termination controls; a "C1 equivalence audit" against conventional prediction; frame information, erasure and retrieval audits; exact recovery dynamics; suppression and correction persistence; a public joint-future-requirements decision protocol.
- `22c82f4` (2026-09-29): continuation field candidate v0 (side). It proposes a directed continuation complex with higher cells for jointly executable independent transformations, so that interleavings of independent events do not inflate counts. It names the intended successor as the author-created OmegaCosmology repository and states that "earlier migration notes naming `alpha` remain historical plans". It also says the minimal `AlphaCore.Frame` does not supply rates, composition, costs or independence.
- 2026-10-02 to 2026-10-05: timing-volume counterexample; quantum frame and record probes; a recorded Shannon/multiscale lushness proposal; Omega Cosmology v3.2 "development edition" with a preserved v3.1 source (`7e73120`, 2026-10-03); physical-flow, finite-fuel, thermal/dispersed/bound and catalytic continuation probes; a reversible 2D chemistry pilot; continuation counts and an exact residual atlas.
- `51b1947` (2026-10-09), `829d0da`, `21a8cfc` (2026-10-10): Omega Cosmology v4 draft and staged rewrite, with a quantum working platform under earlier record `quantum` and per-chapter audits.
- 2026-10-13 to 2026-10-16: a "lushness testbed" (earlier record `lushness_testbed`, side) built on BioNetGen binding calibration: assembly and optimizer experiments, paid growth, embodied actuation and matched shocks, structural harm, feedback worlds, access and renewal, compounding, domination-friction, paid extraction, C5 physical upgrades.
- `4ec30ca` (2026-10-16): an exhaustive embodied policy search (`c5_policy_search/`) and `V4_1_NEXT_EMPIRICAL_PROPOSAL_2026-10-16.md`.

What the v4.1 proposal says (side, that file): it is a "proposal for discussion" authorizing no new run. Its priority is to combine paid access and renewal with control over another party's access, then compare the policies chosen by "self-subject" lushness and by "[whole-field](../web/concept/whole-field.md)" lushness. It states that existing blocking comparisons show a private/global conflict between particular interventions but do not show that blocking is privately optimal; that a 36-table search showed adaptive policy advantages but omitted spatial obstruction; and that machine learning is "a future search backend", not the next intervention. It lists three later gaps: plural ecology versus concentration, uncertainty and correction, and transfer beyond the toy family. Quantum/QFT characterization, phenomenal valence and a resolution-independent magnitude are set aside as separate questions.

Inference: this branch hands Omega Cosmology its working definition of lushness (section 5), the v4 manuscript, the testbed code and evidence, and an explicit next-experiment plan. It is also where the successor's destination replaced the Alpha monograph plan.

---

## 5. Where lushness, thermal, entropy and perplexity-style counting appear

- Entropy. Present from the initial commit. The first manual (`32dea8d`, 2026-05-11) defines [Single Omega](../web/concept/single-omega.md) as Shannon entropy over viable macro-trajectory classes and immediately warns against it; the project stance is "propagation/viability before entropy". On master entropy then functions as a baseline to be separated from (for example "Same Entropy, Different Consequence-Bearing Structure" in earlier record `KNOWN_REDUCTIONS_AND_BASELINES.md`; witness `4b321c5`, 2026-06-11). A MaxEnt local-transition preflight exists as a substrate construction (`c892ddf`, 2026-05-31).
- [Lushness](../web/concept/lushness.md). First in the repo's text on 2026-05-16 (`0b7aadb`, `1054fad`, `fe1b86a`, `4ea8ad0`): "structured branching that propagates", adjacent to [Omega](../web/concept/omega.md) rather than identical, a desideratum "only after compatibility filtering" (`formal_stack_v0.md`). The glossary was patched the next day (`01ff1b8`). It is translated into task-repertoire richness in the [Constructor Theory](../web/outside/constructor-theory.md) note (2026-05-17). The manual later warns against "lushness = entropy", "= complexity", "= branch count". At closeout it is "open/proposed" ("Viable-language entropy / lushness", `active_surface_area_v0.md`), and the colonization-axis documents carry "not lushness" in their claim boundary. So lushness is not a late arrival: it is in the 2026-05-16 formal stack. What is late is treating it as the central measured quantity.
- Post-freeze lushness. The first commit after the freeze is a lushness pilot (`7290567`, 2026-07-30): a duplicate-resistant attribute-coverage order over jointly realizable trajectory families, set against a preference-intersection "effective freedom" order, with explicit literature docking (protocol, side: earlier record `lushness_diversity_protocol_v0.md`).
- Entropy as lushness volume. `lushness_shannon_multiscale_profile_proposal_v0.md` (side, dated 2026-10-01, committed `04149e0` on 2026-10-02) records a proposal by Opus to use Shannon entropy as log-volume with effective volume `2^H`; status "recorded proposal, not adopted". On 2026-10-03 v3.2 adopts, "at the originator's direction" and for exploration only, a normalized frame volume `V = 2^(I(X;R) - H(X))` (side, earlier record `04_LUSHNESS.md`).
- Perplexity and "effective number". Absent from master and from every branch except the last. First in `51b1947` (2026-10-09): v4 chapter 03 defines classical lushness as complete-history perplexity, `L = exp H(p)`, "Shannon effective diversity", at a declared physical resolution (side, earlier record `03_LUSHNESS_AND_QUANTUM_BREADTH.md`). v4's provenance chapter says this "does not settle its universal quantum extension or its adequacy as a value proxy".
- Thermal. On master the word occurs only for GPU thermal throttling in historical probe scripts and reports. "Thermodynamic" appears in theory notes from 2026-05-16 (`1054fad`) and a "thermodynamic dictionary implementation" is on the frozen list. The first physical use of "thermal" is on the side branches: a passing mention of thermal statistics in the v2 packet (`506ef36`, 2026-09-15), then thermal equilibrium as an experimental control from `c5e157e` (2026-10-03, "Compare thermal, dispersed and bound continuation under shared dynamics"; side, `thermal_binding_report_v0.md`) and `d5c213b` (2026-10-04).

Inference: the repo records a full circle. Entropy over viable trajectory classes was the starting object, was rejected within days as "diagnostic, not the object", was kept at arm's length for five months, and returned on 2026-10-09 as the adopted classical calibration of lushness, now weighted by physical probability over complete histories rather than computed over coarse-grained labels. The sources do not themselves draw this connection.

---

## 6. Collaborator roles as the docs describe them

- The author. Sets direction, accepts or rejects claims, decides what enters the repository (earlier record `HUMAN_AI_WORKFLOW.md`). The cosmology packets say the originator "supplied the persistent intuitive object and repeatedly corrected formulations that changed its meaning" (side, v2 v2 References and provenance).
- Codex. The repo's implementing agent throughout: it "edits the repo, writes Lean/Python/docs, runs local validation … and reports what changed" (earlier record `HUMAN_AI_WORKFLOW.md`). The manual has a section "How A New Codex Instance Should Start". Six of the eight side branches carry a `codex` prefix. On the last branch Codex also writes assessments of other assistants' proposals (for example `opus_context_access_audit_2026-10-02.md`, side) and v4 credits it with "formulation, source review, finite implementations and drafting".
- GPT. Master mentions GPT in exactly one file: a 2026-05-30 result note refers to a "GPT-requested triage view" and a "GPT forwarding bundle" (earlier record `rfs_mb0_laptop_spectral_control_mapping_smoke_result.md`). Inference: an off-repo GPT conversation was writing or requesting specs during the RFS phase (the spec-then-implement commit rhythm and the manual's "handoff documents" and "Spec Inbox" are consistent with that), but no document I read uses the title "GPT coordinator" or describes such a role.
- Fable. Named as an external auditor at the very end of master: `archive/fable_reaudit_packet_20260707.md` is a one-day audit hand-off, and `closure_attribution_v21.md` refers to "Fable's audit read".
- Claude / Opus. Not named on master. On the last branch, earlier record `2026-10` holds supplied reports headed "From Claude", and Opus is credited with the Shannon profile proposal, the normalized frame-volume aggregation adopted on 2026-10-03, an [ODT](../web/concept/omega-decision-theory.md) rebuild draft dated 2026-10-09, and reviews of the testbed. The repo treats these as "attributed and unreproduced" until code is supplied (side, v4 `11_PROVENANCE.md`).
- Sol. On the last branch only. Testbed specifications from 2026-10-13 onward are written "for Sol" as implementation hand-offs, yet the running log on that branch also assesses "Sol's" modelling proposals, and v4 says "Sol and Opus supplied proposals and criticism". The docs do not say what system Sol is.
- Astra and Grok. Astra is credited with the v3.1 writing guidance (2026-09-27) and a sampled probe; Grok is mentioned once as someone who "may add registered predictions" (side).
- Standing rule. "AI outputs are not treated as authority" (earlier record `HUMAN_AI_WORKFLOW.md`); "Agreement among assistants is not independent evidence" (side, v4 `11_PROVENANCE.md`).

---

## Contradictions between sources, recorded

1. Successor identity. `MANIFEST_FREEZE.md` and `migration_to_alpha_v0.md` (2026-07-07) name an [Alpha](../web/concept/alpha-and-logos.md) monograph repository as successor. continuation field candidate v0 (side, 2026-09-29) names OmegaCosmology and calls the Alpha notes "historical plans". Whether an Alpha repository was ever created cannot be determined from this repo.
2. "Frozen" versus continued. Master closes on 2026-07-07 with only closeout work "allowed in [Omega](../web/concept/omega.md)", but 89 further commits were made in the same repository on side branches, described there as "post-freeze quarantined" work. Master itself was not changed.
3. Scalar [lushness](../web/concept/lushness.md). Demoted or quarantined on master (2026-07-06); explicitly not rejected in v2 (2026-09-15); adopted in classical form in v4 (2026-10-09).
4. Alpha's standing. A retained Lean primitive floor on master; "an optional inquiry", "not an established universal physical engine" in the v2 glossary; and the last branch's log notes that current `Primitive.lean` "is not treated as proof of current Alpha canon".
5. Running-log coverage. The log's own header asks for an update after every meaningful decision, but master's log stops at 2026-06-25; it resumes on the last side branch with October entries.

---

## Not covered

- The 643 master commits were read by subject line only; I opened diffs for a handful. Of the 89 side-branch commits I inspected file lists for about twenty.
- earlier record `OMEGA_RUNNING_LOG.md`: I read the headings and roughly ten entries in full (2026-05-11, 05-16, 05-17, 05-21, 05-22, 05-27, 06-01 first atlas entry, 06-04 [Alpha](../web/concept/alpha-and-logos.md) entries, 06-07 reorientation, 06-10 continuation, 06-25). The many RFS-MB0 and FFA run entries were not read.
- earlier record `CLAIMS_LEDGER.md`: status classes and about fifteen of roughly ninety rows. earlier record `PUBLIC_RESULTS_INDEX.md` and earlier record `KNOWN_REDUCTIONS_AND_BASELINES.md`: headings and opening sections only. earlier record `OMEGA_PROJECT_MANUAL.md`: about a quarter.
- earlier record `omega_theory`: about fifteen of roughly 230 notes. Not read: `omega_formal_core_v0*.md`, `omega_core_axioms_v0.md`, `standard_core_compression_v0.md`, `layer_a_theorem_spine_v0.md`, most [ODT](../web/concept/omega-decision-theory.md) notes, and `active_surface_area_v0.md` beyond grep hits.
- `formal/lean`: no Lean file was opened; theorem names come from the ledger and manifests. No build or test was run, so "retained" and "checked" are the repo's words, not verified here.
- The PDFs under earlier record `theory_archive` and earlier record `trajectory_space` were not read; whether the progenitor drafts use "[lushness](../web/concept/lushness.md)" is unknown.
- `manifest.json`, earlier record `specs`, earlier record `OMEGA_EXPERIMENTAL_ROADMAP.md`, `results/`, and the paper texts under earlier record `papers` were not read beyond index files.
- Cosmology editions: for v2 I read chapters 00, 04, 08, 09 and the README; for v3.2 and v4 only the opening of the lushness chapter and v4's provenance chapter. The theology, awareness and decision chapters are not summarized. earlier record `quantum` and the testbed result files were not read.
- External material the repo links to (document folders, the successor repository) was not opened.
- Commit author and committer identities were deliberately not examined or recorded.
