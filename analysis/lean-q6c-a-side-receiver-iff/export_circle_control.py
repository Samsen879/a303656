#!/usr/bin/env python3
"""Regenerate the original #3337 circle negative via its pinned half angle."""
import argparse
import importlib.util
import json
import re
from math import prod
from pathlib import Path


def prior_exporter(directory):
    spec = importlib.util.spec_from_file_location("pinned_f34_helpers", directory / "export_f34.py")
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    return helper


def control(helper, raw, prior, receipt):
    g, B = 3**22610, 3**92378
    A, S = (B-g)//2, (B+g)//2
    anchor = json.loads(raw["axes.json"])[0]
    a = int(anchor["a_hex"],16)
    b = helper.exact(A,a)
    d = anchor["q"]*3**anchor["ell"]*prod(helper.cyclotomic_3(j) for j in anchor["J"])
    t = helper.exact(S,d)
    Lstar,Tstar = b-13*a,t-13*d
    x,y = helper.exact(3*Lstar+2*Tstar,26),helper.exact(3*Tstar-2*Lstar,26)
    U = B+2*(x*x+y*y)
    assert helper.hx(U) == anchor["expected_U_hex_sha256"] and U%2**32 == 1694572635
    sigma = 26*(U-B)
    assert Lstar*Lstar+Tstar*Tstar == sigma
    L0,L1 = [int(z,16) for z in json.loads(raw["bridge_case.json"])["bridge"]]
    constants = dict(A=A,S=S,B=B,g=g,U=U,sigma=sigma,L0=L0,L1=L1)
    decoded = {name:int(value,16) for name,value in re.findall(
        r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",prior,re.M)}
    assert all(decoded[name] == value for name,value in constants.items())

    row = receipt["circle_control"]
    p,q = -173798,340019
    h = p*p+q*q
    real, imag = q*q-p*p, -2*p*q
    assert (p,q,h) == (row["p"],row["q"],row["h"]) == (p,q,145818665165)
    assert (real,imag) == (85407175557,118189244324)
    L = helper.exact(real*Lstar+imag*Tstar,h)
    T = helper.exact(-imag*Lstar+real*Tstar,h)
    assert helper.hx(L) == row["L_hex_sha256"] and helper.hx(T) == row["T_hex_sha256"]
    assert L0 <= L <= L1 < 0 < T and L*L+T*T == sigma
    assert (3*L+2*T)%26 == (3*T-2*L)%26 == 0
    assert (L*L+52*A)%11 == (T*T+52*S)%11 == 6
    return dict(Lstar=Lstar,Tstar=Tstar), L*L%11


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive",type=Path)
    ap.add_argument("unpacked_f34_bundle",type=Path)
    args = ap.parse_args()
    helper = prior_exporter(args.unpacked_f34_bundle)
    prior = (args.unpacked_f34_bundle/"NativeF34Data.lean").read_text("ascii")
    data,residue = control(helper,helper.fields(args.archive),prior,helper.receipt())
    print("namespace ReceiverControlData")
    print(f"/- #3337 {helper.PR_HEAD}, control (22), lower radicand mod 11 = {residue}. -/")
    for name,val in data.items():
        prefix = "-" if val < 0 else ""
        print(f"def {name} : Int := {prefix}0x{abs(val):x}")
    print("end ReceiverControlData")


if __name__ == "__main__":
    main()
