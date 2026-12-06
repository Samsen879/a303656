#!/usr/bin/env python3
"""Read published floor/cap metadata and pack the exact published row keys."""
import argparse
import hashlib
import json
import re
from pathlib import Path

PROOF_SHA = "8017512ed98964e0bd59c890b0d74a3561ffee228c33b68d9381154d78d7296e"
LEDGER_SHA = "1029885e08af5ac6e32df1bead4170568d47c3d24fc03483a73cadeb3d727bad"
STOCK33_SHA = "9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878"


def require(test, why):
    if not test:
        raise ValueError(why)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path, expected):
    raw = path.read_bytes()
    require(sha(raw) == expected, f"wrong SHA-256 for {path}")
    return raw


def extract(text, regex):
    m = re.search(regex, text)
    require(m is not None, f"missing published numeric field: {regex}")
    return int(m[1])


def key(row):
    owners, tag, s = row
    require(len(owners) == 3 and owners == sorted(owners)
            and all(x in (29,30,31,32,33,35) for x in owners)
            and tag in (1,17), "invalid original key")
    return tuple(owners),tag,s


def packed(row):
    (a,b,c),tag,s = row
    return (((2*s+(tag==17))*64+a)*64+b)*64+c


def unpack(word):
    word,c = divmod(word,64)
    word,b = divmod(word,64)
    word,a = divmod(word,64)
    s,t = divmod(word,2)
    return (a,b,c),1+16*t,s


def digest_rows(keys):
    return sha(json.dumps(sorted(keys),separators=(",",":")).encode("ascii"))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("proof",type=Path)
    cli.add_argument("ledger",type=Path)
    args = cli.parse_args()
    text = pin(args.proof,PROOF_SHA).decode("utf-8")
    ledger = json.loads(pin(args.ledger,LEDGER_SHA))
    floor = extract(text, r"Every prime divisor of this literal integer is at least\s+(\d+)\.")
    closed_pair = extract(text, r"has pq≤(\d+)\.")
    sqrt_pair = extract(text, r"Its smaller factor is at most (\d+)\.")
    common = extract(text, r"prime lower bound (\d+) on the other two")
    E = extract(text, r"E_U=(\d+)")
    p3 = extract(text, r"p3=(\d+)")
    cutoff = extract(text, r"original s>(\d+)")
    upper_s = extract(text, r"gives s≤(\d+)\.")
    require(floor > 0 and common > 0 and p3 > 0 and STOCK33_SHA in text
            and ledger["stock33_hex_sha256"] == STOCK33_SHA
            and (floor,common,E,p3,cutoff,upper_s)
            == (ledger["conditional_floor"],ledger["common_floor"],ledger["physical_e"][1],
                ledger["F"],ledger["high_s_strict_cutoff"],ledger["exact_division"][2])
            and ledger["j"] == 9 and ledger["U_tag"] == 1694572635,
            "published floor and ledger scopes disagree")
    den = p3*floor*common**2
    require(sqrt_pair**2 <= closed_pair < (sqrt_pair+1)**2 and closed_pair < floor**2
            and [E,den,*divmod(E,den)] == ledger["exact_division"] and upper_s < cutoff,
            "inconsistent strict or closed endpoints")

    stages = [list(map(key,row["excluded"])) for row in ledger["inherited_stages"]]
    new = [key(row["row"]) for row in ledger["newly_excluded"]]
    rest = list(map(key,ledger["remaining"]))
    inherit = sum(stages,[])
    old = sorted(inherit+new+rest)
    require(len(old) == len(set(old)) == 485 and len(stages) == 11
            and [len(old),len(inherit),len(new)+len(rest),len(new),len(rest)] == ledger["counts"]
            and digest_rows(old) == ledger["original_rows_sha256"],"wrong exact original rows")
    frontier = set(old)
    for chunk,receipt in zip(stages,ledger["inherited_stages"]):
        n = len(frontier)
        require(set(chunk) <= frontier, "out of scope inherited key")
        frontier.difference_update(chunk)
        require([n,len(frontier)] == receipt["transition"]
                and digest_rows(frontier) == receipt["remaining_sha256"],
                "wrong exact inherited stage")
    require(frontier == set(new+rest)
            and digest_rows(frontier) == ledger["after3281_rows_sha256"]
            and digest_rows(new) == ledger["newly_excluded_sha256"]
            and digest_rows(rest) == ledger["remaining_rows_sha256"]
            and all(s > cutoff for _,_,s in old)
            and all(33 in owners for owners,_,_ in new)
            and all(33 not in owners for owners,_,_ in rest), "wrong fresh partition")
    rows = sorted((packed(k),i) for i,stage in enumerate(stages+[new,rest]) for k in stage)
    require(all(packed(unpack(x)) == x and 0 <= x < 2**64 for x,_ in rows)
            and len({c for c,_ in rows}) == len(rows)
            and sorted(unpack(c) for c,_ in rows) == old, "packing lost a label or tag")
    print("namespace Owner33Published\n")
    for name,value in (("raised",floor),("pairCap",closed_pair),("pairRoot",sqrt_pair),
                       ("common",common),("p3",p3),("physicalHi",E),
                       ("cutoff",cutoff),("upperS",upper_s)):
        print(f"def {name} : Nat := {value}")
    print("\n-- Entries store (packed exact key, stage). Stages 11 and 12 are new and open.")
    print("def ledger : List (Nat × Nat) := [")
    for j in range(0,len(rows),5):
        line = ", ".join(f"({v}, {i})" for v,i in rows[j:j+5])
        print("  "+line+("," if j+5<len(rows) else ""))
    print("]\n\nend Owner33Published")


if __name__ == "__main__":
    main()
