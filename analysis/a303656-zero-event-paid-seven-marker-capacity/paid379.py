from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import prod
from pathlib import Path
import gzip
import json
import sys

def read(path, digest):
    data = Path(path).read_bytes()
    assert sha256(data).hexdigest() == digest
    return data

def up(x):
    return -(-x.numerator // x.denominator)

def order(g, p):
    return next(k for k in range(1, p) if pow(g, k, p) == 1)

def tag(c, d, u, v, p):
    return (pow(3, c+2*u, p) + pow(5, d+18*v, p)) % p

def fac(p, q):
    return 1 + F(p-q, p*p*(q-1))

B = (7,19,31,11,71)
P5 = (43,127,211,631,883)
P7 = P5 + (271,379)
cross = (34651,23,67,199,331,463,991,2311,2971)
raw = read(sys.argv[1],
    "3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540")
moves = list(reversed(json.loads(gzip.decompress(raw))["moves"]))
steps = []
for move in moves[:10]:
    assert "block" not in move
    ps = sorted(p for p in move["rows"] if p%4 == 3)
    steps.extend((p,move["ell"]-i) for i,p in enumerate(ps))

ps = B + P5 + cross[:-1] + (271,2971,379,4159)
qs = (3,3,5,5,7,7,6,5,4,3,11,11,10,9,8,7,6,5,3,2,3,2)
assert steps == list(zip(ps,qs))
assert [(m["axis"],m["ell"],m["e"]) for m in moves[6:10]] == [
    (0,11,1),(1,11,1),(1,3,1),(0,3,3)]
ords = {p:(order(9,p),order(pow(5,18,p),p)) for p in ps}
assert ords[379] == (189,7)
assert all(a%27 for p,(a,b) in ords.items() if p not in (379,4159))
assert ords[23] == (11,11) and ords[2971] == (495,165)
assert [tag(0,5,0,0,p) for p in B] == [4,10,26,2,2]
assert [tag(0,5,u,0,379) for u in (0,315,630)] == [94,41,144]
assert [tag(0,5,0,v,2971) for v in (0,105)] == [155,1015]
assert [tag(0,5,0,v,23) for v in (0,105)] == [21,11]
assert all(len({tag(0,5,0,105*j,p) for j in range(11)}) == 11
           for p in (23,2971))

K5 = F(1134736,10**6) / prod(fac(*s) for s in steps[:10])
assert fac(271,3) == F(73575,73441)
assert fac(379,3) == F(143829,143641)
K6 = K5 / fac(271,3)
K7 = K6 / fac(379,3)

rho = F(1095,1575)
U = prod(F(p,p-1) for p in P7)
A0 = prod(F(p*(p-2),(p-1)**2) for p in P7)
c0 = [F(1,p-2) for p in P7]

def screen(phi):
    caps, energy = [], []
    c,d = phi
    for p in P7:
        a,b = ords[p]
        x = [pow(3,c+2*u,p) for u in range(a)]
        y = [pow(5,d+18*v,p) for v in range(b)]
        H = Counter((s+t)%p for s,t in product(x,y))
        T = rho*a*b
        caps.append(max(H.values())/T)
        rest, e = T, F(0)
        for w in sorted(H.values(),reverse=True):
            t = min(rest,w)
            e += t*t
            rest -= t
            if not rest:
                break
        assert not rest
        energy.append(e/T**2)

    ell = (1-sum(caps))*U
    assert 0 < ell < 1
    I = sorted(range(7),key=energy.__getitem__)
    V = A0*(1+sum(c0[i]*energy[i]*prod(1+c0[j] for j in I[k+1:])
                  for k,i in enumerate(I)))-1
    assert V >= 0
    return V/(ell*(1+V/(1-ell)))

G,phi = max((screen(phi),phi) for phi in product(range(2),range(18)))
assert phi == (1,0) and up(G*10**12) == 926977884
G = F(926977884,10**12)
assert G < fac(379,3)-1
print("phase cap",phi,up(G*10**12))

M = prod(B)
d0 = F(prod(p-1 for p in B),M)
C,D,E = (F(a,10**24) for a in (
    271772074279126736580,759407019371064967,291803558458345998))
A = 1/(1-E)
beta = (C-D)/(1-E)
U0 = F(7,4)
r = beta*d0/(A*rho)

def ticks(a0,a1):
    t0,t1 = ((U0-1)/(U0*a-1) for a in (a0,a1))
    assert 0 < t0 < t1 <= 1
    f = beta*d0*(U0-1)*(t1-t0)/(A*A*(r+U0)*(r+t0)*(r+t1))
    return f*10**20//1

i5,i6 = (ticks(K,K7*(1+G)) for K in (K5,K6))
assert (i5,i6) == (43552679229342,7528989729041)
print("uniform gap ticks",i5,i6)

old = json.loads(read(sys.argv[2],
    "3c2c5010f978435028031d830a1f1a34a7d7812ef95d45864f00291ef6805e95"))
assert [z["slice"] for z in old] == list(range(216))
base = [int(z["new"]) for z in old]
assert (sum(base),max(base)) == (
    15641421317531544207558399,73280987802786772131906)
out = [a-i5*M for a in base]
assert [i for i,a in enumerate(out) if a == max(out)] == [35,143]
bounds = up(F(sum(out),216*100*M)),up(F(max(out),100*M))
assert bounds == (224448233498001,227140728090878)
print("new",*bounds)
