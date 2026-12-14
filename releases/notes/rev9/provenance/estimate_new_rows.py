"""Reproduce the rev9 new-row estimates with estimator v0.2 and the pinned configs in tools/estimation/configs.
Flint v1.1: own config (RecursiveSI/flint-v1.1 @db1fdc0f). Ternary Bonsai 2.5 27B: the pinned Qwen3.8-27B config, on the
publisher's statement that the model keeps the Qwen3.8-27B hybrid-attention architecture (PrismML publishes no config.json)."""
import json, sys
sys.path.insert(0, "tools/estimation"); from vram_estimate import layout_from_config, kv_bytes
G = 1024**3
for eid, cfg, size in [("flint-v1.1 Q4_K_M", "RecursiveSI_flint-v1.1", 23387911136),
                       ("ternary-bonsai-2.5-27b Q2_0", "Qwen_Qwen3.8-27B", 7673194848)]:
    L = layout_from_config(json.load(open(f"tools/estimation/configs/{cfg}.json")))
    kv = kv_bytes(L, 8192, "f16"); core = size + kv + L["state_bytes"]; total = core + L["vocab"] * 512 * 4 + G
    print(f"{eid}: weights {size/G:.3f} GiB, low(core) {core/G:.3f} GiB, high(total) {total/G:.3f} GiB, kv {kv/G:.3f}, state {L['state_bytes']/G:.3f}; {'; '.join(L['notes']) or 'no notes'}")
