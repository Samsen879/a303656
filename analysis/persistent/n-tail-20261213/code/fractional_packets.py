# python3 -I -B -S code/fractional_packets.py
"""Check t-fold specializations, packet divisibility of the true norm, sieve averages."""
from math import gcd,comb,lcm,prod,isqrt
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
C=Counter()
from hankel_box import det
from energy import fac
from rank_lift import vector,mul,act,syl

def rank(M,p):
    rows={}
    for v in M:
        v=[w%p for w in v]
        while any(v):
            i=next(i for i,w in enumerate(v) if w)
            if i not in rows:
                a=pow(v[i],-1,p)
                rows[i]=[a*w%p for w in v];break
            v=[(w-v[i]*r)%p for w,r in zip(v,rows[i])]
    return len(rows)

def specialize():
    # X in the lemma is the eliminated second variable here.
    p=1000000007
    for t in (1,3,5,7,9,15):
        for j in range(1,9):
            if gcd(j,t)>1:continue
            y,x=25**j,9**j
            a=x*x-x;b=y*y-y
            line={(1,0):a,(0,t):-b,(0,0):b*x-a*y}
            # First variable already equals beta^t.
            P=mul({(0,t):1},mul(line,act(line,2)))
            u,v=[rank(syl(vector(P,z)),p) for z in (2,y)]
            assert u-v>=t
            C['t-root drops']+=1
            E=dict(P)
            E=mul(E,{(1,0):1,(0,0):-y})
            assert not rank(syl(vector(E,y)),p)
            C['vertical drops']+=1

def norms():
    # Determinant after norm in Y of (X^h-1)+c*(Y^g-1);
    # gcd(t,hg)=1. The second norm uses (X^h)^t=9^(jh).
    for p in fk.inert_primes(7,61):
        a,b=fk.periods(p)
        for k in ((1,2) if p<=11 else (1,)):
            h,g=a*p**(k-1),b*p**(k-1)
            for t in (1,3,5,7,9,11):
                if gcd(h*g,t)>1:continue
                for j in (1,2,3,5):
                    if gcd(j,t)>1:continue
                    c=2
                    V=[comb(t,i)*(-1-c)**(t-i) for i in range(t+1)]
                    V[0]+=c**t*25**(j*g)
                    B=9**(j*h)
                    M=[[0]*t for u in range(t)]
                    for a0 in range(t):
                        for u,v in enumerate(V):M[a0][(a0+u)%t]+=v*B**((a0+u)//t)
                    D=det(M)
                    assert D and abs(D)<=(9**(j*h//t+1)+c*25**(j*g//t+1)+1+c)**(t*t)
                    for m in (1,2,5):
                        assert pow(D,m,p**(k*m))==0
                        C['norm powers']+=1;C['p divides t']+=int(t%p==0)
                        C['higher congruence']+=int(k>1)

def tot(t):return prod((p-1)*p**(k-1) for p,k in fac(t).items())

def sieve():
    for d in (1,3,5,77,23*13*17*3):
        for M in (256,3**8,2**16,2**22,2**40):
            U=isqrt(isqrt(M));w=[(n,n+2) for n in (1,3,7,9,15,21,25,1001,11*13*17)]
            W=sum(q for n,q in w)
            total=kept=F()
            for t in range(1,U+1):
                if gcd(t,2*d)>1:continue
                z=F(sum(q for n,q in w if gcd(t,n)==1),W)
                v=z*z*tot(t)/t**2
                total+=v
                if M*z*z<16:continue
                kept+=v;J=M*z/t
                assert J>=4*t
                a=int(-(-J/2//1))
                b=int(J);s=(b-a+1)//t
                assert s>=J/(4*t)
                if b-a<=20000:
                    assert sum(j*t for j in range(a,b+1) if gcd(j,t)==1)>=M*M*v/8
                    C['whole intervals']+=1
                C['active t']+=1
            R=max(prod(F(p+1,p) for p in fac(2*d*i*j)) for i,r in w for j,s in w)
            assert kept>=total/2 and total*2*R>=sum(F(1,t) for t in range(1,U+1))
            C['weighted sieves']+=1

if __name__=='__main__':
    specialize();norms();sieve();print(C)
