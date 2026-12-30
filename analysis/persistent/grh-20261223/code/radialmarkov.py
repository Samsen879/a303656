"""Here: python3 -I -B -S code/radialmarkov.py | cmp - code/receipts/radialmarkov.txt"""
from math import prod,ceil
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radial import fk,invI,tail,ds,fac
def par(l):
    if l>=37:return F(4,l),F(l-2,2*l)
    w=F(1,14) if l==3 else F(3,l) if l==5 else F(5,2*l) if l<=11 else F(2,l)
    return w,F({3:465,5:457,7:456,11:464,13:467,17:472,19:475,23:479,29:483,31:484}[l],1000)
def num(l,a,w):
    y=l-1;r=1 if a else (2 if l>=37 else F(4,3))
    G=3*y**3*a*(a+1)+6*a*y*y+6*y*(y+1)+w*(y**3*a*(a+1)*(2*a+1)+6*a*a*y*y+12*a*y*(y+1)+6*(y+1)*(y+2))
    return r*G,6*y*y*((a+1)*y+r)
def gap(l,a):
    w,h=par(l)
    x,y=num(l,a,w);X,Y=num(l,a+1,w)
    z=h*(1+w*(2*a+1))*y*Y-X*y+x*Y
    return z*(2*l*l if l>31 else 1)
def diff(v):
    d=[]
    while v:
        d.append(v[0]);v=[y-x for x,y in zip(v,v[1:])]
    return d
def verify():
    n=0
    for l in fk.primes_upto(31)[1:]:
        xs=diff([gap(l,a)for a in range(3,11)])
        ys=[gap(l,a)for a in range(3)]
        print('small',l,*par(l),'initial & differences',*ys,*xs[:5])
        assert min(xs+ys)>=0 and all(t==0 for t in xs[5:])
        n+=1
    for b in (0,1):
        rows=[diff([gap(l,a)for l in range(37,49)])for a in range(b,b+(8 if b else 1))]
        for k,col in enumerate(zip(*rows)):
            a=diff(col)
            assert min(a)>=0 and all(x.denominator==1 for x in a) and all(t==0 for t in a[5:])
            if k>=9:assert not any(a)
            if any(a):print("large",b,k,*a[:5])
            n+=1
    print("Newton coefficients",n,"PASS")
    # Direct finite moments plus exact geometric tails. Two tail comparisons straddling the join.
    steps=0
    for l in fk.primes_upto(307)[1:]:
        w,h=par(l);I=1/invI(l);t=F(1,l-1)
        for a in range(11):
            r=I if a==0 else 1
            b=a+4
            z=sum((1 if a==j==0 else I)*F(j+w*j*j,l**max(a,j)) for j in range(b))
            z+=I*F(1+t,l**b)*(b+t+w*(b*b+2*b*t+t+2*t*t))
            m=1+I*t if not a else F(I,l**a)*(1+a+t)
            x,y=num(l,a,w)
            assert z/m==F(x,y) and gap(l,a)>0
            steps+=1
    print("exact jump moments",steps,"PASS")
def inflate():
    Q=1<<24;z=1<<76
    B=z;A=ops=0
    for l in fk.primes_upto(Q)[1:]:
        t=(l-1)**2
        if l>97:
            A+=(B+t-1)//t
            ops+=1
        a,b=(4,3) if l<=31 else (2,1)
        B+=(B*a*(3*l-1)+t*b-1)//(t*b)
    H=tail(F(B,z),Q,6,F(2),0)
    total=F(A,z)+H
    print("Q, steps, product, finite, upper tail, total x1e15",Q,ops,
          *(ceil(x*10**15)for x in (F(B,z),F(A,z),H,total)))
    assert total<F('2.1')
    for k in [8,10,12,14,16,18,20,22,24,30,40]:
        print('level',k,'upper x1e18',ceil(total*10**18/2**k))
    print("positive products PASS")
@cache
def norm(l):
    return 1+F(3*l-1,(l-1)**2)/invI(l)
@cache
def mass(l,a):
    return (1+F(1,l-1)/invI(l) if a==0 else F(a+1+F(1,l-1),l**a*invI(l)))
@cache
def split(l,a,b):
    z=mass(l,a)*mass(l,b)/norm(l)
    k=F(1,l**max(a,b)*invI(l if a+b else 1))
    return z,k-z,int(a==b)*mass(l,a)-z
def matrices():
    n=0
    for l in fk.primes_upto(127)[1:]:
        h=par(l)[1];r=12
        # LDL using the full infinite stationary mass, vectors vanish after state 11.
        for tilt in (0,1):
            tab=[]
            for i in range(r):
                row=[]
                for j in range(r):
                    m,k,v=split(l,i,j)
                    row.append(h*v-k if tilt else k)
                tab.append(row)
            for i in range(r):
                assert tab[i][i]>0
                for j in range(i+1,r):
                    x=tab[j][i]/tab[i][i]
                    for k in range(i+1,r):tab[j][k]-=x*tab[i][k]
                n+=1
    print("strict finite pivots",n,"PASS")
    primes=[3,5,7,11]
    rows=[];vals=[]
    for a in product(range(3),repeat=4):
        t=prod(l**j for l,j in zip(primes,a));p=2*13*t+1
        if fk.is_prime(p):
            rows.append(a);vals.append((2*int(p%3==1)-1, int(p%5 in (2,3)),1))
    A=[F(0)]*16;B=[F(0)]*16;All=Total=F()
    for i,a in enumerate(rows):
        for j,b in enumerate(rows):
            z=sum(x*y for x,y in zip(vals[i],vals[j]))
            u=[split(l,x,y) for l,x,y in zip(primes,a,b)]
            All+=z*prod(x+y for x,y,w in u)
            Total+=z*prod((x+w)for x,y,w in u)
            for s in range(16):
                A[s]+=z*prod(y if s>>k&1 else x for k,(x,y,w) in enumerate(u))
                B[s]+=z*prod(w if s>>k&1 else x for k,(x,y,w) in enumerate(u))
    assert sum(A)==All and sum(B)==Total
    for s in range(16):
        t=prod(par(l)[1] for j,l in enumerate(primes) if s>>j&1)
        assert 0<=A[s]<=t*B[s]
    print("vector tensor",len(rows),len(A),"x1e12",ceil(All*10**12),ceil(Total*10**12),"PASS")
if __name__=='__main__':
    matrices()
    verify()
    inflate()
