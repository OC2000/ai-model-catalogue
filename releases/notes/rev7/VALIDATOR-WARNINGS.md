# rev7 validator warning counts

Policy: errors block; warnings never block. Predicted with `provenance/predict_validator_warnings.py` (mirror of CsvCatalogue.Validator 1.1.0 warning rules; **not** the app validator). Actual counts from the App validator check are posted on the release PR.

| Code | rev6 (accepted) | rev7 (proposed) | From new rows |
|---|---:|---:|---:|
| RESEARCH_ONLY | 41 | 47 | 6 |
| CAPACITY_UNKNOWN | 13 | 19 | 6 |
| SOURCE_GAPS | 9 | 14 | 5 |
| INCOMPLETE_PACKAGE | 5 | 5 | 0 |
| UNRESOLVED_FILE | 0 | 0 | 0 |
| **Total** | 68 | 85 | 17 |

SOURCE_GAPS from new rows: the five Qwen4 rows (no memory source). The Nemotron `_v2` row adds RESEARCH_ONLY and CAPACITY_UNKNOWN only.
