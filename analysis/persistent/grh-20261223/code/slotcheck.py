"""Here: python3 -I -B -S code/slotcheck.py | cmp - code/receipts/slotcheck.txt
Uses a direct order certificate for every accepted prime. No GRH in this test.
"""
from collections import Counter
from math import gcd,lcm,prod
from random import Random
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selector import fk
P=fk.primes_upto(999)
S=prod(p for p in P if 3<=p<=97)
def prime(M,fac):
    p=2*M+1
    # Reject nonprimes before the direct verification.
    if gcd(p,S)>1 or pow(2,p-1,p)!=1 or not fk.is_prime(p):return False
    assert prod(t**i for t,i in fac.items())==M
    for t in [2]+list(fac):
        z=next(a for a in range(2,501) if pow(a,p-1,p)==1 and gcd(pow(a,(p-1)//t,p)-1,p)==1)
        assert z<p
    return True
def order(p,x,fac):
    h=p//2
    assert pow(x,h,p)==1
    for t in fac:
        while h%t==0 and pow(x,h//t,p)==1:h//=t
    assert all(h%t or pow(x,h//t,p)!=1 for t in fac)
    return h
def trial():
    rng=Random(47755)
    group={}
    for _ in range(100000):
        i=rng.randrange(P.index(101),len(P))
        q=P[i];L=[3,q]
        while prod(L)<2**59:L.append(P[rng.randrange(1,i+1)])
        m=prod(L);fac=Counter(L)
        p=2*m+1
        assert 2**60<p<2**70
        if p in group or not prime(m,fac):continue
        h,g=(order(p,x,fac) for x in (9,25))
        D=lcm(h,g)
        k=D//gcd(h,g)
        cat=max(t for t in L if D%t==0)
        assert m%D==0 and pow(3,D,p)==p-1 and p%12==7
        group[p]=D,cat,m//D,h,g,k
    return group
def divs(t):
    out=[1]
    for p in P[1:]:
        n=len(out);u=1
        while not t%p:
            t//=p;u*=p
            out.extend([v*u for v in out[:n]])
    assert t==1
    return sorted(out)
def admissible(T,q):
    assert T%q==0
    return T>=2**47 and T%3==0 and (not T%(q*q) or gcd(2*T+1,S)==1)
def fake(T):
    # A divisor or a Fermat failure. A real prime is never used here.
    n=2*T+1
    return gcd(n,S)>1 or pow(2,n-1,n)!=1
def split(D,q):
    u=1
    while D%q==0:D//=q;u*=q
    return D,u
def check(rows):
    used=set()
    t=Counter();lo=[];hi=[]
    for p in sorted(rows):
        D,q,C,h,g,k=rows[p]
        if q<=97:t['small']+=1;continue
        r,A=split(D,q)
        t['eligible']+=1
        assert p//2%q==0 and all(p//2%l for l in P if l>q)
        t['M']+=1
        d0,H0=split(p//2,q)
        assert d0%r==0 and H0%A==0 and d0//r*(H0//A)==C
        assert admissible(p//2,q) and not fake(p//2)
        if C>1:
            t['Mzero']+=10**6//C
            t['Mgraph']+=10**6*g//(p//2)
        if C==1:
            T=D;t['one']+=1
            if k>31:t['short']+=1
            if k>31 and g==D:t['full']+=1
        else:
            t['many']+=1
            if D%3:t['outside']+=1;continue
            if D<2**47:t['low']+=1;continue
            t['ready']+=1
            def possible():
                # Smallest discarded divisor first. Retain one or two top digits.
                for u in divs(r//3):
                    d=r//u
                    for H in [q,q*q]:
                        if H>A:continue
                        T=H*d
                        if T in used or not admissible(T,q) or not fake(T):continue
                        yield T
            T=next(possible(),0)
            if not T:continue
            t['match']+=1
            if T==D:t['equal']+=1
            if len(lo)<3 and T<D:lo.append((p,D,C,q,T))
            if len(hi)<3 and T==D:hi.append((p,D,C,q,T))
        assert T not in used and D%T==0 and admissible(T,q)
        d,H=split(T,q)
        assert r%d==0 and d%3==0 and H<=A
        # A homogeneous zero line costs H/A. Reserve up to theta=18/100
        # times the smaller uniform graph fraction in the companion table.
        t['zero']+=1;used.add(T)
        B=F(H,A)*(r//d)*(D//g)
        v=min(F(1),1/B)
        assert max(F(H,A),B*v)<=1
        t['graph']+=int(10**6*v)
        if C>1:
            t['graph2']+=int(10**6*v)
            t['Mmatched']+=10**6//C
            t['Mgraphmatched']+=10**6*g//(p//2)
        elif k>31:t['graphlong']+=int(10**6*v)
    assert t['eligible']+t['small']==len(rows) and t['match']+t['one']==len(used)
    assert t['outside']+t['low']+t['ready']==t['many']
    print('labels minp maxp',len(rows),min(rows),max(rows))
    print('totals, graphs x1e6 per prime floor',*sorted(t.items()))
    print('examples p D C q T',*(lo+hi))
def local():
    # Verify the cost ratio of deleting/adding input digits, including mixed
    # divisors, using arbitrary nonnegative kernels as well as literal lines.
    rng=Random(47899);n=k=0
    for r in [1,3,5,9,15,25,27,45]:
        a=[[rng.randrange(21) for _ in range(r)] for _ in range(r)]
        b=max(map(sum,a))
        for d in [1,3,5,7,9,15,21,25,27,35,45,75]:
            e=gcd(r,d);f=d//e
            high=[[max(a[i][j] for i in range(x,r,e) for j in range(y,r,e)) for y in range(e)] for x in range(e)]
            m=max(sum(high[i%e][j%e] for j in range(d)) for i in range(d))
            assert m==f*max(map(sum,high))<=f*(r//e)*b
            # For an old relation with one unit the surviving residues are
            # the disjoint union of f lifts, even if the two depths cross.
            for s in (0,1,2,5):
                for i in range(d):
                    assert sum((s*i-j)%e==0 for j in range(d))==f
                    for j in range(0,d,1+d//9):
                        assert sum((s*i-j-u*e)%d==0 for u in range(f))==int((s*i-j)%e==0)
                        k+=1
            n+=1
    print('local kernel pairs and lift checks',n,k)
if __name__=='__main__':local();check(trial())
