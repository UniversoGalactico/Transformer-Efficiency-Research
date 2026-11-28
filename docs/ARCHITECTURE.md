# Architecture and scope

The historical project is a collection of separately developed experiments, not a unified architecture.

```mermaid
flowchart LR
 A[Token representation / AG06] --> B[Attention AG01 / AG02 / AG03]
 B --> C[Feed-forward AG04]
 C --> D[Output AG09]
 E[Adaptive compute AG05] -.-> B
 F[Learning AG07 and optimizer AG08] -.-> C
 D --> G[Inference AG10]
```

This map shows areas of investigation, not implemented integration. Different tokenizers, model states and benchmarks can invalidate a combination. The reference family in the original fusion used SDPA, RoPE, RMSNorm, SwiGLU, tied embeddings and AdamW.
