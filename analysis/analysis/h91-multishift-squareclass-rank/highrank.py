from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from runpy import run_path
from sys import argv

p = run_path(argv[1])
E,S,BASE,pell,W,jac = (p[k] for k in ("E","S","BASE","pell","W","jac"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
x,y = BASE
assert x*x-250*y*y == 1 and x*x > 2**50 and y > 0
assert F(356,1024)+F(49286,1024**2)+F(356,1024**3)+F(1,1024**4) < F(1,2)

def mul(a,b):
    x,y = a
    u,v = b
    return x*u+250*y*v,x*v+y*u

def first(ds):
    k = len(ds)
    size = 4*k+1
    g = []
    for j in range(size-2):
        c = 4400 if j==0 else -178*g[j-1]
        if j >= 2:
            c -= g[j-2]+sum(g[i]*g[j-2-i] for i in range(j-1))
        g.append(c)
    f = [1,178,1+2*g[0]]+[2*v for v in g[1:]]
    assert [sum(f[i]*f[j-i] for i in range(j+1)) for j in range(size)] == (
        [1,356,49286,356,1]+[0]*(size-5))
    B = [pell(2*sum(ds))]+[(0,0)]*(size-1)
    for d in ds:
        coeff = [(c*x,-c*y) for c,(x,y) in
                 zip(f,(pell(2*d*j) for j in range(size)))]
        B = [tuple(map(sum,zip(*(mul(B[i],coeff[j-i])
                                for i in range(j+1))))) for j in range(size)]
    R = B[:]
    for j in range(k):
        u,v = R[2*k-j]
        x,y = B[j]
        R[2*k-j] = u-x,v+y
    return B[k],next((j for j in range(k+1,size) if R[j]!=(0,0)),None)

assert first([0,1,2,3])[1] == 5
assert first([0,0]) == ((49286,0),None)
print("four-shift residual starts at 5, duplicate residual is zero")

M = 94829
ts = [(192+2*i)*M for i in range(4)]
assert all((t-ts[0])%(2*M)==0 and (E+S*t)%128==64 for t in ts)
assert E+S*ts[0] >= 8*4*S*(ts[-1]-ts[0])+9
expected = {3:[2,2,2,2],313:[188,273,69,200],
            337:[314,95,181,205],797:[178,187,171,389]}
rows = {}
for q,vals in expected.items():
    assert all(q%d for d in range(2,isqrt(q)+1))
    actual = [W(pell(E+S*t,q)[1])%q for t in ts]
    assert actual == vals and all(actual)
    v = sum((jac(z,q)==-1)<<i for i,z in enumerate(actual))
    while v and v.bit_length() in rows:
        v ^= rows[v.bit_length()]
    if v:
        rows[v.bit_length()] = v
assert len(rows) == 4
print("frozen native rank",len(rows),ts)
