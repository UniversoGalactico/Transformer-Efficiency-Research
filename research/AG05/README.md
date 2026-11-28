# AG05 — Adaptive computation

Claim `TER-AG05-C001` / experiment `TER-AG05-E001`.

**Question:** Can learned refinement improve an appropriate baseline without unacceptable loss of quality?

**Setup:** Adaptive refinement with 25% probe budget.

**Baseline:** fixed / random controls. **Candidate:** learned refinement.

**Recorded historical outcomes:** reference loss/time not transcribed versus 37.2% fewer refinement rows (relative to full probes). These are reported results, not a reproduced benchmark.

**Limitation / negative result:** Worse loss, similar elapsed time; routing not robustly better than random.

**Contribution classification:** Variant of adaptive computation. No scientific priority claim.

**Evidence status:** `ORIGINAL_EXPERIMENT_ONLY`. Source report and raw artifacts are retained outside this candidate. Source-report SHA-256: `6fcbe6f8911f01fc1e520e501198e09db2f838c96946f114b217d02294499559`.

**Reproduction gate:** obtain cleared implementation and data manifest; record exact seed, software and hardware; run matched baseline, wall-time and quality tests, then register the result separately.
