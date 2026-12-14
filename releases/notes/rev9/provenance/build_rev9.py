"""Build rev9 from accepted rev8: append seven research rows (no existing row changed). rev8 is not modified.
usage: python3 releases/notes/rev9/provenance/build_rev9.py <reviewed_utc>"""
import csv, io, json, hashlib, sys
SRC = "releases/ai-model-catalogue-v6-20261209-rev8.csv"
DST = "releases/ai-model-catalogue-v6-20261214-rev9.csv"
P = "releases/notes/rev9/provenance/"
NOW = sys.argv[1]
rd = csv.DictReader(io.StringIO(open(SRC, newline="").read())); cols = rd.fieldnames; rows = list(rd)
before = {r["entry_id"]: dict(r) for r in rows}
changes = []
HF = "https://huggingface.co/"
SDCPP_IDEO = "https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/models/ideogram4.md"
NOBUDGET = ("No free-VRAM or host-RAM budget is set (capacity policy: errors-only gating; budgets are not invented), "
            "so this row is not offered as a hardware match.")
NOTEST = "Metadata verification only: no app support, runtime compatibility or local testing is claimed."
RR = "New research row (rev9 update run); appended at the end of the category, ranking unchanged pending review."


def files(key):
    fj = json.load(open(P + key + ".out.json"))["required_files_json"]
    assert all(f["revision"] and f["sha256"] and f["size_bytes"] for f in fj), key
    return fj


def nextrank(cat):
    return str(max(int(x["category_preference_order"]) for x in rows if x["category"] == cat) + 1)


def gib(n):
    return f"{n:,} bytes ({n / 2**30:.2f} GiB)"


def add(key, **kw):
    fj = files(key)
    r = {c: "" for c in cols}
    r.update(file_format="gguf", backend="CUDA", operating_systems="windows_x64", memory_type="dedicated_gpu", gpu_count="1",
             batch_size="1", schema_version="6", access_requirements="public", row_status="research", package_completeness="complete",
             checked_date=NOW[:10], reviewed_utc=NOW, recommendation_reason=RR, memory_scope="unknown", memory_evidence_type="unknown")
    r.update(kw)
    main = [f for f in fj if f["slot"] in ("main_model", "denoiser")][0]
    comp = [f for f in fj if f["slot"] not in ("main_model", "denoiser")]
    r.update(revision=main["revision"], main_weight_filename=main["filename"],
             variant_repo_url=main["repository_url"],
             additional_required_files=";".join(f"{f['repository_url']}/resolve/{f['revision']}/{f['filename']}" for f in comp),
             required_files_json=json.dumps(fj, separators=(",", ":")),
             category_preference_order=nextrank(r["category"]),
             change_note=(f"rev9: new research row; {len(fj)} file(s) pinned (commit, exact filename, size, publisher SHA-256; "
                          f"destination access verified by 1-byte range request). " + NOTEST))
    assert set(r) == set(cols), set(r) ^ set(cols)
    rows.append(r)
    changes.append({"entry_id": r["entry_id"], "change": "new research row", "category": r["category"],
                    "rank": r["category_preference_order"], "files": [[f["filename"], f["size_bytes"]] for f in fj],
                    "totalBytes": sum(f["size_bytes"] for f in fj)})


# ---- light_text: Nanbeige4.3-3B, publisher's own GGUF (Nanbeige/Nanbeige4.3-3B-GGUF)
NB = "Nanbeige/Nanbeige4.3-3B"
for key, q, use in [("nanbeige43_q4km", "Q4_K_M", "8 GB devices or longer context windows (publisher guidance)"),
                    ("nanbeige43_q6k", "Q6_K", "8-16 GB devices; the publisher's recommended tier")]:
    size = files(key)[0]["size_bytes"]
    add(key, entry_id=f"nanbeige4.3-3b_{q.lower()}_light_text_8k_llamacpp_win_cuda", model_id=NB,
        variant_id=f"nanbeige4.3-3b_{q.lower()}_gguf", model_name=f"Nanbeige4.3-3B ({q}, 8K Context)", publisher="Nanbeige",
        category="light_text", capabilities="text_generation", parameter_count_billion_total="4.17", parameter_count_billion_active="4.17",
        quantization=q, runtime_name="llama.cpp", offload_mode="full_gpu", context_tokens="8192", max_output_tokens="4096",
        memory_assumptions=("Not estimated: the looped architecture (nanbeige, num_loops = 2 in config.json) is not modelled by estimator v0.2. "
                            f"Weights {gib(size)}. " + NOBUDGET),
        model_page_url=HF + NB, runtime_support_source_url=HF + NB + "-GGUF",
        short_description=(f"Nanbeige4.3-3B (3B non-embedding / 4.17B total parameters, looped decoder, reasoning and tool use, up to 512K context) "
                           f"as the publisher's own {q} GGUF (QAD-trained quantization per the card)."),
        best_for=use + ". Actual fit untested.",
        limitations=("Research row: the publisher states llama.cpp >= v0.4.0 with nanbeige architecture support; the app's packaged runtime, "
                     "the chat template options (enable_thinking / preserve_thinking) and quality are not verified here and no app support is claimed. "
                     "Memory unknown (looped architecture). Reasoning is on by default; the card recommends temperature 0.6, top-p 0.95, top-k 20 for chat."),
        license_id="Apache-2.0", license_url=HF + NB, memory_source_urls="",
        other_source_urls=HF + NB + ";" + HF + NB + "-GGUF", architecture="nanbeige")

