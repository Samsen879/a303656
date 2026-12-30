"""Here after bash code/radialrows.sh 1024 1025 3 1:
python3 -I -B -S code/markedcap.py | cmp - code/receipts/markedcap.txt"""
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
from collections import Counter,defaultdict
from functools import cache
from pathlib import Path
from math import prod,ceil,gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radiallevels import fk,ds,fac,invI,read,active,price,local
K=9
def one(t=1,i=0):
    y=[F()]*(K+1)
    y[min(i,K)]=F(t)
    return y
def plus(x,y,m=1):
    return [u+v*m for u,v in zip(x,y)]
def times(x,y):
    v=one(0)
    for i,a in enumerate(x):
        if not a:continue
        for j,b in enumerate(y):
            if b:v[min(i+j,K)]+=a*b
    return v
def cum(x):
    t=F()
    for v in x:
        t+=v
        yield t
def phi(x):return x*x-max(x-1,0)**2
def fee(a,b):
    return b-max(b-a,0)**2/b if b else F()
def local_law(p,h,d):
    # Marginalize by the total number of tries H and then by the successful
    # initial run of additional trials. Saturation at max(h,K) preserves both.
    A=invI(p);a=F(1,p*A)
    out=[one(0)for _ in range(h+1)]
    for j in range(max(h,K)+1):
        t=a**j*(1-a if j<max(h,K) else 1)
        if not j or not h:
            out[0][min(K,j*d)]+=t
            continue
        for m in range(1,min(h,j)+1):
            out[m][min(K,j*d)]+=t*A**(m-1)*(1-A if m<min(h,j) else 1)
    assert sum(map(sum,out))==1
    assert all(sum(map(sum,out[i:]))==F(1,A*p**i)for i in range(1,h+1))
    return out
@cache
def factor(p,h,d):
    if h==1 or not d:return one()
    r=F(1,p*invI(p))
    a=[(1-r)*r**j for j in range(K)]+[r**K]
    if h>=2:
        b=one(F(p,p-1))
        b[d if d<K else K]=-F(1,p-1)
        return times([sum(a[i]for i in range(K+1)if min(K,i*d)==j)for j in range(K+1)],b)
    return [sum(a[i]for i in range(K+1)if min(K,i*d)==j)for j in range(K+1)]
def formula(weights,pr,fast=False):
    rows=defaultdict(lambda:one(0))
    def count(u):return sum(pr[p]*h for p,h in fac(u).items())
    for u,w in weights.items():
        for e in ds(u):
            f=u//e
            t=prod((1/invI(p)for p in fac(f)if e%p),start=F(1))
            rows[e][min(K,count(f))]+=w*t/f
    sq=one(0);simple=one(0)
    common=one()
    for p,d in pr.items():common=times(common,factor(p,0,d))
    for e,v in rows.items():
        Pe=one()
        if fast:
            w=F(1)
            for p,h in fac(e).items():
                d=pr[p]
                r=F(1,p)if h>1 else F(1,p*invI(p))
                w*=(1-r)*p**h*invI(p)
                if not d:continue
                Pe=times(Pe,plus(one(1/(1-r)),one(-r/(1-r),d)))
        else:
            for p,d in pr.items():
                P=factor(p,fac(e).get(p,0),d)
                assert min(P)>=0 and sum(P)==1
                Pe=times(Pe,P)
            w=price(e)
        if e==1:first=times(common,v)
        t=times(one(w/(e*invI(e))**2,count(e)),times(v,v))
        simple=plus(simple,t)
        sq=plus(sq,times(Pe,t))
    if fast:sq=times(common,sq)
    assert min(sq)>=0 and all(x<=y for x,y in zip(cum(sq),cum(simple))) and sum(sq)==sum(simple)
    return first,sq,simple
def small():
    pows={3:3,5:2,7:2,37:2}
    labels=[u for u in ds(prod(l**b for l,b in pows.items()))if u%13 not in (1,3)]
    weights={u:F((u*17+37)%21+1,101)for u in labels}
    for j,marks in enumerate([(0,0,0,0),(1,1,1,1),(0,1,1,1),(1,2,3,4)]):
        pr=dict(zip(pows,marks))
        a,b,s=formula(weights,pr)
        assert (a,b,s)==formula(weights,pr,True)
        x=one(0);y=one(0);z=one(0)
        states={1:one()}
        for p,h in pows.items():
            v=local_law(p,h,pr[p])
            states={n*p**r:times(u,w)for n,u in states.items()for r,w in enumerate(v)}
        for n,u in states.items():
            t=sum((w for k,w in weights.items()if n%k==0),start=F())
            x=plus(x,u,t);y=plus(y,u,t*t);z=plus(z,u,phi(t))
        assert (x,y)==(a,b)
        assert all(z[i]<=fee(a[i],b[i])<=min(2*a[i],b[i])for i in range(K+1))
        f=sum(map(fee,a,b))
        h=min(sum(s[:k])+2*sum(a[k:]) for k in range(K+2))
        assert sum(z)<=f<=h<=sum(b)
        if j:assert f<fee(sum(a),sum(b))
        print('model',j,len(states),len(labels),*(ceil(v*10**18)for v in (sum(a),sum(b),h,f,sum(z))))
def aligned(rows):
    z=F()
    for (a,w),(b,y)in combinations_with_replacement(rows,2):
        t=gcd(a,b)
        z+=w*y*invI(t)*t/(a*b*invI(a)*invI(b))*(1 if (a,w)==(b,y) else 2)
    return z
def real():
    header,labels,_,_=read('.work/radialrows_1024_1025_3_1.csv')
    assert header==[1024,1025,3]
    for q in (101,127,211,241):
        for s in [1,2,3]:
            t=[];e=[]
            for p,h,g,sign in labels[q]:
                M,D,r=local(p,h,g,q)
                if not active(s,M):continue
                u=M//q**fac(M)[q]
                if len(t)<8 or u!=r:
                    t.append((r,F(r,M)));e.append((u,F(u,M)))
                if len(t)==16:break
            assert len(set(t))==len(t)==len(set(e))
            pr={p:int(p>=7)for p in fk.primes_upto(q-1)[1:]}
            a,b,c=formula(dict(e),pr,True)
            assert sum(a)==sum(w/(u*invI(u))for u,w in e)
            assert aligned(t)<=aligned(e)==sum(b)
            print('sample',q,s,len(e),sum(v!=w for v,w in zip(t,e)),*(ceil(v*10**24)for v in(aligned(t),sum(b))))
def action():
    # Evaluate the two-point convex replacement in (3390) against a monotone score.
    r=0
    for t in ([1,1],[1,2],[2,1],[3,2]):
        P=local_law(3,t[0],1);Q=local_law(5,t[1],1)
        vals={3**i*5**j:sum(x)*sum(y) for i,x in enumerate(P)for j,y in enumerate(Q)}
        n=3**t[0]*5**t[1]
        for u in ds(n):
            for v in ds(u):
                for c in (F(1,3),F(1,25),F(1,101)):
                    for k in ds(n):
                        def total(d,w):
                            return sum(p*phi(F(10,11)*int(z%k==0)+w*int(z%d==0))for z,p in vals.items())
                        assert total(v,c*v/u)<=total(u,c)
                        r+=1
    print('convex lift comparisons',r)
if __name__=='__main__':
    small();action();real()
    print('PASS')
