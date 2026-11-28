# Negative findings

These limitations are reported historical observations, not general impossibility proofs.

- `TER-AG01-N001`: Faster isolated kernel but higher RSS; downstream local-only control wins; long-range retrieval failures.
- `TER-AG02-N001`: Dense control with same episodic bias is stronger; finite-capacity indexes lose information.
- `TER-AG03-N001`: Detailed dependent-project results and code withheld; no public independent replication.
- `TER-AG04-N001`: Compact control faster (11818 vs 11584 tokens/s); triple-product expressivity limitation.
- `TER-AG05-N001`: Worse loss, similar elapsed time; routing not robustly better than random.
- `TER-AG06-N001`: 11% more parameters; at 512000 bytes BPE wins (3.0224 vs 3.3025 BPB).
- `TER-AG07-N001`: Only benefits redundancy; overhead without duplicates; no evidence of lower sample complexity.
- `TER-AG08-N001`: RSS barely changes; smaller batches slower; other tasks lose quality.
- `TER-AG09-N001`: Interval vs MKN includes zero; second seed at 25 s does not beat MKN; table costs memory.
- `TER-AG10-N001`: At B=1 shared slower; gain depends on identical authorized prefix and deployment.

## Same-auditor boundary checks (PRELIMINARY)

These findings were reproduced by the publication auditor, not independently replicated by an external researcher. Historical source and proposed fixes are not distributed.

- `TER-AG10-N002`: Contiguous caller-owned prefix tensors alias stored cache. Mutating caller inputs changes output; original documents trusted immutable input precondition. Private proposed fix clones inputs.
- `TER-AG10-N003`: Appending suffixes with incompatible dtype silently casts. Private proposed fix rejects dtype/device mismatch.
- `TER-AG09-N004`: Chunked loss silently accepts labels outside vocabulary. Private proposed fix validates labels, chunk size and shapes.

See [second audit](SECOND_AUDIT.md) for scope.
