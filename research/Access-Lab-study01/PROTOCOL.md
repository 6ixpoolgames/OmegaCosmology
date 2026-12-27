# Access Lab 0.1 • comparison plan

Recorded before computing any paired results. This is a retrospective study of published results. File structure, model labels, score increments, one example row, task counts and papers were visible. There is no external preregistration.

## Decision and panels

Use the unmodified 0.1 policy test. Allow each group either to stay with the incumbent (zero loss) or to substitute the candidate with the same budget of 1, 2, 3 or 4 tries. Take the largest mean loss of at-least-one-correct coverage over this family. Tasks have equal weight. Positive means worse for the candidate. Use a 2 percentage point margin, 0.025 per side and strict decisions. Also report 1 and 5 points as sensitivities. The 2 point margin is inherited from the product, without calibration to a client's costs.

- LiveCodeBench v5 code generation, all 880 items by platform. All directed pairs among the multi-draw GPT-4, Claude, Gemini and Mistral/Codestral settings. Require a unique model identifier and ten-draw scoring grid. Omit ambiguous, reasoning and third-party settings. Reconstruct the denominator from runner documentation and the grid. Treat these results as a sensitivity panel since per-row trial metadata is unavailable.
- OSCA SWE-bench Lite, 300 issues, patch step only. Use the test table once. Group by Django, SymPy and other repositories based on issue counts. Compare every ordered pair of distinct models with matching temperature and prompt suffix, using only configurations in the archive.
- OSCA BigCodeBench, the full released 70 + 78 disjoint items as one group. Both directions for each matched temperature. No optimization or training on the reported items.
- Commercial GPT migration archive, all 900 strict scores grouped by benchmark. All directed pairs. Report the three forward migrations separately. This panel has 50 calls per model and question, directly recorded counts and distinct domains.

Do not pool tasks across panels. Tabulate per panel and totals, with and without the reconstructed panel. Also tabulate the simpler fixed-budget family (same choice everywhere), and what a pass@1 point estimate would miss. Treat each directed comparison as a separate deployment question. Shared tasks, systems and reverse directions preclude independent replication or a global error claim.

## Competitors

At the same policy target compare EB+ (empirical Bernstein with a fixed-worst-policy upper bound), the paired fixed-N Gaffke test via numerical integration, a paired task percentile bootstrap (1,999 resamples), and Tseng's fractional pass@k bounds for fixed tasks, both independent runs I and unknown cross-model dependence M. Extend Tseng by simultaneous group bounds for the policy target. For lower limits account for selection over budgets. Include an improved Hoeffding control. For enumerated lower tests with a policy prior, allocate half uniformly to all policies and half uniformly to common budgets as in the shipped tool. No multiplicity penalty on the upper side for a single fixed population maximizer.

These assumptions differ. Gaffke is an IID task comparison here. Bootstrap is descriptive, especially at ties. Tseng is for fixed benchmarks with independent tries within model. Access Lab permits nonidentical independent rows. Do not infer calibration from the decision counts.

## Checks

Report counts of clear, harm and unresolved. Check discordant calls and sensitivity. For a repeatability check randomly partition archived attempts without replacement within model and task, reusing splits across comparisons. Use floor(R/2) for analysis and the remainder for validation, seed 641027. Use the same four attempts ceiling. Evaluate the selected policy frozen on the remainder as well as the remainder's maximum. Compare against held-out point estimates, explicitly including borderline cases. This is a diagnostic on the same tasks, without known population truth. It relies on exchangeable attempts. Flag source mismatches, censored rows or anomalies before interpreting results. Preserve a runnable capsule, per-pair outputs and checksums.
