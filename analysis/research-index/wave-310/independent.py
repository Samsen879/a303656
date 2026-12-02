"""Independent tangent-line bounds and Q4 local arithmetic controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod


def ceil(n,d):
    return -(-n//d)


def convergent(n,d,limit):
    p,op,q,oq=1,0,0,1
    while d:
        t,r=divmod(n,d)
        q1=t*q+oq
        if q1>limit:
            break
        p,op,q,oq=t*p+op,p,q1,q
        n,d=d,r
    return p,q


def tangent():
    k=22610
    B,C=3**92378,3**k
    A,S=(B-C)//2,(B+C)//2
    Q=169*A*S
    H=isqrt(169*(isqrt(2*B*B+25)**2-B*B))
    assert H<=13*B and 30*B*B<Q<43*B*B
    assert 2*B*(2*B+H)<Q
    n,rem=divmod(65*B,8)
    assert 0<rem<8
    w=3**45660//2
    lo,hi=n-w+1,n+w
    D=hi-lo
    assert 0<lo<n-14*C*C+1<n+14*C*C<hi<H
    assert D+1==3**45660-1 and D+1>10**208*28*C*C
    assert gcd(A,S)==C and (A%32,S%2)==(16,1)
    assert A%13==0 and A%169!=0 and S%13!=0
    counts=[]
    for s,t in [(lo,hi),(-hi,-lo)]:
        L=(isqrt(s*s+4*Q)+s)//2
        L+=L*(L-s)<Q
        U=(isqrt(t*t+4*Q)+t)//2
        assert 2*B<L<=U and U-L<=D
        assert (L-1)*(L-1-s)<Q<=L*(L-s)
        assert U*(U-t)<=Q<(U+1)*(U+1-t)
        M=(L+U)//2
        delta=max(M-L,U-M)
        count=0
        for lo3,hi3 in ((1,k-1),(k+1,2*k-1)):
            for a in range(lo3,hi3+1,600):
                b=min(a+599,hi3)
                X,Y=2*13**3*3**a,2*3**(2*k-b)
                assert Q%(X*Y)==0
                i0,i1=ceil(L,X),U//X
                N=3**16*(i1-i0+1)
                assert i1>i0
                den=M*M*Y
                p,q=convergent(Q*X,den,N)
                assert 1<=q<=N and gcd(p,q)==1
                err=den*p-q*Q*X
                assert abs(err)*(N+1)<=den
                first=q*2*Q*M+err*i0
                last=first+err*(i1-i0)
                down,up=min(first,last),max(first,last)
                # Curvature is nonnegative. This compares the two exact
                # rounded endpoints, independently of the width argument.
                assert ceil(down,den)>(L*up+q*Q*delta*delta)//(L*den)
                assert F(1,3**16)+F(43*3**16*D**3,4*B*X*Y)<1
                count+=1
        counts.append(count)
    assert counts==[76,76]
    print("exact original-X signed tangent recheck",counts,"and widened count 3^45660-1")
    for width,band,h,target in ((50000,1700,2,112),(55000,1200,8,608),(57000,600,64,9728)):
        power,m=h*(h+1)//2,h*(2*h+1)
        slack=92378*(m-2*power)+(2*k-(band-1))*power-width*m
        assert slack>0 and 8788>43
        limit=4*h*ceil(k-1,band)
        assert limit==target
        print("determinant candidate bound",width,band,h,limit,"3-exponent slack",slack)
    xs=[2,3,4,5,6]
    R=60
    rows=[[1,i,i*i,R//i,(R//i)**2] for i in xs]
    def determinant(mat):
        if not mat:
            return 1
        return sum((-1)**j*x*determinant([row[:j]+row[j+1:] for row in mat[1:]])
                   for j,x in enumerate(mat[0]))
    assert abs(determinant(rows))*prod(i*i for i in xs)==R**3*prod(
        j-i for i,j in combinations(xs,2))
    print("independent product-row determinant equality")


def shared_and_cut():
    a,b=5850,2933
    L=864*65
    P=L//4
    assert gcd(a,b)==1
    offsets={}
    for phase in (73,181):
        sets=[]
        for p,l in ((2,5),(3,3),(5,1),(13,1)):
            j=0
            while a%p**(j+1)==0:
                j+=1
            assert j>0 and b%p
            mod=p**(j+l)
            inv=pow(b,-1,mod)
            def gate(c,e):
                n=36*(a*a+b*b)+c*c+e*e-48
                if p==2:
                    return c%2==e%2==0 and (n-4*phase)%32==0
                if p==3:
                    return (n-4*phase)%27==0
                return n*(n+96)%p==0
            direct=set()
            for c in range(mod):
                z=b*c+4
                if z%p**j:
                    continue
                e=(z//p**j)*pow(a//p**j,-1,p**l)%p**l
                if gate(c,e):
                    direct.add(c)
            inverse={c for e in range(p**l) if gate(c:=(a*e-4)*inv%mod,e)}
            assert inverse==direct
            sets.append((mod,direct))
        assert [len(r) for _,r in sets]==[4,6,3,4]
        c0=-4*pow(b,-1,a)%a
        out=set()
        for t in range(L):
            c=c0+a*t
            if all(c%m in choices for m,choices in sets):
                e=(4+b*c)//a
                assert a*e-b*c==4 and c%4==e%4==0
                n=36*(a*a+b*b)+c*c+e*e-48
                assert n%4==0
                lands=n//4
                assert lands%216==phase and lands*(lands+24)%65==0
                out.add(t)
        assert len(out)==288 and {(x+P)%L for x in out}==out
        offsets[phase]=out
    assert all({(x+P//2)%L for x in offsets[s]}==offsets[254-s] for s in (73,181))

    # Unshared split roots at the literal g=6 and determinant 4.
    for p in (5,13,17,29):
        i=next(i for i in range(p) if (i*i+1)%p==0)
        a0=2
        for b0 in range(p):
            direct=set()
            for c in range(p):
                e=(4+b0*c)*pow(a0,-1,p)%p
                n=36*(a0*a0+b0*b0)+c*c+e*e-48
                if n*(n+96)%p==0:
                    direct.add(c)
            branches=[]
            for rt,sgn in product((i,-i),(1,-1)):
                z=(a0+rt*b0)%p
                if z:
                    branches.append((sgn,(sgn*rt*a0*6-rt*4*pow(z,-1,p))%p))
            assert direct=={c for _,c in branches}
            if len(branches)>len(direct):
                assert (4*4-36*(a0*a0+b0*b0)**2)%p==0

    a,b=25,3
    roots=[]
    for e in range(25):
        c=(a*e-4)*pow(b,-1,625)%625
        n=36*(a*a+b*b)+c*c+e*e-48
        if n*(n+96)%25==0:
            roots.append(e)
    assert len(roots)>4
    def cut(X,upper,a,b):
        return X/32<a*a+b*b<=upper
    for a,X,upper in ((7,F(2720),F(170)),(5,F(800),F(162,5)),(7,F(1800),F(191,2))):
        lhs,rhs=X/32-a*a,upper-a*a
        bottom=isqrt(lhs.__floor__())+1 if lhs>=0 else 0
        top=isqrt(rhs.__floor__()) if rhs>=0 else -1
        assert list(range(bottom,top+1))==[b for b in range(100) if cut(X,upper,a,b)]
    assert not cut(F(2720),F(170),7,6) and cut(F(2720),F(170),7,11)
    print("shared 2,3,5,13 powers; two 288 phase sets; unshared split poles; hard endpoints")


def partial_and_exponents():
    def histogram(p,j,l,h):
        m=p**j
        return Counter((l*x-4*h*pow(x,-1,m))%m for x in range(1,m) if x%p)
    for p,j,k in ((7,3,2),(13,2,1),(17,3,1)):
        ell=p**k
        for h in (1,p**(k-1)):
            v=0
            while h%p**(v+1)==0:
                v+=1
            m=p**(j-v)
            top=m//p
            counts=histogram(p,j,ell,h)
            reduced=[counts[p**v*x] for x in range(m)]
            assert sum(reduced)==sum(counts.values())
            assert all(len({reduced[x+r*top] for r in range(p)})==1 for x in range(top))
        for h in (p**k,2*p**k):
            full=histogram(p,j,ell,h)
            shrunk=histogram(p,j-k,ell//p**k,h//p**k)
            assert full==Counter({p**k*x:p**k*c for x,c in shrunk.items()})
        for h in (1,p**(j-1),p**j):
            full=histogram(p,j,0,h)
            assert full==Counter((-4*h*x)%p**j for x in range(1,p**j) if x%p)
    print("partial-power mismatch cancellation, matching reduction and Ramanujan controls")
    H,K,R,D=F(2,3),F(1,5),-F(1,40),F(29,2000)
    transition=K/2-3*R/2
    shift=D+K+H-1-3*R
    ext=-1-R+F(3,4)+K+F(3,2)*D
    intr=ext+(K+R)/2-F(3,2)*F(3,50)
    assert (transition,shift,ext,intr)==(F(11,80),-F(263,6000),-F(13,4000),-F(23,4000))
    print("transition, slope shift and relative exponents",transition,shift,ext,intr)


if __name__=="__main__":
    shared_and_cut()
    partial_and_exponents()
    tangent()
