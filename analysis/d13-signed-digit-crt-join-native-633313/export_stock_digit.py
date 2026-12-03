#!/usr/bin/env python3
"""Regenerate one published (633313,17) projection without stock scans."""
import argparse
import ast
import importlib.util
import json
import re
from math import gcd, prod
from pathlib import Path

BAND = "9f3684ab30566534272e2b736c2d17a65f3c89074190045733fe4a2d08d2fb8c"
HANDOFF = "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"
STOCK31 = "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original_archive", type=Path)
    parser.add_argument("unpacked_f34", type=Path)
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location("pinned_f34", args.unpacked_f34/"export_f34.py")
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    root = Path(__file__).parent

    def read(name, expected):
        data = (root/name).read_bytes()
        assert helper.digest(data) == expected
        return json.loads(data)

    band = read("upstream-3338.json", BAND)
    handoff = read("upstream-3016-handoff.json", HANDOFF)
    assert band["j"] == 1 and band["key"] == [633313,17] and band["state"] == 1
    assert band["receiver"] == handoff["receiver_U_tag"] == 1694572635
    assert band["owner_shapes"] == [[31],[31,31]]
    control = band["controls"]["allowed_local_lift"]
    p,partner,u = (control[name] for name in ("p","q","u"))
    assert p*partner == u
    uLo,uHi,stride = band["band"]
    assert uLo <= u <= uHi and (u-uLo)%stride == 0

    source = helper.fields(args.original_archive)
    stock = [int(z,16)**v for z,v in ast.literal_eval(source["compact_stock.txt"].decode())]
    F,G,owner31 = stock[34],stock[36],stock[31]
    assert helper.hx(owner31) == STOCK31 and gcd(owner31,p) == gcd(owner31,partner) == 1
    g,B = 3**22610,3**92378
    A,S = (B-g)//2,(B+g)//2
    N = helper.exact(S,g*F*G)
    assert helper.hx(N) == handoff["original_N_sha256"]
    anchor = json.loads(source["axes.json"])[0]
    a = int(anchor["a_hex"],16)
    b = helper.exact(A,a)
    d = anchor["q"]*3**anchor["ell"]*prod(helper.cyclotomic_3(j) for j in anchor["J"])
    t = helper.exact(S,d)
    L,T = b-13*a,t-13*d
    x,y = helper.exact(3*L+2*T,26),helper.exact(3*T-2*L,26)
    U = B+2*(x*x+y*y)
    assert U%2**32 == band["receiver"] and helper.hx(U) == anchor["expected_U_hex_sha256"]
    sigma = 26*(U-B)
    prior = (args.unpacked_f34/"NativeF34Data.lean").read_text("ascii")
    decoded = {name:int(value,16) for name,value in re.findall(
        r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",prior,re.M)}
    assert all(decoded[k] == v for k,v in
               dict(A=A,S=S,B=B,g=g,U=U,sigma=sigma,F=F,G=G,N=N).items())

    baseDenominator = handoff["denominator"]
    E = baseDenominator*band["key"][0]
    eLo,eHi = handoff["e_inclusive"]
    assert E == band["E"] and eLo <= E*uLo <= E*u <= E*uHi <= eHi and E*u%32 == 17
    Q = helper.exact(N,E)
    assert N%(E*u) == control["N_mod_e"] != 0
    modulus = 26*4913*19
    k = Q*pow(u,-1,modulus)%modulus
    trace = (g*k-13*F*G*E*u)%modulus
    assert (k,trace) == (2199001,1430394)
    assert [(u*u*(R-trace*trace))%4913 for R in (sigma,sigma+52*A)] == control["radicands_mod4913"]

    print("namespace StockDigitData")
    for name,value in dict(E=E,baseDenominator=baseDenominator,uLo=uLo,uHi=uHi,stride=stride,
                           eLo=eLo,eHi=eHi,p=p,partner=partner,u=u,
                           reportedRemainder=control["N_mod_e"]).items():
        print(f"def {name} : Int := {value}")
    print(f"def owner31 : Int := 0x{owner31:x}")
    print("end StockDigitData")


if __name__ == "__main__":
    main()
