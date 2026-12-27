# When to repeat training data

**Decision · Stop development of the predictor for this setup.** Fresh broader text beat a further pass over the same specialty text in all 48 equal-weight comparisons. A perfect forecast would have saved zero bits per token over always taking fresh text. The prespecified minimum was 0.01. The short trial made five wrong choices and added compute.

The strongest result comes from the third branch. **Fresh text from the same specialty beat replay on held-out specialty material in all 48 comparisons.** Repeating a shard could be preferable to switching subjects when we cared mainly about that subject. New examples from the same subject were more effective whenever we scored the specialty alone.

## What was measured

We trained three 23,344,128-parameter causal transformers per corpus on a GeForce RTX 4070 Ti. Each model received eight blocks of background training. We copied it into two streams and repeatedly trained each on a different specialty shard. After 1, 2, 4 and 8 passes we measured three continuations from exactly the same model and optimizer state.

| Action | Next block | Purpose |
|---|---|---|
| R | Replay the same specialty shard, reshuffled | Test another pass |
| G | Train on previously unseen broader material | Main alternative |
| F | Train on the other, unseen specialty shard | Separate the cost of reuse from changing subject |

The two streams exchange the roles of the specialty shards. A decision here means one more block after a particular history of replay. We did not train an entire sequence of adaptive decisions. The primary loss gives half the weight to unseen specialty documents and half to unseen broader documents. Positive G minus R favors replay. Each row below averages six paired decisions.

| Previous passes | Code G − R | Prose G − R | Code reuse cost R − F | Prose reuse cost R − F |
|---:|---:|---:|---:|---:|
| 1 | −0.197 | −0.085 | 0.074 | 0.069 |
| 2 | −0.388 | −0.171 | 0.175 | 0.140 |
| 4 | −0.710 | −0.397 | 0.457 | 0.362 |
| 8 | −1.473 | −1.238 | 1.169 | 1.189 |
| **Mean** | **−0.692** | **−0.473** | **0.469** | **0.440** |

All numbers are bits per scored token. Tokenizers and block sizes differ between corpora. Compare actions within a corpus. On average after one pass, replay still improved the prose score by 0.030 bits relative to its parent. Fresh broader prose improved it by 0.115. A falling loss can therefore coexist with a poor allocation of the next block.

## Does the measurement earn its cost?

Regret is the extra final loss relative to the better of R and G for that decision. Lower is better. The exposure rule was fitted on two families and tested on the third in rotation. The calibration probe ran eight training steps on both actions. Gradient alignment compared the initial calibration gradient with each action's actual first optimizer step.

| Rule | Code mistakes | Code mean regret | Prose mistakes | Prose mean regret |
|---|---:|---:|---:|---:|
| Always fresh | 0 | 0 | 0 | 0 |
| Always replay | 24 | 0.69207 | 24 | 0.47282 |
| Exposure cutoff on other families | 0 | 0 | 0 | 0 |
| Gradient alignment | 1 | 0.00822 | 0 | 0 |
| Eight-step trial | 3 | 0.03451 | 2 | 0.00683 |

An estimated two-branch trial added about 0.41 seconds, or 8.4% of a code block and 4.2% of a prose block. These estimates combine measured component times. They exclude orchestration and data preparation. A timed deployment comparison would require new runs. The decision gate failed even before charging for measurement, so no learned controller or equal-time deployment trial was justified.

## How much does the objective matter?

Scoring only the specialty changed the winner to replay in **15 of 24** code decisions and **12 of 24** prose decisions. In six of those code wins and two of those prose wins, both actions made specialty loss worse than the parent. Replay just lost less. Fresh specialty data improved specialty loss over the parent in all 48 cases.

All six prose comparisons at each of the first two exposure counts favored replay on specialty loss alone. All six at each of the last two favored fresh broader text. That makes a simple exposure cutoff sufficient on these observations. In code, replay won five of six specialty comparisons at each of the first three exposure counts and none after eight passes.

