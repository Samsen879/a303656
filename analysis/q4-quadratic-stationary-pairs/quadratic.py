from itertools import product
from math import comb, prod

p = 1009
A = (0,1,681,545,869,391,607,689,126,884,900,981,991,686,169,759,557,911)
G = {(u+439*v)%p:(u,v) for u,v in product(range(-4,5,2),repeat=2)}
assert len(G)==25 and 439**2%p==2 and pow(11,504,p)==p-1
S = {
 1: [(0,260,230,761),(1,747,108,294),(2,2,311,446),
     (3,751,262,152),(4,876,304,131),(12,876,459,544),
     (13,2,158,367),(15,264,157,48),(17,129,30,453)],
 -1: [(0,266,93,277),(1,878,202,662),(2,880,446,698),
      (3,876,220,351),(13,880,445,593),(15,878,24,695),
      (17,743,56,442)]}

def sm(n,x):
    return n*x[0]%p,n*x[1]%p
def norm(x):
    return (x[0]**2-11*x[1]**2)%p
def mul(x,y):
    a,b=x
    c,d=y
    return (a*c+11*b*d)%p,(a*d+b*c)%p
def inv(x):
    return sm(pow(norm(x),-1,p),(x[0],-x[1]))
def total(xs):
    return tuple(sum(v)%p for v in zip(*xs))

for d in (1,11):
    for sign, rows in S.items():
        w = sign*16*303*d%p
        beta = 303*pow(w,-1,p)%p
        phase, slope, curv, gs = [],[],[],[0]*18
        for i,g,a,b in rows:
            X, r = (d*(1+A[i])%p,d),(a,b)
            assert mul(r,r)==sm(beta,X) and g in G
            gs[i] = g
            phase.append(sm(g,r))
            slope.append(mul(phase[-1],inv(X)))
            curv.append(mul(slope[-1],inv(X)))
        assert sm(2,total(phase))==(p-1,0) and total(slope)==(0,0)
        assert total(curv)==sm(pow(d,-2,p),
                              (98,288) if sign==1 else (876,597))
        assert gs[5]==0 and norm(sm(beta,(392*d%p,d)))==76
        assert pow(76,504,p)==p-1
        M = prod(comb(4,(4+u)//2)*comb(4,(4+v)//2)
                 for u,v in (G[g] for g in gs))
        print(w,M//2)
