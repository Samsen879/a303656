# Replay: python3 -I -B -S code/thinread.py | cmp - code/receipts/thinread.txt
"""Arithmetic checks for THINREAD, not an enumeration of the remote supports."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors
from raygauss import modulo,lm
from orbitmatch import units,phi,div,mu
from complement import loghi,loglo


def constants():
    J=128
    assert loghi(2**13)<F(3,4)*J
    assert loghi(16*(45*J+1)*4)+F(13,4)*J-16*J*loglo(4)<-14*J
    assert loghi(2*(5*J+320*J))<2*J
    assert 16*loglo(2)>10
    assert loghi(100*J)<49*J
    assert 576*16*4096<2**26
    assert 12*16*4096<2**20
    assert 3*loghi(J)<F(J-1,4)
    assert 126*2**26<2**33
    assert 18*27*2**20<2**29
    assert (F(1,2)-loghi(2)/128)**2>F(1,5)
    assert 5*2**29+2<2**32
    print("kernel, Selberg, dyadic, sparse bounds PASS")


def paired(m):
    qs=[p**a for p,a in fk.factorize(m).items()]
    L=lcm(*(phi(q) for q in qs))
    loc=[]
    for q in qs:
        g=next(g for g in units(q) if lm(g,q)==phi(q))
        loc.append({pow(g,j,q):j*(L//phi(q)) for j in range(phi(q))})
    data=list(product(*(range(phi(q)) for q in qs)))
    assert len(data)==phi(m)
    def chars(x):
        d=[i[x%q] for i,q in zip(loc,qs)]
        return tuple(sum(a*b for a,b in zip(d,w))%L for w in data)
    vals={x:chars(x) for x in units(m)}
    cases=single=multi=0
    for t in div(m):
        if t==1:continue
        ker=[x for x in vals if x%t==1]
        reps=set(tuple(vals[x][i] for x in ker) for i in range(len(data)))
        assert len(reps)*phi(t)==phi(m)
        for k,x in enumerate(ker):
            q=ker.index(pow(x,-1,m))
            chosen={k,q}
            if len(chosen)==1:single+=1
            else:multi+=1
            for j in range(len(ker)):
                h=[0]*L
                for f in reps:
                    assert (f[k]+f[q])%L==0
                    for a in chosen:
                        h[(f[j]-f[a])%L]+=1
                h[0]-=len(reps)*(j in chosen)
                assert not any(h) or not any(modulo(h))
                cases+=1
    return cases,single,multi


def kernel():
    rows=[paired(m) for m in (3,9,15,21,27,35,45,63,75,81,105,135,189,225)]
    print("inverse-class restrictions and targets",*map(sum,zip(*rows)))


def actual():
    tests=queries=examples=0
    for p in fk.primes_upto(25000):
        if p<=5 or p%4!=3:continue
        M=p//2
        for b,expected in zip([9,25],fk.periods(p)):
            prodpart=1
            for l,a in fk.factorize(M).items():
                e=0
                for k in range(1,a+1):
                    bit=pow(b,M//l**k,p)==1
                    e+=bit
                    queries+=1
                prodpart*=l**e
            assert expected*prodpart==M
            tests+=1
        if p>=120:continue
        m=M*prod(l for l in fk.primes_upto(p-1) if l!=2)
        assert gcd(p,m)==1
        for l in fk.primes_upto(p-1):
            if l==2:continue
            assert m%(l*M)==0
            for r in {p,pow(p,-1,m)}:
                assert r%M==1 and (r-1)%(l*M)!=0
                examples+=1
    print("true axes",tests,"queries",queries,"cofactor congruences",examples)


def selberg():
    checks=0
    for m in (3,5,15,45,63,75,105,245):
        for z in (2,3,4,8,15,35,127,229):
            G=sum(F(1,phi(d)) for d in range(1,z+1) if gcd(m,d)==1 and mu(d))
            U=sum(F(1,v) for v in range(1,z+1) if gcd(m,v)==1)
            allv=sum(F(1,v) for v in range(1,z+1))
            assert G>=U>=F(phi(m),m)*allv
            checks+=1
    print("radical and coprimality comparisons",checks,"PASS")


if __name__=='__main__':
    constants()
    kernel()
    actual()
    selberg()
