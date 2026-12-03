#!/usr/bin/env python3
"""Regenerate the exact state-58 CRT slice, root tables and closure rows."""
from hashlib import sha256
import json
from math import lcm
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent

def pinned(path, expected):
    data = path.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"unexpected bytes for {path}")
    return data

rec = json.loads(pinned(ROOT / "upstream-3296.json",
    "c7fedb4c89248a55cd55208669d61e85b1f1b3fac698ce1d1f85904dcef26e73"))
handoff = json.loads(pinned(ROOT / "upstream-3016-handoff.json",
    "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
raw = pinned(Path(sys.argv[1]),
    "9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f").decode("ascii")
native = {key:int(val,16) for key,val in re.findall(r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",raw,re.M)}
A,S,B,U,N,g,F,G,sigma = (native[key] for key in ("A","S","B","U","N","g","F","G","sigma"))
if (rec["j"],rec["key"],rec["receiver"],U%2**32,rec["allocation"]) != (
    1,[279089,17],1694572635,1694572635,[31,33]):
    raise ValueError("wrong original chart")
if sha256(format(N,"x").encode()).hexdigest() != handoff["original_N_sha256"]:
    raise ValueError("wrong literal numerator")
E,denominator = rec["E"],handoff["denominator"]
eLo,eHi = handoff["e_inclusive"]
physicalLo,physicalHi = rec["physical"]
stride = rec["step"]
state = rec["bands"][0][0]
a = 1+864*((state-1)*pow(864,-1,323)%323)
residue = (a*124033)%stride
control = rec["adverse"]
anchor = control["u"]
if state != 58 or stride != 279072 or residue != 107617 or anchor%stride != residue or (
    control["p"]*control["q"]!=anchor or N%(E*anchor)!=control["N_mod_e"] or not control["N_mod_e"]):
    raise ValueError("wrong original state or projected control")
if E != denominator*279089 or N%E or (physicalLo,physicalHi) != (-(-eLo//E),eHi//E):
    raise ValueError("wrong physical extent or exact scale")
uLo = physicalLo+(residue-physicalLo)%stride
uHi = physicalHi-(physicalHi-residue)%stride
P = 520
step = lcm(stride,P)
first = uLo+(anchor-uLo)%step
last = uHi-(uHi-anchor)%step
inv = pow(anchor,-1,P)
k = (N//E)*inv%P
trace = (g*k-13*F*G*E*anchor)%P
if not first<=anchor<=last or E*anchor%32!=17:
    raise ValueError("wrong signed CRT slice")

print("namespace Native279089Data")
for key,val in dict(denominator=denominator,eLo=eLo,eHi=eHi,physicalLo=physicalLo,physicalHi=physicalHi,
                    uLo=uLo,uHi=uHi,stride=stride,first=first,last=last,
                    count=(last-first)//step+1,anchor=anchor,quotientDigit=k,inverse=inv,
                    traceDigit=trace,remainder=control["N_mod_e"]).items():
    print(f"def {key} : Int := {val}")

tables = {}
for q in (5,20):
    M = 26*q
    t = trace%M
    lower,upper = [(sigma-t*t+delta)%M for delta in (0,52*A)]
    ls = [x for x in range(M) if x*x%M==lower]
    ms = [x for x in range(M) if x*x%M==upper]
    pairs = []
    for l in ls:
        for m in ms:
            if (m-l)%26 or (m+l)%2 or (3*l+2*t)%26 or (3*t-2*l)%26:
                continue
            a,x,y = (m-l)//26,(3*l+2*t)//26,(3*t-2*l)//26
            if (2*(x*x+y*y)-(U-B))%(2*q) or (
                2*((x+3*a)**2+(y-2*a)**2)-(U-(S-A)))%(2*q):
                continue
            pairs.append((l,m))
    for column,values in (("L",ls),("M",ms)):
        print(f"def square{column}{q} : List Int := [{', '.join(str(x) for x in values)}]")
    print(f"def rows{q} : List (Int × Int) :=")
    print("  [" + ",\n   ".join(", ".join(str(x) for x in pairs[i:i+8]) for i in range(0,len(pairs),8)) + "]")
    tables[q] = pairs

# Independent traversal of the two-letter product language and its terminal sets.
first_rows = []
second_rows = []
for a in (2,3):
    chosen = [pair for pair in tables[5] if pair[0]%5==a]
    first_rows.append(([(a,0)],chosen))
    for b in (2,3):
        lifted = [(l,m) for l,m in tables[20] if m%5==b and (l%130,m%130) in chosen]
        if not lifted:
            raise ValueError("unexpected missing word")
        second_rows.append(([(b,0)],lifted))
print("def certificate : List (List (List (Int × Int) × List (Int × Int))) :=")
print(f"  [[([(0,0)],[(0,0)])],\n   {first_rows!r},\n   {second_rows!r}]")
print("end Native279089Data")
