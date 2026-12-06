from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import prod
from runpy import run_path
from sys import argv

p = run_path(argv[1])
E, S, BASE = (p[k] for k in ("E", "S", "BASE"))
pell, jac, W = (p[k] for k in ("pell", "jac", "W"))
Q, spec, stream = (p[k] for k in ("qset", "spec", "stream"))
M = prod(Q)
assert tuple(Q) == (7,19,23,31) and M == 94829
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert sha256(b"".join(stream)).hexdigest() == (
    "5354ec4694f1758659221c4685c13aec201fc864f53310be42b870a5b527d563")
assert len(stream) == 38 and E%128 == S%128 == 64

def rep(r, label):
    m = 1 << (r+1)
    t = (pow(S//64,-1,m)*(2**r-E//64))%m
    for q,c in zip(Q,label):
        u = (c-E//q)*pow(S//q,-1,q)%q
        t += m*((u-t)*pow(m,-1,q)%q)
        m *= q
    return t

def bitrow(signs):
    return sum((v == -1)<<i for i,v in enumerate(signs))

z = (0,)*4
axes = [z]+[tuple(c if i==j else 0 for i in range(4))
            for j,q in enumerate(Q) for c in range(1,q//2+1)]
labels = [z]*3 + axes
ts = [rep(r,z) for r in range(3)] + [(rep(2,a)+4*M)%(8*M) for a in axes]
assert len(set(ts)) == 42 and all(0<=t<8*M for t in ts)
for t,a in zip(ts,labels):
    assert tuple((E//q+S//q*t)%q for q in Q) == a

literal = []
for i in range(3):
    D, period = pell(64<<i)[0], 256<<i
    assert pell(period,D)==(1,0)
    row = [jac(W(pell((E+S*t)%period,D)[1]),D) for t in ts]
    assert row[i:] == [-1]+[1]*(len(ts)-i-1)
    literal.append(row)
D0 = BASE[1]//2
assert BASE[1] == 2*D0 and D0%2 and jac(5,D0)==-1
assert pell(2,D0)==(1,0)
assert all(jac(W(pell((E+S*t)%2,D0)[1]),D0)==-1 for t in ts)

def odd_column(label):
    out, j = 0, 0
    for q,c in zip(Q,label):
        for _ in spec[q]:
            out |= ((int.from_bytes(stream[j],"little")>>c)&1)<<j
            j += 1
    assert j == 38
    return out

j = 0
for c,q in enumerate(Q):
    j += len(spec[q])
    m,sign = spec[q][-1]
    x = pell(m)[0]
    a,b = 0,1
    for _ in range(q//2):
        a,b = b,2*x*b-a
    D = b+sign*a
    period = 2*q*m
    assert pell(period,D)==(1,0)
    for label in (z,tuple(int(i==c) for i in range(4))):
        t = (rep(2,label)+4*M)%(8*M)
        assert jac(W(pell((E+S*t)%period,D)[1]),D) == (
            1-2*((odd_column(label)>>(j-1))&1))

pivots = {}
for j,label in enumerate(labels):
    v = bitrow(literal[i][j] if i<=j else 1 for i in range(3))
    v |= 8 | (odd_column(label)<<4)
    while v and v.bit_length() in pivots:
        v ^= pivots[v.bit_length()]
    if v:
        pivots[v.bit_length()] = v
assert len(pivots) == 42

def C(b):
    return max(prod(min(q,2*(a+1)) for a,q in zip(A,Q))
               for A in product(*(range(q//2+1) for q in Q)) if sum(A)<=b)

upper = max(sum(Fraction(C(5-j-int(j<d)),M*2**j) for j in range(1,d+1))
            for d in range(1,6))
assert upper == Fraction(128,94829)
receipt = sha256(str(ts).encode()).hexdigest()
assert receipt == "820e8be3096b04e3b807e9966557a9be9fb141150f7b297166d50543b9d59de8"
print("rank",len(pivots),"first phases",ts[:4])
print("phase list SHA256",receipt)
print("five-prime bound",upper)
