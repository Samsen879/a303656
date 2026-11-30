"""Verify the portable source pins and produce the wave-05 evidence manifest."""
import ast
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent

def read(path):
    return (here/path).read_text()

def sha(path):
    return sha256((here/path).read_bytes()).hexdigest()

sources = json.loads(read("source-map.json"))
for item in sources["sources"]:
    data = (here/item["file"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode("ascii")+data).hexdigest()==item["git_blob"]

runs = []
expected = {"837","838","840","841","842-unique","842-inverse","843","844"}
for path in (here/"receipts").glob("*.json"):
    run = json.loads(path.read_text())
    assert run["exit_code"]==0 and not path.with_suffix(".stderr").read_bytes()
    assert run["name"]==path.stem and run["name"] in expected
    expected.remove(run["name"])
    run["stdout_sha256"]=sha(f"receipts/{run['name']}.stdout")
    runs.append(run)
assert not expected

out = subprocess.check_output([sys.executable,"-I","-S","-B",str(here/"check.py")],text=True)
assert out==read("receipts/standalone.stdout")
exact = json.loads(out)
limits = exact["837_842"]
assert read("receipts/837.stdout").splitlines()[0] == (
    f"{limits['real_ceiling']} {limits['effective_ceiling']} 1186591")
assert read("receipts/842-unique.stdout").startswith(str(limits["deep_start"])+" ")
assert read("receipts/842-inverse.stdout").strip().endswith(str(limits["inverse_class_counts"]))
assert "finite distinct exact valuations: 52 33 85" in read("receipts/838.stdout")
assert read("receipts/838.stdout").startswith("2892860903774931255358674862447 ")

dense = read("sources/839/replay-output.txt").splitlines()
raw = read("receipts/839-raw.stdout").splitlines()
counts = dict(ast.literal_eval(dense[-1].removeprefix("counts ")))
assert set(counts)=={(1,6),(6,2)}
assert counts[(1,6)]==0 and str(counts[(6,2)])==exact["839"]["intersection_count"]
assert len(raw)==3 and all(x.endswith("27 28") for x in raw[:2])
assert [x.split()[-3] for x in raw[:2]] == [x.split(") ")[2].split()[0] for x in dense[:2]]
assert raw[-1].split()[-1]==dense[-2].split()[-1]
assert "c8c6be5d3e1743ef289a5f5d02d23bfee8eb010718572ebc04a269ae87b822c4" in     read("sources/839/replay9_p17.py") and "c8c6be5d3e1743ef289a5f5d02d23bfee8eb010718572ebc04a269ae87b822c4" in     read("sources/839/README.md")

special = {}
for name in ("839-raw","standalone"):
    assert int(read(f"receipts/{name}.exit"))==0
    special[name] = {"exit_code":0,"timing":read(f"receipts/{name}.time").strip(),
                     "stdout_sha256":sha(f"receipts/{name}.stdout")}
special["839-raw"]["entry"]="python3 -B check_raw.py <fixed-771-stack>"
special["standalone"]["entry"]="python3 -I -S -B check.py"
print(json.dumps({
    "baseline":sources["baseline"],"local_fixed_head_runs":sorted(runs,key=lambda r:r["name"]),
    "local_independent_runs":special,"exact_arithmetic":exact,
    "published_839_receipt":{"scope":"two blocks of one chart","dense_replay_rerun":False,
                             "stdout_sha256":sha("sources/839/replay-output.txt"),
                             "coefficient_digest_reported":"c8c6be5d3e1743ef289a5f5d02d23bfee8eb010718572ebc04a269ae87b822c4"},
    "native_normalized_inverse_evaluated":False,"aggregate_boolean_sign_proved":False,
    "pell250_tenth_positive_certified":False,"record_367_changed":False,
},indent=2))