# ---- heavy_text: Flint 1.1 (Recursive), ggml-org Q4_K_M (publisher ships no GGUF of v1.1)
FL = "RecursiveSI/flint-v1.1"; fsize = files("flint11_q4km")[0]["size_bytes"]
add("flint11_q4km", entry_id="flint-v1.1_q4_k_m_heavy_text_8k_llamacpp_win_cuda", model_id=FL, variant_id="flint-v1.1_q4_k_m_gguf",
    model_name="Flint 1.1 (Q4_K_M, 8K Context)", publisher="Recursive", category="heavy_text", capabilities="text_generation",
    parameter_count_billion_total="39.8", parameter_count_billion_active="2.5", quantization="Q4_K_M", runtime_name="llama.cpp",
    offload_mode="full_gpu", context_tokens="8192", max_output_tokens="4096",
    estimated_peak_vram_gib_low="22.1", estimated_peak_vram_gib_high="23.4",
    memory_scope="complete_pipeline", memory_evidence_type="derived_estimate",
    memory_assumptions=("VRAM estimator v0.2 (tools/estimation/vram_estimate.py), 8192 tokens, f16 KV cache, full GPU offload (all experts on the GPU), text only. "
                        "Low = weights + KV; high = low + logits/compute allowance + 1 GiB. An estimate, not a measured or lower-bound figure. "
                        f"14 full-attention + 35 sliding-window (513-token) layers, 4 KV heads x 128. Weights {gib(fsize)}. "
                        "Config RecursiveSI/flint-v1.1 @db1fdc0f (SHA-256 a57c33d1...). " + NOBUDGET),
    model_page_url=HF + FL, runtime_support_source_url=HF + "ggml-org/Flint-v1.1-GGUF",
    short_description=("Recursive Flint 1.1: 39.8B-total / ~2.5B-active MoE (256 experts, 6 active + shared expert) for coding agents and tool use; "
                       "Q4_K_M GGUF converted by ggml-org from the current upstream commit (non-expert tensors kept at Q8_0)."),
    best_for="24 GB-class GPUs by estimate (21.8 GiB of weights); agentic coding and tool calling. Actual fit untested.",
    limitations=("Research row: ggml-org states a llama.cpp build with Flint support (PR #30928) is required; minimum release, chat template "
                 "and reasoning_content handling in the app's packaged runtime are not verified here and no app support is claimed. "
                 "Estimate assumes all experts GPU-resident; CPU expert offload not modelled. Recommended sampling: temperature 1.0, top-p 0.95, top-k 20."),
    license_id="Apache-2.0", license_url=HF + FL + "/blob/main/LICENSE", memory_source_urls=HF + FL,
    other_source_urls=HF + FL + ";" + HF + "ggml-org/Flint-v1.1-GGUF;" + HF + "unsloth/flint-v1.1-GGUF", architecture="flint")

