#!/usr/bin/env python3
"""Replay: python3 -I -B -S code/sweep.py [optional output CSV for the small section]"""
from collections import Counter
import hashlib,sys
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,isqrt,prod
from pathlib import Path
from resource import RLIMIT_AS,setrlimit
sys.path.insert(0,str(Path(__file__).resolve().parent))
from polywindow import directions,crt
from energy import fk,Cell,direct,divisors

def code(x,y,v,l):
    return (x//3**v*5**l+y//5**v*3**l)%15**l

def rounds():
    # Codes with l digits have grid size 15^l, also on each row/column.
    trials=0
    for l in (1,2,3):
        N=15**l
        c=[code(x,y,0,l) for x,y in product(range(3**l),range(5**l))]
        assert sorted(c)==list(range(N))
        for q in (3,5):
            for t in range((15//q)**l):
                c=[code(*( (x,t) if q==3 else (t,x) ),0,l) for x in range(q**l)]
                for B,m in ((1,0),(1,N),(3,N//2),(4,N-1),(11,N//3)):
                    for j in range(B):
                        n=sum(m*j<=w*B<m*(j+1) for w in c)
                        assert abs(F(n,q**l)-F(m,N*B))<=F(1,q**l)
                        trials+=1
    # Verify conditional counts given arbitrary primary prefixes for a toy sweep.
    # Only free projective digits are needed after fixing the two charts.
    checked=0
    for cut in ((6,15),(9,15),(10,15)):
        K,L=cut
        digit=Counter()
        for a,b in product(range(3**3),range(5**3)):
            x,y,z=(code(a,b,j,1) for j in range(3))
            hit=0 if x<K else (1 if y<L else 2)
            digit[hit]+=1
            assert hit in (0,1)
        assert digit==Counter({0:K*225,1:(15-K)*225})
        for i,j in product(range(4),repeat=2):
            if min(i,j)>2:continue
            bins=Counter()
            for a,b in product(range(3**3),range(5**3)):
                x,y,z=(code(a,b,h,1) for h in range(3))
                if x>=K and y>=6:
                    bins[a%3**i,b%5**j,z//5]+=1
            for (_,_,_),v in bins.items():
                mass=F(v,3**(3-i)*5**(3-j))
                assert mass<=F(1,3)+F(1,3)
                if min(i,j)==0:
                    assert mass<=(1-F(K,15)+F(1,3))*(1-F(6,15)+F(1,3))*F(2,3)
                checked+=1
    print("sectors and prefix counts",trials,checked)

def ceilroot(x):
    return isqrt((x.numerator-1)//x.denominator)+1

def depletion():
    # Rounding on small grids and an independent check of the survivor update.
    tests=0
    for eps in (F(1),F(2,3),F(1,2),F(1,3)):
        for start in (3,5,10):
            rho=F(1)
            for j in range(start,50000):
                N=15**(2+len(str(j)))
                u2=eps**2/(j*j*rho)
                m=N if 4*u2>=1 else ceilroot(N*N*u2)
                theta=F(m,N)
                assert N*eps>=j and theta**2>=min(1,u2)
                assert theta<=F(2,3) or theta==1
                assert rho*theta**2<=4*eps**2/(j*j)
                if m!=N:
                    assert rho*theta**2>=eps**2/(j*j)
                rho*=1-theta
                tests+=1
                if not rho:break
            assert not rho
    print("depletion",tests)

def endpoint():
    for j in (24,32,64,128,256,1024,4096,8192):
        K=1<<j
        assert 9*K**10*K**38<=9*15**(16*j)
        H=K*K//2048
        assert K//32>=32*j
        assert 2**(2*j)*j**2<2**(32*j)
        assert 9*H*4*j*j<K**38
        assert (33*K//32)*2<3*(7*K//8)
        assert 2*K-isqrt(2*K)>33*K//32
        assert 1+5*j+5*4*j<=12*4*j
        assert F(2**17*(17+1),2**40)<1
    for n in (2,4,32,1024,10**20):
        J=2**16*n**4
        assert 4*(n*J)**3 < J**5
        assert 5*J.bit_length() < J
        assert (128*n*n*J).bit_length()<J//2
        assert 2*J**3<=J**5
    # Projective count and determinant agreement for small pairs.
    cases=0
    for a,b in ((1,1),(1,2),(2,1),(2,2),(3,2)):
        D=3**a*5**b
        w=list(directions(a,b))
        assert len(w)==8*D//5
        for u,v in product(range(-6,7),repeat=2):
            if gcd(u,v)!=1:continue
            for t in divisors(D):
                n=sum((x*v-u*y)%t==0 for x,y in w)
                assert n<=2*D//t
                assert n*prod(q+1 for q in (3,5) if t%q==0)*t==len(w)*prod(q for q in (3,5) if t%q==0)
                cases+=1
    print("direction counts and endpoints",cases)

def det(A,B):
    return A[0]*B[1]-A[1]*B[0]

def panel():
    # Low zero directions are exactly the pairs sharing one diagonal
    # projection but not both. A ray is paid for with 14 other labels.
    small=list(directions(1,1))
    a=[(x,y) for x,y in small if gcd(x-y,15) in (3,5)]
    b=[(x,y) for x,y in small if gcd(x-y,15)==1]
    h=[(x,y) for x,y in directions(2,2) if gcd(x-y,15)==1]
    assert (len(a),len(b),len(h))==(8,15,225)
    return [(15,u,0) for u in a]+[(15,u,k) for k,u in enumerate(b[1:],1)]+[(225,u,0) for u in h]

def real():
    marks=panel()
    # Use actual complete order and never assume that 9^D=25^D=1.
    rows=[];used=set()
    for D in (15,225):
        todo={pair:k for n,pair,k in marks if n==D}
        for m in range(350001,8000000,2):
            if m in used or not fk.is_prime(m):continue
            p=1+2*D*m
            if not fk.is_prime(p):continue
            x,y=pow(9,m,p),pow(25,m,p)
            if lcm(fk.order(x,p),fk.order(y,p))!=D:continue
            if pow(9,D,p)==1 or pow(25,D,p)==1:continue
            pair=next((v for v in todo if pow(x,v[0],p)==pow(y,v[1],p)),None)
            if pair is None:continue
            k=todo.pop(pair)
            A,B=pair
            assert all(p%l and m%l for l in range(2,isqrt(m)+1))
            assert all(p%l for l in range(isqrt(m)+1,isqrt(p)+1))
            h,g=fk.periods(p)
            assert lcm(h,g)==D*m and h%m==g%m==0
            E=crt(1,2*D,0,m)
            c,e=pow(3,E,p),pow(5,E,p)
            assert fk.order(c*c%p,p)==h//m and fk.order(e*e%p,p)==g//m
            assert pow(c,D,p)==p-1
            z=0 if not k else (pow(c,k+(1-k%2)*D,p)+pow(e,k+k%2*D,p))%p
            assert bool(z)==bool(k)
            rows.append((D,A,B,k,p,m,h,g,E,z))
            used.add(m)
            if not todo:break
        assert not todo
        print("panel",D,len(used),"last m",m)
    assert len(rows)==247
    P=prod(used)
    actual=direct(Counter(Cell(h,g) for _,_,_,_,_,_,h,g,_,_ in rows))
    projected=direct(Counter(Cell(h//m,g//m) for _,_,_,_,_,m,h,g,_,_ in rows))
    assert actual< F(1,10**8) and projected>1
    scale=10**15
    print("prices at scale",scale,"ceil actual",-(-actual*scale//1),
          "floor projected",projected*scale//1)
    table={(x,y) for x,y in product(range(225),repeat=2)}
    zero=set()
    for D,A,B,k,p,m,h,g,E,z in rows:
        # All prefix lifts represented by the global CRT exponents u,v.
        E0=P*pow(P,-1,450)
        assert E0%(2*D*m)==E
        r=[pow(3,(E0%(p-1))*(a+225*(1-a%2)),p) for a in range(225)]
        s=[pow(5,(E0%(p-1))*(a+225*(a%2)),p) for a in range(225)]
        assert all((r[a]+s[b])%p==0 for a,b in [(A,B)])
        if not k:
            # Verify the full 225 x 225 line by listing and counting rows.
            actual_hits={(a,b) for a,b in product(range(225),repeat=2) if (r[a]+s[b])%p==0}
            assert len(actual_hits)==225**2//D
            assert all((a*B-b*A)%D==0 for a,b in actual_hits)
            zero.update(actual_hits)
        else:
            assert all((r[a]+s[b])%p==z for a in range(k,225,15) for b in range(k,225,15))
        table={v for v in table if (r[v[0]]+s[v[1]])%p!=z}
    assert not table
    print("zero union",len(zero),"remaining after all",len(table))
    data="D,A,B,k,p,m,h,g,E,z\n"+"".join(",".join(map(str,row))+"\n" for row in rows)
    print("panel sha256",hashlib.sha256(data.encode()).hexdigest())
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(data)
if __name__=="__main__":
    assert __debug__
    setrlimit(RLIMIT_AS,(192<<20,192<<20))
    rounds()
    depletion()
    endpoint()
    real()
