"""Here: python3 -I -B -S code/freqpaircheck.py | cmp - code/receipts/freqpaircheck.txt"""
from math import gcd,lcm,isqrt
from itertools import product
from collections import defaultdict,Counter
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from choicecheck import fk,I,J,divs,sample,k

def integral(P,T,e):
    f=P[3][4][e];g=T[3][4][e]
    return F(sum(x*y for x,y in zip(f,g)),P[3][2]*T[3][2]*e*e)
def check():
    cts=Counter()
    for c in product([0,1],repeat=2):
        by=defaultdict(list)
        for p in fk.primes_upto(3100):
            if p<43 or p%4!=3:continue
            q=fk.top_prime(p)
            if q<=13:
                h,g=fk.periods(p)
                by[q].extend((p,h,g,a) for a in sample(p,q,c,Counter()))
        for q,rows in by.items():
            for P0 in rows:
                H=defaultdict(F)
                for T0 in rows:
                    P,T=P0,T0
                    if P0[3][0] and not T0[3][0]:P,T=T,P
                    p,h,g,A=P;t,l,r,B=T
                    e=gcd(A[1],B[1])
                    mu=integral(P,T,e)
                    if B[0] and not A[0]:
                        s=gcd(e,(A[-1]//h)*l,(A[-1]//g)*r)
                        lam=F(isqrt(t)+1,B[2])
                        assert integral(P,T,s)==mu
                        assert mu<=min(s*B[6][s],B[6][1]+(s-1)*lam)
                        cts['mixed reduced']+=s<e
                        cts['lambda']+=s>1 and lam<B[6][s]
                    elif A[0]:
                        s=lcm(gcd(e,h,l),gcd(e,g,r))
                        assert integral(P,T,s)==mu
                        cts['nonzero reduced']+=s<e
                    else:s=e
                    val=0;K={}
                    for u in divs(e):
                        a=k(A,B,u,True)
                        b=a
                        if s%u:b=0
                        elif A[0]:
                            U=gcd(u,h,l);V=gcd(u,g,r)
                            w=F(A[-1],u*max(h//U,g//V))
                            y=F(B[-1],u*max(l//U,r//V))
                            b=min(a,w*B[3],y*A[3])
                            cts['axis']+=b<a
                        elif B[0] and u>1:b=min(b,lam)
                        assert 0<=b<=a
                        K[u]=b;val+=J(u)*b
                        assert all(K[v]>=b for v in divs(u))
                        Z=T0[3]
                        H[u]+=I(Z[1])*q*u*b/(Z[-1]*I(u))
                    assert mu/I(e)<=val
                    cts['pairs']+=1
                m=P0[3][3]
                full=cap=0
                for u in divs(P0[3][1]):
                    t=J(u)*I(u)/u
                    full+=t*H[u];cap+=t*min(q*m,H[u])
                    cts['clip']+=q*m<H[u]
                assert min(q*m,full)<=cap<=full
    assert min(cts.values()) and cts['pairs']==5578
    print(*sorted(cts.items()),'PASS')
if __name__=='__main__':check()
