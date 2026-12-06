#!/usr/bin/env python3
"""Independent bounded controls for the #3032/#3034 projections."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, isqrt, prod

X, H, V = 2**960, 2**640, 1024
p, q, f = 37, 41, 17
D = p*q


def isprime(n):
    return n > 1 and all(n%d for d in range(2,isqrt(n)+1))


def y(prime):
    return Q(prime+1,2*prime-1)


@dataclass(frozen=True)
class Row:
    z: int

    @property
    def top(self):
        return 11+216*self.z, 8+216*self.z

    @property
    def A(self):
        s,t = self.top
        return s*s+t*t

    @property
    def dot(self):
        s,t = self.top
        return 2*(s+t)

    @property
    def x(self):
        return Q(self.dot,self.A)

    @property
    def a0(self):
        return self.A+Q(36,self.A)-12

    def m(self,j):
        return self.A*j*j+2*self.dot*j+self.A-4

    def pair(self,j):
        s,t = self.top
        c,b = 2+j*s,2+j*t
        return (s-b,t+c),(s+b,t-c)

    def roots(self,r):
        return [j for j in range(r) if self.m(j)*(self.m(j)+24)%r==0]

    def m_mod(self,j,r):
        return ((self.A%r*j+2*self.dot%r)*j+(self.A-4)%r)%r

    def disk(self,j,Y):
        return self.A*(self.x+j)**2 <= Y-self.a0


def row_for(phase,multiple):
    for magnitude in range(50,109,2):
        for j in (-magnitude,magnitude):
            if Row(0).m(j)%216 != phase:
                continue
            base=next((z for z in range(p) if (Row(z).m(j)+multiple)%p==0),None)
            if base is None:
                continue
            outside=next(z for z in range(q) if Row(z).m_mod(j,q) not in (0,(-24)%q))
            residue=base+p*((outside-base)*pow(p,-1,q)%q)
            t=(isqrt(X//(4*(1+j*j)))-11)//216
            return Row(t-(t-residue)%D),j
    raise AssertionError("no exact native row")


def roots_and_gate(row, phase, j, multiple):
    s,t=row.top
    assert gcd(s,t)==1 and 2*(s-t)==6
    m=row.m(j)
    pair=row.pair(j)
    assert [sum(z*z for z in a) for a in pair] == [m,m+24]
    u,rem=divmod(m+multiple,p)
    assert rem==0 and (m+24-multiple)%p!=0 and m%216==phase
    forms=(u,p*u+(24 if multiple==0 else -24))
    assert tuple(sorted((p*forms[0],forms[1])))==(m,m+24)
    assert m*(m+24)%q!=0
    assert m==row.a0+row.A*(row.x+j)**2
    rts={}
    for r in (p,q,f):
        actual=row.roots(r)
        generic=4-2*(row.A%r==0)-((row.A-6)%r==0)-((row.A+6)%r==0)
        assert 0<len(actual)==generic<=4
        rts[r]=len(actual)

    bases=[i for i in range(108) if row.m_mod(i,216)==phase]
    marks=[]
    for base in bases:
        for a in range(base,108*D,108):
            value=row.m_mod(a,D)
            if value*(value+24)%D==0:
                marks.append(a)
    assert Counter(a%108 for a in marks)==Counter({a:rts[p]*rts[q] for a in bases})
    remaining=[a for a in range(108*p) if row.m_mod(a,216)==phase
               and row.m_mod(a,p) in (0,(-24)%p)]
    assert Counter(a%(108*p) for a in marks)==Counter({a:rts[q] for a in remaining})
    assert j%(108*p) in remaining and j%(108*D) not in marks
    restored=0
    for i in range(q*f):
        a=j+108*p*i
        val=row.m_mod(a,q*f)
        restored+=val*(val+24)%(q*f)==0
    assert restored==rts[q]*rts[f]
    negative_projection=-Q(rts[q],108*D)+y(f)*Q(restored,108*D*f)
    assert negative_projection==-Q(rts[q],108*D)*(1-y(f)*Q(rts[f],f))

    far=[a for a in range(j-54*p,j+54*p) if abs(a-j)>1 and a%(108*p) in remaining]
    assert far
    for a in far:
        residual=row.m(a)-m
        d=abs(a-j)
        assert residual==2*row.A*(row.x+j)*(a-j)+row.A*(a-j)**2
        assert abs(residual)<=2*row.A*abs(row.x+j)*d+row.A*d*d
    return m,rts,len(far)


def plateau_and_atoms(row,j,atom):
    # 6<loglog X<7 by 1/2<log 2<3/4, 8/3<e<11/4.
    assert Q(11,4)**6 < 960*Q(1,2) and 960*Q(3,4) < Q(8,3)**7
    height_scale=X//H
    lo,hi=Q(6*height_scale,256),Q(7*height_scale,256)
    full=height_scale//32
    one=full+Q(1,p)
    original=full+Q(1,D)
    assert hi < full < original < one < 2*lo
    assert int(108*D*full)%D==0
    assert gcd(int(108*D*one),D)==q and gcd(int(108*D*original),D)==1
    for Z in (atom-H,atom,atom-Q(1,3)):
        assert Q(X,3)<Z<X and row.a0<=Z-H
        for Y in (Z,Z+H):
            assert 16*Q(row.A,H**2)*36*(Y-row.a0) > (2*hi)**2
    assert int(row.disk(j,atom))-int(row.disk(j,atom-H))==1
    assert int(row.disk(j,atom+H))-int(row.disk(j,atom))==0
    assert not row.disk(j,atom-Q(1,3))


def split_bin(r):
    j=0
    while r**(2**(j+1))<=V:
        j+=1
    assert r**(2**j)<=V
    return j


def elementary(weights):
    polys=[Q(1)]
    for z in weights:
        polys=[a+z*b for a,b in zip(polys+[0],[0]+polys)]
    return polys


def at_values(bins, weights, include_correction):
    parts=[]
    for j,primes in enumerate(bins):
        coeff=elementary([weights[r] for r in primes])
        k=13+2*j
        parts.append((sum((-1)**r*c for r,c in enumerate(coeff[:k])),
                      coeff[k] if k<len(coeff) else Q(0)))
    basic=prod(u for u,v in parts)
    return basic-sum(v*prod(b for k,(b,_) in enumerate(parts) if k!=j)
                     for j,(_,v) in enumerate(parts)) if include_correction else basic


def letter_coefficients(row):
    primes=[r for r in range(5,V+1,4) if isprime(r)]
    bins=[[r for r in primes if split_bin(r)==j] for j in range(3)]
    assert set().union(*(set(b) for b in bins))==set(primes)
    weights={r:y(r)*Q(len(row.roots(r)),r) for r in primes}
    for a,b in ((37,41),(29,37)):
        marked={a,b}
        def mixed(correction):
            return sum((-1)**(2-i-k)*at_values(bins,weights|{a:i,b:k},correction)
                       for i in (0,1) for k in (0,1))
        factors=[]
        optional=Q(1)
        for j,primes_j in enumerate(bins):
            s=sum(r in marked for r in primes_j)
            ts=[weights[r] for r in primes_j if r not in marked]
            coeff=elementary(ts)
            k=13+2*j-s
            U=sum((-1)**a0*c for a0,c in enumerate(coeff[:k]))
            Vterm=coeff[k] if k<len(coeff) else Q(0)
            Qj=prod(1-z for z in ts)
            assert sum(ts)<=4 and all(0<=z<=Q(8,15) for z in ts)
            assert 0<=(-1)**(k-1)*(U-Qj)<=Vterm
            factors.append(((-1)**s*U,Vterm))
            optional*=Qj
        exact=prod(A for A,_ in factors)-sum(
            B*prod(C for k,(C,_) in enumerate(factors) if j!=k)
            for j,(_,B) in enumerate(factors))
        assert mixed(True)==exact and mixed(False)!=exact and optional!=exact
        print("mixed derivative and essential correction", (a,b),[split_bin(a),split_bin(b)])


def exceptional(s,t,g):
    A=s*s+t*t
    return A*((g*A)**2-(6//g)**2)


def check_exception_sum():
    rs=(5,17,37)
    for g in (1,3):
        values=[exceptional(s,t,g) for s in range(3,38,2) for t in range(-10,18,2)
                if gcd(s,t)==1]
        assert all(values)
        lhs=sum(prod(Q(r,r-2) for r in rs if E%r==0) for E in values)
        rhs=Q(0)
        for k in range(4):
            for choice in combinations(rs,k):
                d=prod(choice)
                rhs+=sum(E%d==0 for E in values)*prod(Q(2,r-2) for r in choice)
        assert lhs==rhs
        local={r:sum(exceptional(a,b,g)%r==0 for a in range(r) for b in range(r)) for r in rs}
        assert all(z<=6*r for r,z in local.items())
        d=5*37
        assert sum(exceptional(a,b,g)%d==0 for a in range(d) for b in range(d))==local[5]*local[37]
        print("positive row expansion",g,len(values),lhs,local)


def progression_roots():
    for sign in (-1,1):
        for r in (2,3,5,p,q):
            rho=sum(u*(p*u+sign*24)%r==0 for u in range(r))
            assert rho==(1 if (24*p)%r==0 else 2)<r
            for j in (1,2):
                modulus=r**j
                assert sum((p*u+sign*24)%modulus==0 for u in range(modulus))==(0 if r==p else 1)


def main():
    assert V==32**2 and H**3==X**2 and X==V**96
    progression_roots()
    check_exception_sum()
    for phase, multiple in ((73,0),(181,24)):
        row,j=row_for(phase,multiple)
        atom, counts, far=roots_and_gate(row,phase,j,multiple)
        plateau_and_atoms(row,j,atom)
        print("native phase, shift, branch, roots, far",phase,j,multiple,counts,far)
        if phase==73:
            letter_coefficients(row)
    print("PASS exact mixed coefficients, both projected fibers, actual logarithmic band and literal atoms")


if __name__=="__main__":
    main()
