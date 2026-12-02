"""Verify and fold the external raw j10 receipts without executing native engines."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "sources/2795/evidence"
OLD = ROOT / "sources/wave-348/sources"
ARCHIVE = "e8e05335c245e9725ee9beeae2a1426812e144c6a9b205fae4a5681de1627408"
RESULT = "7d634498b1277b02d23151451b18de0d0fb6b0a2eeacb3afd989d4471a436258"
PLAN = "ae54f7000229727ae39152e0291185402584deb35f0a641cfc7d3e5f9b1adc43"
SELECTION = "cfece8cb8c699d1afb403aff6778e5ed54fb90eaf0fde163fbf38e7d9cab310a"
FACTOR = 44207255603145529268429377537
LOW = 6052340913597920775225260228174851431103096879347420921089
HIGH = 6182504721181719864649965336131991909024182184542026695705


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def read(raw, pin=None):
    if pin is not None:
        assert digest(raw) == pin
    value = loads(raw)
    assert raw == canonical(value)
    return value


def keyed(rows):
    table = {tuple(row["key"]): row for row in rows}
    assert len(table) == len(rows)
    return table


def fold(row, registrations, stocks, omit=None):
    s, sign = row["key"]
    first, step, size = row["native"]
    width, expected = row["clip_width"], row["clips"]
    multiplier = FACTOR * s
    lo, hi = row["physical"]
    assert (lo, hi) == ((LOW + multiplier - 1) // multiplier, HIGH // multiplier)
    assert first - step < lo <= first <= first + step * (size - 1) <= hi < first + step * size
    assert step == 32 * 3**21 and expected == (size + width - 1) // width
    cover = row["cover"]["blocks"]
    edges = row["cover"]["edges"]
    assert len(cover) == len(set(cover)) and edges and all(set(edge) <= stocks.keys() for edge in edges)
    valid = (c for k in range(1, len(stocks) + 1) for c in combinations(stocks, k)
             if all(set(c).intersection(edge) for edge in edges))
    smallest = min(valid, key=lambda c: (prod(stocks[b] for b in c), c))
    assert tuple(cover) == smallest and row["cover"]["native_mod9"] == first % 9
    modulus = prod(stocks[b] for b in cover)
    assert modulus.bit_length() == row["cover"]["modulus_bits"]

    missing = [i for i in range(expected) if i not in registrations or i == omit]
    summary = dict(key=[s, sign], clips=expected - len(missing), expected_clips=expected, missing=missing)
    if missing:
        return dict(summary, status="open", gcd=None)

    counts = Counter()
    products = defaultdict(lambda: 1)
    visit_columns = []
    commitment = []
    previous = (-1, first - step, multiplier * (first - step))
    whole_product = 1
    for i in range(expected):
        raw = registrations[i]
        box = read(raw)
        receipt = box["receipt"]
        assert box["sha256"] == digest(canonical(receipt))
        assert (receipt["key"], receipt["clip"], receipt["role"], receipt["plan_sha256"]) == ([s, sign], i, "whole", PLAN)
        assert receipt["cover"] == cover and receipt["modulus_bits"] == modulus.bit_length()
        index = [width * i, min(width * (i + 1), size) - 1]
        u = [first + step * j for j in index]
        e = [multiplier * x for x in u]
        assert [receipt["index"], receipt["u"], receipt["e"]] == [index, u, e]
        assert [index[0], u[0], e[0]] == [previous[0] + 1, previous[1] + step, previous[2] + multiplier * step]
        assert LOW <= e[0] <= e[1] <= HIGH and all(x % 96 == sign for x in e)
        previous = (index[1], u[1], e[1])

        stream, other = receipt["stream_hashes"]
        assert stream == other and len(bytes.fromhex(stream)) == 32
        atoms = receipt["atoms"]
        assert receipt["atom_hashes"] == [digest(canonical(atoms))] * 2
        tags = [tag for tag, _, _ in atoms]
        assert tags == sorted(set(tags))
        assert len(receipt["visits"]) == 4 and all(x >= 0 for x in receipt["visits"])
        visit_columns.append(receipt["visits"])
        terminal = sum(n for _, n, _ in atoms)
        assert (terminal, 9 * terminal) == (receipt["terminal"], receipt["terminal_bytes"])
        clip_product = 1
        for tag, n, h in atoms:
            residue = int(h, 16)
            assert 1 <= tag < 64 and n > 0 and 0 <= residue < modulus and f"{residue:x}" == h
            counts[tag] += n
            products[tag] = products[tag] * residue % modulus
            clip_product = clip_product * residue % modulus
        assert [f"{clip_product:x}", f"{gcd(clip_product, modulus):x}"] == [receipt["product"], receipt["gcd"]]
        whole_product = whole_product * clip_product % modulus
        commitment.append([i, digest(raw), stream])

    assert previous[0] + 1 == size
    visits = list(map(sum, zip(*visit_columns, strict=True)))
    assert visits == row["visits"]
    assert counts == {tag: n for tag, *_, n in row["masks"] if n}
    assert sum(counts.values()) == row["terminal"]
    assert whole_product == prod(products.values()) % modulus
    common = gcd(whole_product, modulus)
    return dict(summary, status="excluded" if common == 1 else "nonunit_requires_localization",
                gcd=f"{common:x}", cover=cover, modulus_bits=modulus.bit_length(),
                terminal=row["terminal"], visits=visits, product=f"{whole_product:x}",
                atom_counts=sorted(counts.items()), e_bounds=[multiplier * first, previous[2]],
                clip_commitment_sha256=digest(canonical(commitment)))


def replay(archive, pin_output=None):
    assert digest(archive.read_bytes()) == ARCHIVE
    evidence = {p.name: p.read_bytes() for p in EVIDENCE.glob("*.json")}
    rank_raw = (OLD / "2785/exact.json").read_bytes()
    prior_raw = (OLD / "2787/evidence/result.json").read_bytes()
    rank, prior = read(rank_raw), read(prior_raw)
    plan = read(evidence["plan.json"], PLAN)
    selection = read(evidence["selection.json"], SELECTION)
    expected = evidence["result.json"]
    read(expected, RESULT)
    assert plan["phase"] == rank["phase"] == prior["phase"] == 10 and plan["reference_only"] == []
    assert plan["rank_sha256"] == digest(rank_raw) and selection["prior_result_sha256"] == digest(prior_raw)
    assert plan["measured_jobs_sha256"] == digest((OLD / "2785/jobs.json").read_bytes())
    assert plan["anchors"] == rank["anchors"] == [1694572635, 337744603]
    assert plan["literal_control"] == rank["literal_control"]
    assert rank["literal_control"][1:] == [7776, 55432752090077377]
    assert selection["plan_sha256"] == PLAN
    catalog, current = keyed(rank["windows"]), keyed(plan["whole_windows"])
    assert len(catalog) == 74 and len(current) == 52 and all(catalog[k] == row for k, row in current.items())
    empty = {k for k, w in catalog.items() if w["terminal"] == 0}
    completed_control = keyed([w for w in rank["controls"] if w["complete"]])
    assert set(completed_control) == {(1326817, 17)}
    initial = keyed(prior["whole_windows"])
    assert len(initial) == 8 and all(w["status"] == "excluded" and w["gcd"] == "1" for w in initial.values())
    legacy = initial.keys() | completed_control.keys()
    assert len(legacy) == 9 and legacy == set(map(tuple, selection["excluded_prior_keys"]))
    assert len(empty) == 5 and not any((empty & legacy, empty & current.keys(), legacy & current.keys()))
    assert sum(w["terminal"] for w in catalog.values()) == 7047693864
    assert sum(w["clips"] for w in catalog.values() if w["terminal"]) == 39623
    remaining = sorted(catalog.keys() - (empty | legacy | current.keys()))
    assert remaining == [(1, 1), (1, 17), (17, 1), (17, 17), (97, 1), (97, 17), (193, 1), (769, 1)]
    assert sum(catalog[k]["clips"] for k in remaining) == 39055

    stock_text = dict(read(evidence["stocks.json"]))
    stocks = {b: int(v, 16) for b, v in stock_text.items()}
    full_stock = prod(stocks.values())
    assert len(stocks) == 6 and full_stock.bit_length() == 35505
    assert plan["stock_blocks"] == read((OLD / "native/2764/exact.json").read_bytes())["residual_blocks"]
    for b, order, bits, sha in plan["stock_blocks"]:
        m = stocks[b]
        assert gcd(m, full_stock // m) == 1 and m.bit_length() == bits and digest(stock_text[b].encode()) == sha
        assert pow(3, order, m) == 1
        for p in range(2, order + 1):
            if order % p == 0 and all(p % d for d in range(2, isqrt(p) + 1)):
                assert gcd(pow(3, order // p, m) - 1, m) == 1
    for k, w in completed_control.items():
        control = int(w["product"], 16)
        assert w["index"] == [0, catalog[k]["native"][2] - 1]
        assert w["modulus_bits"] == full_stock.bit_length() and 0 <= control < full_stock
        assert w["gcd"] == "1" and gcd(control, full_stock) == 1 and w["terminal"] == catalog[k]["terminal"]

    registrations = {}
    with ZipFile(archive) as source:
        names = source.namelist()
        assert len(names) == len(set(names)) == 577
        for name, pinned in evidence.items():
            assert source.read(f"evidence/{name}") == pinned
        assert source.read("prior_result.json") == prior_raw
        # The archive uses the legacy nested-ZIP interface. The Git package
        # uses a different byte-pinned public-tree adapter.
        archive_sources = {
            "j10_batch.py": "c4b4a4d11b7a31dcb13ac1b17caa65e47a5d7118074c43c883dc8665749ede6f",
            "advance.py": "140e1153c22c06d9f1af14e6fd5ada21b564a19e1a27bb647e8106fd33e48bcb",
            "audit.py": "195e468111f1540ea16d893869c39cecaec1506580ddfc73ec9a026837ac2b9b",
        }
        for name, pin in archive_sources.items():
            assert digest(source.read(name)) == pin
        rank_archive = source.read("D13_fixed_U_qp3_j10_cached_bands.zip")
        assert digest(rank_archive) == plan["archive_sha256"]
        with ZipFile(BytesIO(rank_archive)) as zr:
            assert zr.read("exact.json") == rank_raw and zr.read("jobs.json") == (OLD / "2785/jobs.json").read_bytes()
            assert digest(zr.read("band_worker.cpp")) == plan["engine_source_sha256"]["eight_bands"]
            assert digest(zr.read("sealed_j11_s1.json")) == rank["closed_j11_receipt_sha256"]
            with ZipFile(BytesIO(zr.read("D13_fixed_U_qp3_j11_budget.zip"))) as zb:
                assert zb.read("exact.json") == (OLD / "native/2764/exact.json").read_bytes()
                assert zb.read("verify_j11_budget.py") == (OLD / "native/2764/verify_j11_budget.py").read_bytes()
                with ZipFile(BytesIO(zb.read("D13_fixed_U_qp3_j12_public_source.zip"))) as zn:
                    assert digest(zn.read("packed_binary.cpp")) == plan["engine_source_sha256"]["packed"]

        for lane, jobs in enumerate(selection["workers"]):
            assert len(jobs) == len({(s, sign) for s, sign, _ in jobs})
            assert sum(clips for _, _, clips in jobs) == (255, 303)[lane]
            dirname = f"evidence/worker-{lane}"
            assert source.read(f"{dirname}/stocks.json") == evidence["stocks.json"]
            for s, sign, clips in jobs:
                key = s, sign
                assert current[key]["clips"] == clips and key not in registrations
                registrations[key] = {i: f"{dirname}/whole-{s}-{sign}-{i:05d}.json" for i in range(clips)}
        assert registrations.keys() == current.keys()
        raw_paths = {p for table in registrations.values() for p in table.values()}
        assert raw_paths == {n for n in names if "/whole-" in n} and len(raw_paths) == 558
        contents = {p: source.read(p) for p in raw_paths}
    pins = canonical(dict(archive_sha256=ARCHIVE, result_sha256=RESULT,
                          members={p: digest(b) for p, b in contents.items()}))
    if pin_output is not None:
        pin_output.write_bytes(pins)
    assert pins == (ROOT / "indices/native-receipts.json").read_bytes()

    windows = [fold(row, {i: contents[path] for i, path in registrations[k].items()}, stocks)
               for k, row in current.items()]
    assert all(w["gcd"] == "1" and w["status"] == "excluded" for w in windows)
    actual = dict(phase=10, plan_sha256=PLAN, whole_windows=windows, reference_only=[], whole_excluded=len(windows))
    assert canonical(actual) == expected and sum(row["terminal"] for row in windows) == 99766729
    omit_key, omit_clip = (289, 1), 66
    reduced = fold(current[omit_key],
                   {i: contents[path] for i, path in registrations[omit_key].items()}, stocks, omit=omit_clip)
    full = keyed(windows)[omit_key]
    assert full["clips"] == 133
    assert reduced == dict(key=[289, 1], clips=132, expected_clips=133, missing=[66], status="open", gcd=None)
    assert sum(w["status"] == "excluded" for k, w in keyed(windows).items() if k != omit_key) == 51
    print("Independent raw fold:", RESULT)
    print("255 + 303 receipts, 52 complete unit gcds, 99,766,729 terminal records")
    print("Omit (289,1) clip 66: 132/133 clips, open, null gcd, 51 complete exclusions")
    print("Fixed j10 scope: 74 signed windows, five empty, 9 prior + 52 new exclusions, eight nonempty open (39055 clips)")
    print("Open keys:", remaining)


if __name__ == "__main__":
    assert __debug__
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--write-pins", type=Path)
    args = parser.parse_args()
    replay(args.archive, args.write_pins)
