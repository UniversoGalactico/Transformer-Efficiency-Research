# AG06 — Sequence compression

Claim `TER-AG06-C001` / experiment `TER-AG06-E001`.

**Question:** Can fixed groups of 8 + memory improve an appropriate baseline without unacceptable loss of quality?

**Setup:** 65 s time budget, two seeds, byte-normalized loss.

**Baseline:** BPE + memory. **Candidate:** fixed groups of 8 + memory.

**Recorded historical outcomes:** 2.6184 bits/byte versus 2.5215 bits/byte. These are reported results, not a reproduced benchmark.

**Limitation / negative result:** 11% more parameters; at 512000 bytes BPE wins (3.0224 vs 3.3025 BPB).

**Contribution classification:** Variant of hierarchical byte patching. No scientific priority claim.

**Evidence status:** `ORIGINAL_EXPERIMENT_ONLY`. Source report and raw artifacts are retained outside this candidate. Source-report SHA-256: `d5a960de449e9110c8860c74c27163f707858baf0984024638355919b2e48ff2`.

**Reproduction gate:** obtain cleared implementation and data manifest; record exact seed, software and hardware; run matched baseline, wall-time and quality tests, then register the result separately.
