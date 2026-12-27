# When is another epoch worth more than fresh data?

**Research proposal · revision 1 · pilot pending**

A training team has used its best domain corpus several times. It can spend the next two million tokens on another pass or on fresh general text. **Can a short trial of each option predict which will give lower loss on unseen documents by the end of the block?** The tool earns its place if it also beats the best simpler rule after paying for both trials.

The research question is narrower. Once we know the average early improvement, does it matter **which groups of unseen documents improved together**? This is the part motivated by Omega. A training update may make further learning easier elsewhere, or it may exhaust one local opportunity. Both can produce the same immediate change in perplexity.

## The decision

Start both actions at the same checkpoint, including optimizer state. Let **R** replay the scarce corpus and **G** use fresh general text. After an equal training budget $B$, score both on the same sealed set. Use mean negative log probability in bits per token, with half the weight on domain text and half on general text. Report each component separately. The equal mix is a proposed engineering objective. Fix it before seeing outcomes.

$$
\Delta_B=L_G(B)-L_R(B), \qquad
\frac{\mathrm{PPL}_R}{\mathrm{PPL}_G}=2^{-\Delta_B}.
$$

Positive values favor replay. A gain of 0.01 bits per token lowers perplexity by about 0.69%. Either action may improve on the parent. The choice depends on the difference between them.

For the experiment only, add a third fork **F** with fresh text from the same domain. This gives an exact accounting for each parent.

$$
\Delta_B =
\underbrace{[L_G(B)-L_F(B)]}_{\text{advantage of fresh domain text}}
-
\underbrace{[L_R(B)-L_F(B)]}_{\text{cost of reuse}}.
$$

Either term may be negative. This separates two reasons to switch data sources. The model may have learned most of what the domain offers, or this particular corpus may have become too familiar. F is an experimental control. The deployed rule sees only R and G.

## Why the distribution of learning might help

Perplexity is the inverse geometric mean probability assigned to the scored tokens. Even a complete histogram of those losses leaves the effect of an update undetermined. In a binary logistic model at weight zero, a positive example with feature $+1$ or $-1$ has perplexity 2. With natural-log loss and an SGD step of $2\ln 2$, training on one or the other sends the weight to $+\ln 2$ or $-\ln 2$. A separate positive test example with feature $+1$ now has perplexity 1.5 or 3. Gradient alignment solves this example, so it belongs in the benchmark.

The harder test starts **after** a short trial. Consider two equally weighted groups of unseen documents. Each begins at one bit per token. Compare two ways the second interval could unfold.

| Learning pattern | Losses after trial | Mean | Further fractional reductions | Final mean loss |
|---|---|---:|---|---:|
| Both groups keep improving | 0.8, 0.8 | 0.8 | 20%, 20% | 0.64 |
| The same group improves again | 0.6, 1.0 | 0.8 | 40%, 0% | 0.68 |
| Improvement moves to the other group | 0.6, 1.0 | 0.8 | 0%, 40% | 0.60 |

All three have the same trial perplexity. Even the mean fractional reduction in the second interval is the same. Concentration loses when additional progress keeps landing on the group with less loss left. It wins when progress moves to the other group. The last two rows share every observable in the trial. A useful forecasting rule therefore needs some regularity across training runs.

### An exact identity and a testable prediction

For one action, take a fixed panel of document groups $i$ with evaluation weights $a_i$ summing to one. Let $\ell_{it}>0$ be group loss at the start, after the short trial $b$, and at the end $B$. Set $L_t=\sum_i a_i\ell_{it}$. Define

$$
w_i=\frac{a_i\ell_{i0}}{L_0},\qquad
x_i=1-\frac{\ell_{ib}}{\ell_{i0}},\qquad
y_i=1-\frac{\ell_{iB}}{\ell_{ib}}.
$$

Here $w_i$ is the group's share of initial loss. The two fractional reductions $x_i,y_i$ can be negative. With both means and covariance weighted by the **initial** shares,

$$
\frac{L_B}{L_0}=\sum_i w_i(1-x_i)(1-y_i)
=(1-\bar x)(1-\bar y)+\operatorname{Cov}_w(x,y).
$$

