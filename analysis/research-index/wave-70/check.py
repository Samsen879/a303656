from ast import literal_eval
from collections import Counter
from hashlib import sha1, sha256
from itertools import combinations, product
from json import dumps, loads
from math import prod
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
P = 11


def read_json(name):
    return loads((ROOT/name).read_text())


def audit_blobs():
    for row in read_json("source-map.json")["files"]:
        b = (ROOT/row["local"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == row["sha"]
    base = ROOT/"sources/1293"
    for folder in (base/"transport", base/"a303656-second-ordinary/frozen-1257"):
        for line in (folder/"SHA256SUMS").read_text().splitlines():
            digest, name = line.split("  ",1)
            assert sha256((folder/name).read_bytes()).hexdigest() == digest, name


def independent_overlap():
    x, y = 2**18, 128
    lim = 2*x//9
    spf = list(range(lim+1))
    for p in range(2, lim+1):
        if spf[p] == p:
            for k in range(p*p, lim+1, p):
                if spf[k] == k:
                    spf[k] = p
    small_fail, big_bad = bytearray(lim+1), {}
    for m in range(5, lim+1, 24):
        left, odd = m, []
        while left > 1:
            p = spf[left]
            parity = 0
            while left % p == 0:
                left //= p
                parity ^= 1
            if p % 4 == 3 and parity:
                odd.append(p)
        small_fail[m] = any(p <= y for p in odd)
        if odd and not small_fail[m]:
            assert len(odd) == 2 and prod(odd) == m
            big_bad[m] = odd
    a,b = [3**4],[5**5]
    while 9*a[-1] < 2*x:
        a.append(9*a[-1])
    while 5**18*b[-1] < 2*x:
        b.append(5**18*b[-1])
    tags = [u+v for u,v in product(a,b) if u+v < 2*x]
    counts = [Counter() for _ in range(7)]
    overlaps = []
    target_counts = [0]*7
    for n in range(x+1+(10-x)%216, 2*x+1, 216):
        hits = [(s,*big_bad[(n-s)//9]) for s in tags if (n-s)//9 in big_bad]
        cell = n % 7
        target_counts[cell] += 1
        counts[cell][len(hits)] += 1
        for u,v in combinations(hits,2):
            assert len(set(u[1:]+v[1:])) == 4
            overlaps.append([n,list(u),list(v)])
    false_counts = [sum(k*v for k,v in row.items()) for row in counts]
    factorial = [sum(k*(k-1)*v for k,v in row.items()) for row in counts]
    assert (sum(false_counts),sum(factorial),len(overlaps)) == (121,6,3)
    assert overlaps[0] == [458795,[3206,223,227],[9686,139,359]]
    problem = [458795, (3206,223,227), (9686,139,359)]
    frozen = (ROOT/"receipts/frozen-1292.stdout").read_text().strip()
    assert frozen == f"121 3 {tuple(problem)}"
    address_controls = {}
    for ell in (5,7,11,13,17,19):
        by_h = [sum(u*v*(h+u*v)%ell == 0 for u,v in product(range(ell),repeat=2))
                for h in range(ell)]
        assert by_h == [2*ell-1]+[3*ell-2]*(ell-1)
        address_controls[ell] = [by_h[0],by_h[1]]
    return {"targets_mod7":target_counts,"false_labels_mod7":false_counts,
            "factorial_sum_mod7":factorial,"unordered_overlaps":overlaps,
            "bad_address_count_dividing_and_nondividing":address_controls}


def transport():
    source = (ROOT/"sources/1293/transport/verify.py").read_text()
    anchors = literal_eval(source.split("anchors=",1)[1].split("seen=set()",1)[0])
    numeric = (ROOT/"receipts/numeric-1293.stdout").read_text().splitlines()
    raw, shifts, sheets = {}, {}, {}
    for line in numeric:
        if line.startswith("RAW "):
            i, v, k, digest = re.fullmatch(r"RAW (\d+) (\([^)]*\)) (\([^)]*\)) ([0-9a-f]{64})",line).groups()
            raw[int(i)] = [literal_eval(v),literal_eval(k),digest]
        if line.startswith("SHIFT "):
            _,i,j,_ = line.split(" ",3)
            shifts[int(i)] = int(j)
        if line.startswith("TRANSPORT "):
            _,i,digest = line.split()
            sheets[int(i)] = digest
    roots = [(w,y,(5+3*w*(w+2)+5*(w+1)*y)%P) for w,y in product(range(P),repeat=2)
             if (y*y+2*w*(w+2))%P == 0]
    widths = {w:tuple(y for u,y,_ in roots if u==w) for w in range(P)}
    assert len(roots) == 10 and all(v for _,_,v in roots)
    assert {w for w,v in widths.items() if len(v)==1} == {0,9}
    key = lambda center: tuple(c%P**4 for c in center)
    d0,d1 = (64,2,74,6,33),(7,0,4,9,0)
    union = set()
    assert set(shifts) == set(raw) == set(sheets) == set(range(11))
    for s,center in enumerate(anchors):
        table = {}
        for i,j in product(range(P**2),range(P)):
            k = key(c+P**2*a*i+P**3*b*j for c,a,b in zip(center,d0,d1))
            w = (i+9*j-shifts[s])%P
            assert k not in table
            table[k] = (w,widths[w])
        tuples = sorted((k,w,ys) for k,(w,ys) in table.items())
        assert len(table) == 1331 and sum(bool(ys) for _,ys in table.values()) == 726
        assert sha256(repr(tuples).encode()).hexdigest() == sheets[s]
        assert not union.intersection(table)
        union.update(table)
        v,k,_ = raw[s]
        assert key(v) == k and 4 in table[k][1]
    digest = sha256(repr(sorted(union)).encode()).hexdigest()
    assert f"UNION {len(union)} {digest}" in numeric and len(union) == 14641

    motion = (ROOT/"receipts/motion-1293.stdout").read_text().splitlines()
    records, finished, images = {}, {}, {}
    for line in motion:
        if line.startswith("MOTION "):
            i,origin,columns,size,live = re.fullmatch(
                r"MOTION (\d+) (\([^)]*\)) (\[.*\]) PHYSICAL (\d+) AT18 (\d+)",line
            ).groups()
            columns = literal_eval(columns)
            image = {(sum(d*a for d,(a,_) in zip(digits,columns))%P**2,
                      sum(d*b for d,(_,b) in zip(digits,columns))%P)
                     for digits in product(range(P),repeat=len(columns))}
            assert len(image) == int(size)
            possible = [sum(bool(widths[(x+9*y+t)%P]) for x,y in image) for t in range(P)]
            assert int(live) in possible
            images[int(i)] = image
            records[int(i)] = {"origin":literal_eval(origin),"columns":columns,
                    "reached":int(size),"at18":int(live),"missing":P**3-len(image),
                    "possible_AT18_under_shifts": sorted(set(possible))}
        if line.startswith("FINISH "):
            _,i,digest_row = line.split()
            finished[int(i)] = digest_row
    assert set(finished) == set(records) == set(range(11))
    for i,rec in records.items():
        assert (rec["reached"],rec["at18"]) == ((1241,677) if i==6 else (1331,726))
    offset = (ROOT/"receipts/offset-chart6.stdout").read_text().splitlines()
    assert "OFFSET 6 (0, 0) 4" in offset
    assert [s for s in offset if s.startswith(("MOTION ","FINISH "))] == [
        s for s in motion if s.startswith(("MOTION 6 ","FINISH 6 "))
    ]
    indices = images[6]
    all_indices = set(product(range(P**2),range(P)))
    missing = all_indices-indices
    assert len(missing) == 90 and sum(bool(widths[(i+9*j-4)%P]) for i,j in missing) == 49
    assert sum(bool(widths[(i+9*j-4)%P]) for i,j in indices) == 677
    center = anchors[6]
    missing_keys = sorted(key(c+P**2*a*i+P**3*b*j for c,a,b in zip(center,d0,d1))
                          for i,j in missing)
    assert sum(v["reached"] for v in records.values()) == 14551
    assert sum(v["at18"] for v in records.values()) == 7937
    return {"seventh_missing_i_j":sorted(missing),
            "seventh_missing_physical_sha256":sha256(repr(missing_keys).encode()).hexdigest(),
            "motion_finish_digests":finished,
            "ambient_keys":len(union),"ambient_at18":11*726,"ambient_digest":digest,
            "numeric_original_33_row_controls":len(raw),"raw_coordinate_records":raw,
            "common_branches_w_Y_row29_quotient":roots,"motion_records":records,
            "motion_reached_sum":sum(v["reached"] for v in records.values()),
            "motion_live_at18_sum":sum(v["at18"] for v in records.values())}


def integrity():
    manifest = read_json("manifest.json")["files"]
    actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file() and p.name != "manifest.json"}
    assert set(manifest) == actual
    for name, digest in manifest.items():
        assert sha256((ROOT/name).read_bytes()).hexdigest() == digest
    receipts = read_json("receipt-index.json")["receipts"]
    assert set(receipts) == {"numeric-1293","motion-1293","offset-chart6","frozen-1292","independent"}
    for name,row in receipts.items():
        assert row == read_json(f"receipts/{name}.json") and row["id"]==name and row["exit_code"]==0
        for stream in ("stdout","stderr"):
            path = row[stream]["path"]
            assert manifest[path] == row[stream]["sha256"]


if __name__ == "__main__":
    audit_blobs()
    data = loads(dumps({"1292":independent_overlap(),"1293":transport()}))
    if sys.argv[1:] == ["--arithmetic"]:
        print(dumps(data,indent=2))
    else:
        assert not sys.argv[1:] and data == read_json("arithmetic.json")
        integrity()
        print("PASS Wave 70: frozen blobs, numerical transports, motion receipts, overlap and local address counts")
