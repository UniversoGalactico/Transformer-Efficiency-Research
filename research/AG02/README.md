# AG02 — Selective retrieval

Claim `TER-AG02-C001` / experiment `TER-AG02-E001`.

**Question:** Can learned hash + extra probes improve an appropriate baseline without unacceptable loss of quality?

**Setup:** Synthetic retrieval, 67,824 parameters, seed 1, 720,000 tokens, nine tasks at lengths 50/100/200.

**Baseline:** Dense episodic SDPA. **Candidate:** learned hash + extra probes.

**Recorded historical outcomes:** 87.89% macro accuracy versus 77.28% macro accuracy. These are reported results, not a reproduced benchmark.

**Limitation / negative result:** Dense control with same episodic bias is stronger; finite-capacity indexes lose information.

**Contribution classification:** Combination of learned indexing and episodic retrieval. No scientific priority claim.

**Evidence status:** `ORIGINAL_EXPERIMENT_ONLY`. Source report and raw artifacts are retained outside this candidate. Source-report SHA-256: `3523e37679cb9dccf9b3fb7cafbc599460d92c144289397114059dfc6cbb2435`.

**Reproduction gate:** obtain cleared implementation and data manifest; record exact seed, software and hardware; run matched baseline, wall-time and quality tests, then register the result separately.
