"""Here: python3 -I -B -S code/fivefactors.py"""
from fractions import Fraction as F
from math import gcd,lcm,ceil
from pathlib import Path
from itertools import combinations
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from allowance import rational_mask
from moments import divisors,fk
def bands():
    print('L s* up e* up beta5 down beta0 up x0 down x5 down (1e9)')
    for L in (15,16,20,22,24,26,30,32,40,51,64,128,262,512,1024):
        s,e=rational_mask(L)
        j=2**L
        # Round up each of s,e individually before using them.
        a,b=ceil(s*10**9),ceil(e*10**9)
        s,e=F(a,10**9),F(b,10**9)
        z=(F(1,2)-F(3,2)*e-F(7,2*j))/(F(5,2)+F(3,2)*s)
        z0=(F(3,4)+F(3,2)*e+F(3,j))/(4-F(3,2)*s)
        x=(1-s)*min(z0,z)-e-F(2,j)
        v=(1-s)*z-e-F(2,j)
        assert F(1,6)<z<F(1,5)
        assert 0<s<F(23,100) and e<F(15,1000)
        print(L,a,b,int(z*10**9),ceil(z0*10**9),*(int(t*10**9) for t in (x,v)))
    assert F(1,5)*F(23,100)+F(15,1000)+F(1,2**14)<F(1,12)
    # beta0 itself decreases when s,e,1/j decrease, but its x threshold increases.
    for i in range(15,257):
        a=rational_mask(i);b=rational_mask(i+1)
        assert all(v<w for v,w in zip(b,a))
def powers():
    # Whole and partial common factors for all selector primes.
    n=cnt=0
    for row in csv.reader((Path(__file__).resolve().parent/'receipts/sel.csv').open()):
        p,q,h,g=map(int,row)
        if n%113==0:assert (h,g)==fk.periods(p)
        n+=1
        m=p//2;A=m//h;B=m//g;D=lcm(h,g);C=m//D
        k=D//gcd(h,g)
        assert A*B==C*C*k and gcd(A//C,B//C)==1 and D%k==0
        for t in divisors(k):
            u=gcd(t,A//C);v=t//u
            assert A%(u*C)==B%(v*C)==0 and u*v==lcm(u,v)==t
            assert lcm(u*C,v*C)==C*t
            cnt+=1
        # Independent integer comparison of C*Gamma to 21/8 times Y.
        z=41**3*k*k
        a=0;b=41*k+1
        while b-a>1:
            d=(a+b)//2
            if d**3*D>=z:b=d
            else:a=d
        G=C if 16*k*k<=D else min(min(A,B),C*F(b,16))
        V=max(C**3,min(min(A,B)**3,F((A*B)**2,m)))
        assert (8*G)**3<=21**3*V
    print('selector, subproducts',n,cnt)
def enumerate_logs(N):
    # For each exponent list test all subset sums, including whether a common
    # index is used on neither, both, or just one side. Repeated log entries
    # are *allowed* (the primes with those exponents can be distinct).
    half=N//2
    states=tot=qual=masks=rep=0
    trace=[]
    for B in range(1,N//5+1):
        for c in range((B-1)//2+1):
            low=N//2-1
            hi=half+3*B//2
            def rec(P,sub,data,q,start):
                nonlocal states,tot,qual,masks,rep
                states+=1
                if P>=low:
                    tot+=1
                    assert B*6>N
                if P>=max(4*B,low):
                    qual+=1
                    G=half+2*c-2*B
                    large=[t for t in data if t>G]
                    S=sum(data)-sum(large)
                    assert len(large)==5 and 16*B>3*N+8*c+4*S
                    assert all(x+y>half-B for x,y in combinations(large,2))
                    assert max(large)+S+2*c<B
                    for j,t in enumerate(large[:-1]):
                        if t==large[j+1]:
                            # A repeated prime would give the l^2 multiplier.
                            assert half-t-1>=B
                            rep+=1
                    for mask in range(32):
                        s=sum(t for i,t in enumerate(large) if mask>>i&1)
                        other=sum(large)-s
                        if 2*(c+max(s,other))>=N+B:continue
                        assert mask.bit_count() in (2,3)
                        masks+=1
                    trace.append((B,c,tuple(large),S))
                for t in range(start,hi-P+1):
                    # New singleton must first pass both charge inequalities.
                    if min(t,half-t)>=B or t+min(t,half-t)>=2*B:continue
                    nxt=sub|(sub<<t)
                    # Test forbidden subproduct intervals by bit sets. Include
                    # the quadratic test if stronger than the first.
                    q0=max(q,t)
                    limit=min(B,2*B-q0)
                    good=True
                    for i in range(3):
                        lo=max(0,limit-i*c)
                        up=half-limit-(c if i else 0)
                        if up>=lo and ((nxt>>lo)&((1<<(1+up-lo))-1)):
                            good=False;break
                    if good:rec(P+t,nxt,data+(t,),q0,t)
            rec(2*c,1,(),0,1)
    print('grid',N,'states',states,'large products',tot,'qualifying',qual,'axis choices',masks,'equal logs',rep)
    if trace:
        print('limits',min(trace),max(trace))
    return qual
if __name__=='__main__':
    bands()
    powers()
    assert enumerate_logs(100)>0
    assert enumerate_logs(128)>0
