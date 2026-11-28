# Selected related work

These are comparison targets, not evidence that TER reproduces or improves their results. The search was selective, not an exhaustive 2026 priority review.

- [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness (2022)](https://arxiv.org/abs/2205.14135) — AG01; exact GPU attention baseline.
- [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints (2023)](https://arxiv.org/abs/2305.13245) — AG01/AG10; head-sharing baseline.
- [Fast Transformer Decoding: One Write-Head is All You Need (2019)](https://arxiv.org/abs/1911.02150) — AG10; single KV head.
- [Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention (2020)](https://arxiv.org/abs/2006.16236) — AG01/AG03; linear attention.
- [Mamba: Linear-Time Sequence Modeling with Selective State Spaces (2023)](https://arxiv.org/abs/2312.00752) — AG03; selective SSM.
- [Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality (2024)](https://arxiv.org/abs/2405.21060) — AG03; structured duality.
- [Retentive Network: A Successor to Transformer for Large Language Models (2023)](https://arxiv.org/abs/2307.08621) — AG03; retention.
- [Parallelizing Linear Transformers with the Delta Rule over Sequence Length (2024)](https://arxiv.org/abs/2406.06484) — AG03; delta-rule memory.
- [RWKV: Reinventing RNNs for the Transformer Era (2023)](https://arxiv.org/abs/2305.13048) — AG03; recurrent language model.
- [Longformer: The Long-Document Transformer (2020)](https://arxiv.org/abs/2004.05150) — AG01/AG02; sliding and global attention.
- [Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity (2021)](https://arxiv.org/abs/2101.03961) — AG04/AG05; sparse experts.
- [Efficient softmax approximation for GPUs (2016)](https://arxiv.org/abs/1609.04309) — AG09; adaptive softmax.
- [Fast Inference from Transformers via Speculative Decoding (2022)](https://arxiv.org/abs/2211.17192) — AG10; exact speculative sampling.
- [Efficient Memory Management for Large Language Model Serving with PagedAttention (2023)](https://arxiv.org/abs/2309.06180) — AG10; KV memory management and sharing.
- [Adafactor: Adaptive Learning Rates with Sublinear Memory Cost (2018)](https://arxiv.org/abs/1804.04235) — AG08; factored optimizer state.
- [GaLore: Memory-Efficient LLM Training by Gradient Low-Rank Projection (2024)](https://arxiv.org/abs/2403.03507) — AG08; gradient low-rank projection.
- [KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache (2024)](https://arxiv.org/abs/2402.02750) — AG10; KV quantization.
- [Adaptive Computation Time for Recurrent Neural Networks (2016)](https://arxiv.org/abs/1603.08983) — AG05; adaptive compute.
- [MEGABYTE: Predicting Million-byte Sequences with Multiscale Transformers (2023)](https://arxiv.org/abs/2305.07185) — AG06; fixed patches.
- [Byte Latent Transformer: Patches Scale Better Than Tokens (2024)](https://arxiv.org/abs/2412.09871) — AG06; learned/variable patching.
- [Infinite Retrieval: Attention Enhanced LLMs in Long-Context Processing (2025)](https://arxiv.org/abs/2502.12962) — AG02; more recent long-context retrieval.

Additional baseline families: PyTorch SDPA (https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html), exact prefix caching (https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/), fixed and random routing, compact SwiGLU and MKN. No paper code or text is redistributed.

## Additional recent comparison targets (third audit)

- [FlashAttention-3 (2024)](https://arxiv.org/abs/2407.08608): hardware-aware exact attention; a CPU-only SDPA benchmark cannot establish a GPU speed advantage over this baseline.
- [PackInfer (2026)](https://arxiv.org/abs/2602.06072): heterogeneous batching and shared-prefix-aware scheduling. Ideal payload accounting alone is not an evaluation of real serving systems.
- [The Kernel Reality Check (November 2026 preprint)](https://arxiv.org/abs/2611.22947): reports limited realized efficiency gains for kernel approximations against optimized exact attention under its evaluation conditions. Treat this as reported external evidence, not a universal refutation or a reproduction by TER.
