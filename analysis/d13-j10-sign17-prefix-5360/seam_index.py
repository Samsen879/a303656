"""Read exact seam receipts using the normal cold-fold certificate."""
from contextlib import ExitStack
from hashlib import file_digest, sha256
from json import dumps, loads
from pathlib import Path
from sys import argv
from zipfile import ZipFile

if len(argv) != 6:
    raise SystemExit("usage: seam_index.py CERT FIRST_RAW SECOND_RAW THIRD_RAW FOURTH_RAW")
path, *paths = map(Path, argv[1:])
cert = loads(path.read_bytes())
assert cert["omitted_control_clip"] is None
proof = cert["archive_authentication"]
stage = cert["stage"]
[lo, hi], = stage["sealed_ranges"]
groups = proof["authenticated_plans"] + [{
    "archive": "current", "plan_sha256": stage["plan_sha256"],
    "range": [lo, hi], "terminal": stage["verified_terminal"],
    "receipts_sha256": stage["receipts_sha256"],
}]
assert cert["verified_clips"] == hi and cert["sealed_ranges"] == [[0, hi]]

def digest(raw):
    return sha256(raw).hexdigest()

def arc_hash(path):
    with path.open("rb") as source:
        return file_digest(source, "sha256").hexdigest()

def boundary(raw, i, p):
    r = loads(raw)["receipt"]
    assert r["clip"] == i and r["key"] == [1, 17] and r["plan_sha256"] == p
    return {k: r[k] for k in ("clip", "index", "u", "e")} | {"receipt_file_sha256": digest(raw)}

packs = ("prior", "second", "third", "fourth")
out = []
with ExitStack() as stack:
    archives = {label: stack.enter_context(ZipFile(src)) for label, src in zip(packs, paths, strict=True)}
    pins = {
        label: {"archive_sha256": arc_hash(src),
                "certificate_sha256": digest(archives[label].read("range_certificate.json"))}
        for label, src in zip(packs, paths, strict=True)
    }
    pins["current"] = {"certificate_sha256": digest(path.read_bytes())}
    for group in groups:
        label = group["archive"]
        archive = archives.get(label)
        x, y = group["range"]
        p = group["plan_sha256"]
        endpoints = []
        for i in (x, y - 1):
            name = f"whole-1-17-{i:05d}.json"
            if archive is None:
                member = "evidence/clips/" + name
                raw = (path.parent / member).read_bytes()
            else:
                members = sorted(n for n in archive.namelist() if n.endswith("/" + name))
                assert members
                member = members[0]
                raw = archive.read(member)
                assert all(archive.read(alias) == raw for alias in members[1:])
            endpoints.append(boundary(raw, i, p) | {"member": member})
        if out:
            prev = out[-1]["last"]
            assert x == out[-1]["range"][1]
            assert endpoints[0]["index"][0] == prev["index"][1] + 1
            assert endpoints[0]["e"][0] == prev["e"][1] + cert["route"]["exponent_stride"]
        else:
            assert x == 0
        out.append(group | dict(first=endpoints[0], last=endpoints[1]))
route = loads((path.parent / "evidence" / "signed_route.json").read_bytes())
assert sum(g["terminal"] for g in out) == cert["verified_terminal"]
result = dict(key=cert["key"], range=[0, hi], sources=pins, stock31_sha256=route["stock31_sha256"],
              exponent_stride=cert["route"]["exponent_stride"], segments=out)
print(dumps(result, separators=(",", ":"), sort_keys=True))
