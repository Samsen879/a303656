"""Here after bash code/radialrows.sh 1024 1025 3 1:
python3 -I -B -S code/radialleadreal.py | cmp - code/receipts/radialleadreal.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from math import gcd,prod,ceil,lcm
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radiallead import fk,ds,price,fac,psi,lead,invI,coefficient,ray,hi
from radiallevels import sample,DEN,read,local
@cache
def prefix(m,c,k):
    # Sum j(e) on e|m whose leading one or two primes divide c.
    a=F();b=F()
    for l,h in sorted(fac(m).items()):
        z=l**h*invI(l)-1
        if k==31 and l<=31:a+=z*(1+b)
        elif c%l==0:a+=z*(1+b)
        if k==2:
            if c%l==0:b+=z*(prod((r**j*invI(r)for r,j in fac(m).items() if r<l),start=F(1)))
        else:b+=z*(1+b)
    return a
@cache
def parts(m):
    t=F(1);out=[]
    for l,h in sorted(fac(m).items()):
        a=l**h*invI(l)
        out.append((l,(a-1)*t))
        t*=a
    return out
def identities():
    n=0
    for m in range(1,2600,2):
        for c in ds(m):
            for k in [1,2,31]:
                s=F()
                for e in ds(m)[1:]:
                    P=sorted(fac(e),reverse=True)
                    v=prod(P[:k]) if k!=31 else P[0] if P[0]>31 else 1
                    if c%v==0:s+=price(e)
                assert s==prefix(m,c,k),(m,c,k,s,prefix(m,c,k))
                n+=1
    print('exact prefix comparisons',n)
def run():
    identities()
    head,rows,_,_=read('.work/radialrows_1024_1025_3_1.csv')
    assert head==[1024,1025,3]
    stats=Counter();a=defaultdict(Counter);n=defaultdict(Counter)
    def push(par,diag,key,x):
        v=x.numerator//x.denominator
        for s in par:a[s,diag][key]+=v;n[s,diag][key]+=1
    for q in (101,127,211,241):
        P={}
        for p,h,g,s in rows[q]:
            M,D,r=local(p,h,g,q);u=M
            while u%q==0:u//=q
            assert u not in P
            bad=1
            for l in fac(u):
                x,y=ray(l,p)
                assert (x==y==1)==(M//D%l==0)
                if x==y==1:bad*=l
                stats['prime tests']+=1;stats['zero']+=int(x==y==1)
            P[u]=r,bad
        for diag,par,u,j,m,z,c,W in sample(q,rows[q],stats,False):
            r,b=P[u];t,f=P[j]
            assert z==gcd(r,t)
            if m==1:continue
            weight=W*invI(u)*invI(j)/(invI(r)*invI(t))
            v=c*invI(c)-1
            push(par,diag,'contact',weight*v)
            for k in (1,2,31):
                h=prefix(z,c,k)
                assert v<=h
                raw=lead(z)[{1:1,2:2,31:3}[k]]
                push(par,diag,f'true{k}',weight*h)
                push(par,diag,f'angle{k}',weight*(h-raw))
            for k,im,ir in [(1,1,4),(31,3,5)]:
                s=z0=F()
                for l,t0 in parts(m):
                    if k==31 and l<=31:continue
                    if b%l and f%l:
                        assert z%l==0
                        s+=t0*(int(c%l==0)-F(1,l+1))
                for l,t0 in parts(z):
                    if k==31 and l<=31:continue
                    if b%l==f%l==0:
                        z0+=t0*F(l,l+1)
                assert weight*z0<=W*lead(m)[ir]
                for name,val in (('mean',W*lead(m)[im]),('known',W*s),('extra',weight*z0),('bound',W*lead(m)[ir])):
                    push(par,diag,f'{name}{k}',val)
    print('counts',sorted(stats.items()))
    print('1,2,3 parity; x1e27 total floor ceiling and signed off-diagonal floor ceiling')
    for s in [1,2,3]:
        out={}
        for k in sorted(a[s,True]):
            def bounds(d):
                v=sum(a[s,h][k] for h in d)
                return F(v,DEN),F(v+sum(n[s,h][k]for h in d),DEN)
            x,y=out[k]=bounds((True,False));v,w=bounds((False,))
            assert y>=0
            print(s,k,(x*10**27).__floor__(),ceil(y*10**27),(v*10**27).__floor__(),ceil(w*10**27))
        for k in ['1','31']:
            assert out['true'+k][0]<=out['mean'+k][1]+(hi(out['known'+k][1])+hi(out['extra'+k][1]))**2
    print("real directions PASS")
if __name__=='__main__':run()
