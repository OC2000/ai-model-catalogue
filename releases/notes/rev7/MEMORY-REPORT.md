# rev7 memory report

- Nemotron-3.5-Bolt-E4B `_v2`: estimate carried from the superseded row (6.1–7.6 GiB, estimator v0.2, 8K) because the model config is byte-identical and the file differs by 416 metadata bytes; weights figure in `memory_assumptions` updated to 6,180,446,624 bytes. No budget set.
- Qwen4-35B-A3B (5 rows): **not estimated** (architecture `qwen4exp` unsupported by estimator v0.2). Shard sizes recorded in `memory_assumptions`. Unsloth's published tiers are RAM+VRAM combined, not VRAM; the weights shard alone exceeds a 12 GB (UD-IQ2_XXS is 11.06 GiB) or 16 GB (UD-Q3_K_XL is 18.03 GiB) GPU once runtime overhead is added, so partial CPU offload is expected there. No budgets set; published budgets unchanged.
