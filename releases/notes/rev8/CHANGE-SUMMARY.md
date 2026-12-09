# rev8 change summary (owner decision 2026-12-09, issue #20 item 1)

Proposed: `releases/ai-model-catalogue-v6-20261209-rev8.csv`, 47 rows, 161,797 bytes,
SHA-256 `2cbf2602e34f18685c5d36c09d50aa4ff0163b57a63ddb7d87a0dac1f6fc497e`.
Baseline: accepted rev7 (`17184645…5725`, 161,735 bytes). Exactly two rows change; no row added or removed; all pins unchanged.

| Row | Change |
|---|---|
| `nemotron-3.5-bolt-e4b_q4_k_m_light_text_8k_llamacpp_win_cuda` | `row_status` research -> **deprecated**; rank 5 -> 8 (its pinned commit was deleted upstream; download fails) |
| `nemotron-3.5-bolt-e4b_q4_k_m_light_text_8k_llamacpp_win_cuda_v2` | rank 8 -> **5** (takes the retired row's place); recommendation_reason / change_note updated |

Ranks stay unique and consecutive (deprecated row included). This is an owner-approved ranking change, so RUNBOOK rule 12's
"no existing rank changed" condition does not hold literally; the merge is on the owner's explicit approval.

## Tooling
`tools/check_pins.py`: a deprecated row that another row in the same file supersedes is still checked and listed, but reported as
`RETIRED (not blocking)` and excluded from the integrity verdict. With this, `tools/run_checks.sh` passes on rev8 (exit 0), so scheduled
runs no longer stop at the baseline because of the deleted Nemotron commit.
