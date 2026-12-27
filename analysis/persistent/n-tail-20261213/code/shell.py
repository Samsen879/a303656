#!/usr/bin/env python3
"""Here: python3 -I -B -S code/shell.py code/receipts/shell*.txt"""
from fractions import Fraction as F
from math import comb,gcd,lcm,ceil,prod
from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
from energy import fk,fac,divisors
from log_gap import log_int
from gap_sum import root

def analytic():
    assert 25**100<3**293
    assert F(513,512)*F(4,9)*(5000**2+16000+F(9,4))<F(8080**2*50,293)
    assert F(8080,5000)*(1+F(1026,3**100))<F(1616001,10**6)
    assert F(93,100)**100*3**7>1
    assert log_int(3)[0]>F(109,100) and F(46*109,10000)>F(1,2)
    assert F(5,2*200)<F(1,50) and 200<3**5
    print('analytic constants PASS')

def blocks(path):
    lines=Path(path).read_text().splitlines()
    assert lines[0]=='A D bits_a bits_b guaranteed_gap_bits a_mod b_mod'
    rows=[tuple(map(int,t.split())) for t in lines[1:]]
    A=first=rows[0][0]
    assert first>=200
    # Log gap attested by the standalone GMP computation.  For the last
    # twelve rows use the stronger a>8080*3^d check on the old receipts.
    small=[]
    for a,d,h,j,g,u,v in rows:
        assert a==A and d>0 and h>=j>0 and g>0 and 0<=max(u,v)<1000000007
        small.append((a,d))
        A+=d
    assert A==785823
    log23=log_int(3,50)[1]/log_int(2,50)[0]
    assert 2*8080<3**10 and 2*8080*1026<3**20
    old=(base/'receipts'/'gap32.txt').read_text().splitlines()
    assert len(old)==33
    for row in old[21:]:
        d,h,j,g,u,v=map(int,row.split())
        assert A>=2*d+50 and h-1>13+d*log23
        small.append((A,d));A+=d
    assert A==101521867
    cost=0
    for a,d in small:
        w=F(4*d,(2*a+1)*(2*a+2*d+1))
        logr=F(ceil(log_int(a,18)[1]/log_int(3,18)[0]*10**9),10**9)
        factor=2-logr/(2*a)
        assert factor>F(198,100)
        cost+=F(1616001,10**6)*root(w)/factor
    error=F(50,99*first)*root(F(1,first))+F(200,7)*F(93,100)**(first+1)
    tail=F(5671,1000)*root(F(1,A-19))
    mass=cost+error+tail
    u=F(4,129140163)
    fee=F(4,3)*(u+mass)**2
    both=fee+F(4451445479720493,10**18)
    print('A blocks costs error tail mass fee both (ceil times 10^12)',
          first,len(small),*[ceil(t*10**12) for t in (cost,error,tail,mass,fee,both)])
    bounds={206:181710963027,207:181268184997,228:172357250861,229:172083860954,
            240:167806084962,287:153011204931}
    if first in bounds:assert ceil(mass*10**12)==bounds[first]
    if first==207:assert fee<F(11,250)
    if first==229:assert both<F(11,250)
    return first,mass,both

