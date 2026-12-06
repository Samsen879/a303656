#!/usr/bin/env python3
"""Recover the state-77 chart and compute three exact modular controls."""
from hashlib import sha256
from math import lcm
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parent

def pinned(path, expected):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError(f"unexpected source bytes for {path}")
    return raw

rec = json.loads(pinned(ROOT / "upstream-3318.json",
    "3e578500adf1ed05058a966209908e0395e9f0bf59f37c69f3751051c930b8a5"))
handoff = json.loads(pinned(ROOT / "upstream-3016-handoff.json",
    "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
native = pinned(Path(sys.argv[1]),
    "9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f")
x = {k:int(v,16) for k,v in re.findall(r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",native.decode("ascii"),re.M)}
band = next(b for b in rec["bands"] if b["state"] == 77)
denominator = handoff["denominator"]
E = rec["E"]
eLo,eHi = rec["original_height"]
uLo,uHi = band["physical"]
D = rec["stride"]
N = x["N"]
if (rec["key"],rec["j"],rec["receiver"],[eLo,eHi],band["owner_shapes"]) != (
    [148417,17],1,handoff["receiver_U_tag"],handoff["e_inclusive"],[[31,33],[33,31]]):
    raise ValueError("wrong source band")
if x["U"]%2**32 != rec["receiver"] or sha256(format(N,"x").encode()).hexdigest() != handoff["original_N_sha256"]:
    raise ValueError("wrong original receiver")
if E != denominator*148417 or N%E or not E*(uLo-D)<eLo<=E*uLo<=E*uHi<=eHi<E*(uHi+D):
    raise ValueError("wrong literal scale or clipping")
if uLo%D != band["residue"] or uHi%D != band["residue"] or E*uLo%32!=17:
    raise ValueError("wrong original progression")

m0,m1 = 26*17*19,26*17**2*19
d0,d1 = lcm(D,m0),lcm(D,m1)
bad,good = uLo,uLo+4*d0
shifted = good+d1
last = uHi-(uHi-uLo)%d0
count = (last-uLo)//d0+1
Q = N//E
J = 13*x["F"]*x["G"]
def projection(u):
    inv = pow(u,-1,m1)
    k = Q*inv%m1
    t = (x["g"]*k-J*E*u)%m1
    return inv,k,t,(x["sigma"]-t*t)%289
iBad,kBad,tBad,sBad = projection(bad)
iGood,kGood,tGood,sGood = projection(good)
if (kBad,kGood,tBad%m0,tGood%m0,sBad,sGood) != (106641,106641,3346,3346,85,0):
    raise ValueError("wrong depth-17 boundary controls")
if shifted>last or projection(shifted)!=projection(good) or any(N%(E*u)==0 for u in (bad,good,shifted)):
    raise ValueError("wrong physical shift or stock boundary")

print("namespace Native148417Data")
for key,val in dict(denominator=denominator, eLo=eLo, eHi=eHi, uLo=uLo, uHi=uHi,
                    stride=D, first=uLo, last=last, count=count, bad=bad, good=good,
                    shifted=shifted, digit=kBad, badInv=iBad, goodInv=iGood,
                    coarseInv=pow(bad,-1,m0)).items():
    print(f"def {key} : Int := {val}")
print("end Native148417Data")
