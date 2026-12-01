"""Check the joint law, finite-cell error, and determinant shape."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod

def bad(r,h,p):
    return 0<(r-h)%(p*p) and (r-h)%p==0

def local(s,t,p):
    classes={r for r in range(p*p) if bad(r,s,p) or bad(r,t,p)}
    return classes

tested=0
for p in (3,7,11,19,23):
    g=Fraction(p-1,p*p)
    for gap in range(p*p):
        count=len(local(9,9+gap,p))
        wanted=p-1 if gap==0 else p if gap%p==0 else 2*(p-1)
        assert count==wanted
        assert (1-Fraction(count,p*p))/(1-g)**2<=1+(g/(1-g) if gap%p==0 else 0)
        tested+=1
    for delta in (1,p+1):
        removed=0
        for x,y in product(range(p*p),repeat=2):
            removed+=bad(x*x+y*y,delta,p)
        assert Fraction(removed,p**4)==Fraction(p*p-1,p**3)
print("joint gap factors and singleton anchor norm law",tested)

P=(11,19)
Q=72*49
N=137
cells=[25+i*72 for i in (0,5,9,38)]
for b in cells:
    for s,t in ((8,14),(28,14),(28,126),(28,28),(15,15+11*19)):
        n=[b+Q*i for i in range(35,35+N)]
        all_subsets=[R for k in range(3) for R in combinations(P,k)]
        terms=[]
        for R in all_subsets:
            v=sum(all(bad(j,s,p) or bad(j,t,p) for p in R) for j in n)
            rho=prod(len(local(s,t,p)) for p in R)
            d=prod(R)
            # Reduced progression mod d^2 runs through all residue classes.
            assert gcd(Q,d)==1
            assert abs(v-Fraction(N*rho,d*d))<=rho
            terms.append(v)
        true_count=sum(all(not(bad(j,s,p) or bad(j,t,p)) for p in P) for j in n)
        assert terms[0]-sum(terms[1:3])<=true_count<=terms[0]
        assert true_count==terms[0]-sum(terms[1:3])+terms[3]
print("physical-cell CRT discrepancy and opposite Bonferroni bounds",4*5)

def tower_bound(w):
    a,h=1,2
    while 2**a<=w:
        a=2**a
        h+=1
    return h

for w in range(2,8):
    grid=[(i,j,3**i,5**j) for i,j in product(range(w),repeat=2)]
    lines=defaultdict(set)
    for (i,j,x,y),(a,b,u,v) in combinations(grid,2):
        if i==a or j==b: continue
        nx,ny=y-v,u-x
        k=gcd(nx,ny)
        nx,ny=nx//k,ny//k
        if nx<0: nx,ny=-nx,-ny
        line=(nx,ny,nx*x+ny*y)
        lines[line].update(((i,j),(a,b)))
    for pts in lines.values():
        assert len(pts)<=tower_bound(w)
        if len(pts)>2:
            order=sorted(pts)
            gaps=[(u-x,v-y) for (x,y),(u,v) in zip(order,order[1:])]
            assert all(a>0 and b>0 for a,b in gaps)
            for (a,b),(u,v) in zip(gaps,gaps[1:]):
                assert u>=4*5**(b-1) and v>=2*3**(a-1)
    cutoff=3*15**(w-1)
    # Test several actual large-prime phases; histogram avoids a scan of all p.
    p=next(q for q in range(cutoff+(3-cutoff)%4,cutoff+1000,4)
           if q>cutoff and all(q%d for d in range(2,isqrt(q)+1)))
    for a,b in ((0,0),(1,5),(7,10)):
        rows=defaultdict(list)
        for i,j,x,y in grid:
            rows[(3**a*x+5**b*y)%p].append((i,j,x,y))
        for points in rows.values():
            assert len(points)<=tower_bound(w)
            assert len({x for _,_,x,_ in points})==len({y for _,_,_,y in points})==len(points)
            for (_,_,x,y),(_,_,u,v),(_,_,s,t) in combinations(points,3):
                assert (u-x)*(t-y)==(s-x)*(v-y)
print("exhausted integer-line and sampled large-prime hit shapes for widths 2--7")
