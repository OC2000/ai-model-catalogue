"""Build rev8 from accepted rev7: retire the superseded Nemotron-3.5-Bolt-E4B row (deprecated) and give its
replacement its rank (owner decision 2026-12-09, issue #20 item 1). rev7 is not modified.
usage: python3 releases/notes/rev8/provenance/build_rev8.py <reviewed_utc>"""
import csv, io, json, hashlib, sys
SRC = "releases/ai-model-catalogue-v6-20261209-rev7.csv"
DST = "releases/ai-model-catalogue-v6-20261209-rev8.csv"
NOW = sys.argv[1]
rd = csv.DictReader(io.StringIO(open(SRC, newline="").read())); cols = rd.fieldnames; rows = list(rd)
before = {r["entry_id"]: dict(r) for r in rows}
OLD = "nemotron-3.5-bolt-e4b_q4_k_m_light_text_8k_llamacpp_win_cuda"; NEW = OLD + "_v2"
o = next(r for r in rows if r["entry_id"] == OLD); n = next(r for r in rows if r["entry_id"] == NEW)
assert n["supersedes_entry_id"] == OLD and (o["category_preference_order"], n["category_preference_order"]) == ("5", "8")
o.update(row_status="deprecated", category_preference_order="8", reviewed_utc=NOW, checked_date=NOW[:10],
         change_note="rev8: deprecated (owner decision 2026-12-09, issue #20). Pinned commit 0e5d71fc was deleted upstream on 2026-12-04; replaced by " + NEW + ".")
n.update(category_preference_order="5", reviewed_utc=NOW,
         recommendation_reason="Replacement for the retired rev5 row (NVIDIA rewrote the repository history on 2026-12-04); takes its rank 5 (owner decision 2026-12-09).",
         change_note=n["change_note"] + " rev8: moved to rank 5 of the retired row.")
changed = {k for k in before if before[k] != next(r for r in rows if r["entry_id"] == k)}
assert changed == {OLD, NEW}, changed
order = []
for c in dict.fromkeys(x["category"] for x in rows):
    order += [x for x in rows if x["category"] == c]
out = io.StringIO(); w = csv.DictWriter(out, cols, quoting=csv.QUOTE_ALL, lineterminator="\n"); w.writeheader(); w.writerows(order)
data = out.getvalue().encode("ascii"); open(DST, "wb").write(data)
print(DST, len(data), hashlib.sha256(data).hexdigest())
