# rev9 memory report

Estimator v0.2 (`tools/estimation/vram_estimate.py`), 8192 tokens, f16 KV, full GPU offload, text only.
Low = weights + KV + recurrent state; high = low + n_vocab x 512 x 4 logits + 1 GiB allowance. Rounded up to 0.1 GiB.
Estimates, not measurements. Reproduce: `python3 releases/notes/rev9/provenance/estimate_new_rows.py`.

| Row | Weights | KV (8K) | State | Low | High | Config (pinned) |
|---|---|---|---|---|---|---|
| Flint 1.1 Q4_K_M | 21.78 GiB | 0.253 GiB | 0 | 22.035 -> 22.1 | 23.321 -> 23.4 | RecursiveSI/flint-v1.1 @db1fdc0f (added) |
| Ternary Bonsai 2.5 27B Q2_0 | 7.15 GiB | 0.500 GiB | 0.146 GiB | 7.792 -> 7.8 | 9.266 -> 9.3 | Qwen/Qwen3.8-27B @37561816 (publisher states the architecture is unchanged; PrismML publishes no config) |
| Nanbeige4.3-3B Q4_K_M | 2.60 GiB | – | – | unknown | unknown | `num_loops = 2` not modelled |
| Nanbeige4.3-3B Q6_K | 3.47 GiB | – | – | unknown | unknown | `num_loops = 2` not modelled |
| Cohere Transcribe 2 Q8_0 + encoder | 2.11 GiB | – | – | unknown | unknown | encoder-decoder ASR not modelled |
| Cohere Transcribe 2 Nano Q8_0 + encoder | 0.44 GiB | – | – | unknown | unknown | encoder-decoder ASR not modelled |
| Ideogram 4.6 dev Q4_K_M pipeline | 10.41 GiB (all components) | – | – | unknown | unknown | no sd.cpp pipeline method; weights-only sum in `reports/2026-12-14-rev9/estimates.txt` |

Caveats: Flint estimate keeps all 256 experts on the GPU (CPU expert offload not modelled). Bonsai's Hadamard activation buffers are not modelled.
No budget was set, lowered or edited. Existing-row estimates: `reports/2026-12-14-rev9/estimates.txt` (unchanged from baseline).
