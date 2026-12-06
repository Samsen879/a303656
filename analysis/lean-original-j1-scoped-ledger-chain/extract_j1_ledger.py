#!/usr/bin/env python3
"""Authenticate exact published j=1 ledger and class metadata without arithmetic replay."""
import ast
import hashlib
import json
from pathlib import Path

RECEIVER = 1694572635
PHASE = 1
ANCHORS = [1694572635,337744603]
PINS = {
    "source-3158.json": "04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b",
    "atlas3303.json": "5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99",
    "atlas3303-source.py": "bb971db70890a74aa97538b81485855b047ec0e191d0dd78851f97c41a47135d",
    "receipt-3296.json": "c7fedb4c89248a55cd55208669d61e85b1f1b3fac698ce1d1f85904dcef26e73",
    "receipt-3300.json": "84709b20d7c31e86d191334dcee864e5198f0b47972bb36379703efb59a169e2",
    "receipt-3314.json": "8b30122e6ad534670baffa06243a1488f8932cb55ab9ff4d18afe4db5bd99835",
    "receipt-3318.json": "3e578500adf1ed05058a966209908e0395e9f0bf59f37c69f3751051c930b8a5",
    "receipt-3323.json": "428acc2d8c633ac91d007ae4fc20439fe947e4fe330fe8734038fd09968bfe95",
}
WHOLE = [(3296,(279089,17)),(3300,(148417,1)),(3318,(148417,17)),(3323,(111361,17))]


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def pin(name):
    raw = Path(__file__).resolve().with_name(name).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == PINS[name], f"wrong SHA-256 for {name}")
    return raw


def key(row):
    s,t = row
    require(type(s) is int and s > 0 and t in (1,17), "wrong full signed key")
    return s,t


def no_duplicates(keys, label):
    require(len(set(keys)) == len(keys), "duplicate "+label)
    return set(keys)


def fmt_key(k):
    return f"key {k[0]} {k[1]}"


def fmt_list(seq):
    return "["+", ".join(map(str,seq))+"]"


