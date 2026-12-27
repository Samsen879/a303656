# OPENBLAS_NUM_THREADS=1 python3 -I -B code/jet_packets.py
"""Saturated prime packets on exact child orbits, and sharp first-layer filters."""
from math import gcd, prod, log, isqrt, lcm, ceil
from pathlib import Path
from itertools import product
from fractions import Fraction as F
from collections import Counter,defaultdict
import sys
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kernel_packet import det,clean,elt,fk
from unit_determinant import gauss
X=s.symbols("X")
cnt=Counter()

def children():
    all_sets=defaultdict(dict)
    seen={}
    for d in range(3,126,2):
        f=s.Poly(s.cyclotomic_poly(d,X),X)
        q0=int(f(9))
        M=gcd(9**d-1,25**d-1)
        for b in range(d):
            q=gcd(q0,pow(9,b,q0)-25)
            assert M%q==0
            P=q
            while (g:=gcd(P,d))>1:P//=g
            assert q//P==gcd(d,q)
            assert (q//P)<=d
            if P!=1:
                w,v=gauss((d,0),(-b,1))
                assert abs(det(w,v))==d
                assert gcd(clean(elt(w)),clean(elt(v)))%P==0
                for i,j in product(range(-2,3),repeat=2):
                    if i==j==0:continue
                    z=tuple(i*r+j*t for r,t in zip(w,v))
                    assert clean(elt(z))%P==0
                    cnt['lattice combinations']+=1
                assert gcd(prod(seen),P)==1
                seen[P]=(d,b)
                cnt['packets']+=1
            for p in s.factorint(d):
                if d%(p*p)==0:continue
                e=d//p
                k=e,b%e
                old=all_sets[k].get(p,(0,0))
                if q>old[0]:all_sets[k][p]=(q,P)
    for (e,b),table in all_sets.items():
        t=int(s.totient(e))
        for gamma in (F(1,8),F(1,50),F(1,1000)):
            lhs=sum(log(p)*max(0.,log(q)/(t*(p-1))-float(gamma)) for p,(q,P) in table.items())
            rhs=sum(log(p)*(log(e*p)+log(P)*(log(P)>=float(gamma)*t*(p-1)/2))/(t*(p-1))
                    for p,(q,P) in table.items())
            assert lhs<=rhs+1e-12
            cnt['positive partial sums']+=int(lhs>0)
            cnt['partial sums']+=1
    # Explicit p-powers with artificial larger relation lattices.
    for p in fk.inert_primes(7,200):
        for k in (2,3):
            q=p**k
            h=fk.order(9,p)*p**(k-1)
            d=fk.order(25,p)*p**(k-1)
            for u,v in ((1,0),(0,1),(3,-2)):
                assert pow(9,u*h,q)*pow(25,v*d,q)%q==1
                cnt['higher prime powers']+=1

def first():
    for p in (3,5,7,11):
        for a in range(100):
            v=[(i*i+3*i*a+a*a)%17 for i in range(p+1)]
            B=max(max(v),(sum(v)+p-1)//p)
            r=B
            k=[]
            for t in v:
                m=min(B-t,r)
                k.append(m);r-=m
            assert not r
            dirs=[(1,i) for i in range(p)]+[(0,1)]
            for i,(u,w) in enumerate(dirs):
                z=sum(c for c,(x,y) in zip(k,dirs) if (w*x-u*y)%p)
                assert z==B-k[i] and z>=v[i]
                cnt['child costs']+=1
            if B:assert B-1<max(v) or (B-1)*p<sum(v)
            cnt['balanced']+=int(B>max(v))

def constants():
    assert 10**49*32<10**51
    assert 10**51*4*2**9<10**56
    assert 10**52*4<10**54
    assert 10**57*10**4+10**56<10**63
    for d in (1,3,9,125,3**20*5**10):
        for H in (10**6,10**12,10**60):
            J=4*H**12040
            L=J.bit_length()+2
            for X in (2,2**20,H,H*H):
                A=10**4*H*L**2
                if X**6*d**5>=A**10:
                    assert (d*X)**6>=(A**10*d)
                    assert d*X>=4000*H*L**2
                    # H^9/(dX)^5 <= H^(2/3)d^(-5/6).
                    assert H**54*d**5<=H**4*(d*X)**30
                else:
                    # X^(2/5)/sqrt(d) <= A^(2/3)/d^(5/6).
                    assert X**12*d**10<A**20
                cnt['splits']+=1

if __name__=='__main__':
    children();first();constants();print(cnt)
