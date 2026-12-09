"""Build rev7 from accepted rev6: append five Qwen4-35B-A3B research rows (Unsloth official quants) and one
superseding Nemotron-3.5-Bolt-E4B row (upstream history rewritten). rev6 is not modified.
usage: python3 releases/notes/rev7/provenance/build_rev7.py <reviewed_utc>"""
import csv, io, json, hashlib, sys
SRC = "releases/ai-model-catalogue-v6-20261130-rev6.csv"
DST = "releases/ai-model-catalogue-v6-20261209-rev7.csv"
P = "releases/notes/rev7/provenance/"
NOW = sys.argv[1]
raw = open(SRC, newline="").read()
rd = csv.DictReader(io.StringIO(raw)); cols = rd.fieldnames; rows = list(rd)
before = {r["entry_id"]: dict(r) for r in rows}
changes = []
HF = "https://huggingface.co/"
UREPO = "unsloth/Qwen4-35B-A3B-GGUF"
UDOC = "https://unsloth.ai/docs/models/qwen4"

def files(key):
    fj = json.load(open(P + key + ".out.json"))["required_files_json"]
    assert all(f["revision"] and f["sha256"] and f["size_bytes"] for f in fj), key
    return fj

def nextrank(cat):
    return str(max(int(x["category_preference_order"]) for x in rows if x["category"] == cat) + 1)

NOBUDGET = ("No free-VRAM or host-RAM budget is set (capacity policy: errors-only gating; budgets are not invented), "
            "so this row is not offered as a hardware match.")

# ---- 1. Nemotron-3.5-Bolt-E4B: superseding row (old row kept unchanged)
OLD = "nemotron-3.5-bolt-e4b_q4_k_m_light_text_8k_llamacpp_win_cuda"
old = before[OLD]; fj = files("bolt_r2"); f = fj[0]
r = dict(old)
r.update(entry_id=OLD + "_v2", revision=f["revision"], supersedes_entry_id=OLD,
         memory_assumptions=old["memory_assumptions"].replace("6,180,446,208 bytes (5.76 GiB)", "6,180,446,624 bytes (5.76 GiB)")
             .replace("No free-VRAM or host-RAM budget is set: the capacity policy is pending, so this row is not browse/fit eligible.", NOBUDGET),
         runtime_support_source_url=old["runtime_support_source_url"],
         recommendation_reason="Replacement row (rev7): NVIDIA rewrote the repository history on 2026-12-04; the rev6 pin (commit 0e5d71fc) no longer exists. Placed at the end of the category; ranking unchanged pending review.",
         limitations=old["limitations"] + " Re-pinned after an upstream re-upload (file 416 bytes larger; GGUF metadata only by size analysis; tensor bytes not compared because the old file is gone).",
         checked_date=NOW[:10], reviewed_utc=NOW, other_source_urls=old["other_source_urls"],
         change_note=("rev7: supersedes " + OLD + ". Upstream history rewritten (old commit 0e5d71fc gone, pinned download 403). New pin: commit "
                      + f["revision"] + ", 6,180,446,624 bytes, publisher SHA-256 813360d2...; destination access verified. "
                      "BF16 config.json byte-identical to the estimator's pinned copy; GGUF architecture/layers/context unchanged; chat template equals NVIDIA's current chat_template.jinja."),
         category_preference_order=nextrank("light_text"), required_files_json=json.dumps(fj, separators=(",", ":")))
assert r["main_weight_filename"] == f["filename"]
rows.append(r)
changes.append({"entry_id": r["entry_id"], "change": "superseding row", "supersedes": OLD, "rank": r["category_preference_order"],
                "category": "light_text", "files": [[f["filename"], f["size_bytes"]]]})

# ---- 2. Qwen4-35B-A3B, Unsloth quants (two shards: model weights + Engram n-gram table)
template = before["qwen3.6-35b-a3b_q4_k_m_heavy_text_8k_llamacpp_win_cuda"]
Q = [("UD-IQ2_XXS", "12 GB RAM+VRAM (Unsloth guidance); expect partial CPU offload on a 12 GB GPU"),
     ("UD-Q3_K_XL", "16 GB-class GPUs such as RTX 5080 (Unsloth guidance); the 18.0 GiB weights shard exceeds 16 GB VRAM, so expect partial CPU offload"),
     ("UD-IQ4_XS", "24 GB GPUs or 24 GB unified memory (Unsloth guidance)"),
     ("UD-Q4_K_XL", "32 GB GPUs such as RTX 5090, and 32 GB Macs (Unsloth guidance)"),
     ("UD-Q5_K_XL", "48 GB-class GPUs (provisional tier chosen by the product team; Unsloth lists 5-bit at 26-28 GB RAM+VRAM)")]
