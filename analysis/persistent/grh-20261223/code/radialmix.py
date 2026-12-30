"""Here: python3 -I -B -S code/radialmix.py check | cmp - code/receipts/radialmix_check.txt
After RADIAL.md §3 runs: python3 -I -B -S code/radialmix.py price | cmp - code/receipts/radialmix.txt"""
from pathlib import Path
import sys,contextlib,io
from collections import Counter
from functools import cache
from fractions import Fraction as F
from math import ceil,gcd,lcm,isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radial import fk,ds,fac,invI,rho,active,read,tail,tables,sqrt_hi
from pairedsift import extraction,S as T
K=97; B=F(2501,5000); E=F(131,10**6)
@cache
def small(L):return max(x for x in ds(L) if x<=K)
@cache
def env(f):return max(x*y for x in ds(f) if x<=K for y in ds(f) if x*y<=K)
def powers(a,b,q,f):
    L=a*b;c=small(L);z=gcd(a,c);w=c//z
    assert b%w==0 and z*w==c and q>97
    m=gcd(a,q*f)*gcd(b,q*f)
    assert c*m<=L*env(f)
    W=min(F(1),F(K*c,L*L))
    assert W*L*m<=K*env(f) and W*L<=K and W*L*L<=K*K
    assert W*m<=env(f) and W*L*m<=K*env(f)
    return m,W
def test():
    ctr=Counter()
    assert 2+F(1,2**40)<F('2.001') and K*K*F('2.001')/2**40<E**2
    assert F(1,2)+E<B
    B0=F('.5001')
    assert (B*B+B*K/101+sqrt_hi(F('2.001')*K**3/2**41))<1
    for a in range(1,180,2):
        for b in range(1,180,2):
            for f in (1,3,5,7,9,11,15,25,27,45,81,101,303,99099):
                powers(a,b,101,f);ctr['synthetic']+=1
    for p in fk.inert_primes(7,2**20):
        M=p//2;h,g=fk.periods(p);D=lcm(h,g);q=fk.top_prime(p)
        if q<=97 or max(fac(M))!=q:continue
        a=M//h;b=M//g;L=a*b;u=M//q**fac(M)[q]
        ctr['labels']+=1;ctr['over']+=L>K
        for d in ds(u):
            m,W=powers(a,b,q,M//(d*q))
            assert gcd(d,h)*gcd(d,g)*L==m*d*d
            ctr['divisors']+=1
        if M>160000 or ctr['test'+str(int(L>K))]>=20:continue
        ctr['test'+str(int(L>K))]+=1
        for par in fk.CLASSES:
            z=(3**par[0]+5**par[1])%p
            assert z
            pts=fk.fibre(p,par,z)
            ctr['points']+=len(pts)
            mu=F(L*len(pts),M)
            for d in ds(u):
                f=M//(d*q);n1=gcd(d,h);n2=gcd(d,g)
                t=Counter((i%n1,j%n2) for i,j in pts)
                v=F(L*L*n1*n2*sum(v*v for v in t.values()),M*M*d)-mu*mu/d
                assert 0<=W*v<=min(F(p*K*env(f),M*q*f),
                   (F(1,2)+K*sqrt_hi(F(p,M*M)))*env(f)/(q*f)+F(K,2*d))
                ctr['moments']+=1
    assert ctr['over']>100 and ctr['test1']>0
    print("weighted variance, genuine and synthetic",sorted(ctr.items()),"PASS")
    # Two colours in the PSD line majorant. Check all vertex partitions.
    Rs=(1,3,5,9,15,27,45,37,111,225)
    tab=[[gcd(x,y)/F(invI(lcm(x,y))*x*y) for y in Rs] for x in Rs]
    allsum=sum(map(sum,tab));best=0
    for k in range(1<<len(Rs)):
        cross=sum(v for i,row in enumerate(tab) for j,v in enumerate(row) if ((k>>i)^(k>>j))&1)
        assert 2*cross<=allsum
        best=max(best,cross)
    print("cuts checked",1<<len(Rs),"maximal cross x1e9",ceil(best/allsum*10**9),"PASS")
    for d in (1,3,5,9,15,25,35,45,63):
        for e in ds(d):
            x=B if d!=e else F(1)
            assert x<=1 and e>=x
    assert F(25133298033554,10**18)*B/B0<F('.00002514')
def smalltable():
    low=[[[0]*8 for d in range(28)] for s in range(4)]
    Ps=fk.primes_upto(137)[1:]
    n=0
    for v in range(1,65536,2):
        q=max(fac(v),default=1)
        if not 97<q<=137:continue
        r=v
        while r%q==0:r//=q
        num=F(2**52,invI(r)*v)
        for j,d in enumerate(range(1,56,2)):
            if v*d<512 or gcd(2*v*d+1,15015)!=1:continue
            for s in range(4):
                low[s][j][Ps.index(q)-24]+=int(num*(1 if active(s,v*d) else B))
                n+=1
    for s in range(4):
        table,_=read(s+4,True)
        for j,(_,_,v,_) in enumerate(table):
            assert 0<sum(x*x for x in low[s][j])<=v
    print("small table terms, columns",n,112,"PASS")
def price():
    smalltable()
    head,Z=extraction('code/receipts/radialcross.csv')
    assert head==(15015,251,8,4)
    U=F(sum(Z[40][1:]),T)+F(3610,10**12)
    assert U<F('.821')
    mix=E*U/2
    V=F(25133298033554,10**18)*B/F('.5001')
    med=F(15184133345695+62640303759,10**18)
    print("full raw, mixed and variance up x1e18",*(ceil(w*10**18) for w in (U,mix,V)))
    for s in range(4):
        table,ops=read(4+s,False);assert ops==39087128307
        f=h=F()
        for d,i,v,t in table:
            f+=rho(d)*F(v,2**104)
            h+=rho(d)*tail(F(t,2**52)**2,30000000,4,F(2),0)
        a=f+h+med
        z=a+V+mix*bool(s)
        print("s, F H A R x1e18, norm x1e15 at D 0,20,40,60,80 /1000",s,
              *(ceil(v*10**18) for v in (f,h,a,z)),
              *(ceil(sqrt_hi(z+F(i,1000)**2)*10**15) for i in (0,20,40,60,80)))
    print("outward bounds PASS")
if __name__=='__main__':
    {'check':test,'small':smalltable,'price':price}[sys.argv[1]]()
