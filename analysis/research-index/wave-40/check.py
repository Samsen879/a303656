"""Portable Wave 40 verifier. All normal checks use bundled files."""
import ast
import base64
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import runpy
import zlib

ROOT = Path(__file__).resolve().parent
P = 11
ALPHA = (1, 47, 9, 0)


def read(path):
    return (ROOT / path).read_text()


def read_json(path):
    return json.loads(read(path))


def digest(rows):
    return sha256((json.dumps(rows, separators=(",", ":")) + "\n").encode()).hexdigest()


def partition(center):
    i = center[0] % P
    return tuple(x % P for x in (i, 7-i, 35-4*i, 13-3*i, 5))


def source_integrity():
    for row in read_json("source-map.json"):
        blob = (ROOT / row["file"]).read_bytes()
        assert sha1(b"blob " + str(len(blob)).encode() + b"\0" + blob).hexdigest() == row["blob"], row
    manifest = ROOT / "manifest.json"
    if manifest.exists():
        for name, expected in read_json("manifest.json").items():
            assert sha256((ROOT / name).read_bytes()).hexdigest() == expected, name


def certificate_constants(path):
    tree = ast.parse(read(path))
    return next(ast.literal_eval(node.value.value) for node in tree.body
                if isinstance(node, ast.Assign) and isinstance(node.value, ast.Subscript)
                and isinstance(node.value.value, ast.Dict))


def parse_old_receipt():
    totals, classes = {}, {}
    for line in read("inputs/remaining20_5.out").splitlines():
        if line.startswith("TOTAL "):
            key, center, n, live, n12, n13, sha = re.fullmatch(
                r"TOTAL (\([^()]+\)) (\([^()]+\)) (\d+) (\d+) (\d+) (\d+) ([a-f0-9]{64})",
                line).groups()
            totals[ast.literal_eval(key)] = (ast.literal_eval(center), *map(int,(n,live,n12,n13)), sha)
        if line.startswith("CLASS "):
            key, sig, n = re.fullmatch(r"CLASS (\([^()]+\)) (.+) (\d+)", line).groups()
            classes.setdefault(ast.literal_eval(key), {})[ast.literal_eval(sig)] = int(n)
    assert len(totals) == len(classes) == 10
    assert "PARTITION 10 4d9260c1d0a5d1779c9a2f68313668022c69a6de776c0235cb1e108f0d7e45ab" in read("inputs/remaining20_5.out")
    return totals, classes


def check_partition():
    keys = read_json("keys.json")
    atlas = {}
    for filename in ("receipts/p13-atlas.stdout", "receipts/p13-key6.stdout"):
        path = ROOT / filename
        if not path.exists():
            continue
        for line in path.read_text().splitlines():
            if line.startswith("IDENTITY64 "):
                _, index, data = line.split()
                index = int(index)
                payload = json.loads(zlib.decompress(base64.b64decode(data)))
                assert index not in atlas or atlas[index] == payload
                atlas[index] = payload

    old_totals, old_classes = parse_old_receipt()
    constants = certificate_constants("sources/1111/k5joint.py")
    constants.update(certificate_constants("inputs/p14/1106/k5five.py"))
    coverage, physical = set(), set()
    total = charts = 0
    for k, row in enumerate(keys):
        assert row["index"] == k
        center = row["center"]
        key = tuple(center[j] % P for j in range(5))
        assert key == tuple(row["key"]) == partition(center) and key not in physical
        physical.add(key)
        old, new = row["p13_fingerprint"], row["p14_fingerprint"]
        if k != 8:
            c, n, live, n12, n13, sha = old_totals[key]
            assert (c, n, live, n12, n13, sha) == (
                tuple(center), 1221, 211, P**33, 231*P**33, row["p13_all_candidates_fingerprint"])
            classes = old_classes[key]
            expected = {(11,2,()):1001, (11,2,((8,121),)):176,
                        (11,2,((9,11),)):33, (12,4,()):9,
                        (12,4,((8,1331),)):2}
            assert {(d,g,s):v for (_,d,g,s,_),v in classes.items()} == expected
            assert all(rank==(0,1,0) and w==P**23 for rank,_,_,_,w in classes)
            assert sum(v*w*sum(P**d*c for d,c in dims) for (_,_,_,dims,w),v in classes.items()) == n13
        else:
            assert '231p^{33}' in read("inputs/893-README.md")
            assert '2cf2daf1deac7311b6e12c5338153189d2bc80c9d8e02e751fba2de8bd0293c7' in read("inputs/p14/1106/source928.py")
            assert sha256((ROOT / "receipts/key8-wave39.stdout").read_bytes()).hexdigest() == (
                "eaa74b52900500b63de8a0439023e0a0e6795008d597caa5c7fa099d5d701513")
            assert "JOIN928 200 11 0f0a973692bab205a5203967f6030b775f3627b3002ee434b765bccb6c37b731" in read("receipts/key8-wave39.stdout")

        if k in atlas:
            rows = atlas[k]
            assert len(rows) == 211 and all(r[0][0] == center for r in rows)
            ids = {(tuple(map(tuple, r[0])), tuple(r[1])) for r in rows}
            assert len(ids) == 211 and not (coverage & ids)
            coverage.update(ids)
            assert Counter(r[3][-1] for r in rows) == {121: 176, 11: 33, 1331: 2}
            assert all(r[-1] == P**23 for r in rows)
            assert sum(r[-2]*r[-1] for r in rows) == 231*P**33
            target = rows if row["old_schema"] == "full-6-field" else [r[:3] for r in rows]
            assert digest(target) == old, (k, digest(target), old)

        if k in constants:
            assert constants[k][0] == tuple(center)
            assert constants[k][2:] == (old, new, row["atlas"])
            line = f"TOTAL {k} {31*P**36} {new} {row['atlas']}"
            assert line in read(row["count_receipt"]).splitlines()
        else:
            assert old in read(row["old_pin"])
            first = read(row["count_receipt"]).splitlines()[0].split()
            if k==3:
                assert first[:2] == [new, str(31*P**36)]
            else:
                assert first[:4] == [f"K5{k}","211",str(31*P**36),new]
        old_types = {(121, 11):165, (121, 121):11, (11, 11):33, (1331, 121):2}
        assert row["p14_roots"] == sum(n*b for (_, b), n in old_types.items())*P**34 == 31*P**36
        total += row["p14_roots"]
        charts += row["p13_live"]

    assert len(physical) == 11 and charts == 2321
    assert total == 31*P**37
    assert 6 in atlas and read_json("receipts/p13-key6-status.json")["exit_code"] == 0
    assert f"LEDGER 1221 {keys[6]['p13_all_candidates_fingerprint']}" in read("receipts/p13-key6.stdout").splitlines()
    print("K5 p14", len(physical), charts, total, flush=True)
    print("p13 atlas regenerated live chart identities", sorted(atlas), len(coverage))



