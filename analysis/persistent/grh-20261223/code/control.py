"""Here: python3 -I -B -S code/control.py panel | cmp - code/receipts/control.txt"""
from math import gcd,prod,isqrt,ceil
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import fk
def panel():
    primes=list(fk.primes_upto(65537))
    first=[i for i in primes if 1000<i<=5000]
    second=[i for i in primes if 5000<i<=60000]
    q=primes[-1]
    assert q==65537 and 2*first[0]*second[0]*q>2**39
    small=prod(p for p in primes if p<=97)
    A=Counter();B=Counter();C=Counter()
    Z=1<<72;u=0;v=0;count=0;passed=0;rows=[];chosen=set()
    for r in first:
        for s in second:
            D=q*r*s;p=2*D+1
            if gcd(p,small)>1:continue
            passed+=1
            if not all(pow(k,D,p)==1 and all(gcd(pow(k,D//t,p)-1,p)==1 for t in (q,r,s)) for k in (9,25)):continue
            count+=1
            w=Z//(r*s)+1
            u+=w-1;v+=w
            A[r]+=w;B[s]+=w;C[s]+=(2*r-4)*w*w
            if len(rows)<24 or len(rows)<60 and s in chosen:
                rows.append((r,s,w));chosen.add(s)
    assert v==sum(A.values())==sum(B.values())==u+count
    t1=sum(w*w for w in A.values())
    t2=sum(4*w*w+C[s] for s,w in B.items())
    h=isqrt(t1+t2)+1
    extra=16*v*v+8*sum(r*w*w for r,w in [*A.items(),*B.items()])
    low=F(4*u,Z)
    high=F(v+2*h,Z)+F(extra,Z*Z)
    print('q axes',q,len(first),len(second),'candidates',len(first)*len(second),'filter',passed,'selected',count)
    print('active axes',len(A),len(B))
    print('Z, W lower, W upper',Z,u,v)
    print('B1, B2, upper root',t1,t2,h)
    print('upper offdiag',extra)
    print('q^2 times price, x1e15')
    print('base diag lower',int(low*10**15),'offdiag up',ceil(F(extra,Z*Z)*10**15),
          'paid up',ceil(high*10**15),'ratio up',ceil(high/low*10**15))
    print('full square up x1e24',ceil(high*10**24/q**2))
    # Fixed 60x60 independent ordered-pair checks of both products.
    assert len(rows)==60 and len(chosen)==24 and len(set(r for r,s,x in rows))>=3
    z=sum(x*y*(1 if r==t else 0) for r,s,x in rows for t,w,y in rows)
    L=Counter();H=Counter();M=Counter()
    for r,s,x in rows:
        L[r]+=x;H[s]+=x;M[s]+=(2*r-4)*x*x
    assert z==sum(v*v for v in L.values())
    d=sum(x*y*((2*r if r==t else 4) if s==w else 0) for r,s,x in rows for t,w,y in rows)
    assert d==sum(4*v*v+M[s] for s,v in H.items())
    f=16*sum(L.values())**2+8*sum(s*v*v for s,v in [*L.items(),*H.items()])
    assert f>=sum(x*y*(8*gcd(r*s,t*w) if r==t or s==w else 16) for r,s,x in rows
                  for t,w,y in rows if (r,s)!=(t,w))
    print('3600 ordered checks PASS')
if __name__=='__main__' and sys.argv[1]=='panel':panel()