def main():
    receipt = json.loads(pin("source-3158.json"))
    require(receipt["scope"].startswith(f"fixed-U {RECEIVER};"), "wrong original receiver scope")
    phase, = (r for r in receipt["phases"] if r["j"] == PHASE)
    universe = no_duplicates([key(x["key"]) for x in phase["windows"]],"native key")
    open55 = no_duplicates([key(x["key"]) for x in phase["windows"]
                            if x["open_orientation_count"] > 0],"baseline open key")
    empty = no_duplicates([key(x["key"]) for x in phase["windows"] if x["projected"] == 0],
                          "baseline empty key")
    require((len(universe),len(open55),len(empty),len(universe-open55-empty))
            == (74,phase["open"],phase["empty"],phase["covered"]) == (74,55,5,14)
            and not empty & open55, "wrong #3158 phase-one partition")
    atlas = json.loads(pin("atlas3303.json"))
    require((atlas["j"],atlas["receiver"],atlas["anchors"],atlas["live_keys"],atlas["owner31_keys"])
            == (PHASE,RECEIVER,ANCHORS,47,42), "wrong #3303 full scope")
    atlas_open = no_duplicates([key(k) for k,_ in atlas["by_key"]] +
                               [key(k) for k in atlas["non31_only"]],"atlas live key")
    tree = ast.parse(pin("atlas3303-source.py"))
    retired, = [node.value for node in tree.body if isinstance(node,ast.Assign)
                and any(isinstance(t,ast.Name) and t.id == "RETIRED" for t in node.targets)]
    prior_retired = {key(x) for x in ast.literal_eval(retired)}
    require(len(prior_retired) == 8 and prior_retired <= open55
            and atlas_open == open55-prior_retired, "baseline and atlas exact sets disagree")

    closed = {}
    whole_receipts = {}
    for pr,k in WHOLE:
        r = json.loads(pin(f"receipt-{pr}.json"))
        require((r["j"],r["receiver"],r["anchors"],key(r["key"]),r["excluded"])
                == (PHASE,RECEIVER,ANCHORS,k,True), "wrong signed whole-key assertion")
        closed[pr] = k
        whole_receipts[pr] = r
    first_two = {closed[3296],closed[3300]}
    inherited_six = prior_retired-first_two
    require(len(inherited_six) == 6 and first_two <= prior_retired, "wrong inherited frontier")
    start = open55-inherited_six
    inherited = universe-start
    frontier = set(start)
    counts = [len(frontier)]
    for pr in (3296,3300):
        frontier.remove(closed[pr])
        counts.append(len(frontier))
    require(frontier == atlas_open, "two signed promotions must equal the exact atlas set")

    c = json.loads(pin("receipt-3314.json"))
    require((c["j"],c["receiver"],c["owner"],key(c["target"]),c["residue"],
             c["closed_keys"],c["signed_keys_open"],c["unit"])
            == (PHASE,RECEIVER,31,(55969,17),62017,[],len(frontier),True),
            "class-only scope or whole-key declaration changed")
    require([key(k) for k in c["cleared_residue_keys"]] == [(55969,17)],
            "wrong cleared class key")
    updates = c["applied"]
    touched = no_duplicates([key(a["key"]) for a in updates],"class update key")
    require(len(touched) == 24 and touched <= frontier, "wrong class update support")
    for update in updates:
        classes = update["classes_left"]
        cleared = update["cleared_classes"]
        non31 = update["native_non31_arms"]
        require(len(classes) == len(set(classes)) and len(cleared) == len(set(cleared))
                and not set(classes)&set(cleared) and non31 >= 0
                and (non31 > 0 or (classes and update["projection_terms_left"] > 0)),
                "class and arm metadata do not certify a kept key")
        if key(update["key"]) == (55969,17):
            require(cleared == [62017] and update["residue_after"] == []
                    and update["residue_before"] and len(classes) == 11,
                    "wrong class-only omission or surviving classes")
    counts.append(len(frontier))
    for pr in (3318,3323):
        frontier.remove(closed[pr])
        counts.append(len(frontier))
        require(len(frontier) == whole_receipts[pr]["signed_keys_open"],
                "wrong asserted whole-key open count")
    require(counts == [49,48,47,47,46,45] and len(inherited) == 25,
            "unexpected exact whole-key transition")

    print("""import Std

namespace J1Published

structure Key where
  receiver : Nat
  j : Nat
  row : Nat
  tag : Nat
  deriving DecidableEq

def key (row tag : Nat) : Key := ⟨1694572635,1,row,tag⟩

structure ClassNote (K : Type) where
  key : K
  cleared : List Nat
  classesLeft : List Nat
  otherArms : Nat
  deriving DecidableEq
""")
    for name,keys in (("native",universe),("inherited",inherited),("before3296",start),
                      ("atlasOpen",atlas_open),("after3323",frontier),("emptyBase",empty)):
        print(f"def {name} : List Key := [")
        ordered = sorted(keys)
        for i in range(0,len(ordered),5):
            line = ", ".join(map(fmt_key,ordered[i:i+5]))
            print("  "+line+("," if i+5 < len(ordered) else ""))
        print("]\n")
    for pr,k in WHOLE:
        print(f"def whole{pr} : Key := {fmt_key(k)}")
    print("def classTarget : Key := key 55969 17")
    print("def classNotes : List (ClassNote Key) := [")
    for i,x in enumerate(updates):
        line = ("  ⟨"+fmt_key(key(x["key"]))+", "+fmt_list(x["cleared_classes"])+", "+
                fmt_list(x["classes_left"])+f", {x['native_non31_arms']}⟩")
        print(line+("," if i+1<len(updates) else ""))
    print("]\n\nend J1Published")


if __name__ == "__main__":
    main()
