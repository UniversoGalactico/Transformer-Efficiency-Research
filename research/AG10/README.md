# AG10 — Inference

Claim `TER-AG10-C001` / experiment `TER-AG10-E001`.

**Question:** Can shared prefix KV improve an appropriate baseline without unacceptable loss of quality?

**Setup:** Small CPU deployment model, common prefix, T=8192, B=16.

**Baseline:** dense replicated KV. **Candidate:** shared prefix KV.

**Recorded historical outcomes:** 185.8 tokens/s; 1156.50 MiB KV versus 665.1 tokens/s; 76.50 MiB KV. These are reported results, not a reproduced benchmark.

**Limitation / negative result:** At B=1 shared slower; gain depends on identical authorized prefix and deployment.

**Contribution classification:** Independent empirical test of prefix sharing. No scientific priority claim.

**Evidence status:** `ORIGINAL_EXPERIMENT_ONLY`. Source report and raw artifacts are retained outside this candidate. Source-report SHA-256: `4c6eb79f25a8837092b63cecbcb81b603b7e8f064136bef86c6efb22648cd834`.

**Reproduction gate:** obtain cleared implementation and data manifest; record exact seed, software and hardware; run matched baseline, wall-time and quality tests, then register the result separately.
