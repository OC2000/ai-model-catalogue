# rev6 change summary (scheduled update run 2026-11-30)

Proposed: `releases/ai-model-catalogue-v6-20261130-rev6.csv`, 41 rows, 140,243 bytes,
SHA-256 `726c097ea1d8385eec25aa1c808ab17210230b39f1290abe29a24a094f2b2887`.
Baseline: accepted rev5 (`2859c484…2b50`, 125,425 bytes), unchanged: every rev5 line is byte-identical in rev6.

## Existing pins
All 66 rev5 components: same commit, size and SHA-256 match, destination access verified
(`reports/2026-11-30-baseline/`). No `changed-upstream` or `removed-upstream` drift, so no replacement row is proposed.

## New research rows (appended at the end of their category; no existing rank changed)

| Category | Rank | Row | Files (repo @ commit) | Bytes | Estimate (8K, v0.2) |
|---|---|---|---|---|---|
| light_text | 6 | Qwen3.5-4B Q4_K_M | ggml-org/Qwen3.5-4B-GGUF @8d43d974 | 3,032,091,584 | 3.2–4.6 GiB |
| light_text | 7 | DeepSeek-V4-Pro-Qwen3.5-9B Uncensored Heretic Q4_K_M (abliterated) | mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF @a713868a | 5,780,092,768 | 5.7–7.2 GiB |
| heavy_text | 18 | Inkling 2 Mini Uncensored AD-Q4_K (uncensored) | AtomicChat/Inkling-2-Mini-Uncensored-GGUF @08c8d66f | 16,525,559,776 | unknown (inkling2_loop unsupported) |
| transcription | 3 | VibeVoice-ASR Q4_K_M + Q8_0 mmproj | ggml-org/VibeVoice-ASR-GGUF @e010fe1a | 4,683,072,192 + 840,093,952 | unknown (audio projector not modelled) |
| transcription | 4 | Higgs Audio v3 STT Q4_K_M + Q8_0 mmproj | ggml-org/higgs-audio-v3-stt-GGUF @8af2ec73 | 1,282,435,456 + 696,246,528 | unknown (audio projector not modelled) |

Each file: full commit, exact filename, size and publisher SHA-256 from the Hub model detail, cross-checked
against the tree listing; anonymous download verified at the CDN destination by a 1-byte range request whose
total matches the pinned size. No weights downloaded. Specs and outputs: `provenance/*.spec.json`, `*.out.json`.
Build: `python3 releases/notes/rev6/provenance/build_rev6.py $(cat releases/notes/rev6/provenance/reviewed_utc.txt)`.

Licences follow the original models: Qwen3.5 (Apache-2.0), Inkling 2 Mini (Apache-2.0, LICENSE in the AtomicChat repo),
VibeVoice-ASR (MIT), Higgs Audio v3 STT (Apache-2.0).

## Categories with no addition
- light_image_generation: no lead with a primary-source runtime recipe and a licence basis.
- heavy_image_generation: MiniMax-H3-Image (unsloth GGUF) now has a stable-diffusion.cpp recipe, but is **held for an owner decision**: its licence grants rights only outside the EU, UK, Republic of Korea and USA (see UNRESOLVED-ITEMS). Qwen-Image rows untouched (runtime/flow-shift contract still pending).

## Ranking proposals
Not applied; filed as GitHub issue "Ranking proposals 2026-11-30".
