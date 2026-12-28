"""Here: python3 -I -B -S code/flatcheck.py"""
import sys
from fractions import Fraction as F
from math import prod
from functools import cache
from random import Random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from flatsum import dy,neg,U,ew,S,I,atom,param,fk,Flat,after,top,loglo
from flatbands import tilts
zs=tuple(map(F,['3/4','1','5/4','11/8','3/2','7/4','2']))
def local():
    n=0;m=0
    for z in zs:
        for l in fk.primes_upto(2500)[1:]:
            p=param(l,z);A,H=atom(l,z)
            assert 1<H<=2*(1+1/z)
            f=[1]+[p*(1+p)**i for i in range(12)]
            for i in range(12):
                a=sum((F(I(l),l**max(i,j)) if max(i,j)>0 else F(1))*f[j]
                      for j in range(i+1))
                a+=F(I(l),l**i)*f[i+1]/(l-1-p)
                assert a/f[i]==A*(H/l**i if i else 1)
                n+=1
        for i,v,l,single in ew.bins():
            if not single:assert 0<z*F(l-1,l-1-z)*v<1
        for t in tilts:
            v=[max(F(1),2*(1+1/z)*dy(-t*max(12,i-1))) for i in range(642)]
            assert all(a>=b for a,b in zip(v,v[1:]))
            m+=1
    for i in range(1024):
        assert dy(i)**1024>=1<<i
        if i<128:assert dy(i,128)**128>=1<<i
    assert 5*F(225,100)/(256*32*loglo(2))<F('.001982')
    assert F('.001982')+F(1,2**32)<loglo(F('1.002'))
    print('rows',n,'dyadic parameters',m,'constants PASS',flush=True)
def count():
    P=fk.primes_upto(65536)[1:]
    tests=0
    for i in range(121):
        t=next(j for j,p in enumerate(P) if p**8>1<<max(12,i-1))
        w=1
        v=1
        for L in range(1,768):
            while w*P[t+v]<2**L:
                w*=P[t+v]
                v+=1
            assert after(L)[i]>=v
            tests+=1
    print('bounds on number of remaining primes',tests,'PASS',flush=True)
def primebins():
    V=[0]*177
    for p in fk.primes_upto(2**22):
        if p>2**18:V[(p**8).bit_length()]+=top(S,p-1)
    tests=0
    for t in tilts:
        z=F(11,8)
        c=[max(F(0),2*(1+1/z)*dy(-t*max(12,k-1))-1) for k in range(178)]
        for h in range(145,177):
            actual=F(0);upper=F(0)
            for i in reversed(range(145,h+1)):
                actual+=c[i]*F(V[i],S)
                upper+=c[i]*ew.mass(i,1,i==h)
                if i<h:upper+=F(2**18,2**18-1)*(c[i]-c[i+1])*ew.delta(i,1)
                assert actual<=upper
                tests+=1
    print('weighted prime intervals',tests,'PASS',flush=True)
def greedy():
    rng=Random(1348)
    n=0
    for z,t in [(F(5,4),0),(F(3,2),2),(F(7,4),12)]:
        Q=Flat(z,t)
        @cache
        def a(p):return max(F(0),atom(p,z)[1]*neg(p,t)-1)
        for _ in range(384):
            b=rng.randrange(4,15)
            primes=fk.primes_upto(2**b)[1:]
            small=rng.sample(primes,min(len(primes),rng.randrange(1,10)))
            r=prod(small)
            H=r.bit_length()
            u=rng.randrange(0,H+1)
            L=H-u
            f=Q.jump(L)[0] if L else [U]*642
            coeff=prod(atom(p,z)[1] for p in small)
            pieces={1:F(1)};tots={1:1}
            for p in small:
                for d in list(pieces):
                    if d*p<=1<<u:
                        pieces[d*p]=pieces[d]*a(p)
                        tots[d*p]=tots[d]*(p-1)
            x=y=F(0)
            for w,g in pieces.items():
                i=max(8*u-(w**8).bit_length()+1,(max(fk.factorize(w),default=1)**8-1).bit_length())
                val=g*(U if i>b*8 else f[i])
                x+=val;y+=val/tots[w]
            assert coeff*U<=dy(t*H,128)*x
            assert S*y<=Q.harmonic(L,u,b)*U
            n+=1
        a.cache_clear()
        Q.finish()
    print('integer prices',n,'PASS')
if __name__=='__main__':local();count();primebins();greedy()
