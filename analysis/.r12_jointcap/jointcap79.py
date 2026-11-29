from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, prod

from multiy78 import N, UV, label, R
from window77 import D, GUARDS, frozen, panel, valuation

N2 = 33945773551385864237598512
F1 = ((14,1),(25,1),(5,2),(25,2))
F2 = ((14,1),(25,1),(14,2),(25,2),(26,2))

def points(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit

def mass(mask,w):
    return sum(w[i] for i in points(mask))

def remainder(n,x,y):
    return n-3**(1+2*x)-5**(18*y)

def legal_labels(n,F,p,m):
    e = 1 if m==p else 2
    assert m==p**e and len(set(F))==len(F)
    V = defaultdict(lambda:1)
    H = defaultdict(int)
    for i,(x,y) in enumerate(F):
        r = remainder(n,x,y)
        assert r>0
        V[y] *= r
        H[label(x,y,m)] |= 1<<i
    K = {y:valuation(v,p)//e for y,v in V.items()}
    A = {None:0}
    for t,mask in H.items():
        c = Counter(F[i][1] for i in points(mask))
        if all(k<=K[y] for y,k in c.items()):
            A[t] = mask
    actual = sum(1<<i for i,(x,y) in enumerate(F) if remainder(n,x,y)%m==0)
    assert actual==A.get(n%m,0)
    return K,A

def dual(w,rows,d):
    assert len(w)==len(d) and all(0<=t<=v for t,v in zip(d,w))
    scaled = tuple(x-y for x,y in zip(w,d))
    caps = tuple(max(mass(mask,scaled) for mask in row.values()) for row in rows)
    return sum(d)+sum(caps),caps

def pair_exact(A,B,w):
    owner = {}
    for j,mask in B.items():
        for i in points(mask):
            assert i not in owner
            owner[i] = j
    values = {j:mass(mask,w) for j,mask in B.items()}
    order = sorted(B,key=values.get,reverse=True)
    best = 0
    for mask in A.values():
        overlap = defaultdict(int)
        for i in points(mask):
            if i in owner:
                overlap[owner[i]] += w[i]
        disjoint = next((values[j] for j in order if j not in overlap),0)
        tail = max([disjoint]+[values[j]-v for j,v in overlap.items()])
        best = max(best,mass(mask,w)+tail)
    return best

def fractional(w,M,a):
    cover = [Q(0)]*len(w)
    for row,mix in zip(M,a,strict=True):
        assert sum(mix.values())==1 and min(mix.values())>=0
        for lab,v in mix.items():
            for i in points(row[lab]):
                cover[i] += v
    z = tuple(min(1,v) for v in cover)
    return sum(t*v for t,v in zip(w,z)),z

def guard(n,F,rows):
    assert n%133==130 and (n%25,n%841)==(12,592)
    for x,y in F:
        assert remainder(n,x,y)>0 and x in frozen(x,x,n,y,rows,D,GUARDS)

def main():
    rows = panel()
    guard(N,F1,rows)
    residual = set(rows)-set(GUARDS)
    g = gcd(prod(remainder(N,x,y) for x,y in F1),prod(residual))
    assert {p for p in residual if g%p==0}=={23,307,5167}

    data = [legal_labels(N,F1,p,rows[p][0]) for p in (23,307,5167)]
    assert [k for k,_ in data]==[{1:2,2:0},{1:1,2:0},{1:1,2:1}]
    A,B,C = (a for _,a in data)
    assert A=={None:0,8:3}
    assert B=={None:0,57:1,80:2}
    assert C=={None:0,413:1,4577:10,1470:4}
    w = (1,1,1,1)
    M = (A,B,C)
    individual = [max(mass(t,w) for t in m.values()) for m in M]
    pair = {(i,j):pair_exact(M[i],M[j],w) for i,j in combinations(range(3),2)}
    assert individual==[2,1,2] and tuple(pair.values())==(2,3,3)
    assert all(pair[i,j]==max(mass(a|b,w)
               for a,b in product(M[i].values(),M[j].values())) for i,j in pair)
    assert [pair[i,j]+individual[3-i-j] for i,j in pair]==[4,4,5]
    assert B[57]&C[4577]==0
    assert dual(w,M,(1,1,0,0))==(3,(0,0,1))
    assert mass(A[8]|B[80]|C[1470],w)==3
    assert mass(A[N%23]|B[N%307]|C[N%5167],w)==3
    assert all(R(5,2)%m for m,_,_ in rows.values())
    assert 18859%4==3 and valuation(R(5,2),18859)==1
    assert all(18859%d for d in range(2,isqrt(18859)+1))
    u,v = UV
    assert R(7,2)==u*u+v*v
    print("Original caps",individual,"pair-plus-single",[4,4,5],"joint cap 3")

    guard(N2,F2,rows)
    assert 3**53+5**36<N2<5**54
    P,U = legal_labels(N2,F2,23,23)
    Q0,V = legal_labels(N2,F2,5167,5167)
    assert P=={1:2,2:2} and Q0=={1:1,2:1}
    assert U=={None:0,8:19,15:12} and V=={None:0,413:5,4577:10,5016:16}
    assert valuation(remainder(N2,26,2),23)==2
    assert rows[53][0]==2809 and valuation(remainder(N2,26,2),53)==1
    assert legal_labels(N2,F2,53,2809)==({1:0,2:0},{None:0})
    assert legal_labels(N2,F2,53,53)[1][N2%53]==16

    w = (2,2,2,2,1)
    T = (U,V)
    assert pair_exact(U,V,w)==mass(U[8]|V[413],w)==7
    assert max(mass(a|b,w) for a,b in product(U.values(),V.values()))==7
    assert dual(w,T,(Q(1,2),Q(1,2),0,0,0))==(Q(17,2),(4,Q(7,2)))
    mix = ({8:Q(1,2),15:Q(1,2)}, {413:Q(1,2),4577:Q(1,2)})
    assert fractional(w,T,mix)==(Q(17,2),(1,1,1,1,Q(1,2)))
    owner = (23,5167,79,5167,23)
    assert all(remainder(N2,x,y)%rows[p][0]==0 for (x,y),p in zip(F2,owner))
    print("PASS: integer cap 7, exact LP 17/2, square-row cap 0")

if __name__=="__main__":
    main()