def check_metadata():
    repo = read_json("pr-metadata.json")
    prs = {row["number"]: row["head_sha"] for row in repo["prs"]}
    assert prs[787] == read_json("scope.json")["baseline"]["head"]
    assert all(prs[row["pr"]] == row["head"] for row in read_json("keys.json"))
    for row in repo["git_compares"]:
        assert row["base"] == prs[row["older_pr"]] and row["head"] == prs[row["newer_pr"]]
        assert (row["status"],row["ahead_by"],row["behind_by"]) == ("diverged",1,1)


def check_original():
    cross = runpy.run_path(str(ROOT / "inputs/raw-stack/cross.py"))
    raw, original, closure, env = cross["chart"](14)
    anchor = cross["head"](ALPHA, closure, env, 14)
    constants = certificate_constants("sources/1111/k5joint.py")
    count = 0
    for k, carries in {4:(4, 4*P**8), 6:(5, 5*P**8+P**9)}.items():
        old = read(f"sources/1111/k5joint_{k}.out")
        new = read(f"receipts/key{k}.stdout")
        if k == 6:
            assert old == new
        else:
            assert old.splitlines() == [l for l in new.splitlines() if not l.startswith("MIXED")]
        assert read_json("receipts/stage-status.json")[str(k)]["exit_code"] == 0
        [line] = [l for l in new.splitlines() if l.startswith("MIXED")]
        first, E, RJ, G = map(int, line.split()[1:])
        expected_digit, expected_RJ = carries
        assert (first, E, RJ, G) == (constants[k][0][0], expected_digit*P**9, expected_RJ, 0)
        for lift in range(P):
            representative = RJ+lift*P**9
            t = -(representative//P**8) % P
            assert representative % P**8 == 0
            assert (E + P**9*t) % P**10 == (E-P*representative) % P**10 == G
        assert E % P**9 == 0 and E % P**10 and (E-P*(RJ%P**8))%P**10 != G
        special = {}
        for line in new.splitlines():
            if not line.startswith("RAW "):
                continue
            before, point_sha, digits = re.fullmatch(r"(.*) ([0-9a-f]{64}) (\[.*\])", line).groups()
            prefix, is_special, positive, _ = before.split(" ", 3)
            anc, q0, q, lam, v = map(ast.literal_eval, re.findall(r"\(\(.*?\)\)|\([^()]*\)", before))
            expected = tuple(ast.literal_eval(digits))
            x, fields = cross["probe"](raw, original, ALPHA, v, 14, (0,1), expected, point_sha)
            assert x[0] == 1 and (not expected) == (positive == "True")
            assert tuple(t % P for t in v) == partition(constants[k][0])
            assert cross["key_from_physical"](x, anchor, closure["fc"]) == partition(constants[k][0])
            if is_special == "True":
                special[lam] = (anc, q0, fields["nonzero_digits"], fields["ranks"])
            count += 1
        if k == 6:
            assert set(special) == {(0,0), (6,4)}
            u, v = special[(0,0)], special[(6,4)]
            assert u[:2] == v[:2] and u[0][2][0] == 93 and u[0][-1][0] == 12 and u[1][0] == 7
            assert u[2:] == (((28,1),), (27,28)) and v[2:] == ((), (27,27))
    assert count == 6
    print("K5 original 33 rows and 32 directions", count, flush=True)


if __name__ == "__main__":
    source_integrity()
    check_metadata()
    check_original()
    check_partition()
    runpy.run_path(str(ROOT / "inert.py"), run_name="__main__")
