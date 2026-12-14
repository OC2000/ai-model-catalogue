# rev9 validator warning counts

Policy: errors block; warnings never block. Predicted with `provenance/predict_validator_warnings.py` (mirror of CsvCatalogue.Validator 1.1.0
warning rules; **not** the app validator). Actual counts from the App validator check are posted on the release PR.

| Code | rev8 (accepted) | rev9 (proposed) | From new rows |
|---|---:|---:|---:|
| RESEARCH_ONLY | 47 | 54 | 7 |
| CAPACITY_UNKNOWN | 19 | 26 | 7 |
| SOURCE_GAPS | 14 | 19 | 5 |
| INCOMPLETE_PACKAGE | 5 | 5 | 0 |
| UNRESOLVED_FILE | 0 | 0 | 0 |
| **Total** | 85 | 104 | 19 |

SOURCE_GAPS from new rows: both Nanbeige rows, both Cohere rows and Ideogram (no memory source). Flint and Bonsai carry RESEARCH_ONLY and CAPACITY_UNKNOWN only.
