# Access Lab 0.1 against six alternatives

26 December 2026 • Retrospective study • [All estimates and decisions](pairs.csv) · [Task transfer results](transfer.csv) · [Frozen plan](PROTOCOL.md)

**Access Lab reached a decision in 88 of 188 substitution tests. Gaffke reached 122 and Tseng's independent-run method reached 137.** Both agreed with every decision Access Lab made. The evidence supports keeping the retry-policy diagnostic and improving the statistical test. The experiment gives no basis to market the current test as the strongest available.

## What the engineer learns

Consider replacing GPT-5.5 with GPT-5.6 Sol in the [published commercial migration archive](https://github.com/WenJing95/gpt-regression-data). Across the 900 items, one-try strict success fell 0.96 percentage points. Using four tries on everything lost 1.87. In a selective rollout that moved instruction following and hard math to the candidate with four tries but kept knowledge questions on the incumbent, the measured overall loss was 2.70. The slice losses were 5.15 and 8.84 points. Recomputing the rule on half the repetitions gave the same choices, with 2.58 points of loss on the remaining attempts. All seven full-panel tests left this case unresolved. Access Lab's interval was 0.45 to 4.89 points. This example was selected after analysis.

The diagnostic is distinct from the test. Across all panels, 19 of 115 full-data substitutions below 2 points of loss at one try exceeded 2 points under some allowed policy. Eight exceeded 2 even though **every common retry budget** stayed below 2. Access Lab established harm in zero of the 19. Tseng I established two, Gaffke one, the bootstrap three. Nearly all these potential regressions still need evidence. An aggregate pass@1 threshold is a descriptive screen with a different target.

To avoid discovering and validating on the same outcomes, separately select on half the attempts only. Of 113 below the one-try threshold, 19 crossed it under a policy. On the remaining half, 15 crossed with the very same group choices and 16 crossed after choosing again. Of the five half-sample discoveries invisible to every common budget, four crossed with the original choices held fixed. These discovery lists differ from the full-data lists. No inference of prevalence follows.

## Results at the primary two-point margin

| Procedure | Clear | Harm | Unresolved | Decided | With explicit trial counts only |
|---|---:|---:|---:|---:|---:|
| Access Lab 0.1 | 42 | 46 | 100 | 88/188 | 19/56 |
| Gaffke | 66 | 56 | 66 | 122/188 | 31/56 |
| Tseng I | 70 | 67 | 51 | 137/188 | 35/56 |
| Tseng M | 56 | 56 | 76 | 112/188 | 25/56 |
| Paired percentile bootstrap | 66 | 70 | 52 | 136/188 | 35/56 |
| Empirical Bernstein+ | 0 | 23 | 165 | 23/188 | 0/56 |
| Hoeffding+ | 0 | 15 | 173 | 15/188 | 0/56 |

No opposing clear versus harm calls at the primary margin. Tseng M missed seven Access Lab decisions. Gaffke resolved six cases that Tseng I left open, while Tseng I resolved 21 that Gaffke left open. Choosing whichever method passes after seeing the data would invalidate the stated error control.

| Decisions | GPT / 6 | SWE / 40 | BCB / 10 | LCB / 132 | 1 pp / 188 | 5 pp / 188 | Common policy only, 2 pp / 188 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Access Lab | 1 | 18 | 0 | 69 | 72 | 113 | 104 |
| Gaffke | 2 | 29 | 0 | 91 | 114 | 132 | 137 |
| Tseng I | 2 | 26 | 7 | 102 | 143 | 140 | 160 |
| Tseng M | 2 | 16 | 7 | 87 | 95 | 121 | 150 |
| Bootstrap | 2 | 32 | 1 | 101 | 134 | 148 | 146 |
| EB+ | 0 | 0 | 0 | 23 | 25 | 64 | 63 |
| Hoeffding+ | 0 | 0 | 0 | 15 | 16 | 10 | 40 |

The first four columns use the 2 pp margin. A common policy sets the same number of attempts everywhere, including the option to keep the incumbent everywhere. Access Lab cleared 16 additional comparisons under this narrower target. For the three forward GPT migrations, Access Lab cleared 5.4 → 5.5 and left 5.4 → 5.6 Sol and 5.5 → 5.6 Sol unresolved.

## Two checks on repeatability

1. **Different attempts on the same items.** Split counts once by a seeded hypergeometric draw within each task and model. Because the archives give counts, this reconstructs a random partition under exchangeability. It cannot test drift or recover execution order. For every method, every clear decision was followed by a held-out maximum below the threshold, and every harm decision had a frozen policy above it. The methods made very different numbers of decisions. Perfect directional agreement here provides little evidence for choosing among them.
2. **Different tasks.** This [additional analysis](FOLLOWUP.md) followed the first check. Shuffle tasks into halves 12 times, sharing the assignments across models. Each of 2,256 test cases has all of its original trials. A clear miss means the held-out maximum exceeds 2 pp. A harm miss means the originally selected policy falls below 2 pp on the other tasks. A reselected miss allows the policy to change on the held-out tasks. No ties on the primary checks.

| Method | First check decisions / 188 | Second check clear | Clear misses | Harm | Harm misses | Reselected misses after harm |
|---|---:|---:|---:|---:|---:|---:|
| Access Lab | 80 | 206 | 1 | 395 | 0 | 0 |
| Gaffke | 121 | 549 | 4 | 507 | 0 | 0 |
| Tseng I | 106 | 628 | 21 | 702 | 36 | 30 |
| Tseng M | 74 | 370 | 11 | 536 | 22 | 19 |
| Bootstrap | 138 | 636 | 5 | 762 | 18 | 9 |
| EB+ | 23 | 0 | 0 | 129 | 0 | 0 |
| Hoeffding+ | 15 | 0 | 0 | 91 | 0 | 0 |

Access Lab's lone mismatch was a 5.6 Sol → 5.5 clearance on split 2 followed by a maximum of 2.089 points. The reselected maximum is upward biased and its group mix may change. A frozen harm witness can fail even if a different policy would show harm. These are noisy checks of portability. The cases reuse tasks and reversed pairs. They do not measure Type I error, establish calibration, or show that one procedure is more accurate. Fixed-suite methods make no promise about unseen tasks.

## What was run

We reanalyzed public scores without running the models. The [manifest](manifest.json) pins raw files, commits, byte counts and SHA-256 hashes. The [collector](collect.mjs) keeps identifiers, labels and transformed counts. It rejects duplicates and invalid counts. The plan was written before scoring, with access to published descriptions, metadata and an example record. This was an internal freeze. No third-party preregistration or untouched deployment sample exists.

| Panel and provenance | Distinct tasks | Trials per model per task | Configurations | Directed comparisons |
|---|---:|---:|---:|---:|
| [GPT migration study](https://arxiv.org/abs/2608.17719), strict counts from [WenJing95](https://github.com/WenJing95/gpt-regression-data/tree/c0e84807e803e33dca9b5f11cae9613939d21b60), transformed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | 900 | 50 | 3 | 6 |
| [OSCA](https://arxiv.org/abs/2410.22480) [Agentless patch data](https://github.com/LeiLiLab/OSCA/blob/d85561726721aa01fc438f200781ef0396e195f4/swebench_agentless.json) | 300 | 16 | 22 | 40 |
| [OSCA BigCodeBench scores](https://github.com/LeiLiLab/OSCA/blob/d85561726721aa01fc438f200781ef0396e195f4/bcb_results.json) | 148 | 300 | 10 | 10 |
| [LiveCodeBench v5 score table](https://github.com/LiveCodeBench/livecodebench.github.io/blob/f186ab5041d6b768733b8ae8145151c867942134/build/v5.json) | 880 | 10 inferred | 12 | 132 |

The first three panels represent 684,600 recorded attempts. The last adds an inferred 105,600. Multiple comparisons reuse the same calls. The GPT groups are IFBench (300), Omni-MATH hard (100) and SuperGPQA (500). Source collection occurred in different phases for different models. The SWE train and test tables were identical, so we used test once. Django (114), SymPy (77) and other (109) define groups. Shared upstream localization and related issues can break independence. The BCB release contains 70 and 78 disjoint items kept as one group. Its sampling frame is uncertain. OSCA pairs match temperature and prompt suffix. Neither OSCA optimization nor generated content is used.

LiveCodeBench groups are LeetCode (381), AtCoder (490) and Codeforces (9). The [reference runner](https://github.com/LiveCodeBench/LiveCodeBench) documents ten samples. The selected settings have intermediate percentages on the exact ten-point grid, consistent with ten trials. Larger denominators and variation in collection remain possible. A duplicated DeepSeek-V3 identifier and endpoint-only settings were excluded from consideration. The 12 included settings follow the family rule in the protocol. The sensitivity column excludes this whole panel. Its small Codeforces group also makes the maximum unstable. These public archives are convenience samples, not private production traffic. Seek source permissions before redistributing any third-party tables.

## Statistical details

Given R attempts and c hits on one item, compute 1 − choose(R−c,k)/choose(R,k) for each k in 1 through 4 as in [Chen et al.](https://arxiv.org/abs/2107.03374). Under fixed independent repetitions with a stable item probability, this estimates at-least-one success. No correct answer selector, cost model, correlated retry policy or user utility is inferred. For each action, subtract candidate coverage from incumbent coverage. Action zero keeps the incumbent with loss zero. Maximize the task-weighted average over group-specific choices. In three-group panels this gives 125 functions, including the all-zero function. All methods use these same scores and this same target on the observed distribution.

Use 0.025 one-sided error budgets per comparison. Declare clear only if the upper limit is below the margin, harm only if the lower limit exceeds it. The all-zero policy is known. For clearance, a single fixed population maximizer suffices. For enumerated harm tests, allocate half the error uniformly over all policies and half uniformly over common actions. The methods are our implementations or adaptations of published statistics. The source authors did not perform this comparison.

- **Access Lab 0.1** uses the unmodified [product](../Access-Lab-v0.1/migration.mjs) and [method](../Access-Lab-v0.1/METHOD.md). A fixed mixture of bounded bets supports independent paired rows including heterogeneous fixed designs. The computation factors over groups. See [Waudby-Smith and Ramdas](https://arxiv.org/abs/2010.09686).
- **Gaffke** uses [Vlassis and Thomas](https://arxiv.org/abs/2607.08415) and shifted Fourier inversion following [Abraham](https://arxiv.org/abs/2611.29512). For one fixed policy with task losses D and margin d, the clearance p-value is the probability that (1−d)E₀ + Σ(Dᵢ−d)Eᵢ ≥ 0 for independent unit exponentials. Reverse D and d for harm. E₀ is required. An upper-bound shortcut can establish rejection. The code conservatively withholds rejection for a nonnegative mean of the exponential sum. Enumerate policies for each side. This implementation uses an IID task interpretation. An average null for heterogeneous fixed tasks alone does not imply the per-variable null used in this theorem. These tests evaluate the margin directly.
- **Tseng** uses [Theorem 2.1](https://arxiv.org/abs/2612.28138), cases I and M. Independent within-model draws with fixed task probabilities are required. I also assumes independent model runs. M allows arbitrary cross-model dependence. For G groups, the policy adaptation uses the theorem's two-sided radius at error 0.025/G for the fixed worst budget in each group on the upper side and 0.025/(4G) for all budgets on the lower side. Maximize within each group including zero, then sum weighted limits. This extension can be conservative. The common-budget version pools items first.
- **Paired bootstrap** resamples whole task vectors with replacement and recomputes the maximum 1,999 times. Use ordered replicates 50 and 1,950. The percentile interval is approximate and may perform poorly near ties or with sparse groups.
- **EB+ and Hoeffding+** use fixed-policy [empirical Bernstein](https://arxiv.org/abs/0907.3740) and bounded-mean Hoeffding limits on [−1,1] with the same clearance logic and weighted allocation for harm. The prior differs from the uniform lower allocation in the older synthetic demo. No competing routing optimizer is scored against a migration certificate. Related [slice-wise upgrade work](https://arxiv.org/abs/2609.13714) also uses joint non-regression.

The results cannot support choosing an algorithm after looking at its verdict. The intended engineering decision is which target is appropriate before a study. For a frozen benchmark with deep independent repetitions, use the information in those repetitions. For an IID task stream, Gaffke is a strong comparison at small group counts. Access Lab's remaining case is a large policy family or weaker independence assumptions across the two models within a task. This experiment did not test a scaling advantage, and the M comparator permits broader cross-model dependence under its own design.

## Reproduce

Node.js 24.24.0, no packages. Keep the sibling Access-Lab-v0.1 folder. In this directory run the following commands. The first command needs curl and network access. It reconstructs counts.json from the pinned public sources and checks the hashes against the manifest. The final command builds the local HTML report. Both generated files are excluded from this edition. The remaining steps run offline.

~~~text
node collect.mjs
node study.mjs
node study.mjs --check
node transfer.mjs
node verify.mjs
node report.mjs
~~~

The main run checks all 188 primary cases against the product's CSV interface. The check run uses finer quadrature and requires identical records. The verification script checks 90 integral identities, two published Tseng widths, every pass@k calculation and split conservation. Deterministic seeds and method implementations are in the scripts. The JSON uses fractions, and the CSV uses percentage points. The word open in the CSV means inconclusive. The report exports paired counts for each case. The original tool and the wiki are unchanged.
