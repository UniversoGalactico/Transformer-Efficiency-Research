# Transformer Efficiency Research (TER)

**Project status: Research prototype — development temporarily paused.**

**Publication status: research archive with runnable mathematical checks; authorized for public distribution under Apache-2.0.**

TER studies the cost of attention, feed-forward blocks, training and autoregressive inference. Dense attention compares token pairs, feed-forward blocks perform large matrix operations, and inference retains key/value (KV) tensors. Reducing any one of these costs does not guarantee better wall-clock time or prediction quality.

Ten exploratory workstreams tested different tradeoffs on small models and mostly CPU experiments. This archive makes the questions, reported observations, failures and evidence status understandable. It is not a trained model, production library, or proof of a superior Transformer. Historical implementation, datasets, weights and raw results are **not included** because their redistribution rights and dependencies have not yet been established. No original project files are being released by default.

| Workstream | Topic | Main lesson |
|---|---|---|
| [AG01](research/AG01/README.md) | Attention | Faster isolated kernel but higher RSS; downstream local-only control wins; long-range retrieval failures. |
| [AG02](research/AG02/README.md) | Selective retrieval | Dense control with same episodic bias is stronger; finite-capacity indexes lose information. |
| [AG03](research/AG03/README.md) | Hybrid sequence models | Detailed dependent-project results and code withheld; no public independent replication. |
| [AG04](research/AG04/README.md) | Feed-forward layers | Compact control faster (11818 vs 11584 tokens/s); triple-product expressivity limitation. |
| [AG05](research/AG05/README.md) | Adaptive computation | Worse loss, similar elapsed time; routing not robustly better than random. |
| [AG06](research/AG06/README.md) | Sequence compression | 11% more parameters; at 512000 bytes BPE wins (3.0224 vs 3.3025 BPB). |
| [AG07](research/AG07/README.md) | Learning efficiency | Only benefits redundancy; overhead without duplicates; no evidence of lower sample complexity. |
| [AG08](research/AG08/README.md) | Training optimization | RSS barely changes; smaller batches slower; other tasks lose quality. |
| [AG09](research/AG09/README.md) | Output prediction | Interval vs MKN includes zero; second seed at 25 s does not beat MKN; table costs memory. |
| [AG10](research/AG10/README.md) | Inference | At B=1 shared slower; gain depends on identical authorized prefix and deployment. |

## Start here

- [Getting started](docs/GETTING_STARTED.md) — inspect the registry and run the local checks.
- [Scientific status](docs/SCIENTIFIC_STATUS.md) — evidence levels and the compatibility reproduction.
- [Research map](RESEARCH_MAP.md) — IDs linking claims, experiments and negative findings.
- [Related work](docs/RELATED_WORK.md), [limitations](docs/LIMITATIONS.md), [roadmap](docs/ROADMAP.md).
- [AGENTS.md](AGENTS.md) and [llms.txt](llms.txt) for machine readers.

```sh
python tools/validate_registry.py
python -m unittest discover -s tests -v
```

These commands check the archive, not a language model. Run `python examples/reference_checks.py` to reproduce three standalone arithmetic checks (728 cases). See [public reference checks](docs/PUBLIC_REFERENCE_CHECKS.md). The original compatibility experiment is summarized separately and cannot be rerun using this archive alone. Research feedback is welcome, but active maintenance is not guaranteed. AI tools assisted the original research and this documentation; human authorship and rights are not presumed.

## Introducción en español

TER explora cómo disminuir los costes de entrenamiento e inferencia de Transformers sin confundir ahorro de memoria con mejora de calidad. Esta edición de investigación incluye comprobaciones matemáticas ejecutables y conserva una síntesis de las diez líneas, sus límites y resultados negativos. El código histórico, los pesos y los datos no se incluyen hasta acreditar permisos. No demuestra superioridad general. El desarrollo está temporalmente suspendido.

## Licensing

The owner, UniversoGalactico, authorized public distribution of eligible new code and documentation under Apache-2.0; see [LICENSE](LICENSE). This grant covers only rights actually held by the licensor. No rights over excluded historical software, data, weights or third-party material are granted. See [legal status](legal/PUBLICATION_STATUS.md).

## Second audit

See [the second audit](docs/SECOND_AUDIT.md) for selected historical metric cross-checks, 3,086 original-code synthetic configurations, three newly reproduced boundary failures, a known numerical counterexample, private-patch regression, additional workstream suites, and the isolated attention rerun. The archive contains historical summaries and newly written reference checks; the historical source and proposed fixes remain private.
