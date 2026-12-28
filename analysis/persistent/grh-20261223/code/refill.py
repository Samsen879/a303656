"""Here: python3 -I -B -S code/refill.py
Short squarefree majorants, parameters and primitive integer examples.
"""
from pathlib import Path
from itertools import product
from math import prod,ceil,gcd,log,exp
from functools import lru_cache
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import fk,loglo,loghi,up,ehi
from moments import einbounds
def rough():
    P=fk.primes_upto(31)
    U=prod(P)
    a=prod(1-F(1,p) for p in P)
    b=sum(loghi(p)/(p-1) for p in P)
    c=sum(loglo(p)/(p-1) for p in P)
    assert len(P)==11 and 1/a<7 and 0<a*c-F(1,4) and a*(b+1)+F(1,4)<1
    assert a*(b+1)+4096*ehi(-32)<F('4.2')*a
    assert a*prod(1+F(1,3*(p-1)) for p in P[1:])*ehi(F(1,31))<F('.242')
    t0=t1=0;L=10**12
    for j in range(14):
        def add(x,y):
            nonlocal t0,t1
            for n in range(x,y):
                if gcd(n,U)==1:t0+=L//n;t1+=(L+n-1)//n
        if not j:add(1,2)
        lo=F(t0,L)-a*loghi(1<<(j+1))
        add((1<<j)+1,(1<<(j+1))+1)
        hi=F(t1,L)-a*loglo(1<<j)
        assert lo>=0 and hi<=1
    assert F(32,100)*160>45+4 and ehi(4)<55 and sum(loghi(p) for p in fk.primes_upto(54))<45
    print('rough intervals',14,'alpha upper x1e12',ceil(a*L))
@lru_cache(None)
def E(m):
    b=F(m,20)
    return up(einbounds(b,64)[1]+max(F(0),F('.4')*(ehi(b)-1)-(F('1.52')+loglo(2)/2)*b)/4)
@lru_cache(None)
def ex(t):
    # Always round up, also at the very small exponential factors.
    if t<=-32:return F(1,10**13)
    return ehi(up(t))
L=24
def term(eta,v,i,m):
    beta=F(m,20)
    b=(1-2*eta)/(i-1)
    u=-F('.83')+E(m)-beta*(eta/b-1)
    val=b*ex(u)
    if i==L:
        q=2*ex(-beta*eta/(1-2*eta))
        if q>=1:return None
        val/=1-q
    return 2**i*val
def row(a,v):
    eta=F(a,100)
    r=F('.242')*(eta+(F('4.2') if v*eta>=32 else F(7))/v)
    assert isinstance(r,F)
    H=4*r;plan=[]
    for i in range(2,L+1):
        b=(1-2*eta)/(i-1)
        u=float(eta/b-1);step=float(eta/(1-2*eta))
        def score(m):
            t=m/20
            q=2*exp(-t*step) if i==L else 0
            if q>=1:return 1e100
            return exp(float(E(m))-t*u)/(1-q)
        # Floating optimizer selects an allowed parameter, never a bound.
        z=min(range(71),key=score)
        w=term(eta,v,i,z)
        assert w is not None and w>0
        if i<L:
            y=2**i*min(r,F('.242')*(b+F(7,v)))
            if y<w:z=-1;w=y
        H+=w;plan.append(z)
    return ceil(H*10**5),plan
def subtest(n,P,a,limit):
    # Scale all g(d) by 3^s where s counts the small primes of n.
    assert n>=prod(P)
    s=sum(p<=31 for p in P)
    goal=4**s*2**(len(P)-s)
    Y=n**a;D=n**(100-2*a)
    R=prod(P);k=0;A=sorted(P,reverse=True)
    while R**100>Y**2:
        R//=A[k];k+=1
    U=[(1,1,0)]
    for p in P:
        U.extend([(d*p,max(y,p),z+(p<=31)) for d,y,z in U])
    B=0;last=1
    for d,p,z in U:
        d1=d**100
        if d1>Y:continue
        u=1
        while u<k and p**(100*u)<=D and Y**u<d1**u*D:
            if limit:assert D.bit_length()>5*u*100
            u+=1
        last=max(last,u)
        B+=(2**(u+1))*3**(s-z)
    assert B>=goal
    return last
def tests():
    n=0;t=1
    for m in range(3,30001,2):
        P=list(fk.factorize(m))
        for a in (16,24,31,41,46):
            t=max(t,subtest(m,P,a,False));n+=1
    print('small uncut support',n,'deepest',t)
    Q=[];p=2**21+1
    while len(Q)<13:
        if fk.is_prime(p):Q.append(p)
        p+=2
    A=Q[:12];B=[3,7,23]+Q[:11]
    rows=[]
    for P in (A,B):
        x=prod(P)
        assert x>2**231
        rows.append(max(subtest(x,P,a,True) for a in range(16,47)))
    print('actual domain',len(rows)*31,'deepest',*rows)
def main():
    assert ehi(-32)<F(1,10**13)
    rough();tests()
    for v in (160,480):
        for a in range(46,15,-1):
            val,plan=row(a,v)
            print('raw',v,a,val,*plan)
    print('PASS')
if __name__=='__main__':main()