This follows by multiplication. It holds for any trial length, group partition and model. Changing the partition can change the individual terms. The identity alone gives no forecast. The remaining reductions $y$ are unknown at decision time.

A concrete hypothesis is that early and later improvements recur in the same groups to a predictable degree. For example, if $\mathbb E[y_i\mid x,\text{state}]=c+\beta x_i$ with common coefficients across groups in a given state, the expected covariance is $\beta\operatorname{Var}_w(x)$. At fixed mean improvements, positive $\beta$ favors broad early gains. Negative $\beta$ favors concentrated early gains. The experiment must learn whether this relationship transfers to new runs. A shift in the mean later gain can outweigh either effect.

**Where Hill order enters.** Under equal initial loss shares, $m$ groups and nonnegative trial gains with positive total, let $p_i=x_i/\sum_j x_j$. Then

$$
D_2=\frac{1}{\sum_i p_i^2},\qquad
\operatorname{Var}_w(x)=\bar x^2\left(\frac{m}{D_2}-1\right).
$$

Order two appears because the overlap of proportional gains involves a second moment. In the table the trial covers two effective groups in the first row and one in the other rows. This derivation gives no general preference for order two. For unequal starting shares or losses that rise, use the signed weighted variance directly. It retains harms and requires no arbitrary clipping. A model given the corresponding first and second moments already has the Hill information.

## Experiment

1. **Partition the data before training.** For a first test, use technical prose as the scarce domain and general prose as the alternative. Split by provenance and near-duplicate document cluster before sampling. Reserve distinct data for background training, candidate shards, calibration and sealed scoring. Fix the tokenizer, context length, packing and scored positions. Fit any tokenizer or grouping procedure on training data alone.
2. **Counterbalance content.** Draw two matched, disjoint domain shards A and B of equal token count. From one warm parent, train separate streams on A and B. After 1, 2, 4 and 8 passes, fork each stream three ways. After A, replay A, cross over to B, or use G. After B, replay B, cross over to A, or use the same G. Shuffle within each pass. Match step schedule, optimizer state and random seeds across siblings. Average the two reuse penalties within each pair. This cancels additive differences in shard quality. Interactions with training history remain part of the estimate.
3. **Measure early transfer.** Run eight optimizer steps on each of R and G. On a separate calibration panel, measure changes on 32 groups defined in advance by source or topic, 16 per domain. Give each group two independent 512-token excerpts from different documents. Keep domain means separate. The proposed additional feature for each action is the initial-loss-weighted variance of fractional reductions **within** each domain. This prevents the broad domain split alone from looking like a discovery.
4. **Check whether groups mean anything.** Shuffle the pairings of excerpts within each domain, preserving every excerpt's loss trajectory. Repeat the calculation with these artificial groups. Also measure whether early improvement on one half predicts subsequent improvement on the other half, then swap halves. This tests for a shared pattern and reduces artifacts from using the same noisy midpoint in both fractions. Later measurements serve diagnosis only.
5. **Complete all branches for research.** Record blind loss of the parent and each successor. Keep every descendant of a warm parent and every reused document cluster together when splitting development from confirmation. A later checkpoint from the same run is never an independent replicate. Seal confirmation labels until the policy, baselines, thresholds and analysis are frozen.

### What the tool has to beat

| Competitor | Information available at the decision |
|---|---|
| Fixed rules | Always replay, always use fresh text, switch after a development-selected pass |
| Learning curves | Exposure count, unique tokens per parameter, current calibration loss by domain, recent slopes and train–calibration gap |
| Gradient alignment | Predicted calibration improvement from each actual proposed optimizer step, including optimizer moments and preconditioning |
| Short trial | Pick the better mean calibration loss after the two trials. Also fit a predictor using the two domain means and prior curve information |
| Distribution controls | Add ungrouped excerpt moments and the randomly paired version of the group feature |
| Proposed rule | Add the real within-domain group features to the same strong predictor |

