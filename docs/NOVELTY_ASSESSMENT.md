# Novelty assessment

No new scientific discovery is established. Related work demonstrates that the broad ideas have substantial prior art. This is a preliminary classification of research lines, not a patent or priority opinion.

- **AG01**: Variant of existing attention approximations. Faster isolated kernel but higher RSS; downstream local-only control wins; long-range retrieval failures.
- **AG02**: Combination of learned indexing and episodic retrieval. Dense control with same episodic bias is stronger; finite-capacity indexes lose information.
- **AG03**: Experimental combination; novelty unestablished. Detailed dependent-project results and code withheld; no public independent replication.
- **AG04**: Variant of structured gated FFN. Compact control faster (11818 vs 11584 tokens/s); triple-product expressivity limitation.
- **AG05**: Variant of adaptive computation. Worse loss, similar elapsed time; routing not robustly better than random.
- **AG06**: Variant of hierarchical byte patching. 11% more parameters; at 512000 bytes BPE wins (3.0224 vs 3.3025 BPB).
- **AG07**: Independent empirical check of exact computation reuse. Only benefits redundancy; overhead without duplicates; no evidence of lower sample complexity.
- **AG08**: Variant of optimizer-state compression. RSS barely changes; smaller batches slower; other tasks lose quality.
- **AG09**: Combination of adaptive softmax and statistical models. Interval vs MKN includes zero; second seed at 25 s does not beat MKN; table costs memory.
- **AG10**: Independent empirical test of prefix sharing. At B=1 shared slower; gain depends on identical authorized prefix and deployment.
