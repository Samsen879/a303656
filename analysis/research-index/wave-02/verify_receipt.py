from ast import literal_eval
from hashlib import sha256
import json
from pathlib import Path

root = Path(__file__).resolve().parent
m = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
p = m["audit354"]
assert p["phase_count_passed"] == len(p["run_records"]) == 35
assert {tuple(r["phase"]) for r in p["run_records"]} == {
    (a, b) for a in range(2) for b in range(18)
} - {(1, 0)}
assert all(r["exit_code"] == 0 and r["upstream_summary_matched"]
           and r["matching_minimum"][0] > 0 for r in p["run_records"])
assert p["covered_new_corners"] == 35*133
assert p["covered_new_corners"] + p["previous_wave_covered_corners"] == 4785
assert 4785 + p["previous_wave_extra_356_corners"] == 4788
assert not p["pending_phases"] and not p["remaining_phases"]
q = m["audit693"]["merger"]
b = (root / "693/merge.stdout").read_bytes()
assert q["exit_code"] == 0 and sha256(b).hexdigest() == q["stdout_sha256"]
h, g = b.decode().splitlines()[-2:]
assert h.startswith("hist ") and g.startswith("DIGESTS ")
assert [list(x) for x in literal_eval(h[5:])] == q["first_failure_histogram"]
assert [q["matched_final_digests"][k] for k in ("late", "depths", "chart_depths")] == g.split()[1:]
assert sum(c for e, c in q["first_failure_histogram"]) == 19487171
assert q["first_failure_histogram"][-1] == [11, 11]
print("PASS receipts: 4,788 CRT cases, 19,487,171 index-76 parents, three final digests")