Use the same simple regularized regression for nested comparisons. Train on development families to predict $\Delta_B$. Choose replay for a positive forecast. Do not fit a flexible predictor to the pilot. Report each comparator. Select the primary competitor on development data, before opening confirmation. Keep a full comparison with a gradient-informed predictor if gradient features help, charging their measurement time.

**Scientific score.** For a fixed number of training tokens, regret is the chosen final loss minus the lower loss of the R and G siblings. A wrong choice costs $|\Delta_B|$. Measure how much room exists to beat the best constant policy before optimizing a predictor. Report the magnitude and direction of switches, including failures within each domain.

**Engineering score.** Rerun the locked policies with the same elapsed-time allowance on one GPU. Charge model copies, discarded steps, calibration passes, data handling and prediction. Let cheaper rules spend the saved time training on their chosen stream. Use the same time-based learning-rate schedule and exclude only common blind scoring. A trial policy resumes its chosen branch. Estimate the paired advantage in bits per token over the strongest development-selected competitor. Report uncertainty by resampling independent families, with all their decisions kept together.

## First run on a 12 GB RTX 4070 Ti

| Item | Pilot setting |
|---|---|
| Decoder | Six layers, width 512, eight heads, tied 8,192-token vocabulary, 512-token context, about 23M parameters |
| Training block | 256 optimizer steps × 8,192 tokens = 2,097,152 tokens. Accumulate microbatches as needed |
| Trial | 8 steps per action. Keeping the winner discards 3.125% of a block, before calibration and switching costs |
| One family | Eight background blocks, two streams through pass nine, sixteen additional crossover and general branches |
| Three pilot families | 24 related decisions, 264,241,152 training tokens with prefix reuse. Evaluation and timed policy reruns are extra |

First time 100 steps, a state restore and panel evaluation. Verify that resuming a chosen trial reproduces the uninterrupted branch within the stated numerical tolerance. Record peak memory, elapsed time and tokens per second before scheduling the pilot. No throughput or fit claim is implied by the architecture.

**Decision to continue.** Use 0.01 bits per token as a provisional minimum worthwhile average improvement. The exact headroom over the better constant action in the fixed-token pilot is

$$
H=\min(\overline{L_R},\overline{L_G})-\overline{\min(L_R,L_G)}
=\frac{\overline{|\Delta_B|}-|\overline{\Delta_B}|}{2}.
$$

The bars average decisions with equal weight per family. If one action always wins, $H=0$ even if the margin varies widely. If $H$ falls below the threshold, stop this configuration. This is a screen for the sampled decisions. It cannot bound gains on other corpora or under other time budgets. Otherwise use the between-family variability to plan a separate development and confirmation study. Three families support a feasibility decision only.

**Decision to ship.** Require the timed advantage to clear the agreed practical threshold with a positive lower 95% confidence bound on independent confirmation families. Claim evidence for the grouping hypothesis only if the real groups also beat the matched mean, moment and shuffled controls on unseen families. If the mean trial wins alone, ship the simpler rule if it passes the cost test. If no policy wins, publish the decision table and measured limits. A one-block win establishes neither an optimal multi-epoch schedule nor a gain in downstream capability.

## Prior work and scope

[Muennighoff et al.](https://arxiv.org/abs/2305.16264) measured how repeated data substitutes for unique data. [Chai and Xiong](https://arxiv.org/abs/2610.05591) studied the effects of tokens per parameter, order and concentration of repetitions. [Sedova et al.](https://arxiv.org/abs/2605.12715) studied scarce target data mixed with generic data. These studies motivate the exposure and mixture controls.

[DoGE](https://arxiv.org/abs/2310.15393) and [Dynamic Gradient Alignment](https://arxiv.org/abs/2410.02498) motivate the adaptive baselines. The proposed one-step comparison adapts their underlying idea to this decision. A head-to-head claim against a published method requires implementing and tuning that method.

The proposed contribution is a costed test of whether the distribution of early transfer improves a real training decision beyond those alternatives. The identity is elementary. Whether the predictor works is open.

Run [the arithmetic checks](checks.mjs) with `node checks.mjs` to reproduce the examples, verify the identities on synthetic inputs and check the pilot budget.

