#!/usr/bin/env python3
"""Apply a byte-anchored signed-key delta, with an optional #3351 receipt cross-check."""

import argparse
from hashlib import sha1, sha256
import json
from math import gcd
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
D = 279072
WHOLE, PARTIAL = (693617,1), (443713,17)
HEAD = "4199cd6cf05ed0efc8c2db3f6cd053f22441fce0"


def need(ok, why):
    if not ok:
        raise ValueError(why)


def digest(data):
    return sha256(data).hexdigest()


def verify_pin(path, pin):
    raw = path.read_bytes()
    blob = f"blob {len(raw)}".encode()+bytes([0])+raw
    need(len(raw)==pin["bytes"] and digest(raw)==pin["sha256"] and
         sha1(blob).hexdigest()==pin["git_blob"], f"wrong exact bytes: {path.name}")
    return raw


def correct_set(before, after):
    need(len(before)==45 and len(after)==44, "wrong open-key count")
    need(before-after=={WHOLE} and not after-before, "wrong exact signed key set")


def local_square(value, p):
    if not value:
        return True
    parity = 0
    while value%p==0:
        parity ^= 1
        value //= p
    return not parity and pow(value,(p-1)//2,p)==1


def square_gates(gates):
    verdict = True
    need([(p,h) for p,h,_,_ in gates]==[(17,3),(19,2),(41,2),(4297,2)],
         "wrong gate sequence")
    for p,h,values,flags in gates:
        need(len(values)==2 and all(0<=r<p**h for r in values)
             and flags==[local_square(r,p) for r in values], "square-gate mismatch")
        verdict &= all(flags)
    return verdict


def audit_native(delta, source_dir, carried_dir):
    pins = delta["source_ids"]
    data = {}
    for pin in pins:
        pr = pin["pr"]
        if pr not in (3323,3329,3351):
            continue
        name = Path(pin["path"]).name
        folder = source_dir if pr==3351 else carried_dir
        data[pr,name] = verify_pin(folder/name,pin)
    r = json.loads(data[3351,"receipt.json"])
    whole, partial, _ = delta["changes"]
    need((r["receiver"],r["j"],r["anchors"])==(1694572635,1,[1694572635,337744603])
         and (r["predecessor_open"],r["remaining_open"])==(45,44)
         and tuple(r["whole_key"])==WHOLE and tuple(r["partial_key"])==PARTIAL,
         "wrong native receipt scope")
    older,newer = (json.loads(raw) for (pr,name),raw in data.items() if pr in (3323,3329))
    need(older["key"]==[111361,17] and older["excluded"] and newer["key"]==list(PARTIAL)
         and newer["state"]==1 and newer["whole_key_excluded"] is False
         and newer["covered_owner_arms"]==[[31,35],[35,31]]
         and all((a["receiver"],a["j"],a["anchors"],a["signed_keys_open"])==
                 (r["receiver"],r["j"],r["anchors"],45) for a in (older,newer)),
         "wrong scope on the carried receipts")
    prefixes = {}
    B = r["B"]
    for row in [older["finite_owner31"], *newer["fresh"]]:
        lo, hi = row["first"],row["last"]
        residue = lo%D
        need(lo==B+(residue-B)%D and hi%D==residue and hi>=lo and
             row["terms"]==(hi-lo)//D+1 and not row["half_hits"] and not row["stock_hits"]
             and residue not in prefixes, "invalid carried prefix")
        prefixes[residue] = hi
    need(prefixes == {int(k):v for k,v in r["carry"].items()} ==
         {int(k):v for k,v in delta["evidence"]["pr3351_carried_prefixes"].items()},
         "unreconciled owner-31 endpoints")

    bands = {}
    for band in r["bands"]:
        key, state, role = tuple(band["key"]),band["state"],tuple(band["role"])
        tag = key,state,role
        need(key in (WHOLE,PARTIAL) and len(role)==2 and role[0]!=role[1] and 31 in role and tag not in bands,
             "wrong oriented band")
        L,U = band["physical"]
        E = r["denominator"]*key[0]
        require_r = band["r"]
        need(L<=U and L%D==U%D==require_r and require_r%323==state and
             r["height"][0]<=L*E<=U*E<=r["height"][1] and E*require_r%32==key[1],
             "wrong literal band endpoints")
        joins = band["joins"]
        need(all(gcd(a*b,D)==1 and (a*b)%D==require_r and p0%D==a and q0%D==b
                 for a,b,p0,q0,_,_ in joins),"invalid signed CRT record")
        if key==WHOLE:
            # Each factor is >= B, so this bound holds regardless of their order.
            need(all(U//B<=prefixes.get((a,b)[role.index(31)],-1) and n==0
                     for a,b,_,_,_,n in joins),"unpaid whole-key owner-31 class")
        bands[tag] = band

    for record,state_field,expected in ((whole,"whole_states","bands"),(partial,"partial_states","excluded_bands")):
        rows = [row for (key,state,role),row in bands.items() if key==tuple(record["key"])]
        states = sorted({row["state"] for row in rows})
        need(states==r[state_field]==record[expected] and len(rows)==record["orientations"]
             and sum(len(row["joins"]) for row in rows)==record["crt_classes_with_orientation"],
             "incomplete state or orientation reconciliation")
    maximum = max(row["physical"][1]//B for (key,state,role),row in bands.items() if key==WHOLE)
    need(maximum==r["max_whole_owner31_before_new_carry"]==679503718255
         and len(whole["bands"])==14 and len(partial["excluded_bands"])==16,
         "wrong whole bound or state count")
    surviving = r["unclosed_state_one_arms"]
    need(1 not in r["partial_states"] and len(surviving)==newer["remaining_native_arms"]-partial["orientations"]==7
         and all(a[0]==1 for a in surviving)
         and [a[1] for a in surviving]==partial["surviving_owner_shapes"],"partial state was promoted")

    passed = set()
    seen = set()
    for row in r["terminals"]:
        p,q = row["p"],row["q"]
        u,e = row["u"],row["e"]
        state,role = row["state"],tuple(row["role"])
        band = bands[PARTIAL,state,role]
        L,U = band["physical"]
        need((state,role,p,q) not in seen and p<q and u==p*q and L<=u<=U and u%D==band["r"]
             and e==r["denominator"]*PARTIAL[0]*u and e%32==PARTIAL[1],"terminal not in the physical band")
        need(any(p%D==a and q%D==b and p0<=p<=hi and q>=q0
                 for a,b,p0,q0,hi,_ in band["joins"]),"terminal not in its ordered CRT slot")
        seen.add((state,role,p,q))
        valid = square_gates(row["gates"])
        need(row["passes"]==valid,"terminal verdict mismatch")
        if valid:
            stock = row["stock_test"]
            need(stock["stock_gcds"]==[1,1] and 0<stock["original_remainder"]<e,
                 "square pass has no recorded exact stock rejection")
            passed.add((state,p,q))
    need(len(seen)==9 and len({(p,q) for _,_,p,q in seen})==8
         and len(passed)==2 and {s for s,_,_ in passed}=={18,52},
         "terminal scope mismatch")
    adverse = r["omission"]
    p,q = adverse["p"],adverse["q"]
    need(adverse["state"]==35 and adverse["drop_owner"]==31 and q%D==adverse["drop_class"]==87857
         and q<=prefixes[87857] and adverse["u"]==p*q and square_gates(adverse["gates"])
         and adverse["half"]==[pow(3,1224,p),pow(3,2584,q)]
         and all(x!=m-1 for x,m in zip(adverse["half"],(p,q)))
         and 0<adverse["original_remainder"]<adverse["e"],"invalid omission control")
    print("Pinned #3351 arithmetic: all 112 recorded whole-key CRT classes fit the carried cover; 16 partial bands, seven state-1 arms remain.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir",type=Path,help="original #3351 release files")
    parser.add_argument("--carried-dir",type=Path,default=HERE,help="original #3323 and #3329 receipts")
    args = parser.parse_args()
    delta = json.loads((HERE/"A303656_Wave473_3351_delta.json").read_text())
    a = delta["anchor"]
    old_path,check_path = HERE/a["status"],HERE/a["checker"]
    need(digest(old_path.read_bytes())==a["status_sha256"] and
         digest(check_path.read_bytes())==a["checker_sha256"] and
         digest((HERE/"A303656_Wave473_SHA256SUMS.txt").read_bytes())==a["manifest_sha256"],"wrong Wave473 anchor")
    old = json.loads(old_path.read_bytes())
    parent = runpy.run_path(str(check_path))
    parent["validate"](old)
    parent["negative_control"](old)
    need(delta["frozen_main"]==old["base_main"] and
         all(delta["scope"][key]==old["scope"][key] for key in ("receiver","j","anchors")),
         "wrong original delta scope")
    before = set(map(tuple,old["final"]["keys"]))
    whole, partial, control = delta["changes"]
    need((whole["pr"],whole["head"],whole["kind"],tuple(whole["key"])) ==
         (3351,HEAD,"whole_key_exclusion",WHOLE),"bad whole-key provenance")
    need((partial["pr"],partial["head"],partial["kind"],tuple(partial["key"]),partial["remaining_state"]) ==
         (3351,HEAD,"partial_only",PARTIAL,1),"bad partial scope")
    need([(x["open_before"],x["open_after"]) for x in delta["changes"]]==[(45,44),(44,44),(44,44)],
         "non-whole operation decrements the signed key count")
    after = before - set(map(tuple,delta["final"]["removed_from_wave473"]))
    correct_set(before,after)
    ordered = (json.dumps(sorted(after),separators=(",",":"))+"\n").encode()
    need(digest(ordered)==delta["final"]["open_keys_sha256"] and
         set(map(tuple,delta["final"]["retained_named_keys"]))<=after and
         len(after)==delta["final"]["open"]==44 and delta["final"]["empty"]==5 and
         delta["final"]["nonempty_excluded"]==25,"wrong final ledger")
    for pr,key in ((3342,(1649,17)),(3351,PARTIAL)):
        wrong = before-{key}
        need(len(wrong)==44,"mutation must preserve the count")
        try:
            correct_set(before,wrong)
        except ValueError as ex:
            need(str(ex)=="wrong exact signed key set","mutation failed for wrong reason")
        else:
            raise ValueError("a wrong 44-key set passed")
        print(f"Rejected same-count substitution: #{pr} would remove {key} instead of {WHOLE}.")
    need(control["pr"]==3353 and control["kind"]=="native_negative_witness_control" and
         control["original_square_residues_mod31"]==[11,29] and
         all(pow(r,15,31)==30 for r in control["original_square_residues_mod31"]),
         "wrong f34 negative-witness scope")
    print("45 -> 44: only (693617, 1) closes; (443713, 17) state 1 stays open.")
    print("#3353 f34: exact S-side recovery; both original square tests fail; no ledger change.")
    if args.source_dir is not None:
        audit_native(delta,args.source_dir,args.carried_dir)


if __name__ == "__main__":
    main()
