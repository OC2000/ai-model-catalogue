"""Build rev6 from accepted rev5: append five research rows at the end of their categories. rev5 is not modified.
usage: python3 releases/notes/rev6/provenance/build_rev6.py <reviewed_utc>"""
import csv, io, json, hashlib, sys
SRC = "releases/ai-model-catalogue-v6-20261127-rev5.csv"
DST = "releases/ai-model-catalogue-v6-20261130-rev6.csv"
P = "releases/notes/rev6/provenance/"
NOW = sys.argv[1]
raw = open(SRC, newline="").read()
rd = csv.DictReader(io.StringIO(raw)); cols = rd.fieldnames; rows = list(rd)
before = {r["entry_id"]: dict(r) for r in rows}
changes = []

def files(key):
    return json.load(open(P + key + ".out.json"))["required_files_json"]

def nextrank(cat):
    return str(max(int(x["category_preference_order"]) for x in rows if x["category"] == cat) + 1)

EST = ("VRAM estimator v0.2 (tools/estimation/vram_estimate.py), 8192 tokens, f16 KV cache, full GPU offload, text only (no mmproj). "
       "Low = weights + KV + recurrent state; high = low + logits/compute allowance + 1 GiB. An estimate, not a measured or lower-bound figure.")
NOBUDGET = ("No free-VRAM or host-RAM budget is set (capacity policy: errors-only gating; budgets are not invented), "
            "so this row is not offered as a hardware match.")
