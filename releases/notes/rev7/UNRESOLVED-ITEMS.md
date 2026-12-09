# rev7 unresolved items

1. **Old Nemotron row still pinned to a deleted commit.** `nemotron-3.5-bolt-e4b_q4_k_m_light_text_8k_llamacpp_win_cuda` (rank 5) cannot be downloaded; the `_v2` row supersedes it. Until a reviewer deprecates it (row_status = deprecated), `tools/check_pins.py` will report INCONCLUSIVE on every run and scheduled runs will stop at the baseline. Suggested fix (owner decision): deprecate the old row in the next release, and/or teach `check_pins.py` to treat a deleted commit on a row that is superseded in the same file as a known, reported state.
2. **Qwen4 runtime not established.** Needs llama.cpp from PR #33626 onwards (`qwen4exp`); split-file loading, Engram SSD streaming (`--load-mode mmap --lazy-mode on`), chat template / reasoning controls and performance in the app's packaged runtime are for the Manager coder to verify. No app support, runtime compatibility or local testing claimed.
3. **Qwen4 memory unknown.** Estimator v0.2 does not support `qwen4exp`; `memory_source_urls` blank (`SOURCE_GAPS`); no budgets (`CAPACITY_UNKNOWN`). Manager testing (16 GB laptop: UD-Q3_K_XL; RTX 5090: UD-Q4_K_XL; CPU-only 32 GB laptop: a smaller quant) should supply measured figures.
4. **Disk/SSD requirement** not representable in schema v6 (Engram is read from SSD). Schema proposal for the app team.
5. **Engram de-duplication**: four quants share a byte-identical IQ4_NL Engram shard; the app could store it once.
6. **Vision**: mmproj not included (text-only rows).
7. Carried over: Qwen-Image runtime/flow-shift contract pending; MiniMax-H3-Image licence decision; capacity budgets for rev6 rows.
