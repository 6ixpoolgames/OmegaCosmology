# Access Lab 0.1.0

**Can we switch models without losing more than two percentage points of verified task coverage?**

Use this offline audit when the current and candidate models have attempted the same tasks and you have a trustworthy binary grader. A change that looks safe at the average retry budget can hurt workflows that give different kinds of tasks different numbers of attempts.

[Open the standalone tool](Access-Lab.html) · [Statistical method](METHOD.md) · [Simulation results](validation.txt) · [Small sample CSV](examples/sparse.csv)

## Try it in a minute

1. Open **Access-Lab.html** in a recent browser. No server, package installation, API keys or network are needed. All data stay in the browser.
2. Keep the **Specialists** demo, four attempts and the two-point limit. With group-based retries the estimated loss is 10.28 points. Look at the extraction subgroup.
3. Switch to **One global retry budget**. The upper bound falls to 1.60 points. The file is unchanged. A workflow applying the same retry rule to both groups can offset the extraction loss with a classification gain.
4. Choose **Worst individual group** if each advertised service must meet its own coverage requirement. The estimated worst drop is 20.70 points.

The specialists example is synthetic. The local example uses 512 saved attempts on 64 synthetic arithmetic tasks, comparing Gemma 4 E4B with Qwen3.5 9B under the same plain prompt. It was selected for exploration and provides no deployment verdict. The three views illustrate distinct questions. Pick the one that describes your actual exposure before running a release audit.

## Bring results

Supply a UTF-8 CSV with one line per independent paired task. Column order is flexible. Only group can be omitted. Use opaque identifiers. Leave out prompts, private answers and other payloads.

```csv
task_id,group,old_hits,old_trials,new_hits,new_trials
invoice-001,Extraction,3,4,2,4
ticket-002,Classification,1,4,4,4
```

Hits are verified successes. Trials count all independent attempts, including failures. IDs must be unique. Keep tasks with zero hits. Every model on every task must have at least K trials. The tool refuses extrapolation. It accepts up to 100,000 tasks, 100 groups, K from 1 to 16, and at most 24 MB in the browser. Standard single-line CSV quoting is supported. Use a current browser with Map.groupBy support. Larger sets and many distinct count combinations can take time.

For attempt-level JSONL see [the example](examples/attempts.jsonl). The converter rejects unpaired tasks, extra model labels, duplicate attempt IDs within a task and model, changed groups and non-Boolean grades. This two-task file is for testing the format.

```sh
node pair.mjs examples/attempts.jsonl baseline revision | node cli.mjs - --k 2 --scope policy --tolerance-pp 2
```

## Use from CI

Node.js 24. No external dependencies. Run from the extracted package directory. This command runs an illustrative test on synthetic data.

```sh
node cli.mjs examples/specialist.csv --k 4 --scope policy --tolerance-pp 2 --json --confirm
```

Use a real paired CSV in place of the example. Only add `--confirm` if the conditions below hold. Without it, the tool prints an exploratory comparison and exits 4. To run the smoke tests, use `node verify.mjs`. To rebuild the standalone file use `node build.mjs`. To regenerate the synthetic comparison use `node validation.mjs`.

| Exit | Status | Meaning |
|---:|---|---|
| 0 | clear | The upper endpoint is below the limit for the declared test. |
| 1 | harm | The lower endpoint exceeds the limit. Review the affected workflows. |
| 2 | input error | Correct the input or invocation. The error goes to stderr. |
| 3 | inconclusive or conflict | Withhold the decision. The interval overlaps the limit or the directional tests disagree. |
| 4 | exploratory | No release verdict. Use a fresh, prespecified evaluation for a decision. |

Only exit 0 passes this coverage check. Check the process exit code even with JSON output. JSON status is the decision. The comparison field is the numerical result even in exploration. Losses, rates and interval endpoints in JSON are fractions except tolerancePP, which is in percentage points. Reports include group names and omit task IDs. The decision uses unrounded numbers.

## Choose the test that matches the deployment

| Scope | Protected behavior |
|---|---|
| fixed | One common retry count, any value from zero to K. |
| policy | Any rule mapping the pre-call group to a count from zero to K. The bound applies to the average over the task mix. |
| group | Every recorded group individually, at every count from zero to K. |

Each plan uses the current model until its first verified success or the selected cap. Its counterpart uses the candidate at that same cap. A zero means the workflow can bypass this model, with no change in its success score. No credit is taken for gains on traffic that could bypass the switch. A positive drop favors the current model. Estimates in group tables help investigate failures and do not give separate statistical guarantees.

## Before confirming

- Freeze the models, prompts, sampling settings, grader, task source, group definitions, tolerance, scope, budgets and sample sizes before collecting fresh validation answers. Plan an independent evaluation for each selected migration. This version reports a fixed-horizon test.
- Draw independent tasks representative of the intended workload. A fixed test suite supports an inference about that suite under fresh independent runs. Do not count correlated variants of a task as independent. The group-specific guarantee applies only to the groups supplied. Check that every required group is present.
- Keep attempts independent and identically distributed within each task and model. Retain every scheduled trial. Stopping data collection at the first hit biases this input format. Deployment can stop at success.
- The verifier must identify success reliably. The score measures a correct answer appearing within the budget. Selecting a single answer with an imperfect judge requires separate evaluation.
- Group labels must be available before the call. Additional routing signals, adaptive prompt edits, mixed-model retries, latency, cost and failures of the verifier require their own tests.
- Do not keep changing the test until it passes. Reusing a holdout to choose the model, a favorable scope or the tolerance can void the confidence claim.

## Evidence and limits

At a two-point tolerance on 256 simulated panels per condition, with 8,192 tasks and independent 50% success rates, the audit cleared 217 panels. The strongest included empirical Bernstein comparator cleared 204. In the visible-specialist case with a true ten-point loss, the audit flagged 256 of 256 panels at 512 tasks. The same comparator flagged none at that size. Both flagged all of them at 8,192. Close to the limit both withheld judgment. These simulations establish behavior on their specified populations only.

The research question comes from Omega's work on access and substitution. This implementation uses a declared engineering endpoint and requires no philosophical premise. It is a research preview with no claim of general superiority, independent replication or publication priority.
