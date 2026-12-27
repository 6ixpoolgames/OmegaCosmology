# The omegacosmology repository: history as recorded in the repo

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/lineage/04-omegacosmology-repo.html)

Draft for [Omega Nexus](../index.md). Compiled 5 December 2026 from a read-only pass over the repository checked out on branch `codex/repository-preparation` (14 commits, 29 September 2026 to 1 November 2026, last commit `3f98dad`).

Conventions used here:

- Paths are relative to the repository root. `drive/…` abbreviates `archive/drive/2026-10-24/files/…`.
- "Source says" statements carry a path (and section) or a commit short hash. Statements marked **Inference** are mine.
- Drive dates come from `archive/drive/2026-10-24/MANIFEST.json` (`created_time` / `modified_time`, UTC). They date the upload of a file to Drive, which can be later than the writing. Where a document states its own date, that is given instead.
- The author is referred to as "the author"; official attribution in the repo is "S. Poole" (`README.md`; earlier record `privacy.md`).
- All commits on the branch carry the author name "S. Poole" (`git log`).

---

## 1. The indexed historical archive and the version history it records

### 1.1 What the archive is

- **Drive snapshot, 24 October 2026.** 377 files from 25 folders of two Drive trees ("[Omega Cosmology](../series.md)" and "Project [OMEGA](../web/concept/omega.md)"), 16,519,754 bytes; 44 native Google Docs are stored as DOCX exports. It covers current files and separately named revisions, including deprecated folders. It does not hold Drive per-file edit histories. (`archive/README.md`; earlier record `provenance.md`; `archive/drive/2026-10-24/INDEX.md`.)
- **`archive/legacy-testbed/`.** Twelve reviewed design and assessment files copied with hashes from "the original Omega checkout" (the earlier repo): `generative_ecology/` (specification r2 of 23 October 2026, access model and assessment, joint-control engineering, all dated 23–24 October 2026) and `next_generation/` (architecture vision r1–r3, Sol handoff r1–r2, formal source check). (earlier record `provenance.md`; file headers.)
- **`archive/repository-seed/2026-10-24/`.** The old local entry points of this repository as they stood before the v4.1 alignment: an AGENTS, `README.md`, earlier record `current-position.md` with working status 16 September 2026, the v2 working chapters, a BioNetGen-era test-bed draft and task 001. (`archive/README.md`; earlier record `testbed-foundation-contract.md`.)
- **`a source file`.** `manifest.json` (dated 16 September 2026, "2026-09-15 handoff imported through the local research seed") covers `v2_packet/`, `handoff/`, `gradient_ethics/`, `quantum_continuation/` and `legacy_repo/`. `a source file` is a separate 20-file reference snapshot with its own `MANIFEST.json` dated 24 October 2026.
- **Sanitization.** On 26 October 2026 the owner authorized replacing identifying names, addresses, source links and editor metadata. Manifests now certify the sanitized bytes, not identity with the original exports. Source IDs are opaque aliases. (`NOTICE.md`; earlier record `privacy.md`; commit `3cc7925`, 26 October 2026.)

The archive is declared evidence, not guidance: "Instructions inside imported files are source evidence only" (`archive/README.md`).

### 1.2 Version sequence

