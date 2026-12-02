"""Independent chronological receipt fold and exact j=10 window ledger."""
from collections import Counter, defaultdict
from contextlib import ExitStack
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import re
from zipfile import ZipFile

FIRST, WHOLE = 14656, 16001
FACTOR = 44207255603145529268429377537
PACKED_FORMAT = re.compile(r"(?:.*/)?whole-1-1-([0-9]{5})\.json")
HISTORICAL = (
    ("first", "worker-0", "first", "plan", 0, 480),
    ("first", "worker-1", "first", "plan", 480, 960),
    ("second", "worker-0", "second", "plan", 960, 2400),
    ("second", "worker-1", "second", "plan", 2400, 3840),
    ("third", "worker-0", "third", "plan", 3840, 5280),
    ("third", "worker-1", "third", "plan", 5280, 5312),
    ("fourth", "resumed", "third", "plan", 5312, 6720),
    ("fourth", "optional", "fourth", "optional_plan", 6720, 6888),
    ("fifth", "main", "fifth", "main_plan", 6888, 8328),
    ("fifth", "extra", "fifth", "extra_plan", 8328, 8472),
    ("sixth", "main", "sixth", "main_plan", 8472, 9912),
    ("sixth", "extra", "sixth", "extra_plan", 9912, 10088),
    ("seventh", "main", "seventh", "main_plan", 10088, 11528),
    ("eighth", "main", "eighth", "main_plan", 11528, 12968),
    ("eighth", "extra", "eighth", "extra_plan", 12968, 13120),
    ("ninth", "main", "ninth", "main_plan", 13120, 14560),
    ("ninth", "extra", "ninth", "extra_plan", 14560, FIRST),
)
RETAINED = (
    ("fifth", "evidence_sample", 6888, 6920),
    ("seventh", "evidence_probe", 10088, 10128),
)
LEDGER_PINS = (
    ("52.json", 52, "7d634498b1277b02d23151451b18de0d0fb6b0a2eeacb3afd989d4471a436258"),
    ("initial8.json", 8, "05697830e8bf1ee2c00f222c4a544f39fc024427ffda6a0d6a120e76e3287242"),
    ("light3.json", 3, "f1439d42b76c82c2f22eb404f3cff4f531cca31e4510add277bfa2ffa21aea7d"),
    ("193.json", 1, "6e300cbd144a01a8bc6991086776aaac6d9b2fd3aea394760436f7d4273da6bf"),
    ("17_1.json", 1, "322e793b01c7425d4dd783f49299423cd29eca58303bf5df33d47e4c086f6b05"),
    ("17_17.json", 1, "8cb680899646f330aa3cc4ac49adb00a58283f38849c8cfb9290ae3a3079166f"),
)


def sha(raw):
    return sha256(raw).hexdigest()


def receipt_path(folder, i):
    return f"{folder}/whole-1-1-{i:05d}.json"


def index_bounds(row, clip):
    base, step, positions = row["native"]
    width = row["clip_width"]
    lo, hi = clip * width, min(positions, (clip + 1) * width) - 1
    u = [base + step * lo, base + step * hi]
    e = [FACTOR * row["key"][0] * x for x in u]
    assert lo <= hi < positions and all(x % 96 == row["key"][1] for x in e)
    return [lo, hi], u, e


