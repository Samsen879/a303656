from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X,J,B,Z = 2**18,432,220,2**15
p,q,ell = 127,2467,11
m = p*q
assert X<m<=2*X and ell*q<=Z<m

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

norm = bytearray(2*X+1)
for a in range(isqrt(2*X)+1):
    for b in range(a,isqrt(2*X-a*a)+1):
        norm[a*a+b*b] = 1
primitive = norm[:]
for r in range(3,isqrt(2*X)+1,4):
    if prime(r):
        primitive[r*r::r*r] = b"\0"*(2*X//(r*r))

cells = {b:list(range(b+J*((X-b)//J+1),2*X+1,J)) for b in (4,B)}
N = len(cells[B])
for A,D,ij,uv in [(3,5,(1,1),(9,5)),(7,13,(1,0),(3,4))]:
    s,t = [A**i+D**j for i,j in (ij,uv)]
    h = (t-s)//4
    assert t<X and (B-s)%16==(B-t)%16==4
    assert all(prime(r) and r%4==3 and gcd(r,J*h)==1 for r in (p,q,ell))
    bo = [sum(f[n-s]*f[n-t] for n in cells[b])
          for b in (4,B) for f in (norm,primitive)]
    assert bo[:2]==[0,0] and bo[3]>0
    assert all(not any((n-s)*(n-t)%r==0 for r in (p,q,ell))
               for n in cells[B] if primitive[n-s]*primitive[n-t])
    print("Boolean",A,D,s,t,len(cells[4]),N,bo)

    good = [r for r in range(7,Z+1,4) if prime(r) and gcd(r,J*h)==1]
    def opts(i,v,w):
        yield v,w
        for j in range(i,len(good)):
            r = good[j]
            if r*v>Z:
                break
            yield from opts(j+1,r*v,w*F(2,r-2))
    g = list(opts(0,1,F(1)))
    V = sum(w for _,w in g)

    for aux in ((),(ell,)):
        fs = (p,q)+aux
        Q = prod(fs)
        ds = [prod(r for r,b in zip(fs,row) if b)
              for row in product((0,1),repeat=len(fs))]
        lam = {d:prod(F(-r,r-2) for r in fs if d%r==0)
                *sum(w for v,w in g if v<=Z//d and gcd(v,d)==1)/V
               for d in ds if d<=Z}
        W = sum(lam[d]*lam[e] for d,e in product(lam,repeat=2)
                if lcm(d,e)==Q)
        hits = {}
        for row in product((0,1),repeat=len(fs)):
            a,P = B,J
            for r,b in zip(fs,row):
                a += P*((((s,t)[b]-a)*pow(P,-1,r))%r)
                P *= r
            literal = [n for n in cells[B]
                       if all((n-(s,t)[b])%r==0 for r,b in zip(fs,row))]
            assert len(literal)==(2*X-a)//P-(X-a)//P
            if literal:
                hits[row] = literal
        assert hits==({(1,0):[345388]} if not aux else {})
        assert W!=0 and (W>0)==(not aux)
        pure = -F(2*(1<<len(aux))*N,Q)*W
        total = (sum(map(len,hits.values()))-F((1<<len(fs))*N,Q))*W
        print("weights",prod(aux),*(v*10**9//1 for v in (W,pure,total)),hits)

