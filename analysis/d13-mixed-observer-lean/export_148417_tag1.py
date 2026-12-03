#!/usr/bin/env python3
"""Derive one signed CRT slice and a mixed observer certificate."""
from hashlib import sha256
import json
from math import lcm
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent

def pinned(path, expected):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError(f"unexpected bytes for {path}")
    return raw

rec = json.loads(pinned(ROOT / "upstream-3300.json",
    "84709b20d7c31e86d191334dcee864e5198f0b47972bb36379703efb59a169e2"))
handoff = json.loads(pinned(ROOT / "upstream-3016-handoff.json",
    "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
raw = pinned(Path(sys.argv[1]),
    "9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f").decode("ascii")
native = {k:int(s,16) for k,s in re.findall(r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",raw,re.M)}
A,S,B,U,N,g,F,G,sigma = (native[k] for k in ("A","S","B","U","N","g","F","G","sigma"))
if (rec["j"],rec["key"],rec["receiver"],U%2**32) != (1,[148417,1],1694572635,1694572635):
    raise ValueError("wrong signed chart")
if sha256(format(N,"x").encode()).hexdigest() != handoff["original_N_sha256"]:
    raise ValueError("wrong original quotient numerator")
band = next(b for b in rec["bands"] if b["state"] == 58)
uLo,uHi = band["physical"]
D = rec["step"]
E,denominator = rec["E"],handoff["denominator"]
eLo,eHi = handoff["e_inclusive"]
if (uLo%D,uHi%D,D,E*uLo%32) != (band["residue"],band["residue"],279072,1) or (
    E != denominator*148417 or N%E or not E*(uLo-D)<eLo<=E*uLo<=E*uHi<=eHi<E*(uHi+D)):
    raise ValueError("wrong physical state-58 progression")

P = 728
step = lcm(D,P)
first = uLo+2*D
last = uHi-(uHi-first)%step
i = pow(first,-1,P)
k = (N//E)*i%P
trace = (g*k-13*F*G*E*first)%P
if not uLo <= first <= uHi or first-step>=uLo or (i,k,trace)!=(33,73,228) or not N%(E*first):
    raise ValueError("wrong CRT slice control")

print("namespace Native148417Tag1Data")
for key,val in dict(denominator=denominator,eLo=eLo,eHi=eHi,uLo=uLo,uHi=uHi,
                    stride=D,first=first,last=last,count=(last-first)//step+1,
                    inverse=i,quotientDigit=k,traceDigit=trace,remainder=N%(E*first)).items():
    print(f"def {key} : Int := {val}")

tables = {}
for q in (7,14,28):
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
    print("  [" + ",\n   ".join(", ".join(str(x) for x in pairs[j:j+8]) for j in range(0,len(pairs),8)) + "]")
    tables[q] = pairs

# A reference product of the two marginal grids.
grid = [134,342,498,706]
ref = [(l,m) for l in grid for m in grid]
start = ([(p, (0,0)) for p in ref], [((0,0),(0,0))])
prefix = [[start]]
reads = [lambda p:(0,p[0]%7),lambda p:(1,p[1]%364),lambda p:(2,p[1])]
moduli = [None,182,364]

def post(rows, previous, letter, edge):
    return [b for b in rows if b[1] == letter and any(edge(a,b) for a in previous)]

def advance(pool, alphabet, left, right, left_edge, right_edge):
    ans = []
    for a,b in pool:
        for letter in alphabet:
            new = (post(left,a,letter,left_edge),post(right,b,letter,right_edge))
            if new not in ans:
                ans.append(new)
    return ans

same = lambda a,b: a[0]==b[0]
for q,read,old in zip((7,14,28),reads,moduli):
    left,right = [(p,read(p)) for p in ref],[(p,read(p)) for p in tables[q]]
    alphabet = list(dict.fromkeys(obs for _,obs in left))
    joined = lambda a,b: old is None or a[0]==tuple(x%old for x in b[0])
    prefix.append(advance(prefix[-1],alphabet,left,right,same,joined))

def queries(roots):
    return [(p,obs) for p in roots for obs in ((2,p[1]),(3,p[0]))]
left,right = queries(ref),queries(tables[28])
alphabet = [(tag,x) for tag in (2,3) for x in grid]

def close(seeds):
    pool = seeds.copy()
    for _ in range(3):
        extra = [s for s in advance(pool,alphabet,left,right,same,same) if s not in pool]
        if not extra:
            return pool
        pool += extra
    raise ValueError("tail did not stabilize in the expected small depth")

pool = close(prefix[-1])
one_pool = close([prefix[-1][0]])
print("abbrev Pair := Int × Int")
print("abbrev Node := Pair × Pair")
print("abbrev Front := List (List Node × List Node)")
def render(name,typ,value):
    print(f"def {name} : {typ} :=")
    print("  [" + ",\n   ".join(repr(x) for x in value) + "]")
render("prefixRows","List Front",prefix)
render("tailPool","Front",pool)
render("oneSeedPool","Front",one_pool)
print("end Native148417Tag1Data")
print(f"depths={[len(p) for p in prefix]}, tail={len(pool)}, one_seed={len(one_pool)}",file=sys.stderr)
