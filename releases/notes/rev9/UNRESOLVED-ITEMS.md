# rev9 unresolved items

1. **Runtime builds not established** (no app support, runtime compatibility or local testing claimed for any row):
   Nanbeige4.3 (publisher: llama.cpp ">= v0.4.0" with `nanbeige` architecture); Flint 1.1 (llama.cpp PR #30928);
   Ternary Bonsai Q2_0 (stock llama.cpp b11556+; older builds load it silently and produce garbage, so the app's bundled build matters);
   Cohere Transcribe 2 / Nano (llama.cpp PR #34034, `/v1/audio/transcriptions`); Ideogram 4.6 (stable-diffusion.cpp, build not pinned).
2. **Memory unknown** for Nanbeige (looped), both Cohere rows (encoder-decoder ASR) and Ideogram (no pipeline method): `CAPACITY_UNKNOWN` + `SOURCE_GAPS`.
3. **Cohere GGUFs converted from an older upstream commit** (ggml-org `.src_sha`: 2B e317dfd3, Nano bb5db01c; upstream heads now 9a3e4a35 / 6ae4cfe3). Weight equality with the current head not checked. Word timestamps / forced alignment not available in these conversions.
4. **Ideogram 4.6 dev**: Non-Commercial licence; original repository is gated (licence acceptance) and its card is not readable anonymously, so parameter count (9.28B) is from Hub metadata. Scheduler `logit_normal` has no schema field. Offload mode not established (the sd.cpp example uses `--offload-to-cpu`).
5. **Ternary Bonsai**: memory layout borrowed from Qwen3.8-27B on the publisher's statement; confirm against the GGUF header when the app team measures it.
6. **Not added (evidence or policy)**: MedGemma 2 (gated, Health AI Developer Foundations terms, specialised medical use; owner decision needed); Ming-Image 0.2 Design, Retro Diffusion rd-flow-64, SenseNova-Realita (no sd.cpp-supported GGUF / ComfyUI-only); granite-vision 5.0, Molmo3, ERNIE-5.5-Flash (no fitting category or no GGUF); all abliterated/uncensored/fine-tune leads of Qwen4 (RUNBOOK 2026-12-09). **No light_image_generation candidate** had primary-source evidence this week.
7. Carried over: Qwen-Image runtime/flow-shift contract pending (rows unchanged); Qwen4 runtime and memory (rev7 items 2-6); MiniMax-H3-Image licence decision; capacity budgets for rev6/rev7 rows.
