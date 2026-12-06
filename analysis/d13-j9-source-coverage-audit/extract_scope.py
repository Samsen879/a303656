#!/usr/bin/env python3
"""Decode stock values and two scope controls; execute no archive code."""
import sys
from ast import literal_eval
from hashlib import sha256
from io import BytesIO
from json import loads
from lzma import decompress
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile

CAPS = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
STOCK = "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"
PROJECTION = "c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144"
HANDOFF = "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"


def digest(raw):
    return sha256(raw).hexdigest()


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def pin(path, sha):
    raw = path.read_bytes()
    need(digest(raw) == sha, f"wrong pinned input {path.name}")
    return raw


def stock_data(caps):
    raw = pin(caps, CAPS)
    while True:
        with ZipFile(BytesIO(raw)) as archive:
            if "compact_stock.txt" in archive.namelist():
                stock = archive.read("compact_stock.txt")
                need(digest(stock) == STOCK, "wrong nested stock")
                return [(int(p,16), a) for p,a in literal_eval(stock.decode())]
            names = [n for n in archive.namelist() if n.endswith(".zip") and "shallow_top" not in n]
            need(len(names) == 1, "ambiguous nested stock path")
            raw = archive.read(names[0])


def emit(caps, projection, handoff):
    data = loads(decompress(pin(projection, PROJECTION)))
    source = loads(pin(handoff, HANDOFF))
    q = stock_data(caps)
    known = q[:28] + [(p,1) for p in (1326817,2084833,689735055169,1069228162081,3650447809)]
    P = prod(p**a for p,a in known)
    F = 797493430081 * 55432752090077377
    B = 296728550909
    p2 = 18989666581892763852612577
    f = [p**a for p,a in q]
    N,r = divmod(prod(f),f[34]*f[36])
    need(r == 0 and digest(format(N,"x").encode()) == source["original_N_sha256"],
         "wrong original dividend")
    R1,r = divmod(N,F*P*f[28]*p2)
    need(r == 0 and gcd(P,F*R1) == 1 and source["receiver_U_tag"] == 1694572635,
         "wrong disjoint stock or receiver")
    low, high = source["e_inclusive"]
    cap = high//(F*B**2)
    need((cap,high//(F*B)) == (1588372,471315330545295571), "wrong size budgets")
    packets = [(p**a,[p**i for i in range(a+1) if p**i<=cap]) for p,a in known]
    for p in (p for p,_ in known if p<=cap):
        need(p>1 and all(p%d for d in range(2,isqrt(p)+1)), "nonprime small stock base")
    menu = [1]
    for _,choices in packets:
        menu = [a*b for a in menu for b in choices if a*b<=cap]
    menu = sorted(menu)
    need(len(menu) == 37 and
         [(w["s"],w["phase"]) for w in data["windows"]] == [(s,t) for s in menu for t in (1,17)],
         "wrong ordered 74-key projection")

    e = 6065816916062199861209125813070686788456503315399162885777
    s = gcd(e,P)
    need(low<=e<=high and N%e==0 and e==F*s and s>cap and e%96==17 and
         e%(3**5)==data["root"]["17"]*(1+3**4)%(3**5), "archived j=2 control differs")
    high_s = 2084833
    E, Q = F*high_s, 3**19
    root = data["root"]["1"]*(1+3**18)%Q
    need(root==390121420 and data["root"]["17"]*(1+3**18)%Q==772140047, "wrong j=9 residues")
    rem = root+Q*((1-root)*pow(Q,-1,32)%32)
    step = 32*Q
    u0 = rem*pow(E,-1,step)%step
    start = max(B, -(-low//E))
    first = start+(u0-start)%step
    u = next((first+step*i for i in range(16) if gcd(first+step*i,P)==1), None)
    need(u is not None, "no fixed finite j=9 control")
    address = E*u
    need(low<=address<=high and B<=u<B**2 and gcd(address,P)==high_s and
         address%96==1 and address%Q==root and N%address!=0 and high_s>cap,
         "failed j=9 outside-menu control")

    print("-- Generated from three pinned public inputs; no archive programs run.")
    print("import ScopeEntry\n\nnamespace ScopeEntry.Native\n")
    values = dict(receiver=source["receiver_U_tag"], base=F, floor=B, low=low, high=high, cap=cap,
                  known=P, archivedAddress=e, archivedS=s, outsideS=high_s, outsideU=u, outsideAddress=address)
    for name,val in values.items():
        print(f"def {name} : Nat := {val}")
    print(f"\ndef lowMenu : List Nat := {menu}")
    print("def packets : List Packet := [")
    print(",\n".join(f"  ⟨{value}, {choices}⟩" for value,choices in packets))
    print("]\n\nend ScopeEntry.Native")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("usage: extract_scope.py ORDER_CAPS_ZIP PROJECTION_XZ HANDOFF_JSON")
    emit(*map(Path, sys.argv[1:]))
