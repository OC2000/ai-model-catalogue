"""Mirror of CsvCatalogue.Validator 1.1.0 warning rules (Validation.cs) to predict warning counts. Not the app validator."""
import csv, json, re, sys, collections
def warn(path):
    c = collections.Counter(); per = collections.defaultdict(list)
    for r in csv.DictReader(open(path, newline="")):
        w = []
        if r["row_status"] != "candidate": w.append("RESEARCH_ONLY")
        if r["memory_scope"] != "complete_pipeline" or r["memory_evidence_type"] in ("", "unknown") or r["fit_budget_basis"] == "": w.append("CAPACITY_UNKNOWN")
        if not all(r[k] for k in ("checked_date", "reviewed_utc", "runtime_support_source_url", "memory_source_urls")): w.append("SOURCE_GAPS")
        fs = json.loads(r["required_files_json"])
        for f in fs:
            if not (re.fullmatch(r"[0-9a-fA-F]{40}", str(f.get("revision") or "")) and re.fullmatch(r"[0-9a-fA-F]{64}", str(f.get("sha256") or "")) and isinstance(f.get("size_bytes"), int) and f["size_bytes"] > 0): w.append("UNRESOLVED_FILE")
        if not fs or r["package_completeness"] != "complete": w.append("INCOMPLETE_PACKAGE")
        c.update(w); per[r["entry_id"]] = w
    return c, per
for p in sys.argv[1:]:
    c, per = warn(p); print(p, dict(sorted(c.items())), "total", sum(c.values()))
    if len(sys.argv) > 2 and p == sys.argv[-1]:
        old = warn(sys.argv[1])[1]
        for k, v in per.items():
            if k not in old: print("  new row", k, v)
