#!/usr/bin/env python3
"""Read pinned projections and receipts; extract only the original signed key history."""
import ast
import re
import sys
from collections import Counter
from hashlib import sha256
from json import dumps, loads
from lzma import decompress
from pathlib import Path

PINS = {
    "projection.xz": "c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144",
    "3016.json": "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65",
    "3021.json": "0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1",
    "3024.json": "b2cda148b598872b0a70d791695bfa59500071b30f7380a1f7122cd966c0fd21",
    "3027.json": "83216a7732a4b89cec4f450cb6ae1ea772e8d914e6df3b0fb1ddaffa5590a929",
    "3031.json": "8673f0b44f5f343905233429c4ce115fffc6fe91e23e70ce6fcb0cc558cd34ee",
    "3033.json": "3bb1d7144d3c5251519d99a929fa4b45ffba504c4f0b4ef95b41f1390215a01c",
    "3035.json": "5c57979fd13c1ff32ec3049aad2b207d248c207f7d663a62e45132b00bcd5244",
    "3038.json": "f211e4d1edda46e6a375e25cd65c1cea2729b64aa0620d2bacce49106450c0de",
    "3041.json": "5d5a6d4b67d34f23b02d1f52e29f3972f80b00c62af83e825955aea4f36542c1",
    "3044.json": "134f162acf95d5c49965e660b6572d28d0d2622a5036bb558fc0388a01523e29",
    "3048.json": "8e33be24c7afc42690f939030998d7443054d33d507c03c56e0793f2ac980aac",
    "3052.json": "1068091a8934d611bdf1375f7f27b6000bfe3e58b60d7a4df6fc103987c3bfae",
    "3056.json": "cae6fbf6ea47a942eb281e49d618a11f338dae0d7094e0daaaa5e84c97c20487",
}
HEADS = {
    3016: "1a43c693f52966548e453250017e3fd3d3be2db7",
    3021: "afce35094cbf8d84491ebf1eda56d9ed6b516f84",
    3024: "f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5",
    3027: "77c7a00e8d28a0690f9e5175dfe4c0d9ab576176",
    3031: "a3a57cd304f7408fdf56d6f6b37eea5b3f875337",
    3033: "678122d17140f41790d4c2ba4cf21234da04596c",
    3035: "ede7da1bda819f97ee223f54491f6be134cbf4a0",
    3038: "cb142b18c2ef21124aa16a7814f331f4ce094673",
    3041: "26fec61841e5412bdab24be36d6081d514874401",
    3044: "ccd6b651e4bad6a12ea0daae49f184a7801a2620",
    3048: "2464998aead03bf2b920cac90b03c771af8e0e91",
    3052: "af06b8274c8bc7d84f48cabd62e31c755360f34d",
}
BASE_LEAN = "b555a26b72a74d9a3fb1ce0a75c8266f784d0f487fa087a5545b5bd8c45ccbc6"
BASE_KEYS = "236bfce76d06a87964aa51ddc761405a3eab0fa46dd1f112d9990244ec8094cb"
PROJECTION_RAW = "82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"


def digest(raw):
    return sha256(raw).hexdigest()


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def pinned(path, pin):
    data = path.read_bytes()
    need(digest(data) == pin, f"wrong immutable bytes: {path.name}")
    return data


def ordered_sha(keys):
    return digest((dumps(keys, separators=(",", ":")) + "\n").encode())


def key(raw):
    s, t = raw
    need(type(s) is int and s > 0 and type(t) is int and t in (1, 17), "invalid signed key")
    return s, t


def closed(rows):
    return [key(w["key"]) for w in rows if w["status"] == "signed_key_excluded"]


