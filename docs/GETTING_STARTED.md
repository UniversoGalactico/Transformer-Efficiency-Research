# Getting started

Use Python 3.10 or newer; no packages, data, GPU, credentials or network access are needed for the registry tools. From the repository root run `python tools/validate_registry.py` and `python -m unittest discover -s tests -v`. Read the ten workstream summaries and inspect the JSON registries. This package does not install an experimental Transformer. To reproduce historical work, obtain independently cleared code and data, isolate each workstream in its own environment, and match configuration before interpreting results.

## Runnable public reference checks

`python examples/reference_checks.py` runs three small, standard-library mathematical checks with synthetic inputs. See [scope and interpretation](PUBLIC_REFERENCE_CHECKS.md). These do not reproduce the withheld model implementation.
