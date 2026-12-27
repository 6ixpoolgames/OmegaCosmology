# Reproducing the results

This edition separates the research files from the datasets and equipment used to produce them. The [catalogue](research/README.md) links to the notes. The [index](research/index.json) records file paths relative to the research directory, byte sizes and SHA-256 hashes. Run these commands from the repository root with Node.js 24.

## Check the copy

```sh
node verify-corpus.mjs
```

This reads the indexed files without running their code. It checks integrity against the included index. To verify the origin of a copy, compare the Git commit with the version you intended to obtain.

## Repeat a calculation

Each command runs a separate test. These use the distributed inputs and the Node.js standard library.

```sh
node research/Shared-Access-r1/verify.mjs
node research/Shared-Access-r2/verify.mjs
node research/Shared-Access-r3/verify.mjs
node research/Markov-Majorization-r1/verify.js
node research/Invariant-Relations-r1/verify.js
node research/Access-Lab-v0.1/verify.mjs
```

For the [counterexamples](research/Older-Audit-r1/Stress-tests.md) and [institutional comparisons](research/Older-Audit-r1/ethics/Audit.md), use Python 3.12 with assertions enabled.

```sh
python -B research/Older-Audit-r1/counterchecks.py
python -B research/Older-Audit-r1/ethics/check.py
```

Other research scripts may use NumPy, SciPy or adjacent modules. Some analyses write output tables. Work in a separate copy when regenerating results.

## Review the empirical studies

**Pretraining.** From the repository root, change to the pilot directory. The following commands recompute the decisions from the recorded losses without downloading data or training models.

```sh
cd research/Epoch-Value-r1
node checks.mjs
node verify.mjs offline/paired.jsonl
node verify.mjs prose/paired.jsonl
```

Each file covers three model families and 24 related decisions. The [reproduction guide](research/Epoch-Value-r1/Reproduce.md) distinguishes checking the estimates from training new models.

**Access Lab.** The [comparison](research/Access-Lab-study01/README.md#reproduce) includes a frozen plan, source hashes, analysis code and results. The first step downloads pinned public score tables and reconstructs the excluded counts locally. The [policy analysis](research/Access-Lab-policy-check/README.md) uses the same counts. Estimates from these retrospective cases do not establish prevalence in production.

## What changed in this edition

- Research notes retain their revision names. Earlier claims can be qualified by later work. Read the [stress tests](research/Older-Audit-r1/Stress-tests.md) and [criticality audit](research/Critical-Audit-r1/Audit.md) with the original arguments.
- Links to unavailable source material were converted to plain references. Two sections on source history were replaced with brief scope statements. Some Python matrix products use additional whitespace for readability.
- In the theory notes, Sol is an AI assistant credited for contributions to the arguments. Model names in the benchmark tables retain the labels supplied by their sources.
- The [control study](research/When-Control-Pays-r1/When_control_pays.md) runs the theory checks by default. Its earlier numerical profiles are separate. The [early model audit](research/Access-Lab-r1/README.md) retains the exact example and omits a replay that depended on model logs.
- Training text, individual library-file assignments, model weights, original inference logs and third-party benchmark inputs are excluded. The pretraining study includes public source inventories, recorded measurements and analysis outputs. The model audit includes small examples and derived results.
- The [repository license](LICENSE) is unchanged. Refer to the upstream sources for terms covering external material.

An included output log records a particular calculation. This edition does not claim that every script was rerun or that each proposed proof is correct.