def extract(root, base_lean):
    raw = {name: pinned(root / name, pin) for name, pin in PINS.items()}
    docs = {int(name[:-5]): loads(data) for name, data in raw.items() if name.endswith(".json")}
    projection = decompress(raw["projection.xz"])
    need(digest(projection) == PROJECTION_RAW, "wrong original projection")
    projected = loads(projection)
    ordered = [key((w["s"], w["phase"])) for w in projected["windows"]]
    cofs = sorted({s for s, _ in ordered})
    need(len(cofs) == 37 and ordered == [(s, t) for s in cofs for t in (1,17)],
         "wrong ordered original 74")
    records = docs[3021]["keys"]
    need([key(r["key"]) for r in records] == ordered and
         [r["before"] for r in records] == [w["counts"][8] for w in projected["windows"]] and
         docs[3021]["source_commit"] == HEADS[3016], "projection-to-scope inventory mismatch")
    vote = Counter(r["status"] for r in records)
    need(vote == {"previously_sealed": 1,"empty": 5,"transfer_closed": 14,"open": 54}
         and dict(vote) == docs[3021]["status_counts"], "wrong scope verdict counts")
    sealed = [key(r["key"]) for r in records if r["status"] == "previously_sealed"]
    empty = [key(r["key"]) for r in records if r["status"] == "empty"]
    transferred = [r for r in records if r["status"] == "transfer_closed"]
    open_rows = {key(r["key"]): r for r in records if r["status"] == "open"}
    handoff = docs[3016]
    n_sha, height = handoff["original_N_sha256"], handoff["e_inclusive"]
    stride = projected["period"] * 3**19
    receiver = handoff["receiver_U_tag"]
    need(receiver == 1694572635 and handoff["phase"] == 9 and
         handoff["signed_window_excluded"] and [key(handoff["key"])] == sealed == [(1,17)],
         "wrong fixed-U handoff")
    need(empty == [key(k) for k in projected["old_signed_empty"]] ==
         [key(r["key"]) for r in records if r["before"] == 0] and
         all(r["after"] == 0 and r["before"] > 0 for r in transferred) and
         Counter(r["reason"] for r in transferred) == {"block31": 7, "blocks30_33": 7} and
         all(r["after"] > 0 for r in open_rows.values()), "scope reasons differ")
    batches = []
    live = ordered

    def add(number, retired, after):
        nonlocal live
        need(len(retired) == len(set(retired)) and set(retired) <= set(live),
             f"retirement #{number} outside live signed ledger")
        old = live
        live = [k for k in old if k not in retired]
        need(len(live) == after, f"wrong after count #{number}")
        batches.append((number, old, retired, live))

    add(3016, sealed, 73)
    add(3021, [key(r["key"]) for r in records if r["status"] in ("empty","transfer_closed")], 54)
    need(live == list(open_rows), "wrong post-transfer list")
    singleton, pair = docs[3024], docs[3027]
    need(singleton["upstream_commit"] == pair["map_commit"] == HEADS[3021] and
         pair["singleton_commit"] == HEADS[3024] and
         key(singleton["key"]) == key(pair["key"]) == (633313,17) and
         singleton["status"] == "excluded_by_exact_stock_nondivisibility" and
         pair["pair_excluded"] and pair["entire_key_excluded_with_prior_singleton"],
         "singleton and pair must both be present")
    add(3027, [key(pair["key"])], 53)
    mixed, two, bounded = (docs[x] for x in (3031,3033,3035))
    meta53 = mixed["open_key_map"]
    need([key(r["key"]) for r in meta53] == live and
         all(r["signed_addresses"] == open_rows[key(r["key"])]["after"] for r in meta53) and
         mixed["map_commit"] == HEADS[3021] and mixed["prior_commit"] == HEADS[3027] and
         mixed["selected"]["status"] == "entire_signed_key_excluded", "wrong #3031 inventory")
    add(3031, [key(mixed["key"])], 52)
    need(two["upstream_commit"] == HEADS[3031] and len(two["windows"]) == 2,
         "wrong #3033 pair ancestry")
    add(3033, closed(two["windows"]), 50)
    map50 = bounded["scope_map"]
    want50 = sorted((r["signed_addresses"], key(r["key"])) for r in meta53 if key(r["key"]) in live)
    need(bounded["preexisting_open_count"] == 50 and
         [(r["signed_addresses"],key(r["key"])) for r in map50] == want50,
         "wrong priority order of the 50 keys")
    for number, predecessor, count in zip(
        (3035,3038,3041,3044,3048,3052,3056),
        (3033,3035,3038,3041,3044,3048,3052),
        (49,47,45,43,41,39,38),
    ):
        doc = docs[number]
        need(doc["source_commit"] == HEADS[predecessor], f"wrong predecessor #{number}")
        source_rows = [doc["selected"]] if number == 3035 else doc.get("windows", doc.get("shortlist", [doc]))
        add(number, closed(source_rows), count)
        if "open_after" in doc:
            need(doc["open_after"] == count, f"wrong sealed count #{number}")

    for number in (3024,3027,3031,3033,3035,3038,3041,3044,3048,3052,3056):
        doc = docs[number]["selected"] if number == 3031 else docs[number]
        need(docs[number]["phase"] == 9 and (doc["original_N_sha256"],doc["original_height"]) == (n_sha,height)
             and all(obj[k] == stride for obj in (docs[number],doc) for k in ("stride","AP_stride") if k in obj),
             f"scope mismatch #{number}")
    priority38 = [key(r["key"]) for r in map50 if key(r["key"]) in live]
    old_source = pinned(base_lean, BASE_LEAN).decode("utf-8")
    line = re.search(r"^def initial : List Key := (\[.*\])$", old_source, re.MULTILINE)
    need(line is not None, "missing native priority list")
    baseline = [key(k) for k in ast.literal_eval(line[1].replace(".seventeen","17").replace(".one","1"))]
    need(priority38 == baseline and ordered_sha(priority38) == BASE_KEYS and
         [k for k in live if k not in priority38] == [], "38-key seam differs")
    return (n_sha, height, stride, receiver), cofs, ordered, empty, batches, baseline


def keys_text(keys):
    return "[" + ", ".join(f"({s}, .{'one' if t == 1 else 'seventeen'})" for s,t in keys) + "]"


def emit(domain, cofs, ordered, empty, batches, baseline):
    n, (lo,hi), stride, receiver = domain
    print("-- Generated by extract_original74.py from #2757 and the pinned prefix evidence.")
    print("import StockLedger\n\nnamespace StockLedger.NativeEarly\n")
    print(f'def scope : Scope := ⟨9, "{n}",\n  {lo},\n  {hi}, {stride}⟩')
    print(f"def receiver : Nat := {receiver}")
    print(f"def cofactors : List Nat := {cofs}")
    print(f"def original74 : List Key := {keys_text(ordered)}")
    print(f"def projectionEmpty : List Key := {keys_text(empty)}")
    prev = "original74"
    for number, _, retired, live in batches:
        print(f"\ndef live{number} : List Key := {keys_text(live)}")
        print(f'def stage{number} : Stage := ⟨scope, "{PINS[str(number)+".json"]}",\n'
              f'  {prev}, {keys_text(retired)}, live{number}⟩')
        prev = f"live{number}"
    print("\ndef stages : List Stage := [" + ", ".join(f"stage{p}" for p,*_ in batches) + "]")
    print(f"-- Prioritized #3056 seam SHA-256 {ordered_sha(baseline)}.")
    print("\nend StockLedger.NativeEarly")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: extract_original74.py NUMBERED_INPUTS_DIR NativeLedgerData.lean")
    emit(*extract(*map(Path, sys.argv[1:])))
