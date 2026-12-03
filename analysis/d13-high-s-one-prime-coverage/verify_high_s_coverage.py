#!/usr/bin/env python3
"""Verify all twelve pinned sector receipts on the original high-s inventory."""
import argparse
from hashlib import sha256
from json import dumps,loads
from math import gcd,lcm
from pathlib import Path
from subprocess import run
import sys

import audit_next_sector as core
import audit_owner32_tag1 as tiles
import check_owner35 as frozen

# Chronological removal order, with exact receipt identities.
SPECS = (
    (35,17,"OWNER35.REPLAY.txt","00925c08a25c19e6111ac16ed1935c70d500657aa6911938545738e76e0db964"),
    (35,1,"OWNER35-TAG1.receipt.json","b1376adfee0aeab1186eee084a60dad89036e47a6f252ff575e138548c391bd9"),
    (33,1,"OWNER33-TAG1.receipt.json","f44a92ef774843bc49bff1b6f51051e6db4ee1d8978ecb25ed50cd98499fa005"),
    (33,17,"OWNER33-TAG17.receipt.json","b48395007eb48213bc7685f70355b3852790a2a6546b8095371d940a291cc497"),
    (32,1,"OWNER32-TAG1.receipt.json","e58f9a7114423ddc86de52063905ac78ea1852ecddf7a25823bf12f82b9eca68"),
    (32,17,"OWNER32-TAG17.receipt.json","d6bc787b202fe44233168fe61048458418417da603f30d68f765058dd9c209de"),
    (31,1,"OWNER31-TAG1.receipt.json","e25ab6a7fd4f071de2f8be133c3f77c483071ef6957e38a21880074102d59a2b"),
    (31,17,"OWNER31-TAG17.receipt.json","850956defdc74944022542346ca4b3d97c77cd70736eea022270e44104e9ebcf"),
    (30,17,"OWNER30-TAG17.receipt.json","860c626f01e502ff54f2a1a3370281b2e844137540ca13cdb6cac9c61962c30c"),
    (29,17,"OWNER29-TAG17.receipt.json","7146c8f203deaf9870643427f25437b1511d2e0135cfcec567b0f217be39c87d"),
    (30,1,"OWNER30-TAG1.receipt.json","673805117ace616efca7557297424d94a435af5b5e57fc8ca66d8b9d826bd55a"),
    (29,1,"OWNER29-TAG1.receipt.json","877b786415018b31fdca2224a035c5fdaaacdcd7df9d9d2675d1a6542bf1cb74"),
)


def frozen_receipts(directory):
    receipts = {}
    for owner,tag,name,sha in SPECS:
        path = directory/name
        frozen.check(path.is_file(),f"missing pinned sector receipt: {name}")
        receipts[owner,tag] = frozen.pin(path.read_bytes(),sha)
    return receipts


def all_lane_endpoints(table,F,N,H,g,sigma,height_e,height_k):
    phase = frozen.PHASE
    frozen.check(g % phase == 0,"wrong original trace constant at the phase modulus")
    for (owner,tag),rows in table.items():
        order = frozen.ORDERS[owner]
        fixed_step = lcm(frozen.MODULUS,order)
        for s,first,step,count in rows:
            E = F*s
            last = first+(count-1)*step
            lo = max(frozen.FLOOR,frozen.ceil_div(height_e[0],E))
            hi = height_e[1]//E
            e0,e1 = E*first,E*last
            frozen.check(count > 0 and first-step < lo <= first <= last <= hi < last+step
                         and height_e[0] <= e0 <= e1 <= height_e[1]
                         and height_k[0]*e1 <= N <= height_k[1]*e0
                         and step == fixed_step and first % order == 1,
                         f"wrong original physical lane endpoint in {(owner,tag,s)}")
            for e in (e0,e1):
                frozen.check(e % 96 == tag and e % phase == frozen.ROOTS[tag] and
                             (sigma-(13*(H % phase)*(e % phase))**2) % phase == 3**18,
                             f"wrong original signed depth-nine lane in {(owner,tag,s)}")


def replay_legacy(raw,caps,handoff,table,stock):
    # The first certificate pins a fold hash in a text transcript. Recompute
    # both exact wheels and compare that sector's complete transcript.
    checker = Path(__file__).resolve().with_name("check_owner35.py")
    actual = run([sys.executable,"-EB",str(checker),str(caps),str(handoff),"--cross-check"],
                 check=True,capture_output=True).stdout
    frozen.check(actual == raw,"legacy owner-35/tag-17 full replay differs")
    lines = raw.decode("ascii").splitlines()
    projected = {}
    for line in lines:
        if line.startswith("projection "):
            owner,tag,count,addresses = map(int,line.split()[1:])
            projected[owner,tag] = [count,addresses]
    frozen.check(projected == {key:[len(rows),sum(r[3] for r in rows)] for key,rows in table.items()}
                 and f"all projected lanes SHA-256 {core.LANE_SHA}" in lines
                 and f"owner reduced modulus 35 {stock.bit_length()} {frozen.hex_sha(stock)}" in lines,
                 "legacy transcript disagrees with reconstructed lanes or stock")
    fold = next(line.split() for line in lines if line.startswith("owner/sign exact stock fold "))
    frozen.check(fold[4:6] == ["35","17"] and fold[7] == "1","legacy certificate has no stock unit")
    return int(fold[6]),fold[8]


