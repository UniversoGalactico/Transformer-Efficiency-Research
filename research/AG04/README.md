# AG04 — Feed-forward layers

Claim `TER-AG04-C001` / experiment `TER-AG04-E001`.

**Question:** Can LocalGate improve an appropriate baseline without unacceptable loss of quality?

**Setup:** Clean rerun, width 128, 3 seeds, byte prediction.

**Baseline:** full SwiGLU; compact SwiGLU. **Candidate:** LocalGate.

**Recorded historical outcomes:** 1.953640; 1.983030 nats/byte versus 1.951834 nats/byte; 632448 total parameters vs 819840 full. These are reported results, not a reproduced benchmark.

**Limitation / negative result:** Compact control faster (11818 vs 11584 tokens/s); triple-product expressivity limitation.

**Contribution classification:** Variant of structured gated FFN. No scientific priority claim.

**Evidence status:** `ORIGINAL_EXPERIMENT_ONLY`. Source report and raw artifacts are retained outside this candidate. Source-report SHA-256: `f333930eacdcf03a978bc4502a9fdd6d5048fa63d8bb1ec9a3609c0fb53ae7d7`.

**Reproduction gate:** obtain cleared implementation and data manifest; record exact seed, software and hardware; run matched baseline, wall-time and quality tests, then register the result separately.
