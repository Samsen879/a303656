"""Here: python3 -I -B -S code/towerprice.py | cmp - code/receipts/towerprice.txt"""
from fractions import Fraction as F
from math import gcd,lcm,comb,prod
from collections import Counter,defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,phi,divisors
from complement import loglo,loghi

def thresholds():
    T=1024
    assert 1200*42**2*8*T<F('2.7')**(T//4)
    assert 18*(167*F('1.1')/32)**2<32**2
    assert 680*T*(1+3*T//16)**6*2**80<F('2.7')**(5*T//48)
    assert 8<F(5*T,48)
    assert 4/F('.69')**2/(1+9*F('.69'))<F('1.1')**2
    assert 32*106*F('1.1')/2**60<F(1,2**48)
    assert sum(F(a,2**b) for a,b in ((6,44),(1,55),(1,79),(1,48)))<F('.000000000000650')
    for L,d in ((128,120),(256,540),(512,760),(1024,870),(4096,967)):
        assert 120*loghi(2)+6*loghi(1+L)<L*(1-F(d,1000))
        assert L>6
    for i in range(1,500):
        assert 2*(2*i+1)<=comb(5+i,5)
        assert max(4,2*(i+1))<=comb(3+i,3)
    print("powers, heights, two sums and shared margin PASS")

def primitive_kernel(p,D,d):
    x=pow(9,D//d,p)
    y=pow(25,D//d,p)
    Y=defaultdict(list)
    b=1
    for j in range(d):
        Y[b].append(j)
        b=b*y%p
    a=1; pts=set()
    for i in range(d):
        pts.update((i,j) for j in Y[a])
        a=a*x%p
    assert len(pts)==d
    v=min(t for t in pts if gcd(*t,d)==1)
    assert pts=={(v[0]*s%d,v[1]*s%d) for s in range(d)}
    return v,pts

def check(w,lines):
    C=Counter()
    for a,b,points,h in lines:
        for d in divisors(w):
            C[d,frozenset((x%d,y%d) for x,y in points)]+=h
    e=0
    for a,b,P,h in lines:
        for u,v,Q,j in lines:
            k=gcd(w,a*v-b*u)
            assert k==len(P&Q)
            e+=h*j*k
    b={d:sum(h*h for (f,z),h in C.items() if f==d) for d in divisors(w)}
    assert e==sum(phi(d)*b[d] for d in b)
    assert e<=len(b)*max(d*b[d] for d in b)
    return len(lines)**2

def examples():
    synthetic=0
    for w in (*range(1,49,2),63,75,81,105,135):
        X=defaultdict(set)
        for r in range(w):
            for s in range(w):
                if gcd(r,s,w)==1:
                    P=frozenset((i*r%w,i*s%w) for i in range(w))
                    X[P].add((r,s))
        assert len(X)==prod(l**i+l**(i-1) for l,i in fac(w).items())
        synthetic+=check(w,[(*min(S),P,1+(len(S)+j*53)%17) for j,(P,S) in enumerate(X.items())])
    print("synthetic direction pairs incl diagonal",synthetic)
    rows=defaultdict(list); chosen=0
    for p in fk.inert_primes(7,2**18):
        D=lcm(*fk.periods(p));q=fk.top_prime(p)
        w=D//q**fac(D)[q]
        if w>133:continue
        v,pts=primitive_kernel(p,D,w)
        for d in divisors(w):
            assert {(x%d,y%d) for x,y in pts}==primitive_kernel(p,D,d)[1]
        chosen+=1
        rows[D,w].append((*v,pts,p.bit_length()))
    print("true primes, orders, repeated orders, ordered pairs",chosen,len(rows),
          sum(len(X)>1 for X in rows.values()),sum(check(w,X) for (D,w),X in rows.items()))

if __name__=="__main__":
    thresholds()
    examples()
