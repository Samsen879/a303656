#!/usr/bin/env python3
"""Here: python3 -I -B -S code/moment4.py test .work/raydata .work/moment4 ; python3 -I -B -S code/moment4.py read code/receipts/moment42b.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd,lcm,isqrt,prod,ceil
from pathlib import Path
from subprocess import check_output,check_call,DEVNULL
import sys
from tempfile import TemporaryDirectory
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors,band

B=(128,16,3,F(7,4),F(5,4),F(17,16))
T=F(29,125)
def rate(q):return F(4,3) if q<=31 else F(5,4)
def kk(q):return F(4,3) if q<=31 else F(25,16)
@cache
def I(r):return prod((rate(l) for l in fac(r)),start=F(1))
def cubert(t):
    a,b=0,t
    while a+1<b:
        m=(a+b)//2
        if m**3>=t:b=m
        else:a=m
    assert a**3<t<=b**3
    return b
@cache
def bound(p,x,y):
    t=x*y
    k=min(x,y,t//p+isqrt(p-1)+1)
    if t>=27000000:k=min(k,int(F(41,20)*cubert(t)+F(4*t,p)))
    return k
@cache
def price(r):
    return prod((rate(l)*((e+1)*(l-1)+1)/(l-1+rate(l)) for l,e in fac(r).items()),start=F(1))
@cache
def rho(r,d):
    assert r%d==0
    return prod((F(l-int(r//d%l==0),(e+1)*(l-1)+1) for l,e in fac(r).items()),start=F(1))
@cache
def params(p):
    h,g=fk.periods(p);D=lcm(h,g);u=gcd(h,g);q=max(fac(D));L=q**fac(D)[q];r=D//L
    return h,g,D,u,q,L,r,bound(p,h,g)
def record(p,d):
    h,g,D,u,q,L,r,K=params(p)
    v=gcd(d,u);x=h//gcd(h,d);y=g//gcd(g,d)
    R=(K*K,K*bound(p,x,y),K+(x-1)*(y-1)-(u//v-1),p+K*K//(v*d))
    assert lcm(x,y)==D//d and gcd(x,y)==u//v
    assert v*min(R)*max(h,g)<=K*D*u
    return R,F(v,u*u)
def ave(p):
    h,g,D,u,q,L,r,K=params(p)
    z=F(0);a=F(0)
    for d in divisors(r):
        R,v=record(p,d)
        z+=rho(r,d)*v*min(R)
        a+=rho(r,d)
    assert a==1 and z<=F(K*D,max(h,g)*u)
    return z

def small():
    n0=nz=op=pt=0
    for p in fk.inert_primes(7,400):
        h,g,D,u,q,L,r,K=params(p)
        for a,b in product((0,1),repeat=2):
            sol=defaultdict(list)
            for i,j in product(range(h),range(g)):
                z=(pow(3,2*i+a,p)+pow(5,2*j+b,p))%p
                sol[z].append((i,j))
            assert len(sol[0]) in (0,u)
            for d in divisors(r):
                R,v=record(p,d)
                for z,pts in sol.items():
                    c=Counter((i%gcd(h,d),j%gcd(g,d)) for i,j in pts)
                    k=sum(t*t for t in c.values())
                    if not z:
                        n0+=1
                        assert k*v==int(bool(pts))
                        if pts:op+=1
                    else:
                        nz+=1;pt+=len(pts)
                        assert k<=min(R) and len(pts)<=K
                        assert k-len(pts)<=R[2]-K
    print('projection zero, occupied zero, nonzero, points',n0,op,nz,pt)

def pairwise():
    ps=fk.inert_primes(7,360)
    n=0
    for a,b in product((0,1),repeat=2):
        rows={}
        for p in ps:
            h,g,D,u,q,L,r,K=params(p)
            vals=defaultdict(list)
            for i,j in product(range(h),range(g)):
                z=(pow(3,2*i+a,p)+pow(5,2*j+b,p))%p
                vals[z].append((i,j))
            z=min(vals,key=lambda t:(-len(vals[t]),t))
            rows[p]=(z,{d:Counter((i%gcd(h,d),j%gcd(g,d)) for i,j in vals[z]) for d in divisors(r)})
        for p,w in product(ps,repeat=2):
            h,g,D,u,q,L,r,K=params(p)
            H,G,D1,u1,Q,L1,s,K1=params(w)
            if q!=Q:continue
            d=gcd(r,s)
            def f(x,y,t):
                l,r1,D2,u2,_,_,_,_=params(t)
                i,j=gcd(l,d),gcd(r1,d)
                return F(i*j*rows[t][1][d][x%i,y%j],l*r1)
            v=sum(f(i,j,p)*f(i,j,w) for i,j in product(range(d),repeat=2))/d**2
            def cap(p):
                R,b=record(p,d)
                return min(R)*b if rows[p][0] else F(1)
            assert (v*D*D1/d)**2<=cap(p)*cap(w)
            n+=1
    print('projection pairs',n)
    for q in (3,5,7,11,17,23):
        ps=[l for l in fk.primes_upto(q-1) if l>=3]
        C=prod((1+rate(l)/(l-1) for l in ps),start=F(1))
        for r in range(1,72,2):
            if r>1 and max(fac(r))>=q:continue
            for d in divisors(r):
                w=F(1)
                for l in ps:
                    e=fac(r).get(l,0);i=fac(d).get(l,0)
                    if i<e:w*=rate(l)
                    elif e:w*=rate(l)*l/(l-1)
                    else:w*=1+rate(l)/(l-1)
                assert w==C*price(r)*rho(r,d)

def sharp():
    # The lower construction uses N(x)=floor(M/g(x)).
    for a in (3,4,5,8,10):
        C=1+F(1,a*(a-2))
        for M in range(1,101):
            prices=[]
            for j in range(1,M+1):
                u=max(1,int((M/(j*a))**(1/(a-1))))
                prices.append(u)
            for i,x in enumerate(prices):
                if i%2:prices[i]=x+F(i,5*M)
            for w in (prices,prices[::-1]):
                z=sum((2*i+1)*x**a for i,x in enumerate(w))
                assert sum(w)**2<=C*z
    # N=int(M/g), sampled by taking level cuts at the inverse derivative
    # for F(u)=u on [0,1] then u^3. Use rational roots rounded down.
    ratios=[]
    for M in (3,30,300,3000,30000,300000):
        v=[max(10**6,isqrt(M*10**12//(3*i))) for i in range(1,M+1)]
        r=F(10**6*sum(v)**2,sum((2*i+1)*q**3 for i,q in enumerate(v)))
        assert r<=F(4,3)
        ratios.append(int(r*10**6))
    assert ratios[-1]>1330000
    print('sharp cubic x1e6',ratios)
    print('power constants',500, 'cases')

def parse(txt):
    h,*data=txt.splitlines()
    tag,Y,Z,*scale=h.split()
    assert tag=='moment4' and scale==['48','60','50','64']
    bills=[]
    for i,row in enumerate(data):
        tag,k,*x=row.split()
        x=list(map(int,x))
        assert tag=='band' and int(k)==i and len(x)==23
        assert x[0]>=x[1]>=x[2]>=x[3]>=x[4]>=0 and x[0]>=x[5] and x[6]>=x[5]
        assert max(x[8:11])<=x[0] and x[7]>=x[2]
        for j in range(11,23,2):assert x[j]<=x[j+1]
        for j in range(11,17):assert x[j]<=x[j+6]
        bills.append(x)
    assert len(bills)==6
    return int(Y),int(Z),bills

def costs(Y,Z):
    inert=fk.inert_primes(Y+1,Z)
    primes=set(fk.primes_upto(Z))
    x=F(1);y=F(1);t=2**88;cols={}
    for q in sorted(l for l in primes if 2<l<=Z//2):
        cols[q]=(x,y)
        x=F(int(t*x*(1+rate(q)/(q-1))),t)
        y=F(ceil(t*y*(1+rate(q)/(q-1))),t)
    fees=[[F(0)]*23 for _ in range(6)]
    for p in inert:
        h,g,D,u,q,L,r,K=params(p);i=band(q)
        m=(p-1)//(2*D)
        ts=[2*D*k+1 for k in range(1,m,2) if 2*D*k+1>Y]
        s=sum(v in primes for v in ts)
        A=max(1,ave(p))
        old=K*D>max(h,g)*u
        counts=[1,int(D!=max(h,g)),int(old),int(A>1),int(A>4),int(s>0),s,len(divisors(r))*old]
        for j,z in enumerate(counts):fees[i][j]+=z
        k=B[i]*kk(q)
        rad=4*T*k*I(r)*max(K,u)/(h*g*L)
        z=rad*2**180
        lo=isqrt(int(z))
        for b in range(2):
            cut=F(lo+b,2**90)
            w=k*cols[q][b]*price(r)*F(9,8)*A*A/((q-1)*D)
            for j,l in enumerate((m,1+2*len(ts),1+2*s)):
                fees[i][11+2*j+b]+=min(l*w,cut)
                fees[i][17+2*j+b]+=l*w
    return fees

def checks(build,exe):
    for Y,Z in ((20,200),(200,2000),(256,5000),(5000,50000),(1990000,2000000)):
        with TemporaryDirectory(dir='.work') as d:
            name=Path(d)/'raw.bin'
            check_call([build,str(Y),str(Z),str(name)],stderr=DEVNULL)
            y,z,rows=parse(check_output([exe,str(name),str(Y),str(Z)],stderr=DEVNULL,text=True))
        assert (y,z)==(Y,Z)
        ref=costs(Y,Z)
        for a,b in zip(rows,ref):
            assert a[:8]==b[:8]
            for j in range(11,23,2):
                assert a[j]<=2**64*b[j]<=2**64*b[j+1]<=a[j+1],(a,b,j)
        print('sieve+weights',Y,Z,sum(row[0] for row in rows))

def summary(f):
    Y,Z,rows=parse(Path(f).read_text())
    print('panel',Y,Z)
    for x in rows+[list(map(sum,zip(*rows)))]:
        a=[(x[j]*10**15+((1<<64)-1)*(j%2==0))//2**64 for j in range(11,23)]
        print(*x[:11],':',*a)
    total=list(map(sum,zip(*rows)))
    assert Y==400000000 and Z==2000000000 and total[0]==38443908
    for j,u in ((11,144),(13,97),(15,60)):
        assert total[j+1]*1000<u*2**64
    assert total[21]>T*2**64
    print('active budgets OK')

if __name__=='__main__':
    assert __debug__
    if sys.argv[1]=='test':
        small();pairwise();sharp();checks(*sys.argv[2:])
    else:summary(sys.argv[2])
