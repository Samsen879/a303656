"""Here: python3 -I -B -S code/histcheck.py"""
from collections import Counter,defaultdict
from math import gcd,lcm,prod
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import fk,invI,fac,ds
count=Counter()
def support(G):
    coords=[(0,0)]
    B=1
    for l,v in sorted(fac(G).items()):
        e=l**v
        # At every node delete exactly floor(e^2/4) children; their
        # positions depend on both past residues. Here all l <= 31.
        assert l<=31
        fresh=[]
        for a,b in coords:
            for i in range(e):
                for j in range(e):
                    x=a+i*B;y=b+j*B
                    w=(x%e+e*(y%e)+2*a+7*b+a*b+1)%(e*e)
                    if w>=e*e//4:fresh.append((x,y))
        assert len(fresh)==len(coords)*(e*e-e*e//4)
        coords=fresh;B*=e
    assert B==G
    return coords
def test(G):
    nodes=support(G)
    byq=defaultdict(list)
    for p in fk.inert_primes(101,16000):
        h,g=fk.periods(p)
        D=lcm(h,g);n=gcd(h,g);k=D//n
        q=fk.top_prime(p)
        if q<11 or 2*D+1!=p or k>31:continue
        r=D
        while r%q==0:r//=q
        if G%r:continue
        count['labels']+=1
        if k>1:count['unequal']+=1
        target=1+p%11
        sign=(1,0)
        x=pow(3,sign[0],p);y=pow(5,sign[1],p)
        pos={}
        for j in range(g):
            pos[(target-y)%p]=j;y=y*25%p
        hits=[]
        for i in range(h):
            if x in pos:hits.append((i,pos[x]))
            x=x*9%p
        E=len(hits);b=F(E,n)
        V={};choices=[];fct=fac(r)
        for d in ds(r):
            a=gcd(h,d);c=gcd(g,d);v=gcd(d,n)
            grid=Counter((i%a,j%c) for i,j in hits)
            point=F(a*c*max(grid.values(),default=0),n)
            assert max(point-F(1,2),0)**2<=F(p*d**4,n*n)
            assert a*c==v*d
            V[d]=F(v*sum(t*t for t in grid.values()),n*n)-b*b/d
            f=D//(d*q);m=gcd(k,q*f)
            assert F(v,n)==F(m,q*f)
            large=prod(t**i for t,i in fac(f).items() if t>31)
            assert m<=min(31,f//large)
            # Use b and p/D themselves in place of the large-D constants.
            assert 0<=V[d]<=b*F(m,q*f)+min(F(31,d),F(p*31*m,D*q*f))
            count['projections']+=1
            if d==r:
                arr=[grid[i%a,j%c] for i,j in nodes]
                factor=F(a*c,n)
            cutoff=max(fac(d),default=1)
            if prod(l**v for l,v in fct.items() if l<=cutoff)==d:
                choices.append((cutoff,point*invI(d)/invI(r)))
        byq[q].append((p,r,arr,factor,b,V,choices))
    for group in byq.values():
        for j,(p,r,x,c,b,V,U) in enumerate(group):
            for t,s,y,e,z,W,T in group[:j+1]:
                d=gcd(r,s)
                value=c*e*F(sum(u*v for u,v in zip(x,y)),len(nodes))
                count['self' if p==t else 'pair']+=1
                # Test every possible pair of cutoffs, not only minimizers.
                for i,cost in U:
                    for h,fee in T:
                        if max(fac(d),default=1)>max(h,i):
                            assert max(0,value*invI(lcm(r,s))-b*z)**2<=d*d*V[d]*W[d]
                            count['late']+=1
                        else:
                            assert value<=cost*fee
                            count['early']+=1
                            if i!=h and d>1:count['mixed']+=1
    print('G, live atoms',G,len(nodes))
for G in (105,315):test(G)
assert all(count[s]>0 for s in ('pair','self','mixed','late','unequal'))
print(dict(sorted(count.items())),'PASS')
