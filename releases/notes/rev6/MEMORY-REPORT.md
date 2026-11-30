# rev6 memory report

Estimator v0.2 (`tools/estimation/vram_estimate.py`), 8192 tokens, f16 KV, full GPU offload, text only.
Low = weights + KV + recurrent state; high = low + n_vocab x 512 x 4 logits + 1 GiB allowance. Rounded up to 0.1 GiB.
Estimates, not measurements. Reproduce: `python3 releases/notes/rev6/provenance/estimate_new_rows.py`.

| Row | Weights | KV (8K) | State | Low | High | Config (pinned) |
|---|---|---|---|---|---|---|
| Qwen3.5-4B Q4_K_M | 2.82 GiB | 0.250 GiB | 0.049 GiB | 3.123 -> 3.2 | 4.597 -> 4.6 | Qwen/Qwen3.5-4B @851bf6e8 |
| DeepSeek-V4-Pro-Qwen3.5-9B Heretic Q4_K_M | 5.38 GiB | 0.250 GiB | 0.049 GiB | 5.682 -> 5.7 | 7.156 -> 7.2 | xtools-at/...-heretic @fbccdc6a |
| Inkling 2 Mini Uncensored AD-Q4_K | 15.39 GiB | – | – | unknown | unknown | inkling2_loop unsupported |
| VibeVoice-ASR Q4_K_M + mmproj | 5.14 GiB | – | – | unknown | unknown | audio projector not modelled |
| Higgs Audio v3 STT Q4_K_M + mmproj | 1.84 GiB | – | – | unknown | unknown | audio projector not modelled |

Configs added to `tools/estimation/configs.tsv` with commit and SHA-256. No budget was set, lowered or edited.
Existing-row estimates: `reports/2026-11-30-rev6/estimates.txt` (unchanged from baseline).