# ---- heavy_text: Ternary Bonsai 2.5 27B (PrismML, Qwen3.8-27B derivative), publisher's own Q2_0 for stock llama.cpp
TB = "prism-ml/Ternary-Bonsai-2.5-27B-GGUF"; bsize = files("bonsai25_q20")[0]["size_bytes"]
add("bonsai25_q20", entry_id="ternary-bonsai-2.5-27b_q2_0_heavy_text_8k_llamacpp_win_cuda", model_id=TB,
    variant_id="ternary-bonsai-2.5-27b_q2_0_gguf", model_name="Ternary Bonsai 2.5 27B (Q2_0, 8K Context)", publisher="PrismML",
    category="heavy_text", capabilities="text_generation", parameter_count_billion_total="26.9", parameter_count_billion_active="26.9",
    quantization="Q2_0", runtime_name="llama.cpp", runtime_version_or_commit="", offload_mode="full_gpu", context_tokens="8192",
    max_output_tokens="4096", estimated_peak_vram_gib_low="7.8", estimated_peak_vram_gib_high="9.3",
    memory_scope="complete_pipeline", memory_evidence_type="derived_estimate",
    memory_assumptions=("VRAM estimator v0.2, 8192 tokens, f16 KV cache, full GPU offload, text only (mmproj excluded). "
                        "Low = weights + KV + recurrent state; high = low + logits/compute allowance + 1 GiB. An estimate, not a measured or lower-bound figure. "
                        "Layout from the pinned Qwen/Qwen3.8-27B config (PrismML publishes no config.json; its card states the Qwen3.8-27B hybrid-attention "
                        "architecture is kept); recurrent state f32; Hadamard activation transform buffers not modelled. "
                        f"Weights {gib(bsize)}. " + NOBUDGET),
    model_page_url=HF + TB, runtime_support_source_url="https://github.com/ggml-org/llama.cpp/releases/tag/b11556",
    short_description=("Ternary (1.58-bit, g128, Hadamard-rotated) agentic fine-tune of Qwen3.8-27B by PrismML; Q2_0 packing, the variant the "
                       "publisher states runs on stock llama.cpp."),
    best_for="12 GB-class GPUs by estimate (7.1 GiB of weights); a 27B hybrid-attention model for tool use and agentic coding on smaller cards. Actual fit untested.",
    limitations=("Research row: the publisher states Q2_0 needs stock llama.cpp b11556 or newer and that older builds load the file without warning "
                 "and produce garbage; the app's packaged llama.cpp build is not verified here and no app support is claimed. "
                 "The faster PTQ1_0/PQ2_0 packings need PrismML's llama.cpp fork and are not catalogued. Licence Apache-2.0 per the publisher "
                 "(base model Qwen3.8-27B, Apache-2.0)."),
    license_id="Apache-2.0", license_url=HF + TB, memory_source_urls=HF + "Qwen/Qwen3.8-27B;" + HF + TB,
    other_source_urls=HF + TB + ";" + HF + "Qwen/Qwen3.8-27B", architecture="qwen35")

# ---- transcription: Cohere Transcribe 2 and 2 Nano, ggml-org llama.cpp GGUF (decoder + encoder mmproj)
for key, mid, name, params, src, use in [
        ("cohere2_q8", "CohereLabs/cohere-transcribe-2.0", "Cohere Transcribe 2", "2.15", "e317dfd3",
         "Accurate multilingual transcription (14 languages)"),
        ("cohere2nano_q8", "CohereLabs/cohere-transcribe-2.0-nano", "Cohere Transcribe 2 Nano", "0.456", "bb5db01c",
         "Small multilingual transcription model (14 languages) for low-memory machines")]:
    fj = files(key); tot = sum(f["size_bytes"] for f in fj); slug = mid.split("/")[1]; repo = "ggml-org/" + slug + "-GGUF"
    add(key, entry_id=f"{slug}_q8_0_transcription_llamacpp_win_cuda", model_id=mid, variant_id=f"{slug}_q8_0_gguf",
        model_name=f"{name} (Q8_0 + Q8_0 audio encoder)", publisher="Cohere", category="transcription", capabilities="speech_to_text",
        parameter_count_billion_total=params, parameter_count_billion_active=params, quantization="Q8_0", runtime_name="llama.cpp",
        offload_mode="full_gpu",
        memory_assumptions=("Not estimated: architecture or components unsupported by estimator v0.2 (encoder-decoder ASR; audio encoder in the mmproj file). "
                            f"Files {gib(tot)}. " + NOBUDGET),
        model_page_url=HF + mid, runtime_support_source_url=HF + repo,
        short_description=(f"{name} ({params}B, Conformer encoder + Transformer decoder; 14 languages, verbatim or clean transcripts) as llama.cpp GGUF "
                           f"from ggml-org: Q8_0 decoder plus Q8_0 encoder (mmproj)."),
        best_for=use + f" ({tot / 1e9:.2f} GB of files); unknown hardware fit until memory is established.",
        limitations=("Research row: runs through llama.cpp audio input (ggml-org states a build including llama.cpp PR #34034 is required; "
                     "served via llama-server /v1/audio/transcriptions), not whisper.cpp; minimum build not verified here and no app support is claimed. "
                     "Word-level timestamps and forced alignment are not available in this conversion (heads not converted). "
                     f"Converted from upstream commit {src} (ggml-org .src_sha); the upstream repository head has since moved. Memory not estimated."),
        license_id="Apache-2.0", license_url=HF + mid, memory_source_urls="",
        other_source_urls=HF + mid + ";" + HF + repo, architecture="cohere_asr_v2")

