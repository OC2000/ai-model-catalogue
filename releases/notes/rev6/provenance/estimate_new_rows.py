"""Reproduce the rev6 new-row estimates with estimator v0.2 and the pinned configs in tools/estimation/configs."""
import json, sys
sys.path.insert(0, "tools/estimation"); from vram_estimate import layout_from_config, kv_bytes
G = 1024**3
for eid, cfg, size in [("qwen3.5-4b", "Qwen_Qwen3.5-4B", 3032091584),
                       ("deepseek-v4-pro-qwen3.5-9b-uncensored-heretic", "xtools-at_DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic", 5780092768)]:
    L = layout_from_config(json.load(open(f"tools/estimation/configs/{cfg}.json")))
    kv = kv_bytes(L, 8192, "f16"); core = size + kv + L["state_bytes"]; total = core + L["vocab"] * 512 * 4 + G
    print(f"{eid}: low(core) {core/G:.3f} GiB, high(total) {total/G:.3f} GiB, kv {kv/G:.3f}, state {L['state_bytes']/G:.3f}; {'; '.join(L['notes'])}")
