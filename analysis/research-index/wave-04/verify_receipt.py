"""Check published full receipts separately from the runs performed in wave-04."""
import ast
from hashlib import sha1, sha256
from itertools import product
import json
from pathlib import Path
import re

here = Path(__file__).resolve().parent
root = here.parents[1]
p = 11

def load(path):
    return json.loads(path.read_text())

def sha(data):
    return sha256(data).hexdigest()

def canonical(value):
    return sha((json.dumps(value,separators=(",",":"))+"\n").encode("ascii"))

def blob(path):
    s = path.read_bytes()
    return sha1(f"blob {len(s)}\0".encode() + s).hexdigest()

def read(pr, name):
    return (here/"sources"/str(pr)/name).read_text()

def local(name):
    return (here/"receipts"/(name+".stdout")).read_text()

def exact_receipts():
    # Full #835 stdout rows are ordered by the runner, so sort by actual
    # original mod-121 coordinates before hashing and joining #807.
    parent_rows, gates = [], []
    for line in read(835,"all-parent-replay.txt").splitlines():
        if line.startswith("native control "):
            assert line in local("raw-and-arithmetic").splitlines()
            continue
        form = re.fullmatch(r"receipt (\d+) (\([^()]+\)) (\([^()]+\)) ([0-9a-f]{64}) ([0-9a-f]{64}) Counter\(\)",line)
        assert form, line
        j, x, counts, keys_hash, terminal_hash = form.groups()
        x, counts = ast.literal_eval(x), ast.literal_eval(counts)
        assert len(x)==32 and x[1]==2 and all(0<=a<p*p for a in x)
        assert counts == tuple(2*p**k for k in range(34,38))+(0,)
        parent_rows.append((x,*counts))
        gates.append(dict(j=int(j), key_receipt=keys_hash, terminal_receipt=terminal_hash))
    assert sorted(r["j"] for r in gates)==list(range(11))
    assert len({x[0] for x in parent_rows})==11
    assert len({r["terminal_receipt"] for r in gates})==11
    parent_rows.sort()
    old = ast.literal_eval(read(807,"index12_p15_non_thin_ledger.txt"))
    assert old == [row[:-1] for row in parent_rows]
    d14, d15, d16 = [canonical([row[:stop] for row in parent_rows]) for stop in (4,5,6)]
    assert d14=="7ff184517d361b7f32fcbfc8ec36366320c9cde301335dd39dd7ab3a4476a136"
    assert d15=="0a313b2e103a6a33e4b83a7583f29fac93edf3a86386a1231deb2fa4a6fe4d71"
    assert d16=="a8b8edecd245c5d13d9db3f71cf47ead053760336b0ca04b9285eed9705ecbdd"
    isolated = read(835,"isolated-probe.txt").splitlines()
    assert local("835-isolated").splitlines()==isolated
    isolated_count = re.search(r"Counter\(\{\(0, 0\): (\d+), \(0, (\d+)\): (\d+)\}\)",isolated[1])
    assert tuple(map(int,isolated_count.groups()))==(20,p**13,2)

    thin_receipt = read(779,"replay-output.txt").splitlines()
    assert [int(row.split()[0]) for row in thin_receipt[:3]]==[0,1,6]
    assert int(thin_receipt[-2].split()[0])==12*p**29
    thin_hash=thin_receipt[-1].split()[-1]
    assert thin_hash=="f5e922fe7e8fe4b05fbf1602084dc85df94acc958b7bfabc235bb39db683132c"
    for line in local("779-raw").splitlines():
        assert line.split()[-1] in read(779,"README.md") or line.split()[-1] in (
            "c4954be624606e0e277e9fe99581d1d7291ba38422118016f402d8ade9c94090",
            "c20924b3a01d818525f1dc03481c6a5a70d1ddcc55ab597aefedb0555ee04ca1")
    for line in local("807-raw").splitlines():
        assert line.split()[-1] in read(807,"README.md")
    assert sum(row[-2] for row in parent_rows)==22*p**37
    assert sum(row[-1] for row in parent_rows)==0

    chart = read(833,"replay-output.txt").splitlines()
    assert [line for line in local("raw-and-arithmetic").splitlines()
            if line.startswith("control16 ")] == [line for line in chart if line.startswith("control16 ")]
    assert chart[-1]==f"N16 {31*p**39} 3dca4286edee8c62b60fcdc655287525a181a7c30382d356b97eb1630543a010"
    both = [(a,b) for a,b in product(range(p),repeat=2) if (a+b+3)*(a+4*b-3)%p==0]
    intersect = [(a,b) for a,b in both if (a+b+3)%p==(a+4*b-3)%p==0]
    assert len(both)==21 and intersect==[(6,2)]
    assert p**40 + 20*p**39 == (31*p**34)*p**5
    return {
        "index12": {"fixed_gauge":"x_1=2, twist one", "thin_11_15_digest_reported":thin_hash,
                    "nonthin_original_parent_digests_recomputed":{"14":d14,"15":d15,"16":d16},
                    "surviving_parents_11_14":14,"surviving_parents_11_15":11,
                    "roots_11_15":str(22*p**37),"roots_11_16":"0",
                    "terminal_gates_reported":11*242,"isolated_gates_rerun":22,
                    "per_parent_receipt_digests_reported":gates},
        "index14_j9_one_chart":{"blocks":21,"intersection":[6,2],"roots_11_16":str(31*p**39),
                               "liftable_parents_11_15":str(31*p**34),"children_per_parent":p**5,
                               "dense_census_rerun":False},
    }

if __name__ == "__main__":
    for source in load(here/"source-map.json"):
        candidate = here/source["local"]
        if candidate.exists():
            assert blob(candidate)==source["blob"], source["path"]
    print(json.dumps(exact_receipts(), indent=2))
