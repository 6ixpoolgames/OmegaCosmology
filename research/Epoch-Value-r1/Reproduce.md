# Reproduction guide

Working directory for the two pilots is **Epoch-Value-r1**. All commands below use PowerShell. Read [the pilot protocol](Protocol-r2.md) and [the prose amendment](Prose-protocol.md) first. The two studies share a trainer. Hold out each whole family when selecting an exposure cutoff.

## Verify recorded results without training

Use Node.js 24. The independent verifier needs only the 24 rows for each corpus. The score program also uses the timing log. It writes aggregate summaries, the independent results and the two small CSV tables in each results directory.

    node checks.mjs
    node verify.mjs offline/paired.jsonl
    node verify.mjs prose/paired.jsonl
    node score.mjs offline
    node score.mjs prose
    node review.mjs offline prose
    node sensitivity.mjs offline prose

## What the release contains

The two paired.jsonl tables contain measured losses, timings and identifiers. The other tables report checks and decisions. The [code source inventory](code-inventory.json) records package versions, array shapes and family hashes. Per-file assignments are omitted. The [prose source record](prose-inventory.json) pins the original WikiText revision. No source code from training packages, prose, token arrays, trained tokenizers or model weights are distributed here.

## Repeating the training

Use a separate copy for new measurements. The trainer [pilot.py](pilot.py) expects arrays built by [code_data.py](code_data.py) or [prepare27.py](prepare27.py). Rebuilding the Python inputs requires a populated uv cache with the package versions in the inventory. The [prose downloader](fetch_prose.py) reads the current dataset revision. Check the revision and file digests against the source record before using it. Regenerated tokenizers or windows may differ. [validate.py](validate.py) needs the matching arrays and records to test data separation and replay continuity.

The original setup used CPython 3.12, NumPy 1.26.4, PyTorch 2.11.0+cu128 and a GeForce RTX 4070 Ti. Preparation used tokenizers 0.23.3 for code and 0.21.4 for prose. Prose preparation also used PyArrow 20.0.0 and requests 2.34.2. With the matching arrays in place, use fresh output directories.

    python -B pilot.py --data code_data --output code-repeat
    python -B pilot.py --data prose27 --output prose-repeat

Every family uses a fresh model. Parameters, optimizer states and training tensors remain in GPU memory during each family. The saved records contain measurements and seeds. There are no model-weight exports. The benchmark uses random data and is excluded from both results. Wall times for the experimental branches include evaluation, synchronization and measurement. An estimate of probe overhead in summary.json charges two copies, discarded training, the necessary restores and two calibration evaluations. A deployed policy needs its own equal-time test.

## Columns

In decisions.csv, R replays the specialty shard, G switches to new broader text, and F switches to a disjoint specialty shard. A positive G_minus_R favors replay. The switch_weight is the fraction of the evaluation objective assigned to specialty loss at which the two actions tie. It is empty when there is no interior crossing. The weight sweep keeps trained models fixed. It measures a change of evaluation priorities. It cannot establish what would have happened under a different training mix.

In summary.json, the paired transfer statistic is the unweighted covariance of early and later fractional improvements on distinct excerpts of the same group minus the expected covariance under uniform random rematching within the same domain. The standardized form divides by the product of the two population standard deviations. This difference can exceed one in magnitude. It is descriptive and distinct from the initial-loss-weighted identity in the proposal.