**Exploratory sensitivity analysis.** Keep each trained model fixed. Vary the scoring weight on specialty loss continuously from 0 to 1. For each weight compare perfect R-or-G choices to the best replay-through cutoff fitted on all the same observations. This favors the simple schedule. It is a description of the sample, not an estimate of future performance.

| Corpus | Largest possible gain over that schedule | Specialty weight at peak |
|---|---:|---:|
| Code | 0.03293 bits per token | 95.99% |
| Prose | 0.00297 bits per token | 79.42% |

The bound is exact for these observed losses, up to rounding. Each schedule has an affine loss as the weight changes. The loss from choosing the better sibling at every checkpoint is the average of minima of affine functions and is concave. Between adjacent schedule intersections the gap is convex, so it suffices to check intersections and endpoints. [The sensitivity calculation](sensitivity.mjs) also checks a 1,001-point grid.

In a separate three-action comparison, replay could beat both fresh alternatives at some weight in **one** code case and no prose cases. The exception was code family 0, stream B after one pass, with specialty weight approximately 58.87% to 99.11%. Its best margin was 0.03369 bits. The practical two-action question remains relevant when a fresh specialty shard is unavailable.

## What this says about the Omega hypothesis

The proposed mechanism is that early improvement on one set of documents predicts the capacity to improve on related documents. Its practical test requires states where the best decision actually changes. The primary objective supplied no such states. The pilot cannot establish the incremental value of an order-two Hill statistic.

We compared early and later fractional gains across paired excerpts with random rematching within the domain. On the broader panel after switching to fresh broader data, the standardized excess averaged 0.300 in code and 0.138 in prose. On the specialty panel after replay it was 0.008 and −0.022. The latter varied in sign across families. These are descriptive differences in association. They supply no evidence of a decision advantage. Pairing used software provenance for code and lexical overlap for prose.

**Most useful next test.** If the engineering target really is specialty code completion with little fresh specialty data, choose the specialty weight from the intended application before collecting any more outcomes. Vary replay spacing and mixture history at fixed exposure count. First test whether the best action still changes between matched checkpoints. Only then compare a transfer predictor with the best exposure rule and a mean-loss probe. Choosing the observed 95.99% peak as the new target would fit the objective to this pilot.

## Scope and audit

- Code used 8,960 disjoint source files from 35 local public Python packages, 1,048,576 tokens per intervention and 132,120,576 training tokens. Prose used 21,106 disjoint articles from [WikiText-103 raw](https://huggingface.co/datasets/Salesforce/wikitext), 2,097,152 tokens per intervention and 264,241,152 training tokens. The specialty was defined by vocabulary concentration. We expanded the prose cutoff from 25% to 27% for capacity before any prose outcomes were collected.
- The two pilots used 396,361,728 training tokens. Recorded family runs took 662 and 1,327 seconds in total, respectively, about 33 minutes combined. That excludes data preparation, benchmarks and process startup. Peak training allocations were 2,952 and 3,145 MiB.
- Each corpus has three model families sharing a tokenizer and source distribution. The 24 decisions in each are related. No population confidence or universal epoch limit follows. Training was short, with consecutive specialization and a fixed learning rate after warmup. Changing the training mix or schedule may change the result.
- We verified source separation, unique full windows, input and script hashes, calibration averages and all 12 replay transitions between passes one and two. Repeated ideas, shorter fragments and related templates can remain. The benchmark's maximum absolute parameter and optimizer difference after restoring and continuing was zero.

[Decision protocol](Protocol-r2.md) · [Prose amendment](Prose-protocol.md) · [Reproduction guide](Reproduce.md) · [Code decisions](offline/decisions.csv) · [Prose decisions](prose/decisions.csv) · [Code sensitivity](offline/sensitivity.json) · [Prose sensitivity](prose/sensitivity.json)

