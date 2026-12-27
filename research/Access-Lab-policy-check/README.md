# Which rollout choice exposed the missed losses?

**Exploratory reanalysis of [Access Lab study 01](../Access-Lab-study01/README.md).** This check was designed after inspecting the original results. The question is which part of the policy menu was necessary to cross the original two-percentage-point threshold. All scores here are descriptive point estimates of loss of at-least-one-correct coverage. A crossing does not establish statistical harm.

Keep the published task groups, the task weights, the same one to four attempts for both models in each exposed group and the original half-attempt split. For an unexposed group keep the incumbent, giving zero change. Enumerate the policy menus below, taking the largest loss permitted by each. There are 188 directed comparisons involving shared models, tasks and reverse directions.

| Policy menu | All comparisons above 2 points | Of the eight extra full-data crossings | Of five extra half-sample crossings | Of those five, repeated on held-out attempts with the simpler policy frozen |
|---|---:|---:|---:|---:|
| Migrate everyone at a common budget | 84 | 0 | 0 | 0 |
| Select which groups migrate, one common budget for those groups | 92 | 8 | 5 | 4 |
| Migrate everyone, vary budgets across groups | 85 | 1 | 1 | 0 |
| Select groups and vary budgets | 92 | 8 | 5 | 4 |

The eight cases are those in which all common budgets stayed below two points and the full menu exceeded two points. The five cases selected in the half-sample are a different list. Verification uses a second partition of attempts on the same tasks. Six of the eight full-data cases and four of the five half-sample cases use LiveCodeBench with reconstructed trial counts. The remaining two full-data cases come from one commercial migration archive. These data cannot estimate real deployment frequency. A permitted worst-case rollout need never be deployed.

At this margin **selective rollout alone recovers every additional crossing if its one common positive budget is allowed to range from one to four**. Some numerical losses differ between menus. In one of the eight cases, keeping the incumbent for some groups and using one common budget elsewhere yields 3.0682 points, while allowing every group its own budget raises that to 3.1818. Both exceed the chosen threshold. The observation concerns a particular decision rule, corpus and margin.

First run the [study collector](../Access-Lab-study01/README.md#reproduce) in the adjacent Access-Lab-study01 directory to restore counts.json. Then run `node check.mjs` in this directory. It reads the original local counts, verifies their hash, reconstructs both partitions and asserts agreement with all 376 original common and full policy maxima. It writes [the four sets of estimates and policy choices](policies.json). The original study and its inference procedures are unchanged.

