# Gradient Ethics and the rise and dial-back of the cosmology

[Wiki index](../README.md) · [Live page](https://omegacosmology.fyi/lineage/06-gradient-ethics-and-cosmology.html)

Draft for [Omega Nexus](../index.md), written 2026-12-05. Two threads traced from primary documents: (A) the progenitor drafts and [Gradient Ethics](../web/concept/gradient-ethics.md); (B) the scope of the cosmology manuscript from v2 to v4.3.

**Conventions.** "The author" is the project's originator; official attribution is "S. Poole". Lines marked **[inference]** are the historian's reading, not a statement in a source. Chapter classifications (metaethics, physics, cosmology, theology) are the historian's throughout. Quotes are short and verbatim. Dates are from document text unless marked "commit" or "inferred".

**Source abbreviations.**

- **OMEGA-master**: repository `omega`, checked-out `master`.
- **OMEGA-occ**: the same repo, branch `origin/codex/operational-continuation-comparison`, under earlier record `cosmology`.
- **OC**: repository `omegacosmology`, working branch `codex/repository-preparation`.
- **V43**: working manuscript 4.3.
- **NEXUS-origins**: early papers.

**How the reading was done.** Thread A was read directly. The six PDFs could not be opened page by page (the PDF page renderer is not installed), so their text was extracted with `pdftotext`; page numbers below are the PDFs' own printed page numbers. Most of Thread B was read by a delegated reader whose notes were then spot-checked against the files (about a dozen quotations re-verified); see "Not covered".

---

## 1. The progenitor papers, in order, and what each handed on

Six PDFs sit in OMEGA-master earlier record `progenitor_drafts`. They were added on 2026-05-11 and moved into the archive folder on 2026-06-10 (commit dates). The folder README calls them "early theoretical work and drafts only" but also "still the broad theory-side source for the project". A positioning note of 2026-05-17 (commit date), earlier record `progenitor_stack_as_pipeline.md`, arranges them as a pipeline and says they "should not be treated as merely interesting history".

None of the six PDFs contains the words "[Omega](../web/concept/omega.md)" or "[lushness](../web/concept/lushness.md)" (text search of all six). The connection to Omega is made by the README and the pipeline note, not by the papers themselves.

### 1.1 ECHO: "The Thermodynamic Price of Information" (7 December 2025)

File `echo_rosetta_version.pdf`, 15 pages, marked "Preprint. Not peer reviewed."

- **Claim.** Reliably maintained information has a thermodynamic cost. The "Price-per-Bit Theorem" (§4.2, Theorem 1, with a derivation "sketch" in §4.3) bounds dissipation from below by an architecture-dependent multiple of the Landauer cost, and so caps the sustainable information rate for a fixed dissipation budget (§4.4).
- **Use.** The same ceiling is applied to [Integrated Information Theory](../web/outside/iit.md), the [Free Energy Principle](../web/outside/friston.md) and Assembly Theory (§5). The paper calls itself a "constraint-level Rosetta stone" (abstract) and does not unify the three theories.
- **Self-limits.** The inefficiency parameter is not derived; no optimization principle is assumed; ECHO "does not address normative questions" (§8).
- **Handed on.** A feasibility ceiling and the overhead parameter, both reused by [TELOS](../web/concept/echo-telos-agape.md).

### 1.2 TELOS: "Thermodynamic Emergence Of Localized Observer Systems" (9 December 2025)

File `telos_2_0_draft.pdf`, 16 pages.

- **Claim.** Within ECHO's ceilings, a "persistence functional" combining viability, coherence and [empowerment](../web/outside/empowerment.md) minus overhead-scaled dissipation (§4.1) scores which policies and architectures can last. The abstract claims that value is "strictly localized" to self-modelling bounded observers, that sustained deception is unstable, and that architectures with superlinear coordination overhead are metastable.
- **Normativity.** "Conditional normativity" (§1.5): TELOS "makes no attempt to derive value from physics"; it constrains which strategies stay viable "given that something is valued at all".
- **State of the draft.** Sections 2, 3, 6, 7 and 10 to 13 are headings with no body text in this file, including the "Structural Theorems" (§6) and the conclusion (§13). The theorems the abstract announces are therefore not present in the archived copy. **[inference]** The archived TELOS is an incomplete draft.
- **Handed on.** ECHO is named as "the companion framework"; "Where ECHO is a theory of limits, TELOS is a theory of regimes" (§1.2). The conditional form of normativity, the empowerment term and the fragility of centralized control all reappear in the January paper.

### 1.3 Gradient Ethics: "Value Preservation Under Uncertainty" (5 January 2026)

File `gradient_ethics.pdf`, 25 pages. Read in full; treated in item 2. The phrase "[Gradient Ethics](../web/concept/gradient-ethics.md)" does not occur in the paper; the name comes from the file name and later documents. It does not cite ECHO or TELOS (its reference list is empty in this copy).

### 1.4 "Robust Agency via Constrained Reachability" (26 March 2026)

File intelligent agency under computational irreducibility, 13 pages, "Pre-print draft".

- **Claim.** A control law for agents under irreversibility, uncertainty and adversarial information: baseline [reachability](../web/concept/reachability.md) maximization is amended by reversibility weighting, a variance penalty, epistemic grounding and adaptive trust (§1.1, §4). Each term is introduced to remove one failure mode shown in "minimal environments" (§5 to §6).
- **Self-limits.** Results hold only in those minimal environments; trust and grounding are heuristic and not shown to converge (§7.4 to §7.5). Appendices A to C are headings only.
- **Handed on.** An operational version of the January paper's "avoid irreversible loss of reachability". The pipeline note calls it "the direct predecessor of the validation metrics".

### 1.5 "Dynamics, Coherence, and Value" v5.1 (5 May 2026)

File `gradient_field_theory_of_value_v51.pdf`, 33 pages, "early draft".

- **Claim.** Value-relevant structure exists where action-relevant distinctions persist and are recoverable. A coherence functional (propagation times [recoverability](../web/concept/recoverability.md) times one minus fragility, Definition 4.9) is positive exactly in that case, and Definition 9.1 identifies value-relevant structure with a positive value of it.
- **Results.** Four "theorems" derive connectivity, redundancy, distributed control and hierarchy as necessary conditions (§5.2 to §5.5). Proposition 7.4, with a "proof sketch", says concentrating shaping capacity raises fragility; §7.9 describes a "Singleton Failure Mode".
- **Self-limits.** Multi-scale claims are "heuristic rather than formally derived" (§13.2); the functional is "generally not directly computable" (§13.6); the framework does not establish "why agents ought to preserve" coherence (§13.9).
- **Handed on.** The pipeline note calls it "the structural middle layer" and "one of the closest theoretical ancestors of the current task-space framing". It reuses the January paper's "agentic field" and "branch points" (§9.3, §11.4).

### 1.6 "A Thermodynamic Theory of Scalable AI Systems" (undated)

File `scaling_paper_v2.pdf`, 22 pages, "Anonymous Authors", no date in the text.

- **Claim.** A system is scalable only if its architectural coordination exponent does not exceed its resource exponent; otherwise it meets a finite viability ceiling (§2.5, §3). Applied to dense attention, sparse and mixture-of-experts architectures and distributed training (§4).
- **Place in the lineage.** It is listed in the README but has no layer in the pipeline note. **[inference]** Its overhead-exponent argument matches TELOS's "overhead cascade" theme, so it probably belongs to the December 2025 group; the documents do not say so.

### 1.7 The intended relationships

The pipeline note gives a reading order that is not the order of writing: ECHO, TELOS, Gradient Field Theory, Gradient Ethics, Constrained Reachability, then "Omega / [Constructor Theory](../web/outside/constructor-theory.md) / VAL0-CT". Its summary of what each supplies: feasibility ceiling; persistence and localized value gradients; structural requirements for a coherent value-bearing substrate; "conditional normativity from preserving future reachability under uncertainty"; an operational control law; and an empirical programme.

By date, the papers run ECHO, TELOS, Gradient Ethics, Constrained Reachability, Gradient Field Theory. **[inference]** The note places the May 2026 paper before the January 2026 one because it reads the stack by logical layer, not by chronology.

The note also lists bridges it regards as open: "TELOS derivation of the persistence functional", "Cinfo-to-Omega formal mapping", "lushness operationalization", "scale consistency", "multifield Omega". It states: "The progenitor stack does not prove Omega."

---

## 2. Gradient Ethics: original statement and later restatements

### 2.1 The January 2026 paper

Source: OMEGA-master `docs/theory_archive/progenitoran unpublished draft.

**Framing.** An AI-alignment paper. It asks "what constraints must hold for any system that persists as an agent under uncertainty" (§1) and disclaims being a moral theory or an algorithm. Definitions are "semi-formal" (§1.4).

**Core definitions.**

- *Gradients and filters* (§2.1): persistent structure arises where some configurations resist dissolution along a gradient. This is the source of the name.
- *[Valuer](../web/concept/valuer.md)* (§3.1): "a coherent, bounded physical system that persists over time" whose interactions help maintain that persistence. Defined functionally, without preferences or consciousness.
- *Agency* (§3.2 to §3.5): graded; a "first phase transition" at active inference; measured by [empowerment](../web/outside/empowerment.md); "fractal and nested" across scales.
- *Boundaries* (§4): [Markov blankets](../web/outside/friston.md), "observer-relative but non-arbitrary", redrawable for collectives.
- *Value* (§5.1): "the preservation and expansion of the probability-weighted measure" over a system's reachable futures, subject to its continued coherence. Non-scalar, a partial order, not computable (§5.2, §5.6).
- *Agentic field* (§7.2): a descriptive construct for how agents alter one another's reachable futures.

**Core results** (all argued in prose; the paper contains no numbered theorems or proofs).

- *Irreversibility asymmetry* (§6.3): actions risking irreversible loss of [reachability](../web/concept/reachability.md) are "structurally disfavored, regardless of potential reversible benefits"; even small probabilities "dominate" (§6.1).
- *Conditional normativity* (§6.4): a hypothetical imperative for systems that persist as agents; no categorical ought.
- *Norms as heuristics* (§8): rights, justice, trust and honesty are constraints on dangerous classes of action; deception is "near-universally value-negative".
- *Distributed agency* (§9): preserving multiple centres of agency is "a robustness requirement"; for a dominant agent it is "instrumentally necessary"; "[singleton futures](../web/claim/singleton-futures-are-fragile.md) are structurally fragile"; unilateral control is "structurally unstable" (§9.3 to §9.5).
- *Branch points* (§10): a "second phase transition" when an agent can reliably create irreversible branch points; protections strengthen near it.
- *Corrigibility* (§11.2, §13.4): "a structural requirement".

**Stated limits** (§12): no utility function, no decision procedure, no aggregation rule, no categorical obligation; open problems include aggregation, hard conflicts, measurement and boundary definition.

**Relation to [lushness](../web/concept/lushness.md) and [Omega](../web/concept/omega.md).** Neither term appears. The nearest idea is §5.3: effective reachability "increases with the diversity of accessible trajectories". **[inference]** This is the seed of what later documents call lushness.

### 2.2 Cosmology v2 (15 September 2026)

Source: OMEGA-occ `v2/03_GRADIENT_FILTER_AND_AGENCY.md` and `v2/05_GRADIENT_ETHICS_DECISION_AND_POWER.md`.

- **Kept.** Gradient and filter (03 §1); "[value requires valuers](../web/claim/value-requires-valuers.md)" (05 §1); irreversibility as central (05 §3); rights and virtues as durable policies (05 §4); a positive offer to AI development (05 §8).
- **Weakened.** The normative step is now an explicit "proposed moral commitment" that the facts "do not entail"; Hume is cited (05 §1). The "first phase transition" becomes a "proposed qualitative change", since a literal transition would need parameters that "have not been supplied" (03 §4). Irreversibility "gives consequence persistence, not moral sign" (05 §3). Rights are "a family of rights arguments, not a deduction of a complete rights code" (05 §4).
- **Plurality.** "There is no theorem that plurality has more effective power simply because it is plural." Singleton fragility is "one regime in a larger phase space" (05 §7). The target is "a phase diagram of regimes, not a universal assurance that the generous policy wins" (03 §7).
- **Added.** "[Deformers](../web/concept/deformer.md)" (03 §3), Ashby's [requisite variety](../web/outside/ashby.md) (03 §6), viability before optimization (05 §5), and a staged "[Omega Decision Theory](../web/concept/omega-decision-theory.md)" (05 §6).
- **Lushness and Omega.** Lushness "names the richness of persistent, differentiated, recursively generative value-capable continuation" (`v2/04_VALUERS_FUTURES_AND_LUSHNESS.md` §3), with no adequate definition adopted. A viability calculation "cannot certify that the chosen register exhausts valuerhood or lushness" (05 §5). On the cosmology: it "is not a prerequisite for that argument" (05 §9), and [Gradient Ethics](../web/concept/gradient-ethics.md) "can be assessed without accepting" the habitation conjecture or the theology (`v2/00_ORIENTATION.md`, "Commitments and evidential status").

### 2.3 The September reconstruction (15 September 2026)

Source: OC `a source file`, titled "Gradient Ethics v2 — foundation draft", status "first reconstruction of the core argument", "AI-assisted reconstruction". OC `a source file` lists it (20,787 bytes, with hash, mode "unchanged"). It entered OC in the commit of 2026-10-24.

This is the most explicit record of what changed, because §10 is a table of "Changes to the earlier argument". In summary:

| January formulation | September position (§10) |
| --- | --- |
| Value is probability-weighted reachability | Continuation is a substrate for possible valuation; "lushness remains unidentified" |
| Small probabilities of irreversible loss dominate | Trade-off claims need stakes, probabilities, horizons and alternatives |
| Distributed agency is necessary for every dominant agent | "no universal necessity is established" |
| Rights follow as unavoidable constraints | Rights-like practices are "hypotheses about productive constraints" |
| Quantum or block structure adds moral authority | It constrains the semantics; ethical commitments stay explicit |

- **Retracted in terms.** "The old draft's claim that preserving distributed agency is instrumentally necessary for every sufficiently powerful agent is withdrawn from this reconstruction" (§8). "No theorem currently makes every singleton fragile or every plurality robust" (§8). The source list says the January paper's "stronger value-identification and singleton-necessity claims are not inherited as established results".
- **Added.** A finite quantum construction as the process semantics (§4), and one small proved statement: states that are equivalent under a quotient retaining the violation effects license the same policies (§6, equations 2 to 3). The draft calls this "an elementary bridge", "not a new derivation of rights".
- **Lushness and Omega.** "No lushness ordering is adopted in this draft" (§1). "The cosmology is a compatible interpretation"; the finite arguments "can stand under multiple ontologies"; theology "should remain a modest apophatic commentary" (§11).
- **Not yet available** (§12): a definition of valuerhood, a value-space, a lushness quantity, a map of rights-supporting regimes, a demonstrated alignment advantage.

### 2.4 Cosmology v3.2 (3 October 2026)

Source: OMEGA-occ `v3.2/07_GRADIENT_ETHICS.md`.

- **Commitment.** One sentence, tagged "[proposed]": "The possibility of value warrants consideration in action." It "does not follow from the physics". An "orthogonal controller need not accept it" ("Where the ethical commitment enters").
- **Lushness.** Now "the leading proposal for characterizing value-capable possibility". That lushness can "adjudicate" choices is "a research hypothesis layered on the commitment, not a consequence of it".
- **Irreversibility.** Softened further: it "does not let every small probability dominate" ("Uncertainty, irreversibility, and delay"). This reverses the January §6.1 wording directly.
- **Plurality.** "Singleton fragility is a contingent possibility, not a law" ("Power, plurality, and integration").
- **Rights.** A table of six protections, each tied to a vulnerability, tagged "[proposed]".
- **New.** A "sacrifice and the licensing question" section (sacrifice licensed only "where lushness is solved", with a strong and a graded reading, tagged conjecture); "hard cases"; and an "unrestricted lushness branch" that tests maximizing a lushness candidate without separate ethical protections.
- **Omega.** The "complete consequential object is the reference"; treating a proxy as the target is "the [Goodhart](../web/outside/goodharts-law.md) failure" ("The global object and bounded judgment").

### 2.5 Cosmology v4 (10 October 2026)

Source: OMEGA-occ `v4/04_GRADIENT_ETHICS.md`.

- **Two commitments.** "Value requires valuers" and "Normativity is conditional" ("Value and its conditions"). The January paper's conditional normativity returns as a named premise.
- **Valuer.** Widened: the inquiry "admits every consequential process as a potential valuer", without granting equal standing.
- **Lushness.** "Lushness is the programme's proxy for this substrate"; the "flowerbed intuition" ("Fertile substrate under uncertainty"). It "remains the intended arbitrator" (last section), while any current estimator stays distinct from the intended comparison.
- **Plurality.** No fragility claim at all. A plurality's defensive advantage "depends on coordination, timing, resources"; an engineered system that reproduced a plurality's continuation and added more "would deserve consideration". New terms: "[excision](../web/concept/excision.md)" and "[terminal solitude](../web/concept/terminal-solitude.md)" ("Cooperation, plurality and power").
- **Omega and Alpha-Omega.** The physical programme can clarify the conditions of value "independently of the [Alpha](../web/concept/alpha-and-logos.md)–Omega cosmological interpretation" (04, first section); "Gradient Ethics does not depend on Alpha–Omega" (`v4/07_ALPHA_OMEGA_INTERPRETATION.md`, opening).

### 2.6 After v4

- Standing ruling [46]: Gradient Ethics is "a moniker for the ethics" (V43 Standing rulings §2).
- The v4.3 position statement records, for 12 November 2026, that plurality "is probably better than the monoculture", "a strong expectation and not a theorem, in line with the Gradient Ethics v2 reconstruction" (V43 v4.3 Position statement (r5) §2c).
- "The weak form of lushness is all gradient ethics needs" (author's statement quoted in V43 v4.3 Handoff (12 Nov 2026) §7).

**Answer on plurality versus singleton.** In January 2026 it is asserted as a structural necessity, argued in prose. In May 2026 (Gradient Field Theory) it is a proposition with a proof sketch. From 15 September 2026 onward every version states that there is no such theorem, and the reconstruction withdraws the claim. By November it is an expectation.

---

## 3. What a second book built on Gradient Ethics would inherit

This item is the historian's synthesis of item 2; each line points back to its source.

### Stable core (present in every version from January to v4)

- Value depends on [valuers](../web/concept/valuer.md), identified functionally (January §3.1; v2 05 §1; v3.2 07; v4 04).
- Normative force is conditional, not categorical (January §6.4; v4 04 "Normativity is conditional").
- Action is judged by what it does to the conditions of later valuation, with irreversible [foreclosure](../web/concept/narrowing-and-foreclosure.md) the central concern (January §6; reconstruction §5; v3.2 07).
- Rights, justice, honesty and virtues are read as protective policies under bounded knowledge (January §8; v4 04 table).
- Agency is graded and nested; boundaries are functional (January §3 to §4).
- Constraint before optimization, and the proxy warning (January §6.5 and §12.3; v2 05 §5; v3.2 07 on [Goodhart](../web/outside/goodharts-law.md)).
- The ethics stands without the cosmology (v2 05 §9; reconstruction §11; v4 07 opening).

### Marked unproven or open

- The inclusive commitment itself is adopted, not derived (v2 05 §1; v3.2 07 "[proposed]").
- A definition of valuerhood, and any [lushness](../web/concept/lushness.md) quantity or ordering (reconstruction §12).
- Whether lushness can adjudicate choices (v3.2 07, "research hypothesis").
- Aggregation, hard conflicts, sacrifice, the place of suffering and experience (January §12.2; v3.2 07 "Hard cases"; v4 04 last section).
- Which regimes support rights-like practices; "No numerical phase diagram" exists (reconstruction §7).
- Any competitive advantage for AI systems that preserve correction (v2 05 §8; reconstruction §9).
- The "second transition" (branch-point agency): ruling [49] lists it only as a "candidate".

### Retracted by later versions

- Value identified with probability-weighted [reachability](../web/concept/reachability.md) (reconstruction §10).
- Small probabilities of irreversible loss dominating everything (reconstruction §10; v3.2 07).
- Singleton fragility and the necessity of distributed agency for any dominant agent (reconstruction §8).
- Rights as unavoidable consequences of persistent agency (reconstruction §10).
- "Phase transition" as a literal claim (v2 03 §4).
- **[inference]** Corrigibility as a "structural requirement" is not restated in v2, v3.2 or v4 chapter texts read here; it survives only as "preserving correction".

### What the later plan assigns to the book

The 27 October 2026 style sheet gives the scope of "[Gradient Ethics](../web/concept/gradient-ethics.md) (working name Book Two)": "how a participant acts without the whole view", covering decision rules, protection margins, legitimacy, character, rights, deference and correction, "and most of alignment" (V43 97311478-V42 STYLE SHEET r2 §0). The v4.3 handoff tells a successor to read "the January 2026 paper and the September reconstruction" to see how Book One connects to the next volume (V43 v4.3 Handoff (12 Nov 2026) §7).

---

## 4. Scope of each cosmology version

| Version | Date | Chapters | Balance (historian's classification) |
| --- | --- | --- | --- |
| v2 | 15 Sep 2026 | 00 Orientation; 01 Reality, Completion, and Perspective; 02 Awareness, Identity, and Experienced Time; 03 Gradient, Filter, and Agency; 04 [Valuers](../web/concept/valuer.md), Futures, and [Lushness](../web/concept/lushness.md); 05 [Gradient Ethics](../web/concept/gradient-ethics.md), Decision, and Power; 06 Theology and Divine Completion; 07 Formal Appendices; 08 Glossary and Claim Ledger; 09 References and Provenance | Cosmology 01 to 02; ethics 03 to 05; theology 06; formal 07 |
| v3.1 / v3.2 | "September 2026" (Drive, last modified 27 Sep) / 3 Oct 2026 | 00 Orientation; 01 Physical object and frames; 02 Continuation and composition; 03 Generative organization; 04 Lushness; 05 Identity, persistence, recovery; 06 Agency, valuers, ecologies; 07 Gradient Ethics; 08 [Omega Decision Theory](../web/concept/omega-decision-theory.md); 09 Awareness and time; 10 Alpha-Omega; 11 Worked examples; 12 Formal core; 13 to 16 glossary, claims, references, provenance | Physics and formal 01 to 05, 11 to 12; ethics 06 to 08; cosmology 09; cosmology and theology 10 |
| v4 | 10 Oct 2026 | 00 Orientation; 01 Physical possibility; 02 Organization and [generativity](../web/concept/compounding-generativity.md); 03 Lushness and quantum breadth; 04 Gradient Ethics; 05 Individuals and consciousness; 06 [Omega](../web/concept/omega.md) Decision Theory; 07 Alpha-Omega interpretation; 08 Research and evidence; 09 Formal core and glossary; 10 to 11 references, provenance | Physics 01 to 03, 08 to 09; ethics 04, 06; cosmology 05; cosmology and theology 07 |
| v4.1 | outlines 23 Oct 2026; snapshot 24 Oct | 33 chapters in nine parts (outline r22): I The problem; II The object and its measure; III From physics to value; IV Organization; V Loss; VI Many valuers; VII Acting without knowing; VIII The whole ([Alpha](../web/concept/alpha-and-logos.md), Logos and Omega; Quantum frames; Completion, choice and meaning); IX Deciding it | Metaethics I and III; physics and measure II; applied ethics IV to VI; decision and alignment VII; cosmology VIII; no theology |
| v4.2 | style sheet 27 Oct; "Version C" outline 1 Nov 2026 | Version C: 1 [Value requires valuers](../web/claim/value-requires-valuers.md); 2 Who counts?; 3 The [whole field](../web/concept/whole-field.md); 4 Omega; 5 Counting futures; 6 Futures through time; 7 The central thesis; 8 How the thesis could fail; 9 A small world; 10 On the structure of consequence | Metaethics 1 to 3, 7 to 8; physics and measure 4 to 6, 9; ethics 10; no cosmology or theology chapter |
| v4.3 | 10 to 12 Nov 2026 | 1 Value requires valuers; 2 Who counts?; 3 The whole field; 4 Omega; 5 Counting without [caring](../web/concept/caring.md); 6 Every horizon; 7 Above the baseline; 8 Life; 9 The central thesis; 10 Harm, suffering and deception; 11 Cooperation, power and justice; 12 Proof and falsification | Metaethics 1 to 3, 9, 12; physics and measure 4 to 7; empirical exemplar 8; ethics 10 to 11; no cosmology or theology chapter |

Sources and self-descriptions:

- **v2.** OMEGA-occ `v2/README.md` and `v2/00_ORIENTATION.md`: "first complete working edition"; the source edition is a Google Drive folder. The orientation says: "For the cosmology, read 01–02 and 06." A single commit on 2026-09-15. The branch `origin/codex/omega-v2-process-interface-transport-v0` has only earlier record `v2` under earlier record `cosmology`, with the same twelve files. OC `a source file` holds the same text with mechanical differences.
- **v3.1 / v3.2.** OMEGA-occ `v3.1-source/README.md` (retrieved from Drive 2026-10-03; "historical source"); `v3.2/README.md` and `v3.2/00_ORIENTATION.md`. Status tags: "Established", "Project result", "Proposed", "conjecture". Parts 09 to 10 "preserve the explicitly speculative discussion".
- **v4.** OMEGA-occ `v4/README.md`, `v4/publication.json` ("12 chapters; 23861 words"), `v4/REWRITE_CONTROL.md`. A physics-only extract, `v4/OMEGA_V4_PHYSICAL_PROGRAMME.md`, holds chapters 01 to 03, 08 and 09.
- **v4.1.** OC `a source file`, `MANIFEST.json` (status "incomplete rewrite"), `V41_OUTLINE_r22.md` (canonical) and `V41_OUTLINE_r25.md` (proposed, 32 chapters reordered). Planned length "About 160,000–200,000 words of main text".
- **v4.2.** V43 97311478-V42 STYLE SHEET r2 §0; V43 9023e1c3-V42C OUTLINE r6. The earlier twenty-chapter v4.2 outline is not in the folder.
- **v4.3.** V43 v4.3 Handoff (12 Nov 2026) §1 and §5; V43 v4.3 Outline (r9) §3. Title *The Value of What Follows*, "Book One of [Omega Cosmology](../series.md)"; body "about 29,000 words"; chapters 10 to 12 were unaccepted drafts at hand-off.

**[inference]** The widest planned manuscript was v4.1; the widest set of cosmological and theological claims was v2.

---

## 5. The cosmological and theological claims at the widest point

All of the following are from OMEGA-occ `v2/` unless noted. Status labels are the documents' own. No version read labels any of these a theorem.

- **One completed whole.** Reality is treated as a single completed, internally differentiated whole, with components as "internal differentiations" (`01_…` §1 to §2). Ledger label: "Preferred metaphysical architecture" (`08_…` §3).
- **Block plus Everett.** A "[block-Everett](../web/concept/block-everett.md) picture" is adopted "as working architecture" (`01_…` §2). Kept in v4 as "its working picture" (`v4/07`).
- **[Omega](../web/concept/omega.md) is not an end state.** It "need not be a final time, unique state, or attained maximum" (`04_…` §8).
- **[Alpha](../web/concept/alpha-and-logos.md).** "Alpha as an optional generalization" (`01_…` §7); it "is not required for the quantum realization, the persistence inquiry, or [Gradient Ethics](../web/concept/gradient-ethics.md)". In v3.2 an Alpha / Logos / Omega triad is tagged conjecture (`v3.2/10`).
- **Universal habitation.** "every admissible situated perspective is inhabited" (`02_…` §4); ledger: "Preferred conjecture". In v4: "Phenomenal habitation remains an additional hypothesis" (`v4/05`).
- **One awareness, many perspectives.** Awareness as "a divine property expressed through finite perspectives", called "theological speculation" (`06_…` §7). In v3.2 this appears as cosmopsychism "as the originator holds it", tagged conjecture (`v3.2/09`). In v4 it is "the proposed economical bridge" (`v4/00` ledger).
- **Experienced time.** Flow is accounted for structurally, without a moving awareness on a second timeline (`02_…` §5).
- **Identity.** A "soul invariant" is a placeholder: "No specific scalar, conserved quantity, or identity relation has been discovered" (`02_…` §7).
- **God or ultimate ground.** A symbol for "God-as-such or the ultimate ground named under apophatic restraint"; the notation "does not establish" that it is personal or conscious (`06_…` §2).
- **Divine attributes.** A table reconstructs eternity and marks knowledge, power and providence as needing "further bridges": "Containment is not cognition." (`06_…` §6).
- **Judgment, redemption, heaven, hell, communion.** Offered as structural "reconstructions"; heaven and hell are "images" (`06_…` §8 to §9).
- **Explicit disclaimers.** No "proof of quantum immortality" (`02_…` §8); no established "postmortem destinations, cosmic punishment" (`06_…` §9); participation "does not by itself answer the problem of evil" (`06_…` §7).
- **"Approaching a summa".** Stated as an ambition, "not a formal convergence theorem" (`06_…` §3).
- **Companion formal note.** OC `a source file` (15 Sep 2026) uses "The godly perspective" for completeness relative to a structure (§1) and marks the Planck-resolution idea "Open physical conjecture" (§15). Its proofs "have not been checked in a proof assistant".

**How these moved.** v3.1 and v3.2 compress theology into two sections of Part 10 and say of the awareness material: "The physical programme needs none of them" (`v3.2/09`, "The stance in brief"). v4 re-expands theology into chapter 07 on instruction: the preparation brief says "Restore the theological scope of v2 in a clearly identified part of v4" (`v4-preparation/FOUNDATION_REVIEW.md` §7). v4.1 has no theology: a search of its files for "theolog", "divine", "cosmopsych" and "apophatic" finds nothing.

---

## 6. When and why scope was cut back

### Sequence

1. **15 September 2026.** The [Gradient Ethics](../web/concept/gradient-ethics.md) reconstruction already says theology "should remain a modest apophatic commentary" and that it "does not pursue a summa" (OC `a source file` §11). **[inference]** Narrowing began on the same day v2 was issued.
2. **9 October 2026.** A dated correction by the author: "[Alpha](../web/concept/alpha-and-logos.md)–[Omega cosmology](../series.md) is an interpretive layer on top, not a premise of GE" (OMEGA-occ `v4-preparation/FOUNDATION_REVIEW.md`, header). No text was cut; theology was restored in one chapter.
3. **9 October 2026.** Two physics pivots (NEXUS-origins `pivots-2026-10-09/`). One drops the demand for a literal volume measure: "We had conflated three different levels of ambition" ([effective breadth](https://omegacosmology.fyi/concepts.html#effective-breadth) pivot 2026-10-09, "Reason for the pivot"). The other prefers local quantum field dynamics as foundation. Neither mentions theology or manuscript scope.
4. **About 20 to 23 October 2026.** In v4.1, "Alpha is quarantined"; "The aim is a smaller attack surface" (OC `a source file`, "Changes from r20"). The cosmology keeps a full part (VIII).
5. **27 October 2026.** A three-manuscript plan. The style sheet says: "Alpha, the adapter and the cosmology do not appear in Book One's text" and "Book One's foundations must stand without them"; Book One is "An existence proof, not the final theory" (V43 97311478-V42 STYLE SHEET r2 §0). Two conversation logs of the same date in NEXUS-origins `omega-early/Handoff files/` record the discussion; these were read by search only, and attributing their "User" turns to the author is an inference.
6. **1 November 2026.** Version C: ten chapters; each outline entry lists what leaves Book One and where it goes (V43 9023e1c3-V42C OUTLINE r6).
7. **10 to 12 November 2026.** v4.3: "The experimental arm moves to the physics volume" (V43 v4.3 Position statement (r5) §2). The author's aim: "Think of it as a narrative not a research paper" (V43 v4.3 Handoff (12 Nov 2026) §3).

### Recorded reasons

- A smaller "attack surface" (v4.1 outline r22; standing rulings §4).
- Existence proof over coverage (style sheet §0).
- A readable narrative for a first-time reader (HANDOFF §3).
- An earlier cosmopsychist starting point for the final chapter was set aside as "too unsupported to build on" (HANDOFF §6, "Chapter 12").

### What cosmology remains in v4.3, and its job

- **The object [Omega](../web/concept/omega.md)**: everything that can follow from every present, treated as one physical object (Position r5 §1). Job: the thing compared.
- **Physical branching**: "As far as physics can tell us, the branching is real" (V43 v4.3 Ch. 4: Omega (d6) §4.3), with no interpretation of quantum theory claimed. Job: the source of consequence.
- **Life as exemplar**: "Life is the existence proof" (Position r5 §2). Job: intuition.
- **The world-tree image** on a Go board (Position r5 §2a). Job: illustration.
- Left out by name: "Quantum foundations (Appendix)", "Theories of consciousness", "What experience is" (V43 v4.3 Outline (r9) §3).

### Does the argument work without the cosmology?

Every version says the ethics does not depend on it: v2 (00 ORIENTATION; 05 §9), the reconstruction (§11), v3.2 (09), v4 (07 opening), v4.1 r25 ("The argument of Parts I–VII does not depend on this part"), and the v4.2 style sheet. Two qualifications:

- These are statements of design and requirement ("must stand without them"), not demonstrations. The v4.3 handoff records that the central thesis is "not a theorem already supplied by that machinery" (HANDOFF §8).
- **[inference]** "Without the cosmology" means without Alpha, Logos, [block-Everett](../web/concept/block-everett.md), awareness and theology. No document claims the argument works without the physical possibility structure called Omega. The v4.1 Overview r19 still says of its foundations: "That is what makes it a cosmology and not one species' ethics" (OC `a source file`, TL;DR item 7).

---

## 7. What was deferred to later volumes

- **Series and title.** "*The Value of What Follows*, Book One of [Omega Cosmology](../series.md)" (V43 v4.3 Handoff (12 Nov 2026) §1).
- **Plan of 27 October 2026**: three manuscripts. Book One; "[Gradient Ethics](../web/concept/gradient-ethics.md) (working name Book Two)"; and "The View from Without", covering [Alpha](../web/concept/alpha-and-logos.md), the cosmology, the quantum realization, interpretations of physics and consciousness (style sheet §0). Deferred material is to be called "a problem for a subsequent work", never "open".
- **Plan as of 12 November 2026**: "Later volumes: *Gradient Ethics* (how a bounded agent should act), a physics volume (the models and experiments), and the cosmology" (HANDOFF §2). **[inference]** The physics material, inside "The View from Without" in October, had become its own volume by November. The title "The View from Without" does not appear in the v4.3 files read.
- **To Gradient Ethics**: decision rules, protection margins, legitimacy, rights, deference, most of alignment (style sheet §0); "How to act, rights and legitimacy (next volume)" (outline r9 §3, chapter 11).
- **To the physics volume**: the experimental arm (Position r5 §2); frames and quantum record construction (Version C outline, chapter 4).
- **To the cosmology volume**: Alpha, Logos, consciousness, the origin of orientation (style sheet §0).
- **Theology**: no document assigns it to a named later book. It is absent from every outline after v4. **[inference]** It was dropped without a recorded deferral between 10 October and 23 October 2026.

---

## The author's account, tested

- **"Progenitor manuscripts carry the lineage, most notably [Gradient Ethics](../web/concept/gradient-ethics.md), to be expanded into the second book."** Agrees. The README, the pipeline note and the style sheet all support it. Adds detail: the September reconstruction withdrew the January paper's strongest claims, so the second book inherits a corrected Gradient Ethics, not the January text. The documents use the working name "Book Two"; none read uses the words "expanded and updated".
- **"Repository work before September 2026 was a failed exploration: Lean proofs of a bad approximation of alpha-omega."** Partly agrees. The Lean work and "AlphaOmega" modules exist, and v2's provenance says narrower formal work "ceased to capture enough of the motivating object" (OMEGA-occ `v2/09_…` §4). Differs in tone: no document read uses "failed"; the repository's own labels are "retained" and "historical". This thread did not examine the Lean work itself.
- **"In September 2026 the project moved to the full cosmology, mainly visible in the Drive folder."** Agrees, with detail. v2 is dated 15 September and its source edition is a Drive folder; but v2, v3.2 and v4 are also in the repository in full, and v2's provenance mentions an "earlier six-volume packet" in Drive, so the cosmology predates v2.
- **"Since dialled back to the metaethics, with only enough cosmology to solidify intuition; it works without the cosmology."** Agrees, with two qualifications given in item 6. Also, v4.3 keeps a measure, an empirical chapter and applied ethics; "metaethics" is not the manuscript's own word in the files read.

---

## Not covered

- **PDF reading method.** The six progenitor PDFs were read as extracted text, not as rendered pages. Equations and symbols were partly lost in extraction; no figure was seen. `gradient_ethics.pdf` was read in full. For the other five, the abstract, introduction, main result, limitations and conclusion were read; middle sections were not (ECHO §5 to §7; [TELOS](../web/concept/echo-telos-agape.md) §5, §8, §9; Constrained [Reachability](../web/concept/reachability.md) §2 to §6; Gradient Field Theory §2 to §3, §6, §8, §10 to §12 and the appendix; the scaling paper §2 to §4 and appendices).
- **earlier record `omega_signature_v0_1.pdf`** was not read; only its README.
- **Thread B was read mainly by a delegated reader.** The historian read directly: v2 chapters 03 and 05, v3.2 chapter 07, v4 chapter 04, the reconstruction, HANDOFF §7 to §8, and spot-checked quotations elsewhere. Not read by anyone: v2 chapter 07; v3.2 chapters 02 to 06, 08, 11 to 13, 15; most of the v3.1 file; v4 chapters 02, 03, 06, 08 to 10 and the audits; the v4.1 chapter drafts and appendices; most of the twelve v4.3 chapters; HANDOFF sections other than 1 to 3 and 5 to 8.
- **Not available:** the Drive folders (pre-v2 six-volume packet, September addenda); the twenty-chapter v4.2 outline; any [Gradient Ethics](../web/concept/gradient-ethics.md) text later than 15 September 2026.
- **Outside the assigned sources, used by search only:** two conversation logs dated 27 October 2026 in NEXUS-origins `omega-early/Handoff files/`.
- **Dates.** Commit dates are author dates. File timestamps in V43 and OC are copy times and were not used as evidence.
- **Not assessed:** whether any argument in these documents is correct.
