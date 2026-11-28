# AG01 — Attention

Claim `TER-AG01-C001` / experiment `TER-AG01-E001`.

**Question:** Can stable SHELL improve an appropriate baseline without unacceptable loss of quality?

**Setup:** Isolated CPU attention, T=8192, B=1, H=4, d=32, 2 threads, median of 5.

**Baseline:** SDPA. **Candidate:** stable SHELL.

**Recorded historical outcomes:** 524.865 ms; peak RSS 261.49 MiB versus 83.293 ms; peak RSS 368.92 MiB. These are reported results, not a reproduced benchmark.

**Limitation / negative result:** Faster isolated kernel but higher RSS; downstream local-only control wins; long-range retrieval failures.

**Contribution classification:** Variant of existing attention approximations. No scientific priority claim.

**Evidence status:** `ORIGINAL_EXPERIMENT_ONLY`. Source report and raw artifacts are retained outside this candidate. Source-report SHA-256: `7fdfe2ec00473cce990b7845775d7356ac45561c08cbece41920b77a3ffc7e1c`.

**Reproduction gate:** obtain cleared implementation and data manifest; record exact seed, software and hardware; run matched baseline, wall-time and quality tests, then register the result separately.
