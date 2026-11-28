# AG08 — Training optimization

Claim `TER-AG08-C001` / experiment `TER-AG08-E001`.

**Question:** Can compact fused optimizer improve an appropriate baseline without unacceptable loss of quality?

**Setup:** Compact fused optimizer, B8, two seeds.

**Baseline:** AdamW. **Candidate:** compact fused optimizer.

**Recorded historical outcomes:** 1540.6 KiB state; loss 2.00585 versus 403.9 KiB state; loss 1.99370. These are reported results, not a reproduced benchmark.

**Limitation / negative result:** RSS barely changes; smaller batches slower; other tasks lose quality.

**Contribution classification:** Variant of optimizer-state compression. No scientific priority claim.

**Evidence status:** `ORIGINAL_EXPERIMENT_ONLY`. Source report and raw artifacts are retained outside this candidate. Source-report SHA-256: `b5619306deea94f47cbf078ac992318ebdb220b1e7fbe583c503c923070811d6`.

**Reproduction gate:** obtain cleared implementation and data manifest; record exact seed, software and hardware; run matched baseline, wall-time and quality tests, then register the result separately.