def verify_json(raw,key,rows,stock,before,after,last_sha):
    r = loads(raw)
    frozen.check(tuple(r.get("target",r.get("selected",[])[:2])) == key and
                 r["known_divisor_sha256"] == tiles.DIVISOR_SHA and
                 r["lane_inventory_sha256"] == core.LANE_SHA and
                 r.get("reduced_stock_sha256",r.get("selected_stock_sha256")) == frozen.hex_sha(stock) and
                 r.get("reduced_stock_bits",r.get("selected_stock_bits")) == stock.bit_length() and
                 r.get("still_open",r.get("open_sectors")) == [list(pair) for pair in sorted(after)],
                 f"certified sector or archived open state differs at {key}")
    previous = [v for k,v in r.items() if k.startswith("prior_") and k.endswith("_receipt_sha256")]
    if key == (35,1):
        frozen.check(previous == [] and r["previously_verified"] == [35,17],"wrong founder link")
    else:
        frozen.check(previous == [last_sha],f"broken pinned predecessor link at {key}")
    if "ledger" in r:
        frozen.check(r["ledger"] == dict(before_open=[list(pair) for pair in sorted(before)],
                                         closed_now=list(key),after_open=[list(pair) for pair in sorted(after)]),
                     f"explicit transition differs at {key}")
    entries = r["per_lane"]
    frozen.check([tuple(row[:4]) for row in entries] == rows and
                 all(0 <= row[4] <= row[3] for row in entries) and
                 sum(row[4] for row in entries) == r["survivor_count"],
                 f"pinned receipt omits, duplicates or alters a raw lane at {key}")
    encoded = r.get("fold_hex",r.get("modular_fold_hex"))
    residue = int(encoded,16)
    frozen.check(0 <= residue < stock and gcd(residue,stock) == 1 and
                 r.get("stock_fold_gcd",r.get("reduced_stock_gcd")) == 1,
                 f"pinned numerical fold is not a unit at {key}")
    return r["survivor_count"],sha256(encoded.encode("ascii")).hexdigest()


def terminal_adverse_controls(raw,rows,stock,previous_sha):
    """Test the semantic checks independently of the outer file-hash gate."""
    controls = []
    for name,field,value,expected in (
        ("omit_actual_last_lane","per_lane",loads(raw)["per_lane"][:-1],"omits, duplicates or alters"),
        ("zero_fold","fold_hex","0","numerical fold is not a unit"),
        ("wrong_signed_sector","target",[29,17],"certified sector or archived open state"),
    ):
        r = loads(raw)
        r[field] = value
        try:
            verify_json(dumps(r),(29,1),rows,stock,{(29,1)},set(),previous_sha)
        except ValueError as error:
            frozen.check(expected in str(error),f"wrong rejection reason for {name}")
            controls.append(name)
        else:
            raise ValueError(f"false terminal receipt was accepted: {name}")
    return controls


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps",type=Path)
    parser.add_argument("handoff",type=Path)
    parser.add_argument("receipt_dir",type=Path)
    args = parser.parse_args()
    raw = frozen_receipts(args.receipt_dir)
    handoff = loads(frozen.pin(args.handoff.read_bytes(),frozen.HANDOFF))
    packets,N,A,H,g,sigma,F,P,R,height_e,height_k = frozen.stock_inputs(args.caps.read_bytes(),handoff)
    menu,table = core.reconstruct_inventory(packets,F,P,height_e)
    frozen.check(len(SPECS) == len(raw) == len(table) == 12 and set(raw) == set(table) and
                 core.digest((s,) for s in menu) == tiles.DIVISOR_SHA,
                 "signed sectors do not exhaust the frozen sector labels")
    all_lane_endpoints(table,F,N,H,g,sigma,height_e,height_k)
    opened = set(table)
    history = []
    prev_sha = None
    for owner,tag,name,sha in SPECS:
        key = (owner,tag)
        stock = R[owner]
        before = opened
        opened = before-{key}
        frozen.check(len(opened)+1 == len(before),"a ledger step did not remove exactly one open sector")
        if key == (35,17):
            survivors,fold_sha = replay_legacy(raw[key],args.caps,args.handoff,table,stock)
        else:
            survivors,fold_sha = verify_json(raw[key],key,table[key],stock,before,opened,prev_sha)
        history.append(dict(sector=list(key),receipt=name,receipt_sha256=sha,
                            raw_lanes=len(table[key]),raw_addresses=sum(row[3] for row in table[key]),
                            filtered_survivors=survivors,stock_sha256=frozen.hex_sha(stock),
                            stock_gcd=1,fold_hex_sha256=fold_sha,after_open=sorted(opened)))
        prev_sha = sha
    frozen.check(not opened and history[-2]["after_open"] == [(29,1)],
                 "terminal transition does not close the sole remaining sector")
    controls = terminal_adverse_controls(raw[29,1],table[29,1],R[29],SPECS[-2][3])
    result = dict(terminal_adverse_controls=controls,coverage_scope="original fixed-U j=9 high-s one-prime",
                  conditional_on=["original witness-to-quotient implication","inherited prime floor",
                                  "inherited pure-stock exclusion"],
                  height_e_inclusive=list(height_e),height_k_endpoint_hex_sha256=[frozen.hex_sha(k) for k in height_k],
                  order_caps_sha256=frozen.CAPS,signed_handoff_sha256=frozen.HANDOFF,
                  numerator_hex_sha256=frozen.hex_sha(N),known_divisor_sha256=tiles.DIVISOR_SHA,
                  lane_inventory_sha256=core.LANE_SHA,raw_lane_occurrences=sum(x["raw_lanes"] for x in history),
                  raw_address_occurrences=sum(x["raw_addresses"] for x in history),
                  filtered_survivor_occurrences=sum(x["filtered_survivors"] for x in history),
                  history=history,terminal_transition=dict(before_open=[[29,1]],closed_now=[29,1],after_open=[]))
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
