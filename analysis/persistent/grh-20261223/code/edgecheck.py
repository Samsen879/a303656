"""Here: python3 -I -B -S code/edgecheck.py
Independent tests for the positive weights and the log transfer.
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from math import prod,lcm
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac
import edgeweight as ew
from transferbit import Upper
from functools import cache

def tails():
    P=fk.primes_upto(2**22)
    Q=10**17
    r=Counter()
    for p in P:
        k=(p**8).bit_length()
        if k>18*8:
            r[k,1]+=(Q+p-2)//(p-1)
            r[k,2]+=(Q+p*p-1)//(p*p)
    tests=0
    for i in (1,2):
        for j in range(145,177):
            a=b=0
            for k in range(j,144,-1):
                a+=r[k,i]
                b+=ew.mass(k,i,k==j)
                assert a<=b*Q
                tests+=1
    print('prime bins to 2^22, primes, cumulative tests',len(P),tests)
@cache
def bit(p):
    return (p**256).bit_length()
def sample(f,t):
    # Log replaced by an additive integer weight. Each positive term is
    # checked before summation. Includes prime powers, not in the subset list.
    x=3**len(f)
    A=[(1,x,0,0,1,0)]
    for p in sorted(f):
        s=bit(p);r=p<=31
        A.extend([(v*p,w//3 if r else w,b+s,h+r*s,p,c+r) for v,w,b,h,q,c in A])
    S=sum(bit(p)*e for p,e in f.items())
    H=S-sum(map(bit,f))
    B=max(f)
    a=sum(w*(S-H-b) for v,w,b,h,q,c in A if v<=1<<t)
    d=sum(w*sum((3 if p<=31 else 1)*bit(p) for p in f if v%p==0 and v//p<=1<<t)
          for v,w,b,h,q,c in A if v<=B<<t)
    assert a==d
    extra=sum(w*(b+2*h) for v,w,b,h,q,c in A if v<=B<<t)
    assert extra>=d
    return A
def refill(f,A,u):
    H=prod(p**j for p,j in f.items()).bit_length()
    m=H-2*u
    assert m>0
    k=len(f)
    small=sum(p<=31 for p in f)
    c=0
    for i,(s,r) in enumerate(ew.params):
        v=1+r
        value=(1+s)**small*v**(k-small)
        # Enumerate with the number of selected primes rather than w.
        data=Counter()
        P=[p for p in f if p>31]
        for d,w,b,h,q,l in A:
            if d>1<<u:continue
            n=1
            while n<k and max(q,1)**n<=1<<m and (d**n<<m)>1<<(u*n) and 4*m>23*n:n+=1
            c=max(c,n)
            data[l,sum(d%p==0 for p in P),n]+=1
        total=sum(a*2*v**n*s**l*r**e for (l,e,n),a in data.items())
        assert total>=value
    return c
def examples():
    count=0
    for p in fk.primes_upto(2**16):
        if not fk.is_inert(p) or p<7:continue
        h,g=fk.periods(p);D=lcm(h,g)
        if D==1:continue
        sample(fac(D),p%9);count+=1
    R=Random(303656)
    P=fk.primes_upto(2**16)
    high=0
    for i in range(128):
        f={p:R.choice((1,1,1,2,3)) for p in R.sample(P[2500:],9)}
        if i%3:f.update({3:1+i%7,5:1+i%2})
        if not i%7:f[13]=1
        A=sample(f,24+i%20)
        for u in [36,45,55]:
            high=max(high,refill(f,A,u))
    print('genuine, synthetic, exponents, largest charge index',count,128,384,high)
def recompute(rows):
    # Evaluate the edge weighting by summing positive increments directly.
    u=Upper(rows)
    tests=0
    for i in (0,1):
        for b in (46,144,200,264,501):
            A=rows[b][i]
            for K in (1,2,4,15,59):
                for y in (36,52,80,129,263):
                    for w in (0,8,y-1):
                        a=A[min(w,ew.last)]
                        e=(a<<w)+sum(A[min(s,ew.last)]<<s for s in range(w,y))
                        z=(19*a*K+62*((e+(1<<y)-1)>>y)+20*K-1)//(20*K)
                        assert u.coef(i,b,w,y,K)==z
                        tests+=1
    print('harmonic error checks',tests)
if __name__=='__main__':
    tails()
    examples()
    recompute(ew.tables())