HF = "https://huggingface.co/"
new = [
  dict(key="qwen35_4b", entry_id="qwen3.5-4b_q4_k_m_light_text_8k_llamacpp_win_cuda", model_id="Qwen/Qwen3.5-4B",
       variant_id="qwen3.5-4b_q4_k_m_gguf", model_name="Qwen3.5-4B (Q4_K_M, 8K Context)", publisher="Qwen",
       category="light_text", cap="text_generation", total="4", active="4", quant="Q4_K_M", arch="qwen35", low="3.2", high="4.6", ctx="8192",
       repo="ggml-org/Qwen3.5-4B-GGUF",
       assume="Hybrid Gated DeltaNet / gated attention; recurrent state f32. Weights 3,032,091,584 bytes (2.82 GiB).",
       desc="4B Qwen3.5 hybrid-attention model, Q4_K_M GGUF converted by ggml-org; newer generation than the catalogued Qwen3-4B.",
       best="8 GB-class GPUs wanting a small, current Qwen model for chat and tool use.",
       lim="Research row: text-only (vision mmproj excluded); llama.cpp build compatibility and quality not tested here. Does not replace Qwen3-4B; any re-ranking is a proposal.",
       lic="Apache-2.0", lic_url=HF + "Qwen/Qwen3.5-4B/blob/main/LICENSE",
       mem_src=HF + "Qwen/Qwen3.5-4B", srcs=HF + "Qwen/Qwen3.5-4B;" + HF + "ggml-org/Qwen3.5-4B-GGUF"),
  dict(key="dsq9b_heretic", entry_id="deepseek-v4-pro-qwen3.5-9b-uncensored-heretic_q4_k_m_light_text_8k_llamacpp_win_cuda",
       model_id="xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic", variant_id="deepseek-v4-pro-qwen3.5-9b-uncensored-heretic_q4_k_m_gguf",
       model_name="DeepSeek-V4-Pro-Qwen3.5-9B Uncensored Heretic (Q4_K_M, 8K Context)", publisher="xtools-at",
       category="light_text", cap="text_generation", total="9", active="9", quant="Q4_K_M", arch="qwen35", low="5.7", high="7.2", ctx="8192",
       repo="mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF",
       assume="Config pinned from xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (same text layout as Qwen3.5-9B). Weights 5,780,092,768 bytes (5.38 GiB).",
       desc="Decensored (Heretic ablation) build by xtools-at of Jackrong's DeepSeek-V4-Pro-distilled Qwen3.5-9B; Q4_K_M GGUF quantized by mradermacher.",
       best="Abliterated/uncensored light-text option for 8-12 GB GPUs (owner decision to include such variants).",
       lim=("Research row: refusal behaviour deliberately reduced by the publisher (3/100 refusals reported vs 100/100 for its base); outputs are not safety-filtered. "
            "Derivative chain Qwen/Qwen3.5-9B -> Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B -> xtools-at heretic -> mradermacher GGUF; quality and llama.cpp compatibility not tested here. Text-only (mmproj excluded)."),
       lic="Apache-2.0", lic_url=HF + "Qwen/Qwen3.5-9B",
       mem_src=HF + "xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic",
       srcs=HF + "xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic;" + HF + "Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B;" + HF + "Qwen/Qwen3.5-9B;" + HF + "mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF"),
  dict(key="inkling_unc", entry_id="inkling-2-mini-uncensored_ad_q4_k_heavy_text_llamacpp_win_cuda", model_id="AtomicChat/Inkling-2-Mini-Uncensored-GGUF",
       variant_id="inkling-2-mini-uncensored_ad_q4_k_gguf", model_name="Inkling 2 Mini Uncensored (AD-Q4_K)", publisher="AtomicChat",
       category="heavy_text", cap="text_generation", total="26.4", active="3.4", quant="AD-Q4_K", arch="inkling2_loop", low="", high="", ctx="",
       repo="AtomicChat/Inkling-2-Mini-Uncensored-GGUF",
       assume="",
       desc="AtomicChat's uncensored edit of Thinking Machines' Inkling 2 Mini (looped MoE, 26.4B total / 3.4B active), pre-merged AD-Q4_K GGUF.",
       best="Unknown until memory is established; abliterated/uncensored counterpart of the catalogued Inkling 2 Mini row (16.5 GB file).",
       lim=("Memory unknown: the looped architecture (inkling2_loop) is not supported by estimator v0.2. Publisher states llama.cpp b12600 or newer is required "
            "(not verified here; no runtime compatibility claimed). Refusal behaviour deliberately reduced; outputs are not safety-filtered. Text-only (mmproj excluded)."),
       lic="Apache-2.0", lic_url=HF + "thinkingmachines/Inkling-2-Mini",
       mem_src="", srcs=HF + "AtomicChat/Inkling-2-Mini-Uncensored-GGUF;" + HF + "thinkingmachines/Inkling-2-Mini"),
  dict(key="vibevoice", entry_id="vibevoice-asr_q4_k_m_transcription_llamacpp_win_cuda", model_id="microsoft/VibeVoice-ASR-HF",
       variant_id="vibevoice-asr_q4_k_m_gguf", model_name="VibeVoice-ASR (Q4_K_M + Q8_0 audio projector)", publisher="Microsoft",
       category="transcription", cap="speech_to_text", total="", active="", quant="Q4_K_M", arch="qwen2", low="", high="", ctx="",
       repo="ggml-org/VibeVoice-ASR-GGUF",
       assume="",
       desc="Microsoft long-form ASR (up to 60 min single pass, speaker diarization and timestamps, 50+ languages) as llama.cpp GGUF from ggml-org: Q4_K_M decoder plus Q8_0 audio projector.",
       best="Long recordings needing speaker-attributed, timestamped transcripts; unknown hardware fit until memory is established.",
       lim=("Research row: runs through llama.cpp audio input (ggml-org cites llama.cpp PR #32329), not whisper.cpp like the other transcription rows; PR status and minimum build "
            "not verified here and no app support is claimed. Memory not estimated (audio projector and long-audio context not modelled). Parameter count not established from the publisher."),
       lic="MIT", lic_url=HF + "microsoft/VibeVoice-ASR-HF",
       mem_src="", srcs=HF + "microsoft/VibeVoice-ASR-HF;" + HF + "ggml-org/VibeVoice-ASR-GGUF"),
  dict(key="higgs", entry_id="higgs-audio-v3-stt_q4_k_m_transcription_llamacpp_win_cuda", model_id="bosonai/higgs-audio-v3-stt",
       variant_id="higgs-audio-v3-stt_q4_k_m_gguf", model_name="Higgs Audio v3 STT (Q4_K_M + Q8_0 audio projector)", publisher="Boson AI",
       category="transcription", cap="speech_to_text", total="2.68", active="2.68", quant="Q4_K_M", arch="qwen3", low="", high="", ctx="",
       repo="ggml-org/higgs-audio-v3-stt-GGUF",
       assume="",
       desc="Boson AI speech-to-text model (Whisper-Large-v3 encoder + Qwen3 decoder, 2.68B total) as llama.cpp GGUF from ggml-org: Q4_K_M decoder plus Q8_0 audio projector.",
       best="Compact transcription candidate (1.98 GB of files); unknown hardware fit until memory is established.",
       lim=("Research row: runs through llama.cpp audio input (ggml-org cites llama.cpp PR #32329), not whisper.cpp like the other transcription rows; PR status and minimum build "
            "not verified here and no app support is claimed. Memory not estimated (audio projector not modelled)."),
       lic="Apache-2.0", lic_url=HF + "bosonai/higgs-audio-v3-stt",
       mem_src="", srcs=HF + "bosonai/higgs-audio-v3-stt;" + HF + "ggml-org/higgs-audio-v3-stt-GGUF"),
]
template = next(x for x in rows if x["entry_id"].startswith("gemma-4-26b-a4b-it_q4_0"))
for n in new:
    r = {c: "" for c in cols}
    for c in ("file_format", "runtime_name", "backend", "operating_systems", "memory_type", "gpu_count", "offload_mode", "batch_size", "schema_version", "access_requirements"):
        r[c] = template[c]
    assert r["runtime_name"] == "llama.cpp" and r["file_format"] == "gguf"
    fj = files(n["key"])
    assert all(f["revision"] and f["sha256"] and f["size_bytes"] for f in fj), n["key"]
    main = fj[0]; extra = [f"{f['repository_url']}/resolve/{f['revision']}/{f['filename']}" for f in fj[1:]]
    known = bool(n["low"])
    r.update(entry_id=n["entry_id"], model_id=n["model_id"], variant_id=n["variant_id"], model_name=n["model_name"], publisher=n["publisher"],
             category=n["category"], capabilities=n["cap"], parameter_count_billion_total=n["total"], parameter_count_billion_active=n["active"],
             quantization=n["quant"], runtime_version_or_commit="", estimated_peak_vram_gib_low=n["low"], estimated_peak_vram_gib_high=n["high"],
             memory_scope="complete_pipeline" if known else "unknown", memory_evidence_type="derived_estimate" if known else "unknown",
             memory_assumptions=(EST + " " + n["assume"] + " " + NOBUDGET) if known else ("Not estimated: architecture or components unsupported by estimator v0.2. " + NOBUDGET),
             context_tokens=n["ctx"], max_output_tokens=template["max_output_tokens"] if n["cap"] == "text_generation" else "",
             model_page_url=HF + n["model_id"], variant_repo_url=HF + n["repo"], revision=main["revision"], main_weight_filename=main["filename"],
             additional_required_files=";".join(extra), runtime_support_source_url=HF + n["repo"],
             recommendation_reason="New research row (rev6 update run); appended at the end of the category, ranking unchanged pending review.",
             short_description=n["desc"], best_for=n["best"], limitations=n["lim"], license_id=n["lic"], license_url=n["lic_url"],
             checked_date=NOW[:10], memory_source_urls=n["mem_src"] if known else "", other_source_urls=n["srcs"],
             row_status="research", architecture=n["arch"], package_completeness="complete", reviewed_utc=NOW,
             change_note=f"rev6: new research row; {len(fj)} file(s) pinned (commit, exact filename, size, publisher SHA-256; destination access verified by 1-byte range request).",
             category_preference_order=nextrank(n["category"]), required_files_json=json.dumps(fj, separators=(",", ":")))
    rows.append(r)
    changes.append({"entry_id": r["entry_id"], "change": "new research row", "rank": r["category_preference_order"], "category": r["category"],
                    "files": [[f["filename"], f["size_bytes"]] for f in fj]})
order = []
for c in dict.fromkeys(x["category"] for x in rows):
    order += [x for x in rows if x["category"] == c]
for eid, old in before.items():  # existing rows must be byte-for-byte unchanged
    assert next(x for x in order if x["entry_id"] == eid) == old, eid
out = io.StringIO(); w = csv.DictWriter(out, cols, quoting=csv.QUOTE_ALL, lineterminator="\n"); w.writeheader(); w.writerows(order)
data = out.getvalue().encode("ascii")
open(DST, "wb").write(data)
json.dump(changes, open(P + "changes-rev6.json", "w"), indent=1)
print(DST, len(data), hashlib.sha256(data).hexdigest())
