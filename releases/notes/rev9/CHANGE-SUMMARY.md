# rev9 change summary (scheduled update run 2026-12-14)

Proposed: `releases/ai-model-catalogue-v6-20261214-rev9.csv`, 54 rows, 185,815 bytes,
SHA-256 `238e133033b9fdb52c84d8fcb2ed784077d378f293e7e7acfd4812408432badb`.
Baseline: accepted rev8 (`2cbf2602…c497e`, 161,797 bytes; baseline check passed, `reports/2026-12-14-baseline/`).

**7 rows added, 0 superseded, 47 unchanged (byte-for-byte), no rank changed.** Every new row is `row_status = research`, appended at
the end of its category, all files pinned (commit, exact filename, size, publisher SHA-256) with download access verified by a
1-byte range request (no weights downloaded). Build: `provenance/build_rev9.py` (asserts every existing row is unchanged).

| New row | Category (rank) | Files | Memory estimate |
|---|---|---:|---|
| Nanbeige4.3-3B Q4_K_M (publisher GGUF) | light_text (9) | 2.79 GB | unknown (looped architecture) |
| Nanbeige4.3-3B Q6_K (publisher GGUF, publisher's recommended tier) | light_text (10) | 3.72 GB | unknown (looped architecture) |
| Flint 1.1 (Recursive, 39.8B-A2.5B MoE) Q4_K_M, ggml-org | heavy_text (24) | 23.39 GB | 22.1-23.4 GiB VRAM (8K) |
| Ternary Bonsai 2.5 27B Q2_0 (PrismML, publisher GGUF) | heavy_text (25) | 7.67 GB | 7.8-9.3 GiB VRAM (8K) |
| Cohere Transcribe 2 Q8_0 + Q8_0 encoder, ggml-org | transcription (5) | 2.27 GB | unknown |
| Cohere Transcribe 2 Nano Q8_0 + Q8_0 encoder, ggml-org | transcription (6) | 0.47 GB | unknown |
| Ideogram 4.6 dev Q4_K_M (leejet, sd.cpp) + Qwen3-VL-8B Q4_K_M + FLUX.2 VAE | heavy_image_generation (8) | 11.17 GB | unknown |

No capacity budget (`required_free_vram_gib`, `required_free_host_ram_gib`, `fit_budget_basis`) was set on any row.
Qwen-Image rows untouched (runtime/flow-shift contract still pending). No abliterated/uncensored variants added (RUNBOOK owner decision 2026-12-09).

## Pin drift
None actionable. The only `changed-upstream` file is the already-deprecated Nemotron row (retired, superseded by `_v2` in rev7).
11 `unchanged-newer-commit` components (Qwen4 shards, Inkling 2 Mini Uncensored): no change (RUNBOOK rule 2).

## Tooling
`tools/estimation/configs.tsv` + `configs/RecursiveSI_flint-v1.1.json`: Flint 1.1 config pinned (commit db1fdc0f, SHA-256 a57c33d1…).
