import argparse
from fractions import Fraction
from hashlib import sha1, sha256
from json import loads
from math import ceil
from os import environ
from pathlib import Path
from subprocess import run
import sys

ROOT = Path(__file__).resolve().parent

def load(name):
    return loads((ROOT / name).read_text())

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    for name, digest in load("manifest.json").items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    sources = load("source-map.json")["sources"]
    for source in sources:
        content = (ROOT / source["local"]).read_bytes()
        header = f"blob {len(content)}\0".encode()
        assert sha1(header + content).hexdigest() == source["git_blob"], source
    receipts = load("receipt-index.json")
    assert [receipt["id"] for receipt in receipts] == ["pr-1488", "pr-1491", "independent", "pinned-types"]
    for receipt in receipts:
        assert receipt["exit_code"] == 0 and receipt["wall_seconds"] > 0
        for stream in ("stdout", "stderr"):
            record = receipt[stream]
            content = (ROOT / record["path"]).read_bytes()
            assert sha256(content).hexdigest() == record["sha256"], receipt
        if receipt["id"] in ("pr-1488", "pr-1491"):
            published = ROOT / "sources" / receipt["id"] / "replay_log.txt"
            assert published.read_bytes() == (ROOT / receipt["stdout"]["path"]).read_bytes()
        if args.full:
            proc = run([sys.executable, *receipt["argv"][1:]], cwd=ROOT / receipt["cwd"],
                       env={**environ, "OPENBLAS_NUM_THREADS": "1"},
                       capture_output=True, check=True)
            for stream in ("stdout", "stderr"):
                assert sha256(getattr(proc, stream)).hexdigest() == receipt[stream]["sha256"], receipt

    scope = load("scope.json")
    rows = load("slice-totals.json")
    assert [row["slice"] for row in rows] == list(range(216))
    assert scope["selector"]["addresses"] == 216 * 3220063
    lines = (ROOT / "receipts/independent.stdout").read_text().splitlines()
    selector = scope["selector"]
    expected_hist = [selector[key] for key in
                     ("eligibility_lists", "addresses", "min_k", "addresses_at_minimum",
                      "types", "histogram_sha256")]
    assert lines[0] == "K7 " + scope["K7"]
    assert lines[1] == "Independent literal-selector histogram " + " ".join(map(str, expected_hist)) + " weighted ties 579832902"
    type_line = f'TYPE_SCORES {selector["types"]} {selector["type_scores_sha256"]}'
    assert lines[-1] == type_line
    assert (ROOT / "receipts/pinned-types.stdout").read_text().strip() == type_line
    columns = tuple(scope["projections"])
    assert len(columns) == 4
    for row, line in zip(rows, lines[6:-1], strict=True):
        assert line.split() == ["SLICE", str(row["slice"]), *(row[name] for name in columns)]
        values = [int(row[name]) for name in columns]
        assert values[0] >= values[1] >= values[2] > values[3]
    for name, record in scope["projections"].items():
        values = [int(row[name]) for row in rows]
        largest = max(values)
        assert sum(values) == int(record["sum"])
        assert largest == int(record["max"])
        assert ceil(Fraction(sum(values), 216 * 100 * 3220063)) == int(record["overall_num"])
        assert ceil(Fraction(largest, 100 * 3220063)) == int(record["fixed_num"])
        if name in ("single", "pair"):
            assert [i for i, val in enumerate(values) if val == largest] == [23, 131]
    print(f"Wave 108 PASS: {len(sources)} pinned blobs, {len(receipts)} receipts, {len(rows)} exact slice totals")

if __name__ == "__main__":
    main()
