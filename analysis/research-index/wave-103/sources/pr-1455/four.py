from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import runpy
import sys

def four_cut(H, marks, V, ell):
    if ell == 1:
        return F(0)
    b = 1 + V/(1-ell)
    U = prod(F(p,p-1) for p in marks)
    if b >= U:
        return F(0)
    n = sum(H.values())
    dims = tuple(range(4))
    owner = {(0,1,2):(0,1), (0,1,3):(0,3),
             (0,2,3):(0,2), (1,2,3):(1,2)}
    assert len(set(owner.values())) == 4
    E = {I:Counter() for I in combinations(dims,2)}
    T = {I:Counter() for I in combinations(dims,3)}
    A = [[0]*p for p in marks]
    for t,w in H.items():
        assert w > 0
        for i,a in enumerate(t):
            A[i][a] += w
        for bank in (E,T):
            for I in bank:
                bank[I][tuple(t[i] for i in I)] += w

    u = U/n
    m = u.numerator*b.denominator
    den = u.denominator*b.denominator
    off = b.numerator*u.denominator
    G = [Counter(m*t for t in a) for a in A]

    def hist(I):
        out = Counter({0:1})
        for i in I:
            nxt = Counter()
            for x,a in out.items():
                for y,c in G[i].items():
                    nxt[x+y] += a*c
            out = nxt
        return out

    def prefix(C):
        Y = sorted(C)
        S = [[0] for _ in range(4)]
        for y in Y:
            for k in range(4):
                S[k].append(S[k][-1]+C[y]*y**k)
        def ask(z,d):
            j = bisect_left(Y,z)
            return sum((-1)**k*comb(d,k)*z**(d-k)*S[k][j]
                       for k in range(d+1))
        return ask

    complement = lambda I: tuple(i for i in dims if i not in I)
    head, back = hist((0,1)), prefix(hist((2,3)))
    Q = {I:prefix(hist(complement(I))) for I in list(E)+list(T)}
    moments = []
    for d in (2,3):
        def hinge(z):
            return max(0,z)**d
        z0 = m*n-off
        base = sum(w*back(z0-x,d) for x,w in head.items())
        pair = tri = quad = 0
        for I,table in E.items():
            q = Q[I]
            for t,w in table.items():
                z = z0-m*sum(A[i][a] for i,a in zip(I,t))
                pair += q(z+m*w,d)-q(z,d)
        for I,table in T.items():
            q, P = Q[I], owner[I]
            for t,w in table.items():
                e = E[P][tuple(t[I.index(i)] for i in P)]
                assert e >= w
                z = z0-m*sum(A[i][a] for i,a in zip(I,t))
                tri += q(z+m*(e-w),d)-q(z+m*e,d)
        for t,w in H.items():
            z = z0-m*sum(A[i][a] for i,a in enumerate(t))
            quad += hinge(z+m*w)-hinge(z)
        assert base >= 0 and pair+tri >= 0 and quad >= 0
        moments.append(F(base+pair+tri+quad,prod(marks)*den**d))
    return (1-ell/b)*moments[0]/(ell*b*b)+moments[1]/(b**3*U)

path = Path(sys.argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "3fa764cc8710c43b8e20b733b1c578599d630751ae987e0e18a3d5f8685551c5")
old = runpy.run_path(str(path))
seed, tag = old["seed"], old["tag"]
pre = (7,19,31,11,71)
marks = (43,127,883,211)
assert all(pow(9,315,p)==pow(5,630,p)==1 for p in marks+pre)
H = Counter(tuple(tag(u,v,p) for p in marks)
            for u,v in product(range(315),range(35))
            if all(tag(u,v,p)!=seed%p for p in pre))
assert sum(H.values()) == 9387 and len(H) == 9105
L4 = four_cut(H,marks,F(85488999,10**12),old["ell"])
assert L4 > old["L3"]
print(len(H), L4*10**15//1, (L4-old["L3"])*10**15//1)
