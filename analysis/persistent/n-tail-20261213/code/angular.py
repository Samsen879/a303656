#!/usr/bin/env python3
"""Replay: python3 -I -B code/angular.py (after code/gap_cert.cpp)"""
from fractions import Fraction as F
from math import comb,gcd,lcm,prod,ceil
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from gap_sum import K,S,root
from log_gap import log_int
from energy import fk


def pure():
    z=F(0)
    for k in range(1,21):
        d=0
        while 3**d<7*k:d+=1
        z+=(2+F(1,14*k))/(28*k-d)
    assert 3**14<5000000 and 14*21>287
    A=287
    p=F(0)
    for line in (here/'receipts'/'gap32.txt').read_text().splitlines()[1:]:
        d=int(line.split()[0])
        assert d==min((A-50)//2,S)
        p+=F(5,2)*root(F(1,A*A)+F(d,14*A*(A+d)))
        A+=d
    assert A==101521867 and K<2**47*A
    m=F(5,2)*root(F(1,S*S)+F(1,14*S))*(33+F(S,A))
    last=1080*root(root(F(1,K)))
    extra=(p+m+last+F(1,287**3)+F(1,28*287**2))*F(250,491)
    assert z+extra<F(344,1000)
    print('pure q, up x1e12',*[ceil(t*10**12) for t in (z,p,m,last,extra,z+extra)])


def constants():
    assert F(97*561,96)<F(83**2,12)
    assert F(83,2)<=42 and 386*42<2**14
    assert 2*42+11<152 and 386*42<2**14
    assert 2**22*4*4==2**26
    assert 4096**2==2**(50-26)
    assert 63**2<=4095 and F(13,12)**8<2
    assert 287**500<3**(9*287)
    a=F(250,491)
    # max s/w=1/14; near levels only used at s/w <= 1/(4*(38+log w)).
    far=a/F(14)*(F(21,8)*F(1001,1000)*F(13,63)+F(2,14**2*2**100))
    near=a*(F(21,8)/4+F(2,4*38*14**2))
    assert far<F(20,1000) and near<F(335,1000)
    assert F(344,1000)+far<F(364,1000)
    print("zero fast/near x1e12 up",ceil(far*10**12),ceil(near*10**12))
    # Nonzero bounds
    L=5000000
    assert log_int(L,50)[0]>15
    # Upper bound via a rational partial sum for exp(16).
    assert sum(F(16**j,1)/prod(range(1,j+1)) for j in range(38))>L
    assert 9**7<L and L**2>300**3
    assert F(25,81)<F(31,100) and 170**3<L and F(2,169)<F(2,100)
    assert F(481,1000)**3>F(1,9)
    assert sum(F(66,100)**j/prod(range(1,j+1)) for j in range(8))>F(1000,519)
    nonzero=F(41,20)*F(33,10)*F(31,100)*F(102,100)*F(66,100)/15
    assert 2*(F(1,15)+F(1,7))*(F(1,15)+F(8,7))<1
    u=F(1,L)
    harm=16**2*u*(1+u)/(1-u)**3
    assert harm<F(1,10000) and nonzero+harm<F(95,1000)
    print('nonzero first,harmonic,all x1e12 up',*[ceil(t*10**12) for t in (nonzero,harm,nonzero+harm)])
    assert F(1,L**2)+F(364+95,1000)<F(46,100)


def key(u,v,d,r,A,B):
    return u%d,v%d,(B*(u//d)+A*(v//d))%r


def small(q,t,A,B,cells):
    # Exact sparse Gaussian elimination for tiny native angular examples.
    L=q**t
    X,Y=9**L,25**L
    dim=sum(d*d*r*m*(m+1)//2 for r,d,m,primes in cells)
    pts=[]
    s=0
    while len(pts)<=dim:
        pts.extend(((s-3*v)//2,v) for v in range(s//3+1) if (s-3*v)%2==0)
        s+=1
    pivots={}
    for r,d,m,primes in cells:
        assert gcd(A,B,r)==1
        grouped={}
        for n,(u,v) in enumerate(pts):
            grouped.setdefault(key(u,v,d,r,A,B),[]).append(n)
        assert len(grouped)<=r*d*d
        for ii in grouped.values():
            for i in range(m):
                for j in range(m-i):
                    row={k:F(comb(pts[k][0],i)*comb(pts[k][1],j)) for k in ii}
                    row={k:v for k,v in row.items() if v}
                    while row:
                        h=min(row)
                        a=row[h]
                        if h not in pivots:
                            pivots[h]={k:v/a for k,v in row.items()}
                            break
                        for k,v in pivots[h].items():
                            w=row.get(k,0)-a*v
                            if w:row[k]=w
                            else:row.pop(k,None)
    e=next(i for i in range(len(pts)) if i not in pivots)
    sol={e:F(1)}
    for h in sorted(pivots,reverse=True):
        sol[h]=-sum((sol.get(j,0)*c for j,c in pivots[h].items()),F(0))
    den=lcm(*(x.denominator for x in sol.values()))
    coeff={pts[k]:int(den*v) for k,v in sol.items() if v}
    val=sum(a*X**u*Y**v for (u,v),a in coeff.items())
    assert val
    total=1
    for r,d,m,primes in cells:
        for p in primes:
            assert fk.top_prime(p)==q and lcm(*fk.periods(p))==r*d*L
            assert pow(X,d*A,p)==pow(Y,d*B,p) and p%4==3
            assert gcd(total,p)==1
            mod=p**m
            total*=mod
            x=pow(X,p**(m-1),mod)
            y=pow(Y,p**(m-1),mod)
            assert (X-x)%p==0 and (Y-y)%p==0
            assert pow(x,r*d,mod)==pow(y,r*d,mod)==1
            assert pow(x,d*A,mod)==pow(y,d*B,mod)
            # Direct Hasse derivatives at the lifted point, independent of key().
            for i in range(m):
                for j in range(m-i):
                    assert not sum(a*comb(u,i)*comb(v,j)*pow(x,u,mod)*pow(y,v,mod)
                                   for (u,v),a in coeff.items())%mod
    assert not val%total
    print('native q,t,A,B,rows,rank,terms,modulus bits',q,t,A,B,dim,len(pivots),len(coeff),total.bit_length())


def angles():
    for n in (3,5,7,9,15,25,27,35,45):
        for A in range(n):
            for B in range(n):
                if gcd(A,B,n)!=1:continue
                ker={(u,v) for u in range(n) for v in range(n) if (B*u+A*v)%n==0}
                assert len(ker)==n and ker=={(j*A%n,-j*B%n) for j in range(n)}
    small(11,1,1,0,[(1,1,7,[23,67])])
    small(5,1,1,2,[(1,1,6,[11]),(3,1,4,[31])])
    small(5,1,1,18,[(1,1,4,[11]),(27,1,2,[271])])
    small(5,1,1,0,[(1,1,4,[11]),(3,5,2,[151])])
    small(5,2,1,0,[(3,1,5,[151]),(1,5,2,[251]),(9,5,1,[2251])])
    small(7,1,1,7,[(3,1,5,[43]),(5,1,4,[71])])
    print("angular quotient and prime-power tests pass")


if __name__=="__main__":
    assert __debug__
    pure()
    constants()
    angles()