def toy(layers,X,Y):
    # Match 9 lifts by differences of Hasse coefficients for each base class.
    R=sum(4*(3**(2*(d-1)))*m*(m+1) for d,m,ps in layers)
    assert all(d>=1 and m>=1 for d,m,ps in layers)
    terms=[]
    while len(terms)<=R+1:
        b=max([u+3*v for u,v in terms],default=-1)+1
        terms.extend((b-3*j,j) for j in range(b//3+1))
    if R==8:terms=[(u,v) for u in range(3) for v in range(3)]
    piv={}
    nrow=0
    for d,m,ps in layers:
        n=3**d;r=n//3
        for i in range(m):
            for j in range(m-i):
                rows=[{} for _ in range(n*n)]
                for k,(u,v) in enumerate(terms):
                    val=F(comb(u,i)*comb(v,j))
                    if val:rows[(u%n)*n+v%n][k]=val
                for h in range(n*n):
                    a,b=divmod(h,n)
                    z=a%r*n+b%r
                    if z==h:continue
                    nrow+=1
                    row=rows[h].copy()
                    row.update({k:-t for k,t in rows[z].items()})
                    while row:
                        t=min(row);val=row[t]
                        if t not in piv:
                            piv[t]={k:c/val for k,c in row.items()}
                            break
                        for k,c in piv[t].items():
                            v=row.get(k,0)-c*val
                            if v:row[k]=v
                            elif k in row:del row[k]
    assert nrow==R
    # Positive test on a polynomial nonzero at (1,1) when possible.
    best=None
    for key in range(len(terms)):
        if key in piv:continue
        q={key:F(1)}
        for k in sorted(piv,reverse=True):
            q[k]=-sum((q.get(i,0)*x for i,x in piv[k].items()),F(0))
        den=lcm(*(v.denominator for v in q.values()))
        P={terms[k]:int(den*v) for k,v in q.items() if v}
        Z=sum(c*X**u*Y**v for (u,v),c in P.items())
        if Z:
            best=Z,P
            if sum(P.values()):break
    assert best is not None
    Z,P=best
    for d,m,ps in layers:
        n=3**d
        for p in ps:
            assert fk.is_inert(p) and lcm(fk.order(X%p,p),fk.order(Y%p,p))==n
            M=p**m
            U,V=pow(X,p**(m-1),M),pow(Y,p**(m-1),M)
            for i in range(m):
                for j in range(m-i):
                    assert sum(c*comb(u,i)*comb(v,j)*pow(U,u,M)*pow(V,v,M)
                               for (u,v),c in P.items())%M==0
            assert Z%M==0
    return nrow,len(piv),len(P),int(sum(P.values())!=0)

def test_toy():
    tests=[]
    for x,y in [(-3,25),(-27,25**3)]:
        raw={}
        for p in fk.inert_primes(7,5000):
            D=lcm(fk.order(x%p,p),fk.order(y%p,p))
            if D in (3,9):raw.setdefault(D,[]).append(p)
        for a,b in [(1,0),(2,0),(3,0),(7,0),(0,1),(1,1),(2,1),(3,1)]:
            layers=[(d,m,raw.get(3**d,[])) for d,m in enumerate([a,b],1) if m]
            tests.append(toy(layers,x,y))
    assert any(t[3] for t in tests)
    print('Hasse checks rows/rank/terms/nonzero at identity',tests)

def sieve():
    count=0
    for z in (1,5,7,15,26,47,83):
        ds=[d for d in range(1,z+1) if gcd(d,6)==1 and all(e==1 for e in fac(d).values())]
        phi={d:prod(p-1 for p in fac(d)) for d in ds}
        G=sum(F(1,phi[d]) for d in ds)
        assert G>=sum(F(1,i) for i in range(1,z+1) if gcd(i,6)==1)>=log_int(z)[0]/3
        lam={d:sum(F((-1)**len(fac(d))*d,phi[e]) for e in ds if e%d==0)/G for d in ds}
        assert max(map(abs,lam.values()))==lam[1]==1
        assert sum(lam[d]*lam[e]/lcm(d,e) for d in ds for e in ds)==1/G
        for k in (4,5,6,7):
            for M in (1,2,3,19,200,501):
                seq=[1+2*3**k*m for m in range(1,M+1,2)]
                W=sum(sum(a for d,a in lam.items() if p%d==0)**2 for p in seq)
                assert sum(all(p%t for t in fk.primes_upto(z)) for p in seq)<=W<=len(seq)/G+z*z
                count+=1
    print('Selberg checks',count)

if __name__=='__main__':
    assert __debug__
    analytic()
    for path in sys.argv[1:]:blocks(path)
    test_toy();sieve()
