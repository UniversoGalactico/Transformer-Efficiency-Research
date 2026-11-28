# AG07 — Learning efficiency

Claim `TER-AG07-C001` / experiment `TER-AG07-E001`.

**Question:** Can exact deduplication improve an appropriate baseline without unacceptable loss of quality?

**Setup:** Synthetic shared prefixes, two seeds, 655360 logical tokens.

**Baseline:** no deduplication. **Candidate:** exact deduplication.

**Recorded historical outcomes:** 53.46 s versus 31.15 s; 225280 physical tokens. These are reported results, not a reproduced benchmark.

**Limitation / negative result:** Only benefits redundancy; overhead without duplicates; no evidence of lower sample complexity.

**Contribution classification:** Independent empirical check of exact computation reuse. No scientific priority claim.

**Evidence status:** `ORIGINAL_EXPERIMENT_ONLY`. Source report and raw artifacts are retained outside this candidate. Source-report SHA-256: `6a92a4f23ef27d8f8328031b42a88c0669c281b34ac7d36e8ebd126b9659089a`.

**Reproduction gate:** obtain cleared implementation and data manifest; record exact seed, software and hardware; run matched baseline, wall-time and quality tests, then register the result separately.
