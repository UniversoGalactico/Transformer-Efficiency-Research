# Standalone mathematical checks

Run from repository root with Python 3.10+:

```sh
python examples/reference_checks.py
python -m unittest discover -s tests -v
```

No network, package downloads, hardware acceleration, original source, weights, or datasets are needed. The archived reference output is `results/public_reference_checks.json`. The test suite reruns all checks; small platform-dependent differences in floating point error are permitted.

| ID | Identity | Cases | Interpretation |
|---|---|---:|---|
| TER-PUBLIC-R001 | Log-sum-exp across disjoint partitions vs. 65-digit Decimal reference | 360 | Stable arithmetic on bounded synthetic integer logits. Does not test historical chunked-head API validation. |
| TER-PUBLIC-R002 | Weighted means vs. repeated values, using exact rational arithmetic | 240 | Multiplicity accounting only; stochastic layers, per-example losses and gradients require separate verification. |
| TER-PUBLIC-R003 | Ideal replicated vs. shared K/V payload bytes | 128 | Formula check, not real memory consumption, cache correctness, authorization, or throughput. |

For a nonempty partition of finite logits, log(sum(exp(x))) equals log(sum(exp(local log-sum-exp))). For a repeated scalar value, its multiplicity times the value equals its repeated sum. If B independent sequences genuinely share an identical prefix of P tokens, the ideal K/V payload difference is `(B-1)*P*2*heads*head_width*bytes_per_element`. This last statement excludes all overhead, and sharing is not authorized solely by identical bytes.

The checks were created for the publication audit, not copied from the historical implementations. They demonstrate limited identities, not new architectures, new training methods, trained models, or superior Transformer performance. They cannot substitute for historical replication. The numerical test uses a fixed seed and a 2e-12 absolute tolerance; exact rational and integer identities have no numerical tolerance.
