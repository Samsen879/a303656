#!/usr/bin/env python3
"""Authenticate the original j=1 signed AP and cross-check its receiver."""
import argparse
import ast
import importlib.util
import json
import re
from math import prod
from pathlib import Path

BAND_PIN = "af84eedc89473fbac9374afdf408097da07489a7cab17033c7165135170b02df"
HANDOFF_PIN = "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"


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
    def receipt(name, expected):
        raw = (root/name).read_bytes()
        assert helper.digest(raw) == expected
        return json.loads(raw)

    band = receipt("upstream-3345.json", BAND_PIN)
    handoff = receipt("upstream-3016-handoff.json", HANDOFF_PIN)
    assert band["j"] == 1 and band["state"] == 1 and band["key"] == [74593,17]
    assert band["receiver"] == handoff["receiver_U_tag"] == 1694572635
    assert band["owner_shapes"] == [[31],[31,31]]

    source = helper.fields(args.original_archive)
    fats = [int(z,16)**v for z,v in ast.literal_eval(source["compact_stock.txt"].decode())]
    F,G = fats[34],fats[36]
    assert F == helper.cyclotomic_3(15504) and 5302369*G == helper.cyclotomic_3(139536)
    g,B = 3**22610,3**92378
    A,S = (B-g)//2,(B+g)//2
    N = helper.exact(S,g*F*G)
    assert helper.hx(N) == handoff["original_N_sha256"]
    a0 = json.loads(source["axes.json"])[0]
    a = int(a0["a_hex"],16)
    b = helper.exact(A,a)
    d = a0["q"]*3**a0["ell"]*prod(helper.cyclotomic_3(j) for j in a0["J"])
    t = helper.exact(S,d)
    L,T = b-13*a,t-13*d
    x,y = helper.exact(3*L+2*T,26),helper.exact(3*T-2*L,26)
    U = B+2*(x*x+y*y)
    assert U%2**32 == band["receiver"] and helper.hx(U) == a0["expected_U_hex_sha256"]
    L0,L1 = (int(z,16) for z in json.loads(source["bridge_case.json"])["bridge"])
    values = dict(F=F,G=G,N=N,A=A,S=S,B=B,g=g,U=U,sigma=26*(U-B),L0=L0,L1=L1)
    prior = (args.unpacked_f34/"NativeF34Data.lean").read_text("ascii")
    decoded = {name:int(value,16) for name,value in re.findall(
        r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",prior,re.M)}
    assert all(decoded[key] == value for key,value in values.items())

    s,phase = band["key"]
    originalDenominator = handoff["denominator"]
    E = originalDenominator*s
    eLo,eHi = handoff["e_inclusive"]
    uLo,uHi,stride = band["signed_u_band"]
    assert N%E == 0 and E*uLo%32 == phase and stride%32 == 0
    assert E*(uLo-stride) < eLo <= E*uLo <= E*uHi <= eHi < E*(uHi+stride)
    assert (uHi-uLo)%stride == 0
    print("namespace NativeBandData")
    for name,value in dict(key=s,originalDenominator=originalDenominator,eLo=eLo,eHi=eHi,
                           uLo=uLo,uHi=uHi,stride=stride).items():
        print(f"def {name} : Int := {value}")
    print("end NativeBandData")


if __name__ == "__main__":
    main()
