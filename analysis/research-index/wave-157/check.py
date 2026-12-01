"""Check and replay Wave 157. Use --full to repeat the complete GMP census."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument("--full", action="store_true")
args = parser.parse_args()

def read(name):
    return loads((root / name).read_text())

manifest = read("manifest.json")
optional = {"check.tmp", "replay.tmp", "receipts/pr-1740.json", "receipts/pr-1740.stdout", "receipts/pr-1740.stderr"}
assert {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} - optional == set(manifest) | {"manifest.json"}
for path, digest in manifest.items():
    assert sha256((root / path).read_bytes()).hexdigest() == digest, path
sources = read("source-map.json")["sources"]
scope = read("scope.json")
assert len(sources) == 7
for row in sources:
    assert scope["results"][str(row["pr"])]["head"] == row["head"]
    b = (root / row["local"]).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == row["git_blob"]
ids = read("receipt-index.json")
assert ids == ["pr-1738","pr-1739","pr-1740-direct-absent","pr-1740-direct-same","independent"]
jobs = {}
for name in ids:
    r = read(f"receipts/{name}.json")
    assert r["id"] == name and r["exit_code"] == 0 and r["wall_seconds"] > 0
    expected = []
    for stream in ("stdout", "stderr"):
        row = r[stream]
        data = (root / row["path"]).read_bytes()
        assert sha256(data).hexdigest() == row["sha256"]
        expected.append(data)
    jobs[name] = (r, expected)
assert jobs["pr-1740-direct-absent"][1][0].strip() == b"1594323 1594323 -1 0"
assert jobs["pr-1740-direct-same"][1][0].strip() == b"1594323 1594323 -1 0"

def replay(name, binaries):
    r, expected = jobs[name]
    command = r["argv"][:]
    command[0] = binaries.get(command[0], command[0])
    out = run(command, cwd=root / r["cwd"], capture_output=True, timeout=1800)
    assert (out.returncode, out.stdout, out.stderr) == (0,*expected), name

light = [name for name in ids if not name.startswith("pr-1740")]
for name in light:
    replay(name, {})
if args.full:
    with TemporaryDirectory(prefix="wave-157-") as folder:
        binaries = {}
        for stem in ("replay",):
            source = root / f"sources/1740/{stem}.cpp"
            binary = str(Path(folder) / stem)
            run(["g++","-O3","-std=c++17",str(source),"-lgmpxx","-lgmp","-o",binary], check=True)
            binaries[f"./{stem}.tmp"] = binary
        names = [name for name in ids if name.startswith("pr-1740")]
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(lambda name: replay(name, binaries), names))
print(f"Wave 157 PASS: {len(sources)} pinned blobs, {len(ids)} receipts" + ("; all rerun" if args.full else "; fast controls rerun"))
