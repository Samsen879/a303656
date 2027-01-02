"""Here: python3 -I -B -S code/edgeweight.py
Harmonic upper tails on an eighth-bit grid. Sums of 1/(p-1) over prime
bins above 2**18 are majorized cumulatively, not individually.
"""
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from math import ceil,prod
from hashlib import sha256
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from capacity import pow2_hi
from complement import loglo

S=2**120
finer=8
last=256
limit=64
small=18
grid=2**92
def top(x,y):
    return (x+y-1)//y

def bins():
    # Single primes through 255, then consecutive upper log bins.
    a=Counter();lo={}
    for p in fk.primes_upto(2**small)[1:]:
        k=(p**finer).bit_length()
        if p<256:
            yield (k,F(1,p-1),p,True)
        else:
            a[k]+=top(S,p-1)
            lo.setdefault(k,p)
    for k,A in sorted(a.items()):
        yield (k,F(A,S),lo[k],False)

@lru_cache(None)
def minus(k):
    j,r=divmod(-k,4*finer)
    return pow2_hi(r,4*finer)/(1<<(-j))
@lru_cache(None)
def delta(k,i):
    assert k>=small*finer and 1<=i<=2
    f=F(13,4) if i==1 else F(17,10)
    return f*minus(k*(4*i-3))*finer/k
@lru_cache(None)
def mass(k,i,end=False):
    # Upper bound for a cumulative measure when we sum to k/u, endpoints included.
    assert k>small*finer
    t=delta(k-1,i)-(0 if end else delta(k,i))
    if i==1:
        t+=F(1,k-1)
        t*=F(1<<small,(1<<small)-1)
    else:
        t+=(minus(4*(k-1))-minus(4*k)+F(1,2**80)) * finer / ((k-1)*loglo(2))
    assert t>0
    return F(ceil(t*grid),grid)
def step(k,x,y,E):
    # Positive majorant 1+x*t/(1-y*t), the shift per t being k units.
    a,b=x.numerator,x.denominator
    c,d=y.numerator,y.denominator
    assert 0<=y<1
    n=len(E)
    C=[top(a*E[0]*d,b*(d-c))]
    if c:
        for i in range(1,n):
            j=max(0,i-k)
            C.append(top(a*E[j]*d+c*C[j]*b,b*d))
    else:
        for i in range(1,n):C.append(top(a*E[max(0,i-k)],b))
    for i,t in enumerate(C):E[i]+=t

# Two columns, g and the square-root weight.
params=((F(1,3),F(1)),(F(154701,10**6),F(414214,10**6)))
def tables():
    steps=list(bins())
    n=last*finer+1
    A=[[S]+[0]*(n-1) for z in params]
    rows={}
    j=0
    def export(k,a):
        out=tuple(t[::finer] for t in a)
        for t in out:assert len(t)==last+1 and all(x>=y>=0 for x,y in zip(t,t[1:]))
        assert k not in rows
        rows[k]=out
    for k in range(1,small*finer+1):
        while j<len(steps) and steps[j][0]<=k:
            r,w,p,single=steps[j]
            j+=1
            for t,(a,b) in zip(A,params):
                x=w*(a if p<=31 else b)
                step(r,x,0 if single else x/2,t)
        export(k,A)
    assert j==len(steps)
    for k in range(small*finer+1,limit*finer+1):
        tmp=[t.copy() for t in A]
        for Z,end in [(tmp,True),(A,False)]:
            for t,(a,b) in zip(Z,params):
                x=b*mass(k,1,end)
                step(k,x,x/2,t)
        export(k,tmp)
    return rows

def check(R):
    assert F(13,4)*loglo(2)>F(225,100)
    assert F(17,10)*loglo(2)>F(117,100)
    assert (1+params[1][0])**2>=F(4,3) and (1+params[1][1])**2>=2
    # All squarefree odd d up to 2**16 by a separate sieve.
    P=fk.primes_upto(2**16)
    sp=[0]*2**16
    for p in reversed(P):
        for n in range(p,len(sp),p):sp[n]=p
    A=Counter()
    for n in range(1,2**16,2):
        i=n;phi=1;b=1;c=e=0
        while i>1:
            p=sp[i];b=p.bit_length()
            i//=p;phi*=p-1
            if i%p==0:break
            if p<=31:c+=1
            else:e+=1
        else:
            s=n.bit_length()-1
            for ri,(x,y) in enumerate(params):
                A[b,s,ri]+=int(S*x**c*y**e/phi)
    tests=0
    for b in range(1,17):
        for ri in range(2):
            m=0
            for s in reversed(range(16)):
                m+=sum(A[i,s,ri] for i in range(1,b+1))
                assert m<=R[b*finer][ri][s]
                tests+=1
    print('squarefree d below 65536, comparisons',tests)
    assert prod(P[1:11])<2**37 and P[10]==31
    for b in (8,16,24,28,32,36,40,48,64):
        print('b',b,'x1e8',*(top(x[k]*10**8,S) for k in (0,64,96,128) for x in R[b*finer]))
    print('SHA256 ceil rows',sha256(repr(R).encode()).hexdigest())
if __name__=='__main__':
    check(tables())
