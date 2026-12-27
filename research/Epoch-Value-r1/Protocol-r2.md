# Is it worth measuring the next epoch?

**Pilot plan, revision 2.** This narrows the [original proposal](Proposal.md) to a decision about whether to develop a checkpoint predictor. The first test is whether knowing the future would be worth enough to pay for.

## Two ceilings on the benefit

For each saved model state, compare one more pass over a specific block of domain text (R) with an equal amount of previously unseen general text (G). Score the continuations on unseen documents in bits per token. Give the two evaluation domains equal weight. Keep both components.

* First compute the advantage of perfect decisions over the better fixed action.
* Then compute the advantage of perfect decisions over the best simple schedule in this sample. A schedule repeats through exposure count 0, 1, 2, 4 or 8, then takes fresh text. The first and last schedules are the two constant actions. A schedule fitted on these decisions is an optimistic baseline. Also choose the schedule on two training families and evaluate on the third, rotating through all three.

Both advantages are averages of avoidable loss. An error costing 0.001 bits matters one hundredth as much as an error costing 0.1 bits. The pilot is a collection of one-block interventions on replay histories. Applying the choices sequentially would change the future checkpoints and needs a separate experiment.

**Decision gate.** Keep the original minimum of 0.01 bits per token for the equal-weight score. Below that first ceiling, end work on a predictor in this configuration. Below that second ceiling alone, investigate replication of the simple schedule first. If both clear it, proceed to independent development families. These are practical screens on the sampled decisions. No inference from 24 independent observations is valid here. There are three families.

## What changes the decision?

For each intervention record the domain difference $d=L_G^d-L_R^d$ and the general difference $g=L_G^g-L_R^g$. With domain weight $w$, replay wins when $g+w(d-g)>0$. If the two differences have opposite signs, report the switch point $-g/(d-g)$. The primary weight stays at 0.5. Any other weighting is a sensitivity analysis. Do not select a favorable weight after the run.

For each parent add a matched fresh domain continuation F. Record $L_G-L_F$ and $L_R-L_F$. Their difference equals the decision margin. Pair the two orderings of domain shards to reduce confounding by differences in content. F cannot influence the policy. Report whether the comparison is driven by the advantage of the domain or by the penalty for repetition.

## Early learning

At step eight, compare the mean calibration loss of R and G. Ties choose G. Record the entire loss vector before, during and after each trial. The calibration and scoring documents must be disjoint. Measure alignment with the calibration gradient at the parent using the actual first parameter displacement including optimizer state. The pilot assesses these simple rules descriptively. It does not train a model to select predictors.

Assess the mechanism separately. Within each domain pair calibration excerpts on topic before looking at losses. Compare early fractional gains on one document to later gains on the other, in both directions. Compare to permuted partners from the same domain. Weight each family equally. Keep negative gains. Correlation between gains on the same text can arise from noise at the shared midpoint. Cross-document transfer is a harder check. A difference between real and shuffled pairs alone cannot establish a useful decision advantage.

The final decision about engineering utility requires a separate timed comparison charging every method for its measurements. Training full sibling branches here measures the opportunity and supplies labels. It cannot establish time savings.

## Execution checks

Freeze the corpus split, model geometry, seeds and schedule before inspecting decision labels. Keep sibling model and optimizer states identical at the fork. Record the numerical error from restoring and replaying a sampled continuation. Log the calibration cost, optimizer steps, number of model parameters, peak GPU allocation, training throughput and hashes of the input partitions. Preserve any deviations from the original design in the run record. The [independent verifier](verify.mjs) will recompute the main scores from the paired results.

## Offline code pilot, fixed before training

Use public Python library source already on the machine. The specialty consists of seven deep-learning libraries. The wider source consists of 28 other libraries including scientific computing, data analysis and web tools. This tests code completion within one language. It does not establish a result on general English. The [data manifest](code-inventory.json) identifies versions and file hashes. The same packages can appear in different families. Files and selected long text matches are separated. Families share a byte-level BPE tokenizer learned on 230 separate files. The tokenizer-fitting files are excluded by exact file hash. This still allows shared idioms and shorter templates.

After filtering, 27,244 specialty and 67,413 broader sequences were available for training. The largest supported block from the ordered inventory rule in [code_data.py](code_data.py) is 128 steps of 8,192 tokens. This halves the original block length. Each eight-step trial uses 6.25% of a block. Count three fresh model initializations, eight background blocks per family with 25% specialty text, two streams of nine passes per family and 16 extra sibling blocks per family. Total training volume is 132,120,576 tokens. Each model state is scored on 256 sequences of 512 tokens per domain, held fixed within family. Each calibration panel contains 16 pairs per domain from the same package or subpackage. Use both directions of each pair and the exact expected covariance under uniform random rematching within domain as the null comparison.

The model is a causal six-layer, eight-head decoder of width 512, using tied input and output embeddings, learned positions, pre-layer normalization, GELU, and no dropout. AdamW uses a linear warmup of 64 steps followed by a fixed learning rate of 0.0006, betas 0.9 and 0.95, weight decay 0.1 and global gradient clipping at 1. Mixed precision uses bfloat16. Seeds are 40913, 41614 and 42315. The budget, objective, gate and baselines are fixed before collecting outcomes.


