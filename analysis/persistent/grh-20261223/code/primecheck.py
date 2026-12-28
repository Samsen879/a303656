"""Here: python3 -I -B -S code/primecheck.py | cmp - code/receipts/primecheck.txt"""
from functools import cache
from collections import Counter
from fractions import Fraction as F
from math import prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shortcheck import table,holes,constants,G,S,out
from charged import fk,floorroot
from plainpower import costs,params,up2,L,mu,Z,entries,raw
r=Path(__file__).parent/'receipts'
pr=fk.primes_upto(18000)[1:]
@cache
def frac(t):
    n=1<<(G*160+t)
    a=floorroot(n,G)
    assert a**G<=n<(a+1)**G
    return F(a,1<<160),F(a+1,1<<160)
def power(t,hi=True):
    q,b=divmod(t,G)
    return frac(b)[int(hi)]*F(2)**q
def fg(l,h):
    assert l>17*G and h>l
    a=F('.648')*(power(-l)-power(-h,False))
    err=F('1.296')*(1+F('.693148')*h/(2*G))*power(-2*l)
    return a+err,a*F(3,7)+err
@cache
def minimum(u):
    return next(i for i in range(30) if prod(pr[:i+1])>4**u)
def upper(delta,i,u):
    if i<=1:return 8*u
    g=1+(delta-1)//(i-1)
    if g>112:return min(g,8*u)
    # Find the last possible i-th prime, using a power comparison.
    a=minimum(u)-1;b=2000
    def possible(k):
        return prod(pr[k+1:k+i])**8<2**delta
    assert not possible(b) and pr[b]>=2**14 and b+i<=len(pr)
    while b-a>1:
        t=(a+b)//2
        if possible(t):a=t
        else:b=t
    if a<minimum(u):return 0
    assert possible(a) and not possible(a+1)
    return next(k for k in range(1,113) if pr[a]**8<1<<k)
def audit(j,k,u):
    assert 226<=j<320 and 0<=k<80 and 22<=u<=44
    l=j*20-1815+15*k;h=l+15
    assert 2*u*G<j*G-h
    delta=ceil(8*F(j*G-l-2*u*G,G))
    sc=F('6.02')*(F('12.1')+u+F(3*h,G))*F('.693148')*power(u*G+3*h-j*G//2)
    a=b=e=0
    for i in range(100):
        q=upper(delta,i,u)
        if q==0:break
        assert 42<=q<=8*u
        t=u-ceil(F(q,8))
        A,B,C,D,M=table()[q]
        x=A[t]-C[u];y=B[t]-D[u];m=M[u]
        if i>=2:
            for g,s,v in holes(q,i,delta,u):
                x-=s;y-=v;m-=(s+v)>>(g+1)
        assert min(x,y,m)>=0
        mul=max(2,1<<i)
        a+=mul*(x+y);b+=mul*(x+2*y)
        e+=mul*min(269*S,m*1000)
    else:raise AssertionError
    p=F(19*a,20*S)
    t=F(19*b,40*S)
    assert p>=t>0
    f,g=fg(l,h)
    w=F('.515')*power(-l)
    return ceil(F(1845500*out,693147*j)*(p*g+(t+(p-t)*w)*(f-g)+f*sc*F(e,1000*S)))
def strips():
    v={};dep={}
    for line in (r/'primecut.txt').read_text().splitlines():
        t=line.split()
        if t[0] not in ('price','depth'):continue
        j,*vals=map(int,t[1:])
        assert len(vals)==80
        a=v if t[0]=='price' else dep
        assert j not in a
        a[j]=vals
    assert v.keys()==dep.keys()==set(range(226,320))
    return v,dep
def verify():
    constants()
    v,dep=strips();dif=Counter()
    for j,xx in v.items():
        for k,x in enumerate(xx):
            c=audit(j,k,dep[j][k])
            assert 0<c<=x,(j,k,c,x)
            dif[(x-c).bit_length()]+=1
    print('verified',sum(dif.values()),sorted(dif.items()))
    for j in raw:
        totals=[sum(v[b][k] for b in range(j,320)) for k in range(80)]
        t=costs(j,*params[0])[0]
        cost,amt,extra=min((t*up2(-F(3*k,32))+F(sum(totals[:k]),out),k,F(sum(totals[:k]),out))
                           for k in range(81))
        full=cost+costs(320,*params[0])[0]
        print('J',j,'eighths',amt,'in 1e12 strips residual plus-320',ceil(extra*10**12),ceil((cost-extra)*10**12),ceil(full*10**12))
        for i,p in enumerate(params):
            pay=ceil((full+sum(costs(j,*p)[1:]))*Z)
            print('row',i,'cost',pay,'room',*(x-pay for x in entries(j)))
if __name__=='__main__':verify()
