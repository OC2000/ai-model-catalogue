# rev6 validator warning counts

Policy: errors block; warnings never block but are counted here and in the PR.

Predicted with `provenance/predict_validator_warnings.py` (a mirror of the warning rules in
CsvCatalogue.Validator 1.1.0 `Validation.cs`; **not** the app validator). The App validator's actual
counts from the GitHub check on the release PR are posted as a PR comment.

| Code | rev5 (accepted) | rev6 (proposed) | From new rows |
|---|---:|---:|---:|
| RESEARCH_ONLY | 36 | 41 | 5 |
| CAPACITY_UNKNOWN | 8 | 13 | 5 |
| SOURCE_GAPS | 6 | 9 | 3 (Inkling Uncensored, VibeVoice-ASR, Higgs STT: no memory source) |
| INCOMPLETE_PACKAGE | 5 | 5 | 0 |
| UNRESOLVED_FILE | 0 | 0 | 0 |
| **Total** | 55 | 68 | 13 |