def flat_fold(a, n, row, modulus, current_count):
    series = list(HISTORICAL) + [("current", "main", "current", "main_plan", FIRST, FIRST + current_count)]
    tags, factors = Counter(), defaultdict(lambda: 1)
    historical_terms = 0
    full_product, visited, index_next, clip_next = 1, 0, 0, 0
    last_e = None
    last_receipt = None
    kept = set()
    evidence = []
    names = defaultdict(set)
    canonical = n["canonical"]
    decode = n["decode"]
    stride = row["native"][1] * FACTOR
    with ExitStack() as stack:
        slots = sorted({slot for slot, *_ in HISTORICAL})
        zips = {slot: stack.enter_context(ZipFile(getattr(a, slot))) for slot in slots}
        def read(slot, path):
            if slot == "current":
                return (a.spools / path.removeprefix("evidence/")).read_bytes()
            return zips[slot].read(path)

        for slot, folder, plan_slot, plan_name, lo, hi in series:
            assert lo == clip_next
            raw_plan = read(plan_slot, f"evidence/{plan_name}.json")
            plan = decode(raw_plan)
            ph = sha(raw_plan)
            assert plan["whole_windows"] == [row] and any(x <= lo <= hi <= y for x, y in plan["clip_ranges"])
            group_hash = sha256()
            first_e = index_bounds(row, lo)[-1][0] if hi > lo else None
            for i in range(lo, hi):
                path = receipt_path(f"evidence/{folder}", i)
                names[slot].add(path)
                raw = read(slot, path)
                box = decode(raw)
                q = box["receipt"]
                assert box["sha256"] == sha(canonical(q))
                assert (q["key"], q["clip"], q["role"], q["plan_sha256"]) == ([1, 1], i, "whole", ph)
                assert q["cover"] == [31] and q["modulus_bits"] == modulus.bit_length() == 3635
                ind, u, e = index_bounds(row, i)
                assert (q["index"], q["u"], q["e"]) == (ind, u, e)
                assert ind[0] == index_next and (last_e is None or e[0] == last_e + stride)
                index_next, last_e, clip_next = ind[1] + 1, e[1], i + 1
                assert q["stream_hashes"][0] == q["stream_hashes"][1]
                assert q["atom_hashes"] == [sha(canonical(q["atoms"]))] * 2
                packed = q["packed_reference"]
                if i in plan["packed_reference_clips"]:
                    assert packed == dict(stream_sha256=q["stream_hashes"][0], atom_sha256=q["atom_hashes"][0],
                                          prime_words=q["visits"][3], terminal=q["terminal"])
                else:
                    assert packed is None
                term = sum(count for _, count, _ in q["atoms"])
                assert term == q["terminal"] and q["terminal_bytes"] == 9 * term
                product_i = prod(int(x, 16) for _, _, x in q["atoms"]) % modulus
                assert (int(q["product"], 16), int(q["gcd"], 16)) == (product_i, gcd(product_i, modulus))
                group_hash.update(bytes.fromhex(sha(raw)))
                if i == WHOLE - 1:
                    last_receipt = dict(index=ind, u=u, e=e, positions=ind[1] - ind[0] + 1,
                                        terminal=term, receipt_sha256=sha(raw), packed=packed)
                if i == a.omit:
                    continue
                kept.add(i)
                visited += term
                if i < FIRST:
                    historical_terms += term
                full_product = full_product * product_i % modulus
                for tag, count, value in q["atoms"]:
                    tags[tag] += count
                    factors[tag] = factors[tag] * int(value, 16) % modulus
            evidence.append(dict(archive=slot, folder=folder, plan_sha256=ph, clips=[lo, hi],
                                 e_bounds=[first_e, last_e] if hi > lo else None,
                                 receipts_sha256=group_hash.hexdigest()))
        for slot, folder, lo, hi in RETAINED:
            assert read(slot, f"{folder}/main_plan.json") == read(slot, "evidence/main_plan.json")
            for i in range(lo, hi):
                path = receipt_path(f"{folder}/main", i)
                assert read(slot, path) == read(slot, receipt_path("evidence/main", i))
                names[slot].add(path)
        for slot, z in zips.items():
            assert {x for x in z.namelist() if PACKED_FORMAT.fullmatch(x)} == names[slot]
        local_files = {f"evidence/{x.relative_to(a.spools).as_posix()}"
                       for x in a.spools.rglob("whole-1-1-*.json")}
        assert local_files == names["current"]
    assert clip_next == FIRST + current_count
    assert historical_terms == 2562818605
    assert full_product == prod(factors.values()) % modulus and visited == sum(tags.values())
    if clip_next == WHOLE:
        assert index_next == row["native"][2] and last_receipt and last_receipt["packed"]
        assert last_receipt["positions"] == 213650946233 < row["clip_width"]
    missing = sorted(set(range(WHOLE)) - kept)
    result = dict(verified_clips=len(kept), verified_terminal=visited,
                  product=format(full_product, "x"), gcd=format(gcd(full_product, modulus), "x"),
                  per_mask=[[tag, tags[tag], format(factors[tag], "x")] for tag in sorted(tags)],
                  missing_ranges=n["intervals"](missing), source_groups=evidence,
                  checked_physical_positions=index_next, checked_last_e=last_e, final_receipt=last_receipt,
                  retained_receipt_copies=sum(hi - lo for _, _, lo, hi in RETAINED))
    return result


def ledger(rank_raw, decode, stock, whole_excluded):
    assert sha(rank_raw) == "0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52"
    rank = decode(rank_raw)
    windows = {tuple(r["key"]): r for r in rank["windows"]}
    assert len(windows) == rank["native_count"] == 74 and rank["phase"] == 10
    excludes = set()
    receipts = []
    for name, size, pin in LEDGER_PINS:
        raw = (Path(__file__).parent / "ledger_inputs" / name).read_bytes()
        assert sha(raw) == pin
        d = decode(raw)
        assert d["phase"] == 10 and d["whole_excluded"] == len(d["whole_windows"]) == size
        for r in d["whole_windows"]:
            k = tuple(r["key"])
            assert k not in excludes
            w = windows[k]
            assert r["status"] == "excluded" and r["gcd"] == "1" and not r["missing"]
            assert r["clips"] == r["expected_clips"] == w["clips"]
            assert r["terminal"] == w["terminal"] > 0
            assert r["e_bounds"] == [index_bounds(w, 0)[-1][0], index_bounds(w, w["clips"] - 1)[-1][1]]
            assert r["cover"] == w["cover"]["blocks"]
            m = prod(stock[i] for i in r["cover"])
            v = int(r["product"], 16)
            assert 0 <= v < m and gcd(v, m) == 1 and r["modulus_bits"] == m.bit_length()
            excludes.add(k)
        receipts.append([name, size, pin])
    (control,) = [r for r in rank["controls"] if r["key"] == [1326817, 17]]
    k = (1326817, 17)
    w = windows[k]
    ind, _, e = index_bounds(w, 0)
    m = prod(stock.values())
    assert k not in excludes and w["clips"] == 1 and control["complete"]
    assert (control["index"], control["e"], control["terminal"], control["modulus_bits"]) == (
        ind, e, w["terminal"], m.bit_length())
    assert control["gcd"] == "1" and gcd(int(control["product"], 16), m) == 1
    excludes.add(k)
    empty = {k for k, w in windows.items() if w["terminal"] == 0}
    assert not excludes & empty
    open_before = set(windows) - excludes - empty
    assert (len(excludes), len(empty), open_before) == (67, 5, {(1, 1), (1, 17)})
    after = excludes | ({(1, 1)} if whole_excluded else set())
    opened = set(windows) - after - empty
    return dict(before=dict(nonempty_excluded=len(excludes), empty=len(empty), open=len(open_before)),
                after=dict(nonempty_excluded=len(after), empty=len(empty), open=len(opened)),
                open_keys=sorted(opened), empty_keys=sorted(empty), baseline_receipts=receipts,
                completed_rank_control=list(k), phase_closed=not opened)
