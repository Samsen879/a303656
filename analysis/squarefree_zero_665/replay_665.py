"""Recompute finite inverse moment, both full tails, and the sharpened bound."""
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Leave assertions enabled")

def run(name, *args):
    proc = subprocess.run([sys.executable, str(ROOT/name), *args], cwd=ROOT,
                          text=True, capture_output=True, check=True)
    return json.loads(proc.stdout)

finite = run("independent_extension35803_check.py")
assert finite["covered_prefix"] == 35803 and finite["covered_rows"] == 3802
assert finite["phases"] == 36 and finite["pencil_blocks"][2]["survivors_lower"] == 2
inv = F(finite["exponential_majorant"])
assert inv == F(10769,9040)
run("explicit_tail_verify.py")
run("canonical_control_independent.py")

H = 10**7
with ThreadPoolExecutor(max_workers=2) as pool:
    a = pool.submit(run, "explicit_native_tail.py", "--limit", str(H))
    b = pool.submit(run, "explicit_native_tail_independent.py", "--limit", str(H))
    a,b = a.result(),b.result()
assert a["rows_exact_order_checked"] == b["rows"] == 660776
assert a["inert_rows"] == b["inert_rows"] == 330484
assert a["split_rows"] == b["split_rows"] == 330292
den = int(b["integer_rounding_denominator"])
coefficient = F(int(b["finite_cost_upper_integer"]), den)
assert abs(coefficient-F(a["finite_c_upper"])) < F(1,10**45)
r = F(int(b["r_T_upper_integer"]), den)
assert r < F(339971,10**6)
assert F(2719,1000)**16 < H and F(17,12)**2 > 2
g = r * F(891,500) * F(513,512) / 3
remainder = g * F(H,H-1)**2 * (F(205,24*isqrt(H)) + F(11,10*H))
bound = (coefficient+remainder)*inv
assert bound < F(665,10**6)
print(json.dumps({"status":"PASS","finite_panel":35803,"all_phases":36,
                  "finite_tail_rows":660776,"inverse_bound":str(inv),
                  "terminal_zero_bound":"665/1000000",
                  "exact_upper":str(bound)},indent=2))