# ---- heavy_image_generation: Ideogram 4.6 dev, stable-diffusion.cpp GGUF by leejet (sd.cpp author)
ID = "ideogram-ai/Ideogram-4.6-dev"; fj = files("ideogram46_q4km"); tot = sum(f["size_bytes"] for f in fj)
add("ideogram46_q4km", entry_id="ideogram-4.6-dev_q4_k_m_heavy_image_generation_sdcpp_win_cuda", model_id=ID,
    variant_id="ideogram-4.6-dev_q4_k_m_gguf", model_name="Ideogram 4.6 dev (Q4_K_M)", publisher="Ideogram",
    category="heavy_image_generation", capabilities="text_to_image;image_editing", parameter_count_billion_total="9.28",
    parameter_count_billion_active="9.28", quantization="Q4_K_M", runtime_name="stable-diffusion.cpp", offload_mode="",
    image_width="1024", image_height="1024", recommended_steps="12", sampler="euler", guidance_scale="1.0",
    memory_assumptions=("Not estimated: no complete-pipeline method for this architecture. Files: Q4_K_M denoiser 5,808,999,520 bytes (5.41 GiB) + "
                        "Qwen3-VL-8B-Instruct Q4_K_M text encoder 5,027,785,568 bytes (4.68 GiB) + FLUX.2 VAE 336,211,292 bytes (0.31 GiB); "
                        f"total {gib(tot)}. The sd.cpp example runs with --offload-to-cpu. " + NOBUDGET),
    model_page_url=HF + ID, runtime_support_source_url=SDCPP_IDEO,
    short_description=("Ideogram 4.6 dev (9.28B diffusion transformer; text-to-image and multi-reference editing, natural-language or JSON prompts) "
                       "as a Q4_K_M GGUF converted by leejet for stable-diffusion.cpp, with the Qwen3-VL-8B-Instruct text encoder and FLUX.2 VAE."),
    best_for=f"Text rendering and reference-image editing; {tot / 1e9:.1f} GB of files, unknown hardware fit until memory is established.",
    limitations=("Ideogram 4.6 Non-Commercial licence applies (original repository is gated behind licence acceptance; the leejet GGUF states it follows "
                 "that licence). Settings from the stable-diffusion.cpp docs: 12 Euler steps, logit_normal scheduler (not a schema field), CFG 1. "
                 "VAE: Comfy-Org flux2-vae.safetensors is byte-identical (same SHA-256) to black-forest-labs/FLUX.2-dev ae.safetensors, the FLUX.2 VAE the "
                 "sd.cpp docs name. Official Magic Prompt is unavailable in sd.cpp. sd.cpp build not pinned; offload mode not established; "
                 "no app support or local testing claimed."),
    license_id="ideogram-4-6-non-commercial", license_url=HF + ID + "/blob/main/model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL",
    memory_source_urls="", other_source_urls=HF + ID + ";" + HF + "leejet/Ideogram-4.6-dev-GGUF;" + HF + "black-forest-labs/FLUX.2-dev;" + SDCPP_IDEO,
    architecture="ideogram4")

order = []
for c in dict.fromkeys(x["category"] for x in rows):
    order += [x for x in rows if x["category"] == c]
for eid, o in before.items():  # existing rows must be byte-for-byte unchanged
    assert next(x for x in order if x["entry_id"] == eid) == o, eid
out = io.StringIO(); w = csv.DictWriter(out, cols, quoting=csv.QUOTE_ALL, lineterminator="\n"); w.writeheader(); w.writerows(order)
data = out.getvalue().encode("ascii")
open(DST, "wb").write(data)
json.dump(changes, open(P + "changes-rev9.json", "w"), indent=1)
print(DST, len(data), hashlib.sha256(data).hexdigest())
