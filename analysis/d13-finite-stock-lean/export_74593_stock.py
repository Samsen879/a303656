#!/usr/bin/env python3
"""Read only pinned inputs and generate a four-address native singleton tile."""
import argparse
import ast
import hashlib
import importlib.util
import json
from math import gcd, prod
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
STOCK = "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def pinned(path, expected):
    raw = path.read_bytes()
    if digest(raw) != expected:
        raise ValueError(f"unexpected bytes for {path}")
    return raw

def numbers(data):
    return {k:int(v,16) for k,v in re.findall(r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",data.decode("ascii"),re.M)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("f34", type=Path)
    parser.add_argument("digit", type=Path)
    parser.add_argument("original", type=Path, nargs="?")
    args = parser.parse_args()
    rec = json.loads(pinned(ROOT / "upstream-3345.json",
        "af84eedc89473fbac9374afdf408097da07489a7cab17033c7165135170b02df"))
    handoff = json.loads(pinned(ROOT / "upstream-3016-handoff.json",
        "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
    native = numbers(pinned(args.f34 / "NativeF34Data.lean",
        "9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f"))
    stock = numbers(pinned(args.digit / "StockDigitData.lean",
        "769e0175648b5e3f6a8b5e1000471a619cd16be1df5194acc62475e08598cff7"))["owner31"]
    if stock.bit_length()!=3635 or digest(format(stock,"x").encode()) != STOCK:
        raise ValueError("wrong authentic reduced owner-31 stock")
    if args.original is not None:
        spec = importlib.util.spec_from_file_location("pinned_f34", args.f34 / "export_f34.py")
        helper = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(helper)
        source = helper.fields(args.original)
        archived = [int(x,16)**v for x,v in ast.literal_eval(source["compact_stock.txt"].decode())]
        if archived[31] != stock or archived[34] != native["F"] or archived[36] != native["G"]:
            raise ValueError("original stock or scale differs")

    A,S,B,U,N,g,F,G,sigma = (native[x] for x in ("A","S","B","U","N","g","F","G","sigma"))
    if (rec["j"],rec["key"],rec["state"],rec["receiver"],rec["owner_shapes"],U%2**32) != (
        1,[74593,17],1,1694572635,[[31],[31,31]],1694572635):
        raise ValueError("wrong source signed band or owner shapes")
    if digest(format(N,"x").encode()) != handoff["original_N_sha256"]:
        raise ValueError("wrong original numerator")

    denominator = handoff["denominator"]
    E = denominator*74593
    eLo,eHi = handoff["e_inclusive"]
    uLo,uHi,stride = rec["signed_u_band"]
    if N%E or (uHi-uLo)%stride or E*uLo%32!=17 or not E*(uLo-stride)<eLo<=E*uLo<=E*uHi<=eHi<E*(uHi+stride):
        raise ValueError("wrong physical clip or signed phase")
    tileLo,tileHi = uLo+6*stride,uLo+9*stride
    if not uLo<=tileLo<=tileHi<=uHi:
        raise ValueError("tile lies outside the signed chart")

    q = 11
    mod = 26*q
    Q = N//E
    rows = []
    statuses = []
    retained = []
    for u in range(tileLo,tileHi+1,stride):
        inv = pow(u,-1,mod) if gcd(u,mod)==1 else 0
        rows.append((u,inv))
        if inv == 0:
            statuses.append("unresolved")
            retained.append(u)
            continue
        k = Q*inv%mod
        t = (g*k-13*F*G*E*u)%mod
        ls = [x for x in range(mod) if (x*x+t*t-sigma)%mod==0]
        ms = [x for x in range(mod) if (x*x+t*t-sigma-52*A)%mod==0]
        passed = []
        for l in ls:
            for m in ms:
                if (m-l)%26 or (m+l)%2 or (3*l+2*t)%26 or (3*t-2*l)%26:
                    continue
                a,x,y = (m-l)//26,(3*l+2*t)//26,(3*t-2*l)//26
                if (2*(x*x+y*y)-(U-B))%(2*q) or (
                    2*((x+3*a)**2+(y-2*a)**2)-(U-(S-A)))%(2*q):
                    continue
                passed.append((l,m))
        statuses.append("pass" if passed else "empty")
        if passed:
            retained.append(u)

    receipt = prod(retained)%stock
    if statuses!=["pass","empty","pass","unresolved"] or gcd(receipt,stock)!=1:
        raise ValueError("unexpected local or stock certificate")
    print("namespace Native74593StockData")
    for key,val in dict(denominator=denominator,eLo=eLo,eHi=eHi,uLo=uLo,uHi=uHi,stride=stride,
                        tileLo=tileLo,tileHi=tileHi,receipt=receipt).items():
        print(f"def {key} : Int := {val}")
    print(f"def addressInverses : List (Int × Int) := {rows!r}")
    print(f"def retained : List Int := {retained!r}")
    print("end Native74593StockData")

if __name__ == "__main__":
    main()
