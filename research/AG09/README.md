# AG09 — Output prediction

Claim `TER-AG09-C001` / experiment `TER-AG09-E001`.

**Question:** Can four-gram neural/statistical mixture improve an appropriate baseline without unacceptable loss of quality?

**Setup:** Strict Python corpus, 35 s, one seed, byte-normalized loss.

**Baseline:** tree; four-gram MKN. **Candidate:** four-gram neural/statistical mixture.

**Recorded historical outcomes:** 2.296191; 2.211439 bits/byte versus 2.189922 bits/byte. These are reported results, not a reproduced benchmark.

**Limitation / negative result:** Interval vs MKN includes zero; second seed at 25 s does not beat MKN; table costs memory.

**Contribution classification:** Combination of adaptive softmax and statistical models. No scientific priority claim.

**Evidence status:** `ORIGINAL_EXPERIMENT_ONLY`. Source report and raw artifacts are retained outside this candidate. Source-report SHA-256: `04d92cfdd98da14203555b8765a5c26b0491488c7a7e5054f5dd38d61cfe7153`.

**Reproduction gate:** obtain cleared implementation and data manifest; record exact seed, software and hardware; run matched baseline, wall-time and quality tests, then register the result separately.
