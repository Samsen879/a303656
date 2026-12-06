#!/usr/bin/env python3
"""Bind one new #3337 circle pattern to its original archive and receipt."""
import argparse
import importlib.util
import json
import re
from math import prod
from pathlib import Path

RECEIPT = "875c0418d7f6555d1bc2d69232c81b0e7337968a78b7eb43c296029186a6db03"
SELECTED = [5,4289,5501,87613,5301533]


def lean_literals(path):
    return {name:int(value,16) for name,value in re.findall(
        r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",path.read_text("ascii"),re.M)}


def anchors(helper, raw):
    g,B = 3**22610,3**92378
    A,S = (B-g)//2,(B+g)//2
    row = json.loads(raw["axes.json"])[0]
    a = int(row["a_hex"],16)
    b = helper.exact(A,a)
    d = row["q"]*3**row["ell"]*prod(helper.cyclotomic_3(j) for j in row["J"])
    t = helper.exact(S,d)
    Lstar,Tstar = b-13*a,t-13*d
    x,y = helper.exact(3*Lstar+2*Tstar,26),helper.exact(3*Tstar-2*Lstar,26)
    U = B+2*(x*x+y*y)
    sigma = 26*(U-B)
    assert helper.hx(U) == row["expected_U_hex_sha256"] and U%2**32 == 1694572635
    assert Lstar*Lstar+Tstar*Tstar == sigma
    L0,L1 = [int(v,16) for v in json.loads(raw["bridge_case.json"])["bridge"]]
    return dict(Lstar=Lstar,Tstar=Tstar),dict(A=A,S=S,B=B,g=g,U=U,sigma=sigma,L0=L0,L1=L1)


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive",type=Path)
    ap.add_argument("unpacked_f34",type=Path)
    ap.add_argument("unpacked_receiver",type=Path)
    args = ap.parse_args()
    spec = importlib.util.spec_from_file_location("pinned_source",args.unpacked_f34/"export_f34.py")
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    raw = helper.fields(args.archive)
    anchor,native = anchors(helper,raw)
    assert anchor == lean_literals(args.unpacked_receiver/"ReceiverControlData.lean")
    previous = lean_literals(args.unpacked_f34/"NativeF34Data.lean")
    assert all(previous[k] == v for k,v in native.items())

    receipt = Path(__file__).with_name("upstream-support-seven.json").read_bytes()
    assert helper.digest(receipt) == RECEIPT
    row, = [p for p in json.loads(receipt)["physical_points"] if p["selected"] == SELECTED]
    assert not row["canonical_conjugation"] and row["sign"] == 1
    c,s,ns,c2 = row["matrix_numerators"]
    den = row["matrix_denominator"]
    assert c == c2 and ns == -s and c*c+s*s == den*den
    L = helper.exact(c*anchor["Lstar"]+s*anchor["Tstar"],den)
    T = helper.exact(-s*anchor["Lstar"]+c*anchor["Tstar"],den)
    assert helper.hx(L) == row["L_hex_sha256"] and helper.hx(T) == row["T_hex_sha256"]
    assert native["L0"] <= L <= native["L1"] < 0 < T
    assert L*L+T*T == native["sigma"]
    assert (3*L+2*T)%26 == (3*T-2*L)%26 == 0
    assert (L%52,T%52,L%338,T%338) == (42,28,328,314)
    upper = L*L+52*native["A"]
    assert upper%23 == 11
    print("namespace JointCutData")
    print(f"/- #3337 {helper.PR_HEAD}, native selected support {SELECTED}. -/")
    for key,value in dict(c=c,s=s,den=den).items():
        print(f"def {key} : Int := {value}")
    print("end JointCutData")


if __name__ == "__main__":
    main()