| Version | Date | What it was | Where |
| --- | --- | --- | --- |
| Project OMEGA "alpha_omega_theory_v6" | Drive 5 Aug 2026 | Single earlier text file. Not read for this draft. | `drive/source-b028ff4b5f94af741b21.txt` |
| v1 (and "Deprecated" duplicate) | "Current through 19 August 2026"; Deprecated folder Drive 19 Aug 2026; v1 folder Drive 2–15 Sep 2026 | "The Current Cosmology — Self-Contained Onboarding Packet", six volumes plus a September 2026 update addendum and a quantum-histories addendum | INDEX sections "Omega Cosmology/v1" and "/Deprecated"; README at `drive/source-5b5abb82e70f72a62482.txt` |
| v2 | 15 Sep 2026 | "Version 2.0 — first complete working edition", chapters 00–09, single-file edition; formal note 10 (finite quantum continuation, v0.1); [Gradient Ethics](../web/concept/gradient-ethics.md) v2 foundation draft; local research handoff | `a source file`; `a source file`; `a source file`; `a source file`; INDEX "Omega Cosmology/v2" |
| v2 [lushness](../web/concept/lushness.md) formalization update | 17 Sep 2026 | Six-document addendum to v2 | INDEX "v2/11_LUSHNESS_FORMALIZATION_UPDATE_2026-09-17" |
| v2.5 | 18–21 Sep 2026 | Two folders: "v2.5 — Candidate Formalization of Lushness" (ten DOCX notes plus a chat log) and "v2.5 checkpoint" (21 text files, "current through 21 September 2026") | INDEX sections of those names |
| v3 | 23 Sep 2026 | "A standalone, multipart primer": 18 parts, about 22 thousand words, 10 worked examples, two runnable research archives | INDEX "Omega Cosmology/v3"; START_HERE at `drive/source-79c505db252cdd6c90a5.md` |
| v3.1 | 27–28 Sep 2026 (stated "28 September 2026") | 17 parts, about 34 thousand words; new part on generative organization; research addenda of 28 Sep and 4 Oct | INDEX "Omega Cosmology/v3.1"; START_HERE at `drive/source-de03e74fb097169912fe.md` |
| "Towards v3.2" notes | 3 Oct 2026 | Eleven working-note documents (orientation, foundations, comparison method, findings, ethics, open problems, rulings ledger, method, an AI assessment, references, side discussions), plus a superseded set | INDEX "Omega Cosmology/Towards v3.2" |
| v3.2 | 3 Oct 2026 | "Development edition", 17 chapters, single generated file | `drive/source-47ec822e6e921895384f.txt` |
| v4 drafts | 7, 9 and 10 Oct 2026 | An untitled-version text "Omega and Gradient Ethics" (7 Oct); "Omega Cosmology v4, Full draft" (9 Oct); "Staged manuscript rewrite" (10 Oct) | INDEX top section "Omega Cosmology" |
| v4 (v4.0) | Chapter set and PDF of 11 Oct 2026; deprecated revisions 10–14 Oct | Chapters 00–14 with per-chapter revision numbers (e.g. `00_PROLOGUE_r11`, `04_LUSHNESS_r6`), adversarial pre-registrations, domination design notes | INDEX "Omega Cosmology/v4" and "/v4/deprecated" |
| v4.1 | Ledger r9 15 Oct 2026; chapter files 16–24 Oct 2026; selected as canonical start 24 Oct 2026 | Incomplete rewrite: overview, 12 chapters, appendices A/C/D, outlines r22 and r25, style sheet r24, foundations r4 | `a source file` (immutable); `manuscript/v4.1/` (working copies); INDEX "Omega Cosmology/v4.1", "/deprecated", "/notes" |
| v4.2 | r1 package, r2 pass 27 Oct 2026, drafting notes "v4.2 r1, 28 October" | A private working folder of 32 Markdown files. **Not in the repository.** Known only through proposed edits against it | `research/evidence/evidence-reconciliation-v42-2026-10-28/EVIDENCE_RECONCILIATION_V42_r1.md` |
| v4.2b | 30–31 Oct 2026 | Appears only as the prefix of request packets (`V42B_CODEX_RUN_REQUESTS_r1/r2`, `V42B_BATCH_12_r1.zip`, `V42B_CODEX_REQUEST_r7.zip`, `V42B_ASTRA_SPEC_REQUEST_r2`). **Not in the repository.** | `research/platform/reviews/v42b-run-requests-2026-10-30/ASSESSMENT.md`; `…/r7-k-j-review-2026-10-31/REPRODUCE.md`; `research/platform/specs/V42C_SCIENTIFIC_CORE_r1.md` §10 |
| "Version C" (v4.2c) | 1 Nov 2026 | "Book One's version C": a redraft direction plus a final experimental package. Manuscript text **not in the repository**; the Nexus holds it in `manuscript` (correction, 6 Dec 2026) | `research/handoffs/OPUS_VERSION_C_REDRAFT_HANDOFF_2026-11-01.md`; `research/platform/specs/V42C_*` |

**Not found:** no file or sentence in the tracked non-archive documents names "v4.2a". "v4.2b" and "v4.2c" are never defined; the labels appear only in file names and in the phrase "version C". **Inference:** a, b and c are successive redrafts of v4.2, but the repo does not say what distinguished a from b.

### 1.3 What each version was and what changed

**v1 (August–September 2026).** The README describes a "status map" connecting five problems: a maximally complete physical or formal reality, perspectives and subjects, awareness, [valuers](../web/concept/valuer.md) and normative constraint, and theological language. Its image is the universal wavefunction as "a completed, atemporal, branching block", with value-neutral continuation structures called [Alpha](../web/concept/alpha-and-logos.md). (`drive/source-5b5abb82e70f72a62482.txt`, sections "What this packet is", "The cosmology in compressed form".)

**v2 (15 September 2026).** A "fresh account" that integrates earlier packets and corrections. Its edition policy says v2 "does not inherit a blanket rejection of scalar lushness, a blanket condemnation of singletons, or a privileged moving locus of awareness". The motivating hypothesis is that "persistent [generativity](../web/concept/compounding-generativity.md) has a special place"; the text adds that the hypothesis "does not supply its own proof". (`a source file`, "Edition policy" and opening.) The same day's handoff overlays corrections: persistence and generativity are "proposed emergent relations", not scoring rules; the branchwise sum in chapter 07 is "a placeholder"; lushness is not "a computable operational target"; a 27-row claim ledger C01–C27 fixes statuses. (`a source file` §§3–4.) The known published v2 lived in the earlier [Omega repository](02-omega-repo.md) on branch `codex/omega-v2-process-interface-transport-v0` at a pinned commit (`a source file` §3).

**Lushness update (17 September 2026).** Four sharpenings: lushness is "valuer-conditioned future structure", not raw count; diversity opens "new composable directions"; a first scalar candidate can be written with valuerhood left as an explicit term; the population problem is constrained by a finite free-energy budget. The candidate is a log-determinant of a valuer-weighted continuation operator, "not yet canonized". (`drive/source-447cbb75da9198e3debe.docx`, "What changed", "The current candidate aggregation geometry".)

