"""Here: python3 -I -B -S code/grid.py"""
from math import ceil, floor, log
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import S,loglo,loghi,ehi,up,down
from moments import einbounds,fk

# j, V0, u, H0, H1, 10*R
rows=((960,665,13,14,21,370),(1024,709,13,15,22,395),(1152,798,14,17,24,445),
      (1280,887,15,18,26,490),(1408,975,16,20,29,535),(1536,1064,16,21,31,580),
      (1664,1153,17,23,34,625),(1792,1242,18,24,36,665),(2048,1419,19,27,41,745))
def elementary():
    Q=10000
    A=P=F()
    for p in fk.primes_upto(Q):
        A+=loglo(p)/p
        if p==2:continue
        I=F(4,3) if p<=31 else 2
        P+=loghi(1+I*F(3*p-1,(p-1)**2))
    c=P-6*loglo(loglo(Q))+6*(loghi(Q)+F(61,100)-A)/loglo(Q)
    assert c<-F(244,100)
    print('base log constant <',float(up(c)))
    assert 3**4*5**5>12**5 and 3**7>2**10
    assert 2-4*F(5,12)+F(25,144)-F(1,2)>0
    assert loghi(22000)<10 and loglo(22001)>9
    assert (1-F(2,22000))*loglo(2)-F(11,22000)-F(8,5)*(ehi(-5)+10*ehi(-F(20,3))/loglo(2))>F(3,5)
    assert (F(26,10)-F(16,10)/ehi(1))*F(1001,1000)<F(202,100)
    assert F(1001,1000)*(1-ehi(-9))**2>1
    assert loghi(4)+6*loghi(10)-F(244,100)+delta(10,20)<32
    print('local derivatives, small top and theta bounds PASS')

@lru_cache(None)
def ec(i):
    k=F(i,10)
    return (2*up(einbounds(k)[1])+4*up(einbounds(k/2)[1]),
            F(311,100)*(2*(ehi(k)-1)+4*(ehi(k/2)-1))-10*k)
def delta(n,i):
    a,b=ec(i);assert b>0
    return a+b/n
@lru_cache(None)
def common(n,i):
    return up(loghi(F(202,100))-F(244,100)+6*loghi(n+1)-loglo(n)-n+F(i,10)+delta(n,i))

def top(n,t,u,i):
    assert 1<=i<=min(40,2*n)
    z=F(i*t,10*(n+1))
    if z>=2*u:g=-z
    else:g=2*u*(loghi(F(2*u)/z)-1)
    return up(common(n,i)+g)

@lru_cache(None)
def tile(b):
    # e^(b/100) rounded up. Largest b used is 0.
    assert -4000<=b<=0
    return up(ehi(F(b,6400))**64)

def verify():
    assert 44<=F(1,5)*257 and ehi(-F(4,5))<F(1,2)
    for j,v,u,h,l,R in rows:
        t=v-l-1;r=F(R,10)
        assert j*loglo(2)>v and j*loghi(2)<v+1
        assert F(t,5)>2*u and F(3*t,257)<2*u
        assert 13<=u<=19 and t>=640
        cap=tile(max(-4000,ceil(100*(r+32-F(t,5)))))
        for n in range(10,257):
            # A floating score only suggests a legal tilt. The certificate below
            # recomputes the chosen entry, including the supremum, rationally.
            def score(i):
                z=i*t/(10*(n+1))
                return float(common(n,i))+(-z if z>=2*u else 2*u*(log(2*u/z)-1))
            i=min(range(1,min(40,2*n)+1),key=score) if n<256 else 30
            arg=r+top(n,t,u,i)
            cap+=(1 if n<256 else 2)*tile(max(-4000,ceil(100*arg)))
        assert cap<1
        print(j,'t',t,'u',u,'R',float(r),'ratio <',float(cap))
def actual():
    from math import lcm,isqrt
    from collections import Counter
    zero=Counter();nonzero=Counter()
    for p in fk.inert_primes(7,2**18):
        h,g=fk.periods(p);M=p//2;D=lcm(h,g);C=M//D;A=M//max(h,g)
        assert M==C*D and C<=A and C%2
        if C<=11:zero[D]+=1
        if A<=121:nonzero[D]+=F(20,C)  # sqrt(3*121) < 20
    assert all(z<=6 for z in zero.values())
    assert all(w<=20*(1+loglo(121)/2) for w in nonzero.values())
    for j,v,u,h,l,r in rows:
        assert u<l and 25*l<v and l>=h
    print('small-order capacity test, distinct D',len(zero),len(nonzero))
if __name__=='__main__':elementary();verify();actual()
