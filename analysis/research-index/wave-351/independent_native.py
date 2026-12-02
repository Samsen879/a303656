"""Verify and fold the external raw j10 receipts without executing native engines."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
from itertools import combinations, groupby
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "sources/2799"
OLD = ROOT / "sources/wave-350/sources"
ARCHIVE = "07b91c2cbefa8d90756b886a1fb039f7ed1630a5c2331f3e9580949f59d003df"
RESULT = "f1439d42b76c82c2f22eb404f3cff4f531cca31e4510add277bfa2ffa21aea7d"
PLAN = "9d5c0b87f070ff1311562b3e6de95165858c9b90f07252af4c88c0dfb8f7b1b8"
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



def runs(indices):
    result = []
    for _, group in groupby(enumerate(indices), key=lambda pair: pair[1] - pair[0]):
        values = [j for _, j in group]
        result.append([values[0], values[-1] + 1])
    return result


def fold(row, registrations, stocks):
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

    assert set(registrations) <= set(range(expected))
    present = sorted(registrations)
    missing = sorted(set(range(expected)) - registrations.keys())
    summary = dict(key=[s, sign], clips=len(present), expected_clips=expected, missing=missing)

    counts = Counter()
    products = defaultdict(lambda: 1)
    visit_columns = []
    commitment = []
    previous = (-1, first - step, multiplier * (first - step))
    whole_product = 1
    previous_clip = -1
    for i in present:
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
        if i == previous_clip + 1:
            assert [index[0], u[0], e[0]] == [previous[0] + 1, previous[1] + step, previous[2] + multiplier * step]
        assert LOW <= e[0] <= e[1] <= HIGH and all(x % 96 == sign for x in e)
        previous = (index[1], u[1], e[1])
        previous_clip = i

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

    assert whole_product == prod(products.values()) % modulus
    terminal = sum(counts.values())
    spool_sha = digest(canonical(commitment))
    compact = dict(key=[s, sign], declared_clips=expected, verified_clips=len(present),
                   completed_ranges=runs(present), missing_ranges=runs(missing),
                   terminal=terminal, physical_index_bounds=[0, size-1], cover=cover,
                   gcd=None, status="open", spool_sha256=spool_sha)
    if missing:
        return dict(summary, status="open", gcd=None), compact

    assert previous[0] + 1 == size
    visits = list(map(sum, zip(*visit_columns, strict=True)))
    assert visits == row["visits"]
    assert counts == {tag: n for tag, *_, n in row["masks"] if n}
    assert sum(counts.values()) == row["terminal"]
    common = gcd(whole_product, modulus)
    full = dict(summary, status="excluded" if common == 1 else "nonunit_requires_localization",
                gcd=f"{common:x}", cover=cover, modulus_bits=modulus.bit_length(),
                terminal=row["terminal"], visits=visits, product=f"{whole_product:x}",
                atom_counts=sorted(counts.items()), e_bounds=[multiplier * first, previous[2]],
                clip_commitment_sha256=spool_sha)
    compact.update(gcd=full["gcd"], status=full["status"], e_bounds=full["e_bounds"])
    return full, compact


def replay(archive, pin_output=None):
    assert digest(archive.read_bytes()) == ARCHIVE
    rpath = OLD / "wave-348/sources/2785"
    rank_raw = (rpath / "exact.json").read_bytes()
    earlier = ((OLD / "wave-348/sources/2787/evidence/result.json").read_bytes(),
               (OLD / "2795/evidence/result.json").read_bytes())
    rank = read(rank_raw)
    pub_plan = (EVIDENCE / "evidence/plan.json").read_bytes()
    plan = read(pub_plan, PLAN)
    assert plan["rank_sha256"] == digest(rank_raw)
    assert plan["measured_jobs_sha256"] == digest((rpath / "jobs.json").read_bytes())
    assert plan["phase"] == rank["phase"] == 10 and plan["reference_only"] == []
    assert plan["anchors"] == rank["anchors"] == [1694572635, 337744603]
    assert plan["literal_control"] == rank["literal_control"]
    assert rank["literal_control"][1:] == [7776, 55432752090077377]
    assert plan["excluded_antecedents"] == [digest(b) for b in earlier]
    assert plan["declared_jobs"] == [[0, 1], [2]]

    prior_keys = set()
    for raw, count in zip(earlier, (8, 52), strict=True):
        receipt = read(raw)
        assert receipt["phase"] == 10 and receipt["whole_excluded"] == count
        table = keyed(receipt["whole_windows"])
        assert len(table) == count and all(w["status"] == "excluded" and w["gcd"] == "1" and not w["missing"] for w in table.values())
        assert not prior_keys.intersection(table)
        prior_keys.update(table)
    control = keyed([w for w in rank["controls"] if w["complete"]])
    assert set(control) == {(1326817, 17)} and not prior_keys.intersection(control)
    prior_keys.update(control)
    catalog, wanted = keyed(rank["windows"]), keyed(plan["whole_windows"])
    assert len(catalog) == 74 and len(prior_keys) == 61
    assert list(wanted) == [(769, 1), (97, 1), (97, 17)]
    assert [w["clips"] for w in wanted.values()] == [266, 395, 395]
    assert all(catalog[k] == row for k, row in wanted.items())
    empty = {k for k, w in catalog.items() if w["terminal"] == 0}
    assert len(empty) == 5 and not any((prior_keys & empty, prior_keys & wanted.keys(), empty & wanted.keys()))
    assert sum(w["clips"] for w in catalog.values() if w["terminal"]) == 39623
    assert sum(w["terminal"] for w in catalog.values()) == 7047693864
    remaining = sorted(catalog.keys() - (empty | prior_keys | wanted.keys()))
    outside = [[*k, catalog[k]["clips"]] for k in remaining]
    assert outside == [[1,1,16001],[1,17,16001],[17,1,2469],[17,17,2469],[193,1,1059]]

    stock_raw = (EVIDENCE / "evidence/fold/stocks.json").read_bytes()
    stock_text = dict(read(stock_raw))
    stocks = {b: int(v, 16) for b, v in stock_text.items()}
    assert list(stocks) == [29, 30, 31, 32, 33, 35]
    full_stock = prod(stocks.values())
    budget = read((OLD / "wave-348/sources/native/2764/exact.json").read_bytes())
    assert plan["stock_blocks"] == budget["residual_blocks"] and full_stock.bit_length() == 35505
    for b, order, bits, sha in plan["stock_blocks"]:
        m = stocks[b]
        assert gcd(m, full_stock // m) == 1 and m.bit_length() == bits and digest(stock_text[b].encode()) == sha
        assert pow(3, order, m) == 1
        for p in range(2, order + 1):
            if order % p == 0 and all(p % d for d in range(2, isqrt(p) + 1)):
                assert gcd(pow(3, order // p, m) - 1, m) == 1
    for k, w in control.items():
        control_product = int(w["product"],16)
        assert w["index"] == [0, catalog[k]["native"][2] - 1] and w["terminal"] == catalog[k]["terminal"]
        assert w["modulus_bits"] == full_stock.bit_length() and 0 <= control_product < full_stock
        assert w["gcd"] == "1" and gcd(control_product, full_stock) == 1

    registrations = {}
    paths = {}
    with ZipFile(archive) as source:
        names = source.namelist()
        assert len(names) == len(set(names)) == 1086
        bound = ("evidence/plan.json", "evidence/fold/result.json", "evidence/fold/stocks.json",
                 "evidence/ab/result.json", "evidence/ab/compact.json", "compact.json",
                 "evidence/recovery-001.json", "evidence/wave-0-000.json", "evidence/wave-1-001.json")
        for name in bound:
            assert source.read(name) == (EVIDENCE / name).read_bytes()
        assert source.read("initial_result.json") == earlier[0]
        assert source.read("advance_result.json") == earlier[1]
        nested = source.read("D13_fixed_U_qp3_j10_cached_bands.zip")
        assert digest(nested) == plan["archive_sha256"]
        with ZipFile(BytesIO(nested)) as zr:
            assert zr.read("exact.json") == rank_raw and zr.read("jobs.json") == (rpath / "jobs.json").read_bytes()
            assert digest(zr.read("band_worker.cpp")) == plan["engine_source_sha256"]["eight_bands"]
            assert digest(zr.read("sealed_j11_s1.json")) == rank["closed_j11_receipt_sha256"]
            with ZipFile(BytesIO(zr.read("D13_fixed_U_qp3_j11_budget.zip"))) as zb:
                assert read(zb.read("exact.json")) == budget
                with ZipFile(BytesIO(zb.read("D13_fixed_U_qp3_j12_public_source.zip"))) as zn:
                    assert digest(zn.read("packed_binary.cpp")) == plan["engine_source_sha256"]["packed"]
        for lane, (key, row) in enumerate(wanted.items()):
            paths[key] = {i: f"evidence/worker-{lane}/whole-{key[0]}-{key[1]}-{i:05d}.json"
                          for i in range(row["clips"])}
            registrations[key] = {i: source.read(n) for i, n in paths[key].items()}
            assert source.read(f"evidence/worker-{lane}/stocks.json") == stock_raw
        members = {n: digest(registrations[k][i]) for k, group in paths.items() for i, n in group.items()}
        assert len(members) == 1056 and members.keys() == {n for n in names if "/whole-" in n}
    pins = canonical(dict(archive_sha256=ARCHIVE, result_sha256=RESULT, members=members))
    if pin_output is not None:
        pin_output.write_bytes(pins)
    assert pins == (ROOT / "indices/native-receipts.json").read_bytes()

    def refold(reg):
        pairs = [fold(row, reg[k], stocks) for k, row in wanted.items()]
        results, compact = map(list, zip(*pairs, strict=True))
        complete = sum(w["status"] == "excluded" for w in results)
        merged = canonical(dict(phase=10, plan_sha256=PLAN, reference_only=[],
                                whole_excluded=complete, whole_windows=results))
        summary = canonical(dict(phase=10, plan_sha256=PLAN, whole_fold_sha256=digest(merged),
                                 prior_whole_excluded=61, new_whole_excluded=complete,
                                 rank_empty=sorted(empty), outside_nonempty=outside,
                                 outside_clips=sum(x[-1] for x in outside), windows=compact))
        return merged, summary

    merged, summary = refold(registrations)
    assert merged == (EVIDENCE / "evidence/fold/result.json").read_bytes() and digest(merged) == RESULT
    assert summary == (EVIDENCE / "compact.json").read_bytes()
    assert [w["terminal"] for w in read(merged)["whole_windows"]] == [50932050, 75719301, 75722144]
    assert read(merged)["whole_excluded"] == 3

    recovery = read((EVIDENCE / "evidence/recovery-001.json").read_bytes())
    checkpoint = recovery["present_checkpoint_indices"]
    assert recovery["plan_sha256"] == PLAN and recovery["next_workers"] == [1,2] and recovery["attempt"] == 1
    assert checkpoint == [list(range(266)), list(range(350)), []]
    partial, compact = refold({k: {i: registrations[k][i] for i in indices}
                               for k, indices in zip(wanted, checkpoint, strict=True)})
    assert partial == (EVIDENCE / "evidence/ab/result.json").read_bytes()
    assert compact == (EVIDENCE / "evidence/ab/compact.json").read_bytes()
    assert read(partial)["whole_excluded"] == 1

    omitted = {k: reg.copy() for k, reg in registrations.items()}
    omitted[97,17].pop(200)
    mutated = read(refold(omitted)[0])
    assert mutated["whole_excluded"] == 2 and keyed(mutated["whole_windows"])[97,17] == {
        "key":[97,17], "clips":394, "expected_clips":395, "missing":[200], "gcd":None, "status":"open"}
    print("Independent final and checkpoint fold bytes matched:", digest(merged), digest(partial))
    print("266 + 395 + 395 receipts, three whole-window unit gcds, 202,373,495 terminal addresses")
    print("Checkpoint: 266 / 350 / 0 clips, one exclusion, two null gcds")
    print("Omit (97,17) clip 200: 394/395 clips, open/null gcd, two complete exclusions")
    print("Fixed j10 scope: 74, with 64 nonempty excluded, five empty, five nonempty open (37999 clips)")
    print("Open keys:", remaining)


if __name__ == "__main__":
    assert __debug__
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--write-pins", type=Path)
    args = parser.parse_args()
    replay(args.archive, args.write_pins)
