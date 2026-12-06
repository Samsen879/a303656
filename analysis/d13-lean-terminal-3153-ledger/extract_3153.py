#!/usr/bin/env python3
"""Bind the final two signed retirements; do not execute the native receipt programs."""
import re
import sys
from hashlib import sha256
from json import loads, dumps
from pathlib import Path

HEAD = "9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43"
PRIOR_HEAD = "b3031fab2bbddced4ebc673fb05d6ef6567f410f"
PRIOR_RAW = "129c92df28a566ff5a7d388d11a58309224e88c08af1c10421cb866c957c7cd9"
FINAL_RAW = "72f3c5ba25bc20e647b631e748e1f34f3cde97571e1f99e4fecb3facb522acfc"
FIRST_RAW = "6046b60fb66b3cbc93af6e6adf0c631c5f817261ec7bd50ff00b2c774448d7c6"
LAST_RAW = "5964a90486db72219609b7e45a492df9f06b043388700b7df736f3495baf75a9"
SEAM = "044887b1e5a2383d243cbb0fa3d89e63d5cb65d4459e5f7ce8da4df6ba93a31a"
DOMAIN = ("phase","original_N_sha256","original_height","stride")


def need(ok, message):
    if not ok:
        raise ValueError(message)


def pinned(path, digest):
    raw = path.read_bytes()
    need(sha256(raw).hexdigest() == digest, f"wrong immutable bytes: {path.name}")
    return raw


def seal(prior, terminal, lean):
    prev = loads(pinned(prior, PRIOR_RAW))
    final = loads(pinned(terminal/"receipt.json", FINAL_RAW))
    first = loads(pinned(terminal/"receipt_17_17.json", FIRST_RAW))
    last = loads(pinned(terminal/"receipt_1_1.json", LAST_RAW))
    native = pinned(lean, SEAM).decode()
    keys = [[17,17],[1,1]]
    need(re.search(r"^def output : List Key := \[\(17, \.seventeen\), \(1, \.one\)\]$",
                   native, re.MULTILINE) is not None, "wrong Lean seam")
    seam = sha256((dumps(keys,separators=(",",":"))+"\n").encode()).hexdigest()
    scope = tuple(final[n] for n in DOMAIN)
    prior_fold, fold, prev_step = prev["ledger_fold"], final["ledger_fold"], final["ledger_3144"]
    t = prev_step["transition"]
    need(scope[0] == 9 and all(tuple(doc[n] for n in DOMAIN) == scope for doc in (prev,first,last)),
         "wrong terminal signed scope")
    need(final["source_commit"] == prev_step["commit"] == PRIOR_HEAD and
         prev_step["predecessor"] == prev["source_commit"] and prev_step["receipt_sha256"] == PRIOR_RAW
         and fold["steps"] == prior_fold["steps"] + [prev_step] and
         t["old_keys_sha256"] == prior_fold["new_keys_sha256"] and
         t["new_keys_sha256"] == fold["new_keys_sha256"] == seam and
         t["retired"] == [w["key"] for w in prev["windows"]] and
         fold["retired"] == prior_fold["retired"] + t["retired"] and
         (prev["open_after"],fold["before"],fold["after"]) == (2,38,2),
         "wrong #3144 predecessor linkage")
    proof = final["last_key_proof"]
    need((proof["first_sha256"],proof["sha256"],last["prior_17_17_sha256"]) ==
         (FIRST_RAW,LAST_RAW,FIRST_RAW) and first["ledger_fold"] == fold and
         first["ledger_3144"] == prev_step and
         first["source_commit"] == last["source_commit"] == PRIOR_HEAD,
         "wrong child digest or predecessor")
    for doc,in_count,out_count,expected in ((first,2,1,keys[:1]),(last,1,0,keys[1:]),(final,2,0,keys)):
        need((doc["initially_open"],doc["open_after"]) == (in_count,out_count) and
             [w["key"] for w in doc["windows"]] == expected and
             all(w["status"] == "signed_key_excluded" and w["unresolved"] == [] for w in doc["windows"]),
             "wrong terminal signed retirement")
    need(final["windows"] == first["windows"] + last["windows"], "different terminal rows")
    return scope


def emit(scope):
    phase,n,(lo,hi),stride = scope
    print(f"-- #3153 {HEAD}; extracted by exact receipt SHA, no native execution.")
    print("import StockLedger\n\nnamespace StockLedger.NativeTerminal3153\n")
    print(f'def scope : Scope := ⟨{phase},"{n}",{lo},{hi},{stride}⟩')
    print(f'def parentSHA : String := "{FINAL_RAW}"')
    print("def input : List Key := [(17,.seventeen),(1,.one)]")
    print("def afterFirst : List Key := [(1,.one)]")
    print(f'def first : Stage := ⟨scope,"{FIRST_RAW}",input,[(17,.seventeen)],afterFirst⟩')
    print(f'def last : Stage := ⟨scope,"{LAST_RAW}",afterFirst,[(1,.one)],[]⟩')
    print("def stages : List Stage := [first,last]")
    print("\nend StockLedger.NativeTerminal3153")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("usage: extract_3153.py RECEIPT_3144 TERMINAL3153_DIR NativeFourToTwo.lean")
    emit(seal(*map(Path,sys.argv[1:])))
