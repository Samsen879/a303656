#!/usr/bin/env python3
"""Independent bounded arithmetic for the #3039 two-prime proof."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm

P, R = 37, 41
D = P*R
X, H = 2**960, 2**640


def isprime(n):
    return n>1 and all(n%k for k in range(2,isqrt(n)+1))


def ceil(x):
    return -((-x)//1)


def lift(a,p,b,q):
    return (a*q*pow(q,-1,p)+b*p*pow(p,-1,q))%(p*q)


@dataclass(frozen=True)
class Row:
    s: int
    t: int
    c: int
    b: int
    g: int = 1

    @property
    def n(self):
        return 6//self.g

    @property
    def A(self):
        return self.s*self.s+self.t*self.t

    @property
    def a0(self):
        return self.g*self.g*self.A+F(self.n*self.n,self.A)-12

    @property
    def x(self):
        return F(self.s*self.c+self.t*self.b,self.A)

    def bottom(self,j):
        return self.c+self.s*j,self.b+self.t*j

    def m(self,j):
        c,b=self.bottom(j)
        return self.g*self.g*self.A+c*c+b*b-12

    def gate(self,j,r):
        m=self.m(j)
        return m*(m+24)%r==0

    def check(self):
        assert self.s%2 and self.t%2==self.c%2==self.b%2==0
        assert self.s*self.b-self.t*self.c==self.n and gcd(self.s,self.t)==1


def affine(z):
    return Row(11+216*z,8+216*z,2,2)


def scaled(residue,target):
    z=(target-11)//216
    return affine(z-(z-residue)%D)


def near_controls():
    lo,hi=F(6*X,256*H),F(7*X,256*H)
    assert F(11,4)**6 < 960*F(1,2) and 960*F(3,4) < F(8,3)**7
    for phase in (73,181):
        for bp,bq in product((0,24),repeat=2):
            for j in sorted(range(-108,110,2),key=lambda j:(abs(j),j)):
                if not 50<=abs(j) or affine(0).m(j)%216!=phase:
                    continue
                zp=next((k for k in range(P) if (affine(k).m(j)+bp)%P==0),None)
                zq=next((k for k in range(R) if (affine(k).m(j)+bq)%R==0),None)
                if zp is not None and zq is not None:
                    break
            else:
                raise AssertionError("no independent assignment")
            row=scaled(lift(zp,P,zq,R),isqrt(X//(4*(1+j*j))))
            row.check()
            m=row.m(j)
            a=(P if bp==0 else 1)*(R if bq==0 else 1)
            b=D//a
            m0=m%D
            assert m0%a==(m0+24)%b==0 and m%216==phase
            c,d=m0//a,(m0+24)//b
            assert b*d-a*c==24 and (b*d+a*c)**2-4*a*b*c*d==576
            assert gcd(b,c)==gcd(a,d)==1
            u=(m-m0)//D
            assert (a*(b*u+c),b*(a*u+d))==(m,m+24)
            for r in (2,3,5,P,R,43):
                assert sum((b*k+c)*(a*k+d)%r==0 for k in range(r))==(1 if 24*D%r==0 else 2)<r
                assert sum((b*k+c)%(r*r)==0 for k in range(r*r))==int(b%r!=0)
                assert sum((a*k+d)%(r*r)==0 for k in range(r*r))==int(a%r!=0)
            assert m==row.a0+row.A*(row.x+j)**2
            for sign in (-1,1):
                xi=sign*(X//(32*H)+F(1,D))
                assert hi<abs(xi)<2*lo and gcd(int(108*D*xi),D)==1
            for Z in (m-H,m,m-F(1,3)):
                assert F(X,3)<Z<X and row.a0<=Z-H
                for Y in (Z,Z+H):
                    assert 576*row.A*(Y-row.a0)/H**2>(2*hi)**2
            def disk(Y):
                return row.A*(row.x+j)**2<=Y-row.a0
            assert disk(m) and not disk(m-H) and disk(m+H) and not disk(m-F(1,3))
            assert int(disk(m))-int(disk(m-H))==1 and int(disk(m+H))-int(disk(m))==0
            print("divided forms",phase,j,a,b,"resultant",b*d-a*c)


def origin(s,t,g):
    if gcd(s,t)!=1 or s%2==0 or t%2==1:
        raise ValueError("nonprimitive or wrong top parity")
    S=abs(s)
    k=-(3//g)*pow(t,-1,S)%S
    b=(3//g+t*k)
    assert b%s==0
    return Row(s,t,2*k,2*(b//s),g)


def local_marks(qs,u,g,chart,r):
    nprime=(6//g) if chart==0 else -(6//g)
    A=qs*qs+u*u
    marks=[]
    for z in range(r):
        for v in range(r):
            if (qs*v-u*z-nprime)%r:
                continue
            m=g*g*A+z*z+v*v-12
            if m*(m+24)%r==0:
                marks.append((z,v))
    assert 1<=len(marks)<=4
    return marks


def branches(qs,u,g,chart,p,r):
    return [(lift(z,p,w,r),lift(v,p,k,r))
            for (z,v),(w,k) in product(local_marks(qs,u,g,chart,p),local_marks(qs,u,g,chart,r))]


def inverse_coeff(qs,u,g,chart,D,mark):
    G=gcd(D,qs)
    J=D//G
    M=G*abs(qs)
    z,v=mark
    nprime=(6//g) if chart==0 else -(6//g)
    d=pow(J,-1,M)*(qs*(v%G)-nprime)%M
    e=-(z%J)*pow(J,-1,M)%M
    assert gcd(d,M)==gcd(nprime,qs)
    assert gcd(u,M)==1
    return G,J,M,z%J,d,e


def phase_bases(row):
    return {j for j in range(108) if row.m(j)%216 in (73,181)}


def pivot_controls():
    strata=set()
    false_samples=[]
    for Q0,chart,sigma in product((105,37**2,41,37*41,37**2*41),(0,1),(-1,1)):
        Q=Q0 if chart==0 else 2*Q0
        qs=sigma*Q
        g=3 if Q0 in (41,37*41) else 1
        for u in range(2 if chart==0 else 3,min(Q,350),2):
            if gcd(qs,u)!=1:
                continue
            row=origin(qs,u,g) if chart==0 else origin(u,qs,g)
            bases={row.m(j)%216:j for j in phase_bases(row)}
            if set(bases)=={73,181}:
                break
        else:
            raise AssertionError("no distinct native pivot control")
        row.check()
        G=gcd(D,Q)
        strata.add((G,chart,sigma))
        z0=row.bottom(0)[chart]
        left,right=-Q*(D//3)-11,Q*(D//2)+7
        jrange=sorted((F(left-z0,qs),F(right-z0,qs)))
        actual={row.bottom(j)[chart] for j in range(ceil(jrange[0]),jrange[1]//1+1) if row.gate(j,D)}
        predicted=set()
        holds=branches(qs,u,g,chart,P,R)
        assert len(holds)==len({j for j in range(D) if row.gate(j,D)})
        for mark in holds:
            GG,J,M,zstar,d,e=inverse_coeff(qs,u,g,chart,D,mark)
            assert G==GG
            A=ceil(F(left-zstar,J))
            B=(right-zstar)//J
            residue=(d*pow(u,-1,M)+e)%M
            first=A+(residue-A)%M
            results={zstar+J*k for k in range(first,B+1,M)}
            assert not predicted&results
            predicted.update(results)
        assert actual==predicted and actual
        for r in (P,R):
            if G%r:
                continue
            for phase,j0 in bases.items():
                hit=next(j0+108*k for k in range(D) if row.gate(j0+108*k,D))
                miss=next(hit+108*(D//r)*k for k in range(1,r)
                          if not row.gate(hit+108*(D//r)*k,r))
                z1,t1=row.bottom(hit)
                mark=(z1%D,t1%D) if chart==0 else (t1%D,z1%D)
                GG,J,M,zstar,d,e=inverse_coeff(qs,u,g,chart,D,mark)
                k_hit=(row.bottom(hit)[chart]-zstar)//J
                k_miss=(row.bottom(miss)[chart]-zstar)//J
                assert (row.bottom(miss)[chart]-zstar)%J==0
                assert (k_miss-k_hit)%Q==0 and (k_miss-k_hit)%M!=0
                assert row.m(hit)%216==row.m(miss)%216==phase
                assert row.gate(miss,D//r) and not row.gate(miss,D)
                false_samples.append((qs,u,G,r,phase,hit,miss))
    assert strata==set(product((1,P,R,D),(0,1),(-1,1)))
    print("signed pivot cases",len(strata),"tested shared false gates",len(false_samples))
    sample=next(row for row in false_samples if abs(row[0])%(P*P)==0 and row[2]==D)
    print("shared p-square and full-overlap false gate",sample)


def fft_field(M,R,D):
    omega_order=lcm(M,R,D)
    modulus=next(k*omega_order+1 for k in range(1,1000) if isprime(k*omega_order+1))
    factors=[r for r in range(2,isqrt(omega_order)+1) if omega_order%r==0 and isprime(r)]
    remaining=omega_order
    for r in factors:
        while remaining%r==0:
            remaining//=r
    if remaining>1:
        factors.append(remaining)
    for x in range(2,modulus):
        primitive=pow(x,(modulus-1)//omega_order,modulus)
        if all(pow(primitive,omega_order//r,modulus)!=1 for r in factors):
            break
    def e(d,k):
        assert omega_order%d==0
        return pow(primitive,(omega_order//d)*(k%d),modulus)
    return modulus,e


def completions():
    p,r,D,R=5,13,65,17
    for Q in (48,60):
        u0=11
        mark=branches(Q,u0,1,1,p,r)[0]
        G,J,M,zstar,d,bias=inverse_coeff(Q,u0,1,1,D,mark)
        field,e=fft_field(M,R,D)
        scaleR=pow(R,-1,field)
        scaleD=pow(D,-1,field)
        scaleM=pow(M,-1,field)
        def weight(u):
            A=Q*Q+u*u
            return (1+2*pow(R-2,-1,field)*int(A*(A-6)*(A+6)%R==0))%field
        coeff=[scaleR*sum(weight(a)*e(R,-k*a) for a in range(R))%field for k in range(R)]
        for u in range(-Q,Q+1):
            a=sum(coeff[k]*e(R,k*u) for k in range(R))
            b=scaleD*sum(e(D,k*(u-u0)) for k in range(D))
            assert a*b%field==weight(u)*(u%D==u0%D)
        h=12
        sequence=[(v,pow(v,-1,M)) for v in range(M) if gcd(v,M)==1]
        kloost=[sum(e(M,a*v+h*d*inv) for v,inv in sequence)%field for a in range(M)]
        def twist(u):
            return e(R,2*u)*e(D,u)%field
        direct=sum(twist(u)*e(M,h*d*pow(u,-1,M)) for u in range(-Q,Q+1) if gcd(u,M)==1)%field
        completed=0
        blocks=0
        for start in range(-Q,Q+1,M):
            block=range(start,min(start+M,Q+1))
            fourier=[scaleM*sum(twist(u)*e(M,-a*u) for u in block)%field for a in range(M)]
            completed+=sum(c*k for c,k in zip(fourier,kloost))
            blocks+=1
        assert blocks==ceil(F(2*Q+1,M))<=3
        assert completed%field==direct
        v= (d*pow(u0,-1,M)+bias)%M
        window=range(-M-8,M+16)
        coeffM=[scaleM*sum(e(M,-a*z) for z in window)%field for a in range(M)]
        assert coeffM[0]==len(window)*scaleM%field
        assert sum(c*e(M,a*v) for a,c in enumerate(coeffM))%field==sum(z%M==v for z in window)
        print("exact finite-field orthogonality",Q,G,M,blocks,"gcd amplitude",gcd(d,M))


def far_control():
    s1=next(i for i in range(1,P) if (i*i+1)%P==0)
    s2=next(i for i in range(1,R) if (i*i+1)%R==0)
    S=lift(-s1,P,s2,R)
    row=scaled((S-19)*pow(432,-1,D)%D,isqrt(X)//2)
    start=row.a0+F(row.A,4)
    assert F(X,3)<=start<=X and row.a0<=start-H
    modulus=108*D
    residue=lift(0,108,-S,D)
    center=F(1,2)-row.x
    j=residue+modulus*ceil((center-residue)/modulus-F(1,2))
    assert (j*j+1)%D==0 and row.gate(j,D) and row.m(j)%216==181
    assert row.m(j)-start>F(X*D,16)
    miss=next(j+108*R*k for k in range(1,P) if not row.gate(j+108*R*k,P))
    assert row.gate(miss,R) and not row.gate(miss,D) and row.m(miss)%216==181
    print("native far mark and one-prime false gate",D,j,miss,(row.m(j)-start)//X)


if __name__=="__main__":
    assert H**3==X**2 and X==32**192 and 32<=P<R<=64 and isprime(P) and isprime(R)
    near_controls()
    pivot_controls()
    completions()
    far_control()
    print("PASS independent near, shared-pivot, weighted-completion, and far controls")