**v2.5 (to 21 September 2026).** The checkpoint moves the technical centre to physics: universal quantum possibility, then a situated "Perspective" defined physically, then records, compatible pasts, consequential continuation, compression and effective geometry, and only afterwards lushness and ethics. Lushness is "not a single universal scalar formula" but a "structured profile of consequence geometry"; the log-determinant is kept as one statistic of non-redundancy. (`drive/source-9b59ece32e212852f5ba.txt`, "Current status"; `drive/source-daa0214f4c4590d8403d.txt`, "Current status", §3.)

**v3 (23 September 2026).** A standalone primer developing the answer "from quantum processes and physical perspectives through consequence, lushness, identity, recovery, agency, Gradient Ethics, and [Omega Decision Theory](../web/concept/omega-decision-theory.md)". It ships finite probes; its own summary is that a covariance summary loses a dependency that the full continuation model retains. (`drive/source-79c505db252cdd6c90a5.md`.)

**v3.1 (27–28 September 2026).** Reframed around a nebula-versus-civilization question and two research targets, generativity and lushness. New Part 03 on generative organization; 18 worked examples; status markers `[established]`, `[project result]`, `[proposed]`, `[conjecture]`. Its provenance appendix lists the sources (a 25 September formalism draft and Astra's 27 September guidance), a migration map from v3, corrections carried in (for example, determinants "do not solve duplicate counting"; "no universal law of organizational decline"), and items considered and not adopted (for example "prescribed winners"). Terminology changes: "futures field" mostly becomes "continuation structure"; the slogan that lushness lives "in responses rather than states" is replaced by the requirement that the representation determine the continuation relations compared. (`drive/source-42e2a0d6f694fc85b0b4.md`, all sections.)

**Towards v3.2 and v3.2 (3 October 2026).** The notes describe a "proof of principle": a comparison of futures computed exactly in small model worlds, from which non-excision, plurality and a form of anti-selfishness "came out" instead of being assumed, with three unfinished pieces (count each distinction once, time, inner experience). The vocabulary is frames, branch volume, tally, bills and the [ultimate frame](../web/concept/frame.md). A rulings ledger records settled decisions. (`drive/source-cb424ed7e0ce0aff7865.docx`; `drive/source-b0b300b1e0fa801a3a48.docx`.) The v3.2 edition proposes "recursive physical [access geometry](../web/concept/geometry-of-access.md)" and names three advances over 3.1: the field precedes valuer identification (noise included); access includes implementation and continuation; concrete counterexamples to simpler readouts. (`drive/source-47ec822e6e921895384f.txt`, "The advance from 3.1".)

**v4 (7–15 October 2026).** The 7 October text starts from Alpha's three primitives (distinction, relation, asymmetry) and "possibility extent". The 9 October full draft records two pivots of that day: the "effective-breadth pivot" drops the requirement of a literal geometric volume element, and the "[QFT pivot](../web/concept/quantum-turn.md)" puts local field dynamics ahead of any finite history matrix. It states: "Complete classical history perplexity is the present calibration"; the frame-volume aggregation and access-atlas proposals of v3.2 "no longer lead the definition". It was "assembled with Codex assistance". (`drive/source-999b989ccb0dbd7bdaac.txt`, chapter 11.) The 11 October chapter set defines lushness as the exponentiated entropy of complete future histories (`drive/source-7623a55fcd172efb9232.md` §4.1) and places Alpha, Logos and Omega last "as an interpretation"; this edition "was drafted with Claude and reviewed by the assistants the research record names Astra and Sol" (`drive/source-82c9615be46a836e2b06.md` §§14.3–14.4).

**v4.1 (15–24 October 2026).** The revision ledger gives the reason: v4 already separates structure from magnitude, and "v4.1 is needed mainly because the empirical program has moved past the evidence and scope statements frozen into the 11 October edition". Ledger revisions r2–r9 fold in reserve, harm, central-wager, compounding and lattice batches and a 15 October audit that struck unconfirmed rulings. (`drive/source-41d3e9e37c110897e5fc.md`, head and "Theme of v4.1".) The manuscript was then rebuilt chapter by chapter under an outline (r1 to r25). Outline r22 (23 October 2026) logs the changes per revision; outline r25 of the same date proposes reordering the whole manuscript around the foundations chain and says "Outline r22 stays canonical until this is approved". (`a source file`, `V41_OUTLINE_r25.md`, heads.) Foundations r4 (23 October 2026) is "the logged foundation". (`a source file`.)

**Selection of v4.1.** On 24 October 2026 the author selected v4.1 as canonical starting reference. The decision "selects a source family, not automatic approval of every proposed revision inside it". Appendix A r19 is the available formal source; an r20 discussed in an Opus review "was not found". (earlier record `0001-v41-reference-and-platform-home.md`; earlier record `provenance.md`; `formal/README.md`.)

**v4.2 (27–28 October 2026 onward).** The reconciliation note read "all 32 Markdown files" of the active v4.2 folder, "including Chapter 19 r4 and Appendices C/D r1, plus outline r2, migration log, style sheet r5". Quoted drafting notes say Appendices C and D were "migrated from v4.1 Appendix C r6" and "Appendix D r7". The quoted migration log mentions a "Movement V", twenty-one chapter TL;DRs and a rule that later works are not named. (`EVIDENCE_RECONCILIATION_V42_r1.md`, "Finding and coverage", ER30.) **Inference:** v4.2 is a shorter restructured manuscript (about 21 chapters in "movements") derived from a v4.1 that had advanced beyond the snapshot in this repo.

**Contradiction to record.** The repo's own v4.1 snapshot stops at Appendix A r19, C r4, D r5 and outline r25, yet later repo documents cite Appendix A r20 and r21, Appendix C r6, Appendix D r7, chapter 18 r6 and r11, outlines r30, r31 and r36, and style-sheet conventions that were never imported (`research/evidence/manuscript-handoff-2026-10-26/REQUEST_STATUS.md`, end; `ECOLOGY_PROGRAMME_SCOPE_r1.md` §1; `K_REPORT.md`). The main branch therefore documents the theory's state at 24 October 2026 and only the evidence side afterwards.

---

## 2. Timeline of the research programme, 24 October to 1 November 2026

Sources for this section: earlier record `current-position.md` (newest first, so read bottom-up), `research/ROADMAP.md`, study and engineering reports as cited, and the commit log.

### 2.0 Before the window: P001 (16 September 2026)

- **Question:** can equal weighted distance matrices of residual processes hide different two-step actuator responses? (`research/probes/P001/spec.md`.)
- **Finding:** yes, in an exact six-bit classical model: identical distance matrices and packing numbers, different reachable response sets. The weighted distance matrix is rejected as a complete description. (`research/probes/P001/report.md`, "Exact comparison", "Scope of the rejection".)
- **Later status:** retained as "historical reference"; it does "not validate the new platform or ethical thesis" (`README.md`; `research/claims.json`, L001–L005).

### 2.1 24 October 2026

- Repository preparation: v4.1 snapshot, Drive archive, legacy imports (`research/platform/engineering/repository-preparation-2026-10-24/REPORT.md`; commit `fcd8f6e`).
- Decision 0002: publish the preparation, then implement M0–M2 (earlier record `0002-…md`).
- **M0–M2 engineering slice:** one rule kernel, exact and sampled backends, continuation queries, formal reference cases (`research/tasks/002-next-generation-platform.md`).
- **R1, constructed access.** Question: what does a constructed access interface change in the continuation, its resource flow and its own rebuilding? (`research/studies/R1-constructed-access-PROPOSAL.md`.) Finding: 144 profiles; the built preparation beats the equal-energy unassembled one in all 24 driven-intact comparisons, as an offset (+33.3 bits limiting at cadence 0.25) because both share one irreducible law; the access mechanism beats its ablation in all 72 comparisons with a positive rate increment. Limits stated: work and activity are not matched; five early contrasts favour the unassembled root. (`research/studies/R1-constructed-access/INTERPRETATION_r1.md` §§1–4.)
- **R2, paid further capacity.** Question: does costed construction of a second interface (storage) get used and raise breadth against a costed sham? Finding: 216 profiles; useful capacity positive against the sham across the grid. (`research/studies/R2-further-capacity/README.md`.)

### 2.2 25 October 2026

- **R2 revised.** Interpretation r2 withdraws the stronger causal reading of r1: the ordered witness shows event order, not enabling ancestry; "upkeep" is not maintenance necessity; a loaded store cannot dissolve; nine comparison/cadence groups reverse with horizon. Scores unchanged. (`research/studies/R2-further-capacity/INTERPRETATION_r2.md`.)
- Analysis repair for interacting ecologies and a coupled engineering smoke (`research/platform/specs/ECOLOGY_ANALYSIS_SPEC_r1.md`; `research/platform/engineering/coupled-slice-2026-10-25/REPORT.md`).
- **E1, coupled autocatalysis.** Question: how do coupled, costed autocatalytic cycles and cross-assistance change whole and local histories? Finding: 650 profiles, 45 laws. At T4096, catalytic cycles and cross-assistance raise whole history in all comparisons; assembled beats unassembled in 30 cases and loses in 15; cross-edge effects are non-additive; many donor effects unresolved. The interpretation says the result "does not isolate productive recursive enabling from all possible non-enabling activity". (`research/studies/E1-coupled-autocatalysis/INTERPRETATION_r1.md`.)
- **E1 precision refinement.** A filtering estimator finds small late donor gains and an early part/whole opposition from the unassembled root, as approximate statistics only (`…/refinement-2026-10-25/INTERPRETATION.md`).
- Programme scope by Astra, S0 evidence handoff, occupied-assistance sprint, and the S3 addendum, which recommends ending E1's certification effort and introduces separate evidence-quality axes (`research/platform/specs/ECOLOGY_PROGRAMME_SCOPE_r1.md`; S3 INTERACTION AND HARM ADDENDUM r1).
- Commits `0705cc5`, `3c8eca1`, `9551d8b`, `2e88acc`.

### 2.3 26 October 2026

- **S3, repair and occupied interaction.** Questions: does one-way help cost the donor while helping the whole, and does damage to repair capacity rank differently from damage to a repaired part? Findings: 168 profiles. At T16 the whole gains while the donor's projected history falls, resolved at two cadences; later donor signs unresolved. Repair feedback reverses the ordering of matched faults. Both fault preparations outrank the intact diagnostic in all 80 comparisons, which the report keeps "prominently" and attributes to a different-energy preparation, not an enacted damage. (`research/studies/S3-repair-and-interaction/INTERPRETATION_r1.md` §§1–3.)
- **S4, kinetic warning.** Question (for manuscript chapter 18): does a hazard-linked warning and response change history breadth, including when escape is blocked? Finding: adding the response raises whole history in all 48 comparisons, including permanent obstruction; the sensor was found weak. (`research/studies/S4-warning-and-obstruction/INTERPRETATION_r1.md`.)
- **S4b, paid write/reset warning.** Successor with a repaired sensor. Supportive result: the warning-by-response interaction at T1024 is negative when permanently blocked and rises through slow, fast and open regimes. Contrary result: futile response still raises breadth (+18.45 bits when blocked). The historical finding that removing futile drive widens continuation is "not reproduce[d]". (`research/studies/S4b-paid-warning/INTERPRETATION_r1.md`.)
- Readiness smoke, fidelity pilot and powered-register calibration; enacted-damage sprint (two damage-minus-sham signs differ) (earlier record `current-position.md`, "Platform status").
- Manuscript handoff: six study cards and a carry-forward register for legacy models **C.1–C.17**; under the literal legacy-law contract all 17 are "not_yet_attempted" (`research/evidence/manuscript-handoff-2026-10-26/CARRY_FORWARD.md`).
- Privacy sanitization (commit `3cc7925`). Commit `6ff5361`.

### 2.4 27–28 October 2026

- Machinery audit: six executable-contract gaps, no retained result shown incorrect; repairs (`research/platform/reviews/machinery-audit-2026-10-27/ASSESSMENT.md`, "Verdict").
- **R2 successor and activity controls.** A construction/transduction smoke passes, but three attempts at an activity/work-matched control fail physical qualification: the rotor misses the work tolerance; the final bank-load control matches both moments yet refunds net bank energy, so the runner stops before scoring. Status: "a comparator-design boundary, not a generativity-principle failure". (earlier record `current-position.md`, "R2 control repair checkpoint".)
- **C.7 replay.** One of twelve historical matched-work points is reproduced from frozen source; the current paired certificate is "inapplicable" because source arrival rates differ (`research/platform/engineering/c7-replay-2026-10-28/REPORT.md` via earlier record `current-position.md`).
- v4.2 evidence reconciliation: 31 proposed edits, not applied. Commit `7ac4b32` (28 October 2026).

### 2.5 30–31 October 2026

- Assessment of the v4.2b run requests: proceed with P0 plus T only; "Freeze inputs, not desired winners"; separate evidence axes (`research/platform/reviews/v42b-run-requests-2026-10-30/ASSESSMENT.md`).
- **P0/T verification.** Six historical contrasts replay with zero observed difference; paired certificates remain inapplicable to the literal inputs. Scoped paired qualification then passes 14 checks. (earlier record `current-position.md`, corresponding sections.)
- **R1-M (source-fed resource-load control).** **Inference:** "R1-M" in the K report is this study; the counts match (96 rows, 72 contrasts, 72 paired passes). Question: does the productive mechanism beat a load that dissipates the same resource without enabling anything? Finding: two controls match stationary event rate and stationary net work separately, not jointly; productive rate differences are positive at three cadences; against the activity control the finite profile crosses three times. (`research/platform/engineering/resource-load-control-2026-10-30/REPORT.md`; earlier record `current-position.md`, "Source-fed activity control".)
- **K review (31 October).** An audit of ten private manuscript drafts against retained evidence: 124 checks agree; eight correction groups. The main one: a claim of no negative interval at cadence 0.5 is false, because four positive endpoints hid three crossings. (`research/platform/reviews/r7-k-j-review-2026-10-31/K_REPORT.md`.)
- **J.** A second bond-gated relaxation route to give a joint activity and net-work match. The physical pilot (105 evaluations) found no joint match; a boundary review found the local inverse needs a negative conductance. (`J_PHYSICAL_REVIEW.md`; `research/platform/reviews/joint-load-boundary-2026-10-31/REPORT.md`.)
- **J2.** A shared-intermediate two-step discharge on a new 100-state law: 122 evaluations, no joint match; histories correctly not scored. "This bounded result is not a global impossibility claim." (earlier record `current-position.md`, "J2 implemented and executed".)
- Commits `90baf70`, `a2859a5`, `f681c7d` (31 October 2026).

### 2.6 1 November 2026: Version C (V42C spatial investment)

- Scientific core: one small world where "organization and disorder must be developments of the same constituents under the same physical rules"; three comparisons C1 (invest versus leave available), C2 (AA versus competing AB construction), C3 (maintained source versus source off after 16) (`research/platform/specs/V42C_SCIENTIFIC_CORE_r1.md`; handoff "What this batch contains").
- Sol feasibility: a 2×3 ladder, 3,672 states; a finite pulse followed by a common irreducible law implies equal eventual rates, so the design targets finite profiles and offsets (`research/platform/reviews/v42c-feasibility-2026-11-01/ASSESSMENT.md` §§2–3).
- Prototype, physical extension, paid operations (7,344 states), Astra review accepted with three repairs (`research/platform/reviews/v42c-astra-review-2026-11-01/README.md`).
- Commit `68dc10e` published a static checkpoint with one of 18 profiles complete.
- **Result** (commit `3f98dad`): all 18 profiles complete. At T4096 the AA investment leads idle and AB in both source settings at all three cadences (for example +119.7 and +108.3 bits under maintained supply at cadence 0.25). Profiles contain reversals; after shutoff AA leads idle despite lower cumulative BB function. "No permanent rate, activity-independent or ethical-sufficiency claim follows." (`research/studies/V42C-spatial-investment/INTERPRETATION.md`; earlier record `current-position.md`, top.)

### 2.7 A note on the label "C"

Three unrelated series share the letter. C.1–C.17 are legacy test-bed models of v4.1 Appendix C. C1–C3 are the Version C comparisons. C1–C23 (with A and B rows) are rows of the v4.1 revision ledger.

---

## 3. Concept genealogy

**[Lushness](../web/concept/lushness.md).**
- v2: "the richness of persistent, differentiated, recursively generative value-capable continuation" (`a source file` §3); corrected the same day so that persistence and [generativity](../web/concept/compounding-generativity.md) are not scoring rules (`a source file` §3).
- 17 September: log-determinant candidate with an unresolved [valuer](../web/concept/valuer.md) weight (`drive/source-447cbb75da9198e3debe.docx`).
- v2.5: a structured profile, "the effective extent and organization of consequential possibility" (`drive/source-daa0214f4c4590d8403d.txt`).
- v3 and v3.1: "the proposed richness of value-capable possibility", a candidate comparison whose name must be earned "through its relation to valuation, not through its size" (`drive/source-6b008f93e83161bc654d.md`).
- v3.2: "the proposed extent of that recursive structure", presented as an access atlas; in the notes, normalized branch volume and a tally (`drive/source-47ec822e6e921895384f.txt`).
- v4: exponentiated Shannon entropy of complete future histories, "an effective number of futures"; identified with the Hill number of order one and with perplexity (`drive/source-7623a55fcd172efb9232.md` §4.1).
- v4.1: L = 2^ℓ, ℓ the entropy of resolved histories "at a declared resolution and horizon"; explicitly "not value itself"; selected by a composition rule (`a source file` §4, step 12).
- This repo: "the effective number of complete continuation histories under the declared conditioning"; in the classical adapter its logarithm is sampled history entropy (earlier record `current-position.md`, "Working commitments").

**[Omega](../web/concept/omega.md).** v2: a completed reality encountered from within (`a source file`). v4: the whole that every orientation describes (`drive/source-82c9615be46a836e2b06.md` §14.2). v4.1: "everything that can follow from each present under the native law", equated with the futures field (`FOUNDATIONS_r4.md` §4). Repo: "the weighted physical continuation structure from admissible presents" (earlier record `current-position.md`).

**Frames and presents.** v2.5: "Perspective", a situated physical structure (`drive/source-9b59ece32e212852f5ba.txt` §4). v3.1 research addenda of 28 September introduce "present frames" (titles in INDEX; not read). Towards v3.2: a frame is "a set of physical registers taken together as a vantage point"; "any subsystem is a frame" (`drive/source-cb424ed7e0ce0aff7865.docx`, glossary). v4 draft: "A physical frame is a present section with its physical state" (`drive/source-3e27a55611c8cd4fda1e.txt`, chapter 00). v4.1 foundations r4: a frame "specifies an admissible present section"; the present is the sufficient specification on it; a frame is not "a thing, an observer, or a valuer" (`FOUNDATIONS_r4.md` §4). The repo instructs that frames "are not simply organisms or compartments" (AGENTS, "Meaning and evidence"). This reverses the v3.2 reading.

**[Thermal baseline](../web/concept/thermal-baseline.md), gas.** Towards v3.2 rulings: "Gas may win in some comparisons"; "Gas is not the thing to beat" (`drive/source-b0b300b1e0fa801a3a48.docx`). Ledger r9: "Randomness counts, and gas is counted"; defend a "sustained rate increment", not a margin (`drive/source-41d3e9e37c110897e5fc.md`, "Standing rulings applied"). v4.1 chapter 3: "The thermal baseline is taken on" (`a source file`, line 491). Ruling 38 removed claims that organization "outrun[s] the thermal background" (`a source file`, r18 drafting note). Foundations lists "the thermal baseline in general" as an open obligation (§11). In the repo no resolved gas comparator exists; Version C calls its lattice "not dilute gas".

**Offsets versus rates.** Formal source: Definition A.3.1 and the offset theorem A.3.5, under which presents settling into one closed class of a finite law differ by "a lasting offset and never a faster rate" (`a source file` §A.3). The ledger's r9 retrospective used this to reclassify a "missing" same-law rate advantage. The repo applies it throughout: same-law preparations give offsets, mechanism contrasts can differ in rate, and the profile is primary: "A stationary calculation does not replace a finite query" (earlier record `current-position.md`). Version C deliberately targets "finite profiles/offsets, not rate splits" (`research/ROADMAP.md`).

**Generativity.** v2: motivating hypothesis. v3.1: processes that "establish, maintain, and transform the conditions for further processes"; "to be extracted rather than rewarded" (`drive/source-42e2a0d6f694fc85b0b4.md`). v4.1: in named model contrasts some organizations raise the rate at which futures open "relative to a stated comparator" (`FOUNDATIONS_r4.md` step 16). Repo: no generativity bonus anywhere; by 1 November the manuscript is asked to drop passages requiring organization "to win universally, forever or on rate" (Opus handoff, "Redraft guidance").

**Access.** v3.1/v3.2: "conditional access" and "recursive physical [access geometry](../web/concept/geometry-of-access.md)". v4.1: "Access is in the law, never a multiplier" (`FOUNDATIONS_r4.md` step 12). Repo: access is tested as a mechanism (R1); the available-work audit "does not define lushness" (`research/ROADMAP.md`).

**Compounding.** v4.1: log lushness adds along a history (step 13). Ruling of 15 October: compounding "is established by our existence" (ledger r9). Repo: R2's sequence witness was downgraded; E1 measures connected depth-3 ancestry but not persistence of it; Version C lists "robust three-generation compounding" as not established.

**The three claims.** Representation, ranking and interpretation appear as a triple in the Opus handoff of 1 November 2026 ("Redraft guidance"). **Inference:** the triple sharpens the earlier "object, magnitude, thesis" separation (`FOUNDATIONS_r4.md` §5) and the v3.1 "three achievements" (carrier, comparison, justification).

**Activity/work-matched controls.** Raised as a limit in R1 (§4) and E1; made a request on 26 October (`REQUEST_STATUS.md`, item 4: "a matched control tests attribution… it does not license stripping the nuisance term out of the objective"); pursued through the rotor, bank-load, R1-M, J and J2; still open at the last commit.

---

## 4. Standing methodological rules and rulings

From earlier record `current-position.md` ("Working commitments") and AGENTS ("Meaning and evidence") unless noted:

1. "All represented physical randomness counts, including thermal and control activity." No randomness is subtracted.
2. No organizational, survival, [generativity](../web/concept/compounding-generativity.md), fair-share or suffering reward enters the score; access and generativity "act through the native law".
3. "Rule A is not a primary filter." (Rule A, "durable records only", was struck as a standing ruling on 15 October 2026: ledger r9.)
4. Field first: a chooser and its options are processes within the field.
5. Scope is the whole modeled field; omitted baths and sources "do not automatically cancel".
6. Three comparison kinds stay distinct: preparations, mechanism contrasts, implemented options.
7. Four things stay distinct: numerical accuracy, physical faithfulness, formal proof, ethical correspondence.
8. "Missed guesses are not automatic theory failures"; adverse observations are preserved. Origin: the author's ruling of 15 October 2026 (ledger r9, "Research stance").
9. **Evidence-quality axes** replace single tiers: numerical confidence, resolution coverage, physical faithfulness (later "physical adequacy"), claim relevance (S3 INTERACTION AND HARM ADDENDUM r1; `V42C…/INTERPRETATION.md`, "Evidence quality and audit").
10. Physical qualification precedes history scoring; an unqualified control is not scored (J2 gate).
11. "Freeze inputs, not desired winners"; no tuning on [lushness](../web/concept/lushness.md) (`v42b-run-requests-2026-10-30/ASSESSMENT.md`).
12. Authority: the author's latest clarification governs meaning; proofs and executable evidence govern results.
13. Source handling: imported bytes unchanged; "Do not auto-promote the highest revision number" (earlier record `repository-plan.md`).
14. **Publication rule:** nothing is committed, pushed or uploaded without the author's scope; one authorization is not recurring. "A specification is not an instruction to run it."
15. **Stopping rule (1 November 2026):** the Version C batch is the final planned experimental package for Book One; an inconvenient valid result "does not automatically warrant another fixture to secure a win" (Opus handoff, "Agreed stopping rule").
16. Privacy: attribution is S. Poole; neutral roles elsewhere (earlier record `privacy.md`).

---

## 5. Open questions and next steps at the last commit (1 November 2026)

**Stated next step:** "Finish manuscript alignment with the actual results; no additional campaign is needed for the agreed scope" (`research/ROADMAP.md`, top). Canonical manuscripts were unchanged at that point (earlier record `current-position.md`, top).

**Open, per the Version C interpretation ("What is established and what remains open"):** activity-independent advantage; dilute-gas superiority; robust three-generation compounding; independent irreversible maintenance; closure of the exterior command; sufficiency of [lushness](../web/concept/lushness.md) for ethical judgments.

**Open, from earlier checkpoints:**
- a jointly activity- and net-work-matched, net-consuming control (J2 found none);
- donor signs at later horizons (E1, S3);
- formal T on S4b, not computed (`REQUEST_STATUS.md`);
- irreversible damage, spatial transport, populations, niches, embodied controllers (`research/ROADMAP.md`, "Scientific progression");
- conformance to Appendix A beyond r19 (`formal/README.md`);
- the eleven K corrections and 31 reconciliation edits, proposed but not applied;
- foundations' open obligations: frame invariance, a global present, physical decomposition, the [thermal baseline](../web/concept/thermal-baseline.md) in general, the compression boundary, faithful cadence, infinite fields (`FOUNDATIONS_r4.md` §11).

`research/claims.json` is dated 25 October 2026 and lists only L001–L005, the platform status and R1, R2 and E1; it was last changed in commit `3c8eca1`. It does not cover S3 or later work.

---

## 6. Collaborators and roles as the documents describe them

- **The author (S. Poole).** Originates the programme, supplies intended definitions and corrections, makes rulings, and authorizes each run and each publication, often by one-word instructions ("Proceed", "Push") quoted in earlier record `current-position.md`. "Decisions remain with the author" (`ARCHITECTURE_VISION_SPEC_r3.md`, head).
- **Codex.** Maintains the code repository and reproduced counts independently in the v3.2 period (`drive/source-cb424ed7e0ce0aff7865.docx`, "Who did the work"); assembled the 9 October v4 draft; reviewed the central-wager batches (ledger r9). **Inference:** Codex is the agent that built and ran this repository: the branch is named `codex/…`, the run requests are addressed to Codex, and AGENTS is its instruction file.
- **Claude / Opus.** Wrote the "Towards v3.2" notes and ran most of the small model worlds then; drafted the v4 edition; in this repo appears as the manuscript drafter and reviewer ("Opus's review is advisory"; "forwarded Opus list"; "Claude Code's Evidence requests r1"), and as recipient of the Version C redraft handoff. Commits on the two older branches carry a Claude Opus co-author line.
- **Astra.** Reviewer and scoper: guidance for v3.1 (27 September); reviews of v4, of foundations and of outline r23; the 25 October ecology scoping pass; the Version C review of 1 November.
- **Sol.** Reviewer and intended implementer: assessments of 13–14 October in the ledger; "intended implementation lead: Sol 6.1" for the platform; the Version C feasibility handoff.
- **Grok.** Contributed proposals assessed in the v3.2 period only (`drive/source-cb424ed7e0ce0aff7865.docx`).

The documents state a rule about these roles: "Agreement among assistants is not independent evidence" (`drive/source-82c9615be46a836e2b06.md` §14.4).

---

## 7. The two older branches

`origin/ccr-c0429c96-3myr42` and `origin/ccr-b0f35e40-5xj6c6` have identical trees (811 files); the second adds one commit of 2 November 2026 (`e13cd1a`) that joins the remote initial commit. Both stop at the E1-era platform of 25 October 2026 and carry the pre-sanitization history (`e2da4f1`, `43167a8`, `55db381`), with Drive files named by original identifiers.

What they hold that the main branch does not: v4.1 manuscript work of 25 October 2026 by a Claude Opus session, namely chapters 23 (Choosing inside the structure, r4), 24 (The gradient, r2), 25 (Controllers that reshape the field, r4) and 26 (Alignment, r2), outline r31, two chapter 26 proposals, superseded drafts under `archive/working-drafts/2026-10-25/`, and an imported `a source file` (outline r30, architecture r2, E1/R2 results). Commit `21a44b7` records the removal of "consequence flux" from chapter 25.

**Inference:** the commit hashes cited in main-branch documents (`e2da4f1`, `43167a8`, `55db381`, `b13ded3`, `89595bf`) do not exist on the main branch because its history was rewritten during the 26 October sanitization; the first three survive on these branches. One commit subject on these branches contains the author's personal name; it is not reproduced here.

---

## Not covered

- The contents of `archive/drive` beyond start-here, orientation, provenance and [lushness](../web/concept/lushness.md) chapters: in particular v1 volumes, the v2.5 notes, the v3.1 research addenda of 28 September, the v4 adversarial pre-registrations and domination notes, the six formal audit notes, and all deprecated revisions (about 350 of 377 files unread).
- Alpha-Omega theory v6 (6 Aug 2026) and the two raw chat logs in the archive.
- `a source file` chapters other than Foundations r4, outline heads, and targeted passages of the Overview, chapters 3, 4 and 12, and Appendix A §A.3. Appendices C and D were not read.
- `a source file` reports and `a source file` and `04` (only headers and the summary table in `06` were read).
- Engineering reports were read mainly through their summaries in earlier record `current-position.md`; only the resource-load, repository-preparation and M0–M2 decision files were opened directly. `NEXT_EVIDENCE_SPRINT.md`, the six model cards and most `research/platform/specs/` files were not read in full.
- JSON data, results, code under `src/`, `scripts/`, `tests/`, and `runs/`.
- The contents of the manuscript chapters on the two older branches (file lists and commit messages only).
- Anything about the private v4.2, v4.2b and Version C manuscripts beyond what repo documents quote.
- Whether the Drive timestamps equal authoring dates.
