# Scientific status

The registries distinguish `ORIGINAL_EXPERIMENT_ONLY`, `PRELIMINARY` (including same-auditor reruns; not external replication), and `INCONCLUSIVE`. No new universal theorem or superiority claim is certified. `INDEPENDENTLY_REPRODUCED` is reserved for genuine independent replication; no current claim or negative finding is assigned that label. The other permitted statuses are `VERIFIED_THEORETICAL`, `HYPOTHESIS`, and `REFUTED`; they require evidence appropriate to the specific claim.

The original fusion had a successful random-input smoke run. A new audit run reproduced the four combinations and a shared-prefix attention comparison. In all four variants the causal error was zero, gradient discrepancies were at most 2.84e-7, and the shared-prefix discrepancy was 2.39e-7 or less. The test also asserted normalized finite log probabilities and a finite loss after one optimizer update. This is functional compatibility, not quality or speed evidence. See `results/compatibility_audit.json`.

Do not rank workstreams by unrelated units or multiply their improvements. No trained integrated system was evaluated.
