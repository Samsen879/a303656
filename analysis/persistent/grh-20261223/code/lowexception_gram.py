# Replay here: python3 -I -B -S code/lowexception_gram.py
# A one-entry Gram feasible point and conversion of the high-order envelopes.
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_low import fact,weight,gamma16,R,ceil
from lowexception_index import mass,classes,tier,V,S
def example():
    p,h,g=22455565807819,2291851991,4864431
    M=(p-1)//2
    assert 1<<41<p<1<<47 and p%4==3
    assert pow(2,p-1,p)==1
    assert all(pow(2,(p-1)//d,p)!=1 for d in [2]+list(fact(M)))
    for a,d in ((9,h),(25,g)):
        assert M%d==0 and pow(a,d,p)==1
        assert all(pow(a,d//l,p)!=1 for l in fact(d))
    n,D=gcd(h,g),lcm(h,g)
    k=D//n
    q=max(fact(D));Q=q**fact(D)[q]
    r=D//Q
    I=weight(fact(r))
    gamma=F(gamma16(h,g),16)
    A,B,L=(2*M//v for v in [h,g,D])
    e=A*B-A-B-L+2
    assert e>=0
    E=min(h,g,(p-2+A+B+L-3+isqrt(e*e*p))//(A*B))
    assert E>=n*gamma
    u,v=gcd(r,h),gcd(r,g)
    w=min(F(E*E+(u*v-1)*p,n*n),k+F(u*v*E,n*n))
    assert w>=25*I*gamma**2 and r>=25*I*gamma
    b=5*I*gamma/D
    assert 0<b<=F(1,5) and b*b<=min(I*w/D**2,I*gamma/(D*Q))
    y=gamma-F(1,n)
    assert gamma>1 and y>F(4*D,p) and y**3>F(208,100)**3*F(k*k,D)
    print("point",p,h,g,n,D,k,q,Q,r,I,gamma)
    print("candidate",E,u,v,w,b,25*I*gamma**2)
def surcharge():
    # Reuse exactly the cutoffs from the price calculation.
    h=mass(2,0)
    Z,sets=classes()
    d=tier()
    assert min(d.values())>=30
    tierraw=next(int(s.split()[2]) for s in (R/"lowexception_tail.txt").read_text().splitlines() if s.startswith("budget 22 "))
    indexed=count=0
    observed=set()
    for s in (R/"lowexception_index.txt").read_text().splitlines():
        mark,*rest=s.split()
        if mark!="cut":continue
        typ=rest[0];q=int(rest[1]);b=int(rest[-1])
        assert 30<=b<=d[q] and (q,typ) not in observed
        observed.add((q,typ))
        if b==d[q]:continue
        z=Z[q] if typ=="Sq" else sets[typ]
        count+=1
        indexed+=2081*z[255-b]*h[q][b]
    assert observed=={(q,t) for q in d for t in [*sets,"Sq"]}
    raw=ceil(F(indexed*S,200*V))
    a=ceil(F(482*tierraw,2081))
    x=ceil(F(482*raw,2081))
    print("hightier",S,tierraw,a)
    print("highindex",count,raw,x,a+x)
if __name__=="__main__":
    assert __debug__
    example();surcharge()
