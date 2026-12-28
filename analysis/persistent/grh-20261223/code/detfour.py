"""From here: python3 -I -B -S code/detfour.py"""
from fractions import Fraction as F
from itertools import product,permutations
from pathlib import Path
from math import gcd,prod
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,divisors
bits=(2,3,5)
bands=[]
Zplus=F(1082324,10**6)
def det(r):
    n=len(r)
    a=[[r[(i-j)%n] for j in range(n)] for i in range(n)]
    den=sgn=1
    for k in range(n-1):
        if a[k][k]==0:
            s=next(i for i in range(k+1,n) if a[i][k])
            a[s],a[k]=a[k],a[s]
            sgn*=-1
        w=a[k][k]
        for i in range(k+1,n):
            x=a[i][k]
            for j in range(k+1,n):
                q,z=divmod(w*a[i][j]-x*a[k][j],den)
                assert not z
                a[i][j]=q
        den=w
    return sgn*a[-1][-1]
def direct(r):
    d=len(r)
    def sign(t):
        return -1 if sum(t[j]>v for i,v in enumerate(t) for j in range(i))%2 else 1
    return sum(sign(t)*prod(r[(i-v)%d] for i,v in enumerate(t)) for t in permutations(range(d)))
def bands_check():
    assert sum(F(1,i**4) for i in range(1,101))+F(1,3*100**3)<Zplus
    extra=Zplus*prod((1-F(1,r**4))/(1-F(1,r**12)) for r in bits)
    assert 1<extra<F(1001,1000)
    for t in product(range(2),repeat=3):
        a=prod(F(r**4,r**4-1)**v for r,v in zip(bits,t))
        bands.append((a,t))
    for (a,t),(b,w) in zip(bands,bands[1:]):
        assert 1001*a<1000*b
    print('bands',len(bands),'ratio upper',extra,'PASS')
def decide(p,d,vec):
    assert sum(vec)==p**4-p
    z=det(vec)
    if d<=5:assert z==direct(vec)
    assert z>0
    mass=F(z,(p**4-p)*p**(9*(d-1)//2))*Zplus**d
    flag,=[bits0 for al,bits0 in bands if al**d<=mass<(F(1001,1000)*al)**d]
    return flag
def sample(limit,cut):
    counts=Counter();allgroups=changes=checks=directs=flip=0
    for p in fk.inert_primes(7,limit):
        M=p//2
        b=next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in fac(p-1)))
        col=[]
        w=1
        for n in range(p-1):
            col.append(30*w*w*(p-w)**2-p**4)
            w=w*b%p
        assert w==1
        A=M//fk.order(9,p);B=M//fk.order(25,p)
        result=[1,1]
        ds=divisors(M)
        for d in ds:
            if d>cut:continue
            vec=[sum(col[i::d]) for i in range(d)]
            flag=decide(p,d,vec)
            expected=tuple(int(pow(t,(p-1)//d,p)==1) for t in bits)
            assert flag==expected
            assert (A%d==0)==bool(flag[1]) and (B%d==0)==bool(flag[2])
            counts[flag]+=1
            if d<=5:directs+=1
            if flag[1]:result[0]=max(result[0],d)
            if flag[2]:result[1]=max(result[1],d)
            if d>1 and flag[1:]==(0,0):
                # Spectral table stays fixed if a local prescription changes both orders.
                assert pow(3,d*((p-1)//d),p)==pow(5,d*((p-1)//d),p)==1
                flip+=1
            if d>1 and p<=131:
                # Replacing the enumeration generator by a unit power only permutes indices.
                k=next((u for u in range(2,d+1) if gcd(u,p-1)==1),p-2)
                new=[vec[(i*k)%d] for i in range(d)]
                assert decide(p,d,new)==flag
                changes+=1
        if M<=cut:
            assert tuple(result)==(A,B)
            allgroups+=1
        checks+=1
    print('p, full, d, naive determinant, relabel, new-both',checks,allgroups,sum(counts.values()),directs,changes,flip)
    print('histogram',*(counts[t] for a,t in bands))
    assert allgroups and flip and changes
if __name__=='__main__':
    bands_check()
    sample(8192,45)
