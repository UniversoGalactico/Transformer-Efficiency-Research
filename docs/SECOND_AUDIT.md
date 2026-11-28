# Second audit: evidence and API hardening

This is an audit of the archived research, not a new architecture. The same publication auditor ran fresh CPU tests; no independent external researcher has replicated these results. The original implementation and private proposed patches remain withheld pending provenance and authorization.

## Archive integrity

All 19 separately obtained source archives (18 TER archives and one private dependency archive) matched the fusion's recorded archive SHA-256. Every imported member matched the corresponding member's bytes. This establishes preservation, not copyright or redistribution permission.

## Evidence cross-check

Nine workstreams have selected numerical evidence cross-checked against historical raw runs or stored summaries; AG03 remains withheld. `results/historical_crosscheck.json` holds aggregate facts and source hashes. These facts are not new training results. Some summaries were recomputed from their constituent measurements; others were compared to archived summary rows. A hash is an identifier, not an accessible public proof.

## Functional checks

| Group | Original pass / total | Private proposed patch pass / total |
|---|---:|---:|
| Four integrated LM combinations, 5 seeds, 3 batch sizes, 9 lengths | 540/540 | 540/540 |
| Attention stress, multiple windows, lengths, seeds and scales | 945/945 | 945/945 |
| Prefix cache comparison to dense attention, FP32/BF16 | 320/320 | 320/320 |
| Normalization, target probabilities, sampling and gradients for six head types | 96/96 | 96/96 |
| Cache boundary checks | 1/3 | 3/3 |
| Invalid target label check | 0/1 | 1/1 |
| Total | 1902/1905 | 1905/1905 |

Tests use synthetic inputs, CPU, and the versions recorded in `results/round2_audit.json`. Configurations share code and are not statistically independent replicates. The single-token causality check is vacuous; other lengths modify a nonempty future. The historical unstable attention variant can fail on constructed extreme-negative logits; passing sampled stress is not proof of stability. Cache comparison tolerances differ by dtype (FP32 2e-5, BF16 0.025 absolute error).

### New findings

- TER-R2-F001 / TER-AG10-C002: contiguous caller tensors alias the stored prefix. This violates a defensive ownership expectation, although the historical API requires a trusted immutable prefix. The private proposal clones inputs; that adds memory/copy cost, not yet measured.
- TER-R2-F002 / TER-AG10-C003: cache append silently casts an incompatible dtype. The private proposal rejects dtype/device mismatch.
- TER-R2-F003 / TER-AG09-C004: the historical chunked loss accepts out-of-vocabulary labels and returns a finite but invalid value. The private proposal validates label domain, shape, dtype and chunk size.

The three targeted tests failed on original code and passed on the proposed private correction; the same ordinary configuration grid was rerun as a regression check. No production-security certification is implied. Prefix sharing still requires authorization and isolation across users, models, positions, precision and context. Never share confidential prefixes simply because a cache key matches.

## Isolated attention rerun

The historical AG01 benchmark harness ran with B=1, H=4, d=32, seed 17, two CPU threads, two warmups, five forward+backward measurements per variant, separate processes. See raw samples in the audit summary. This corroborates an isolated speed/RSS tradeoff on the present CPU, not quality, GPU performance, or end-to-end efficiency. It is a new local run, not a universal speed claim.

## Mathematical reference checks

The original historical attention and FFN modules were also compared with explicit references on CPU. These synthetic checks are distinct from the 1,905-case functional grid.

| Check | Pass / total |
|---|---:|
| Stable/fused SHELL versus its own dense hybrid formula, outputs and gradients | 336/336 |
| Extreme-negative logits | 4/5 |
| FFN projection equivalence | 216/216 |
| 39 FFN variants, shape and gradient checks | 624/624 |
| Total | 1180/1181 |

The failed case reproduces the previously recorded instability of the original `shell` implementation on extreme-negative logits with one key. It is not a newly discovered defect. The stable hybrid attention reference is not an assertion of equivalence to standard dense softmax attention. This mathematical battery was run on original code, not on the proposed private patch. Combined original suites: 3,082/3,086; separate private patch regression: 1,905/1,905. These are overlapping synthetic configurations, not independent statistical trials.

## Additional workstream checks

- AG02: historical `tests2.py` completed successfully and emitted 108 result records, including causality, lookup oracles, forward/gradient equivalence, and deliberately confirmed retrieval counterexamples. These records are not counts of individual assertions.
- AG06: new lossless codec checks passed 816/816 (96 LZ roundtrips, 576 hybrid roundtrips, 120 arithmetic roundtrips, 24 frame checks including size bound and CRC). Synthetic bytes only; no neural/native compression throughput or real-corpus performance claim.
- AG07: eight original unit tests passed, including exact gradient and variance decomposition on small examples. This does not establish faster learning on realistic workloads.
- AG08: four historical token deduplication configurations passed, with identical logits and relative gradient error below 4e-8. No throughput or memory claim is inferred from this test.

## Publication scope

No historical code, private dependency, model weights, data, or private patch is part of the public candidate. Standalone arithmetic checks added in the third audit do not change that boundary. The owner subsequently confirmed rights and permissions, approved pseudonymous attribution and authorized Apache-2.0 distribution of the bounded archive. This is not independent verification of rights or provider terms. This review is not professional legal advice.
