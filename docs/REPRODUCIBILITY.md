# Reproducibility

Run the registry validator and unit tests as described in Getting Started. These are standard-library checks.

## Historical compatibility audit (TER-INT-E001)

A fresh execution used the six selected historical Python files, PyTorch 2.10.0+cpu, one CPU thread, random seed 123, input shape 4×32, vocabulary 256, and a single AdamW step. It checked causality, finite normalized log probabilities, deduplicated gradients, and an exact shared-prefix comparison for unequal suffix lengths. All four variants passed. The source files were not included in this candidate; original run remains inaccessible to a public reader until redistribution clearance. The numeric audit result is available under `results/`.

## Future benchmark requirements

Record commit, exact dependency versions, device, CPU/GPU model, precision, batch/context, parameters, dataset hashes and legal status, split deduplication, tokens/bytes, seeds, wall time, peak RSS and allocated tensors separately, quality, and failed runs. Use matched strong baselines, disjoint held-out data and uncertainty across seeds. Never load opaque pickle checkpoints from untrusted sources.

## Second audit

See [Second audit](SECOND_AUDIT.md) for test matrices, exact scope and a new isolated CPU benchmark. The source remains unavailable to public readers; this is not an independently reproducible public software release.

## Runnable public reference checks

`python examples/reference_checks.py` runs three small, standard-library mathematical checks with synthetic inputs. See [scope and interpretation](PUBLIC_REFERENCE_CHECKS.md). These do not reproduce the withheld model implementation.
