from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod
from pathlib import Path

from guarded74 import W, S, P as PACKER, B
from lift75 import G, PH0, ledgers, q5, score

NP = 63731127280392992509737
NM = 179915173791462
GUARDS = (7, 19, 11, 151, 163, 25, 841)
TARGETS = (4, 16, 10, 0, 42, 12, 592)
OWNERS = ((0,7), (1,1459), (2,19), (3,7), (5,151), (6,7), (7,43),
          (8,223), (9,7), (10,71), (11,19), (12,7), (14,23))

def label(x, y, p):
    return (pow(3, 1+2*x, p) + pow(5, 18*y, p)) % p

def hist(p, shape, sep):
    a, b = shape
    r, s = sep
    assert a % r == b % s == 0
    assert pow(9, a, p) == pow(5, 18*b, p) == 1
    H = [[0]*(r*s) for _ in range(p)]
    for x, y in product(range(a), range(b)):
        H[label(x,y,p)][(x%r)*s+y%s] += 1
    return H

def even(x, odd_period):
    return x + (x%2)*odd_period

def sign():
    residues = [3*pow(9, even(x,5), 25) % 25 for x in range(5)]
    assert len(set(residues + [-r%25 for r in residues])) == 10
    assert pow(9,5,25) == 24 and pow(9,203,841) == 840
    assert pow(5,18,25) == 0 and pow(5,18*203,841) == 1
    X = [3*pow(9, even(x,203), 841) % 841 for x in range(203)]
    Y = [pow(5,18*y,841) for y in range(203)]
    C = {}
    for x, r in enumerate(residues):
        if 12 in (r, -r%25):
            eps = -1 if r == 12 else 1
            C[x] = Counter((u%7,v%7) for u,v in product(range(203),repeat=2)
                           if (eps*X[u]+Y[v]) % 841 == 592)
            assert sum(C[x].values()) <= 87
    assert len(C) == 1
    return C

def separator():
    xy = list(product(range(5), repeat=2))
    ij = list(product(range(7), repeat=2))
    y35 = {(y%5,y%7): y for y in range(35)}
    H = Counter((x%5,y%5) for x,y in product(range(25),repeat=2)
                if label(x,y,11) != 10 and label(x,y,151) != 0)
    assert sum(H.values()) == 525
    A = hist(131, (65,65), (5,5))
    B0 = hist(491, (49,245), (7,35))
    C = sign()
    den = 1225*25*169*49*841

    def cells(a, b):
        return [(H[x,y], a[5*x+y], b[35*i+y35[y,j]],
                 C.get(x,{}).get((i,j),0))
                for x,y in xy for i,j in ij]

    def literal(n):
        assert tuple(n%p for p in GUARDS) == TARGETS
        rows = cells(A[n%131], B0[n%491])
        marg = [F(sum(h*l for h,l,m,k in rows),1225*25*169),
                F(sum(h*m for h,l,m,k in rows),1225*25*49),
                F(sum(h*k for h,l,m,k in rows),1225*25*841)]
        joint = F(sum(h*(169*49*841-(169-l)*(49-m)*(841-k))
                      for h,l,m,k in rows),den)
        naive = F(21,25)*(1-prod(1-v/F(21,25) for v in marg))
        return joint, sum(marg)-joint, joint-naive

    assert literal(NP) == (F(12699192,1470912625), F(16857,1470912625),
                           F(152264211,88291530315625))
    assert literal(NM) == (F(488409,58836505), F(22133,1470912625),
                           F(-54891636,88291530315625))

    # Sum the common mod-7 coordinates before maximizing over both targets.
    best = None
    for v,b in enumerate(B0):
        K = [H[x,y]*sum((49-b[35*i+y35[y,j]]) *
                        (841-C.get(x,{}).get((i,j),0)) for i,j in ij)
             for x,y in xy]
        for u,a in enumerate(A):
            trial = (sum((169-w)*k for w,k in zip(a,K)),u,v)
            best = trial if best is None else min(best,trial)
    value = F(525*49*169*49*841-best[0], den)
    assert best[1:] == (2,16)
    n = 19142633675381787
    assert (n%131,n%491) == best[1:]
    assert value == literal(n)[0] == F(556113,58836505)

    sa = max(sum(H[x,y]*a[5*x+y] for x,y in xy) for a in A)
    sb = max(sum(H[x,y]*b[35*i+y35[y,j]] for x,y in xy for i,j in ij)
             for b in B0)
    sc = sum(H[x,y]*sum(C.get(x,{}).values()) for x,y in xy)
    separate = F(sa,625*169)+F(sb,1225*25*49)+F(sc,1225*25*841)
    assert separate-value == F(4241,210130375)
    print("Exact separator cap and strict gain:", value, separate-value)

def height():
    R, *_ = W.base()
    C = W.columns()
    moduli = set(R) | {C[p][0] for p in S} | {25,841}
    assert len(R) == 7989 and len(S) == 68 and len(moduli) == 8059
    packs = tuple(map(prod, PACKER.REFINED[:4]+B.PACK))
    assert all(PACKER.mask(t,packs) == 18
               for t in (lcm(*R[131]),lcm(*R[491]),5*203))
    assert tuple(NP%p for p in GUARDS) == tuple(NM%p for p in GUARDS) == TARGETS

    r = 246733988675**2+53417844482**2
    assert r+3**17+5**18 == NP
    assert all(r%m for m in moduli)
    for line in Path("catalogue.tsv").open():
        _,m,*_ = map(int,line.split())
        assert r%m

    assert 5**18+3 < NM < 5**36
    assert 3**29+5**18 < NM <= 3**31+5**18
    assert [x for x,p in OWNERS] == [x for x in range(15) if x%9 != 4]
    for x,p in OWNERS:
        assert p in moduli and p%4 == 3 and all(p%j for j in range(2,isqrt(p)+1))
        s = NM-3**(1+2*x)-5**18
        assert s > 0 and s%p == 0 and s%(p*p) != 0
    assert NM == 686375**2+13252523**2+3**9+5**18

    periods = list(R.values())+[C[p][1:] for p in S]+[(10,1),(406,203)]
    P,Q = (lcm(*axis) for axis in zip(*periods))
    assert P*32 == W.P and Q*64 == W.N
    D = (5,7,8)
    f,rho = q5(10,0)
    den,cols = G.profiles(PH0,D)
    delta,H = cols[42]
    cap = F(max(G.dot(g,f) for g in H),den*3125)
    assert score(ledgers((D,))[D])(2675,delta,cap,rho,True) == 159624310
    print("PASS: same positive periodic margin, opposite activated outcomes")

if __name__ == "__main__":
    separator()
    height()
