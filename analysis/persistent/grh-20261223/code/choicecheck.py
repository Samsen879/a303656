"""Here: python3 -I -B -S code/choicecheck.py | cmp - code/receipts/choicecheck.txt"""
from math import gcd,lcm,isqrt
from itertools import product
from collections import defaultdict,Counter
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from unioncheck import fk,I,J,divs
from linechoice import direction

def sample(p,q,c,stats):
    M=p//2;h,g=fk.periods(p);D=lcm(h,g);n=gcd(h,g);r=D
    while r%q==0:r//=q
    if r>45:return
    stats['tags']+=1
    c1,c2=c
    left=[3**c1*pow(9,i,p)%p for i in range(h)]
    right={5**c2*pow(25,j,p)%p:j for j in range(g)}
    zero=pow(3**c1*5**c2,M,p)==p-1
    for z in [0,1,left[0]+5**c2]:
        hits=[(i,right[(z-x)%p]) for i,x in enumerate(left) if (z-x)%p in right]
        if not z:
            assert len(hits)==zero*n
            if not zero:continue
        stats['panels']+=1
        # Use exact first moment on these small rows, with a rational L2 majorant.
        m=F(len(hits),n);b={};d={};line={};ident={};f={}
        for e in divs(r):
            H=gcd(e,h);G=gcd(e,g)
            assert H*G==e*gcd(n,e)
            T=D//e//max(h//H,g//G)
            tab=Counter((i%H,j%G) for i,j in hits)
            f[e]=[tab[i%H,j%G]*H*G for i,j in product(range(e),repeat=2)]
            assert max(f[e])<=n*e*T and sum(f[e])==m*n*e**2
            if not z:
                # Brute force comparison on every point, including non-units.
                line[e]=tuple(pow(9,i*(D//e),p)==pow(25,j*(D//e),p)
                        for i,j in product(range(e),repeat=2))
                assert sum(line[e])==e
                assert f[e]==[e*n*line[e][(2*i+c1)%e*e+(2*j+c2)%e]
                              for i,j in product(range(e),repeat=2)]
                ident[e]=tuple(direction(p,D,s**min(2,a),stats) for s,a in sorted(fk.factorize(e).items()))
                b[e]=d[e]=F(1)
            else:
                x=(m*T*2**32)
                b[e]=F(isqrt(int(x))+1,1<<16)
                d[e]=min(b[e],m)
            assert sum(w*w for w in f[e])<=n*n*e**3*b[e]**2
            stats['projections']+=1
        yield (z,r,n,m,f,b,d,line,ident,D)

def k(pt,qt,u,coarse=False):
    z,r,n,m,f,b,d,L,H,D=pt
    w,s,N,M,g,B,A,T,J0,D1=qt
    if not (z or w):
        return F(H[u]==J0[u] if coarse else L[u]==T[u])
    if not z:return A[u]
    if not w:return d[u]
    return b[u]*B[u]

def check():
    stats=Counter();case=Counter()
    for c in product([0,1],repeat=2):
        rows=defaultdict(list)
        for p in fk.primes_upto(3100):
            if p>=43 and p%4==3:
                q=fk.top_prime(p)
                if q<=13:rows[q].extend(sample(p,q,c,stats))
        for q,tags in rows.items():
            for pt in tags:
                z,r,n,m,f,b,d,L,H,D=pt
                sums=defaultdict(F)
                for qt in tags:
                    w,s,N,M,g,B,A,T,J0,D1=qt
                    e=gcd(r,s)
                    case[int(z!=0)+int(w!=0)]+=1
                    lhs=F(sum(x*y for x,y in zip(f[e],g[e])),e**2*n*N)/I(e)
                    exact=coarse=0
                    for u in divs(e):
                        a=k(pt,qt,u);t=k(pt,qt,u,True)
                        if not (z or w):
                            if u%27:assert a==t
                            else:assert t==k(pt,qt,u//3)
                            stats['mismatches']+=a==0
                        assert a<=t and all(k(pt,qt,v,True)>=t for v in divs(u))
                        exact+=J(u)*a;coarse+=J(u)*t
                        sums[u]+=I(s)*q*u*t/(I(u)*D1)
                    assert lhs<=exact<=coarse
                full=clipped=0
                for u in divs(r):
                    a=J(u)*I(u)/u
                    full+=a*sums[u];clipped+=a*min(q*m,sums[u])
                    stats['clipped']+=sums[u]>q*m
                assert min(q*m,full)<=clipped<=full
    assert min(case.values())>0 and stats['mismatches'] and stats['clipped']
    print('points/ordered pairs by nonzero count',*sorted(stats.items()),*sorted(case.items()),'PASS')
if __name__=='__main__':check()