for q, best in Q:
    key = "qwen4_" + q.lower().replace("-", "_"); fj = files(key)
    w, e = fj[0]["size_bytes"], fj[1]["size_bytes"]
    eng = "IQ4_NL" if e == 11520258240 else "Q5_1"
    r = {c: "" for c in cols}
    for c in ("file_format", "runtime_name", "backend", "operating_systems", "memory_type", "gpu_count", "offload_mode",
              "batch_size", "schema_version", "access_requirements", "max_output_tokens"):
        r[c] = template[c]
    slug = q.lower().replace("-", "_")
    r.update(entry_id=f"qwen4-35b-a3b_{slug}_heavy_text_8k_llamacpp_win_cuda", model_id="Qwen/Qwen4-35B-A3B",
             variant_id=f"qwen4-35b-a3b_{slug}_gguf", model_name=f"Qwen4-35B-A3B ({q}, 8K Context)", publisher="Qwen",
             category="heavy_text", capabilities="text_generation", parameter_count_billion_total="35", parameter_count_billion_active="3",
             quantization=q, runtime_version_or_commit="", estimated_peak_vram_gib_low="", estimated_peak_vram_gib_high="",
             memory_scope="unknown", memory_evidence_type="unknown",
             memory_assumptions=("Not estimated: architecture qwen4exp (Gated DeltaNet + sparse attention, 256-expert MoE, hyper-connections, n-gram Engram) "
                                 f"is unsupported by estimator v0.2. Files: weights shard {w:,} bytes ({w/2**30:.2f} GiB) + Engram shard {e:,} bytes ({e/2**30:.2f} GiB, {eng}). "
                                 "Unsloth states the Engram can stay on SSD (llama.cpp --load-mode mmap --lazy-mode on) and that its size tiers are RAM+VRAM combined, not VRAM alone. "
                                 + NOBUDGET),
             context_tokens="8192", model_page_url=HF + "Qwen/Qwen4-35B-A3B", variant_repo_url=HF + UREPO, revision=fj[0]["revision"],
             main_weight_filename=fj[0]["filename"], additional_required_files="", runtime_support_source_url=UDOC,
             recommendation_reason="New research row (rev7): official Qwen4 quant from Unsloth, appended at the end of the category; ranking unchanged pending Manager testing.",
             short_description=("Qwen4 MoE (35B total, 3B active, plus a 20B n-gram Engram table and MTP layer) with hybrid linear/sparse attention and 1M native context; "
                                f"Unsloth Dynamic {q} GGUF in two shards (weights + Engram)."),
             best_for=best + ". Actual fit untested.",
             limitations=("Research row: requires a llama.cpp build from ggml-org/llama.cpp PR #33626 onwards (Qwen4 support; no release tag given by Unsloth); "
                          "the app's packaged runtime, split-file handling, Engram SSD streaming and prompt format are not verified here and no app support is claimed. "
                          f"Memory unknown. Text-only (mmproj excluded). The {eng} Engram shard is byte-identical across "
                          + ("UD-IQ1_S to UD-Q4_K_XL" if eng == "IQ4_NL" else "the UD-Q5 quants") + " (same SHA-256) and could be shared between installs."),
             license_id="Apache-2.0", license_url=HF + "Qwen/Qwen4-35B-A3B/blob/main/LICENSE", checked_date=NOW[:10],
             memory_source_urls="", other_source_urls=HF + "Qwen/Qwen4-35B-A3B;" + HF + UREPO + ";" + UDOC,
             row_status="research", architecture="qwen4exp", package_completeness="complete", reviewed_utc=NOW,
             change_note=f"rev7: new research row; {len(fj)} shard(s) pinned (commit, exact filename, size, publisher SHA-256; destination access verified by 1-byte range request).",
             category_preference_order=nextrank("heavy_text"), required_files_json=json.dumps(fj, separators=(",", ":")))
    rows.append(r)
    changes.append({"entry_id": r["entry_id"], "change": "new research row", "rank": r["category_preference_order"], "category": "heavy_text",
                    "files": [[x["filename"], x["size_bytes"]] for x in fj]})

order = []
for c in dict.fromkeys(x["category"] for x in rows):
    order += [x for x in rows if x["category"] == c]
for eid, o in before.items():  # existing rows must be byte-for-byte unchanged
    assert next(x for x in order if x["entry_id"] == eid) == o, eid
out = io.StringIO(); w = csv.DictWriter(out, cols, quoting=csv.QUOTE_ALL, lineterminator="\n"); w.writeheader(); w.writerows(order)
data = out.getvalue().encode("ascii")
open(DST, "wb").write(data)
json.dump(changes, open(P + "changes-rev7.json", "w"), indent=1)
print(DST, len(data), hashlib.sha256(data).hexdigest())
