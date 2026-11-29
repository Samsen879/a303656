from collections import defaultdict
from math import gcd, isqrt, prod

from separator76_inline import GUARDS as ANCHORS, TARGETS
from window77 import GUARDS, D, panel, frozen, valuation

N = 18333397067738918378370112
UV = (1798895832618,738549675216)
OWNERS = ((5,151),(7,71),(8,43),(14,23),(16,31),(17,67),(23,79),(25,23))

def R(x,y):
    return N-3**(1+2*x)-5**(18*y)

def label(x,y,m):
    return (pow(3,1+2*x,m)+pow(5,18*y,m))%m

def products(F):
    out = defaultdict(lambda:1)
    for x,y,w,r in F:
        assert w>=0 and r>0
        out[y] *= r
    return dict(out)

def caps(F,p,m,by_y,targets=None):
    e = 1 if m==p else 2
    assert m==p**e
    budget = {y:valuation(v,p)//e for y,v in by_y.items()}
    M = defaultdict(lambda:defaultdict(lambda:[0,0]))
    for x,y,w,r in F:
        t = label(x,y,m)
        if targets is None or t in targets:
            z = M[t][y]
            z[0] += 1
            z[1] += w
    one = defaultdict(int)
    common = 0
    for fibers in M.values():
        for y,(c,w) in fibers.items():
            if c<=budget[y]:
                one[y] = max(one[y],w)
        if all(c<=budget[y] for y,(c,w) in fibers.items()):
            common = max(common,sum(w for c,w in fibers.values()))
    return sum(one.values()),common

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def packed(rows,F):
    residual = {p:m for p,(m,_,_) in rows.items() if p not in GUARDS}
    by_y = products(F)
    g = gcd(prod(by_y.values()),prod(residual))
    ledger = {p:caps(F,p,m,by_y) for p,m in residual.items() if g%p==0}
    total = sum(w for x,y,w,r in F)
    bound = tuple(max(0,total-sum(t[i] for t in ledger.values()))
                  for i in (0,1))
    return ledger,bound

def main():
    rows = panel()
    assert all(p==5 or pow(5,18*b,m)==1 for p,(m,a,b) in rows.items())
    assert tuple(N%m for m in ANCHORS)==TARGETS and N%133==130
    assert N==14556362089138031359186637+433*8722944523327683647075
    assert 3**51+5**36<N<=3**53+5**18 and N<5**54
    assert tuple(x for x,_ in OWNERS)==tuple(x for x in range(26) if x%9 in D)
    for x,p in OWNERS:
        assert p in rows and p%4==3 and prime(p) and valuation(R(x,1),p)==1

    selected = ((14,1,1),(25,1,1),(5,2,3),(25,2,2))
    F = [(x,y,w,R(x,y)) for x,y,w in selected]
    for x,y,w,r in F:
        assert x in frozen(x,x,N,y,rows,D,GUARDS)
    ledger,bounds = packed(rows,F)
    assert ledger=={23:(2,2),307:(1,1),5167:(4,3)} and bounds==(0,1)
    assert rows[5167]==(5167,369,1)
    assert tuple(valuation(v,5167) for v in products(F).values())==(1,1)
    assert len({label(x,y,5167) for x,y in ((14,1),(5,2),(25,1))})==3
    assert label(25,1,5167)==label(25,2,5167)==N%5167
    assert R(14,1)%23==R(25,1)%23==R(25,2)%5167==0
    assert all(R(5,2)%m for m,_,_ in rows.values())
    assert 18859 not in rows and 18859%4==3 and prime(18859)
    assert valuation(R(5,2),18859)==1
    u,v = UV
    assert R(7,2)==u*u+v*v and all(R(7,2)%m for m,_,_ in rows.values())

    cells = defaultdict(list)
    for y in (1,2):
        live = sorted(frozen(0,25,N,y,rows,D,GUARDS))
        assert len(live)==(5 if y==1 else 6)
        for x in live:
            cells[x%9].append((x,y,2**(25-x),R(x,y)))
    total = tuple(map(sum,zip(*(packed(rows,C)[1] for C in cells.values()))))
    assert total==(1050624,1050624) and total[1]>2**20-1

    J = [(5,y,1,R(5,y)) for y in (1,2)]
    for x,y,_,r in J:
        assert x in frozen(x,x,N,y,rows,D,tuple(p for p in GUARDS if p!=151))
    assert R(5,1)%151==0 and R(5,2)%151==4
    assert valuation(prod(r for *_,r in J),151)==1
    assert caps(J,151,151,products(J))==(1,1)

    K = [(7,y,1,R(7,y)) for y in (1,2)]
    for x,y,_,r in K:
        assert x in frozen(x,x,N,y,rows,D,GUARDS)
        assert valuation(r,5)==1
    value = prod(r for *_,r in K)
    assert gcd(value,25)==25 and valuation(value,5)//2==1
    assert len({label(x,y,25) for x,y,_,r in K})==1
    assert caps(K,5,25,products(K))==(0,0)

    print("PASS: sparse bounds",bounds,"full bounds",total)
    print("First panel (x,y)=(5,2); first true norm (x,y)=(7,2)",UV)

if __name__ == "__main__":
    main()
