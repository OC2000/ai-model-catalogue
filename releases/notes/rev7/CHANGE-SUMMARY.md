# rev7 change summary (owner-directed update 2026-12-09)

Proposed: `releases/ai-model-catalogue-v6-20261209-rev7.csv`, 47 rows, 161,735 bytes,
SHA-256 `171846450980f1d42d1c4e44895fdd200e2fbdb2b8103baa021ea33ad7aa5725`.
Baseline: accepted rev6 (`726c097e…2b2887`, 140,243 bytes), unchanged: every rev6 row is byte-identical in rev7.

## Why this run was owner-directed
The scheduled run of 2026-12-07 stopped at the baseline: NVIDIA rewrote the history of
`nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB` (and `-BF16`) on 2026-12-04, so rev6's pin (commit `0e5d71fc`) no longer exists
and its download returns 403. `tools/check_pins.py` reports this as INCONCLUSIVE (Hub 404 "Invalid rev id"). After verification
(below) the owner directed this release on 2026-12-09: supersede the Nemotron row and add official Qwen4 quants.
The pin check on rev7 is INCONCLUSIVE **only** for that old, superseded rev6 row (kept as the runbook requires); all 83 other
components, including all 11 new ones, are same-commit with verified destination access.

## Superseding row
| Category | Rank | Row | Pin |
|---|---|---|---|
| light_text | 8 | `nemotron-3.5-bolt-e4b_q4_k_m_light_text_8k_llamacpp_win_cuda_v2` supersedes `…_win_cuda` (rank 5, kept) | nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB @f42033d1, 6,180,446,624 bytes, SHA-256 813360d2… |

Verification of the re-upload (no weights downloaded): same publisher, filename and licence (OpenMDW-1.1); the BF16 repo's
`config.json` is byte-identical to the estimator's pinned copy (SHA-256 6f7a13f1…); the new GGUF header (metadata only, range request)
shows gemma4, 42 blocks, 65,536 context, 720 tensors, Q4_K_M; its chat template equals NVIDIA's current `chat_template.jinja`;
the tensor-data region has the same length as before, so the +416 bytes are in the metadata header. Tensor bytes could not be
compared because the old file is gone. `tools/estimation/configs.tsv` re-pinned to the BF16 repo's new commit 45cdd367 (same config SHA-256).

## New research rows: Qwen4-35B-A3B, Unsloth official quants (heavy_text, appended)
Each row = two shards in `unsloth/Qwen4-35B-A3B-GGUF` @252c8a4e: weights + Engram (n-gram table). Licence Apache-2.0 (Qwen).

| Rank | Quant | Weights shard | Engram shard | Total | Indicative tier (not a budget) |
|---|---|---:|---:|---:|---|
| 19 | UD-IQ2_XXS | 11,876,524,128 (11.06 GiB) | 11,520,258,240 IQ4_NL | 23.4 GB | 12 GB RAM+VRAM |
| 20 | UD-Q3_K_XL | 19,360,743,520 (18.03 GiB) | 11,520,258,240 IQ4_NL | 30.9 GB | 16 GB GPU (partial offload) |
| 21 | UD-IQ4_XS | 20,516,282,464 (19.11 GiB) | 11,520,258,240 IQ4_NL | 32.0 GB | 24 GB |
| 22 | UD-Q4_K_XL | 24,719,106,144 (23.02 GiB) | 11,520,258,240 IQ4_NL | 36.2 GB | 32 GB |
| 23 | UD-Q5_K_XL | 27,838,636,640 (25.93 GiB) | 15,360,344,256 Q5_1 | 43.2 GB | 48 GB+ (product team) |

The IQ4_NL Engram shard has the same SHA-256 (419b9385…) in all four quants that use it.

## Policy
No abliterated/uncensored rows added (owner decision 2026-12-09, PR #18). Existing two such rows unchanged.

## Ranking proposals
Not applied; filed as GitHub issue "Ranking proposals 2026-12-09".
