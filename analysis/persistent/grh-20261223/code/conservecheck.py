"""Here: bash code/conserve.sh 15015 251 24 4
Here: python3 -I -B -S code/conservecheck.py | cmp - code/receipts/conservecheck.txt
"""
from pathlib import Path
from math import gcd
import sys,subprocess,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from conserve import F,D
from pairedsift import fk
def up(x,d):return (x+d-1)//d
def direct(r,p,j,c):
    raw=subprocess.check_output(['.work/conserve_15015_251_24_4',str(r),str(p),str(j),str(c),'detail'],text=True)
    rows=list(csv.reader(raw.splitlines()))
    assert rows[0][:6]==['setup',*map(str,(r,p,j,c,D))]
    cells=list(zip(*(list(map(int,row[1:])) for row in rows if row[0]=='cell')))
    A,w,t,L,K,uu,vv,hh=cells
    assert list(A)==list(range(r))
    units=[a for a in A if gcd(a,r)==1]
    primes=fk.primes_upto(1<<j)[1:]
    P=[0]*r
    for ell in primes:
        if ell>p:P[ell%r]+=up(2*D,ell)
    assert P==list(L)
    # Forward products on the unit group.
    H=[D*int(i==1) for i in A];Y=H[:]
    for k in range(1,26):
        W=[0]*r
        for a in units:
            for b in units:W[(a*b)%r]+=H[a]*L[b]
        H=[up(z,k*D) for z in W]
        assert rows[k]==['power',*map(str,(k,sum(H),max(H)))]
        Y=[x+y for x,y in zip(Y,H)]
    assert [x+(i in units) for i,x in enumerate(Y)]==list(K)
    U=[0]*r;V=[0]*r
    for b in units:
        for a in A:
            U[a*b%r]+=K[b]*w[a]
            V[a]+=K[b]*t[b*a%r]
    assert [up(x,D) for x in U]==list(uu)
    assert [up(x,D) for x in V]==list(vv)
    assert [up(x*x,D) for x in vv]==list(hh)
    price={int(i):int(t) for label,i,t in (z for z in rows if z[0]=='test')}
    assert price=={a:sum(uu[b]*hh[b*a%r] for b in A) for a in units}
    top=max(price.values())
    assert int(rows[-1][-1])==top
    # Direct untruncated Euler product including all odd primes below 2^j.
    # For powers with p^v >= 2^160, overpay their total by 2/(p^v(1-1/p)).
    S=1<<116
    W=[S*int(a==1) for a in A]
    def mask(a):
        t=2*a+1
        if gcd(t,r)>1:return 0
        return int(c==4 or ((t%3==1)*(c>>1)+(t%5 in (2,3))*(c&1))%2==1)
    T=[S*mask(a) for a in A]
    for x in primes:
        m,n=(4,3) if x<=31 else (2,1)
        e=x
        while e<1<<160:e*=x
        X=[z+up(2*x*sum(W),e*(x-1)) for z in W]
        Z=[z+up(2*x*max(T),e*(x-1)) for z in T]
        u=x
        while u<e:
            y=m*(n*x-m if u==x else n*(x-1))
            for a in A:
                dest=(u*a)%r
                X[dest]+=up(W[a]*y,u*n*n*x)
                Z[a]+=up((n if r%x==a%x==0 else m)*T[dest],u*n)
            u*=x
        W,T=X,Z
        if x==p:
            assert all(0<=a*S-b*D<=10**6*S for a,b in zip(w+t,W+T))
    z=max(sum(W[b]*T[b*a%r]**2 for b in A) for a in units)
    assert F(z,S**3)<F(top,D**2)*F(p*p,p*p-1)**3
    print(r,p,j,c,'cells',r,'exponential stages',25,'shifts',len(units),'direct Euler price*1e9 up',up(z*10**9,S**3),'PASS')
for args in [(15,37,7,4),(105,43,9,2),(105,43,9,4)]:direct(*args)
