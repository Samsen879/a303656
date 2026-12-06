#!/usr/bin/env python3
"""Exact independent controls for rectangular localization and farther-out coherence."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import sys

PIN = "d025ac511cc6e714869dea721a379ba402881b86d0360ea06c102c499a25109e"
E, AA, BB, CC = 1080, 6481, 1080, 229
NN = AA*AA+BB*BB


def merge(a,m,b,n):
    assert gcd(m,n)==1
    return (a+m*((b-a)*pow(m,-1,n)%n),m*n)


def ceil_cube(n,d):
    # This tiny-discriminant checker only evaluates finite residue boxes.
    return next(k for k in range(1,n+1) if d*k**3>=n)


def rectangular():
    n,x0,y0,U,V,z0 = 13**2*17,1782,-9,95,37,22
    assert U*U<=n*V and V*V<=n*U and gcd(E,n)==1
    a,b = x0,y0+z0*pow(E,-1,n)
    gamma = -6*pow(E,-1,n)%n
    direct = {(x,y) for x in range(U+1) for y in range(V+1)
              if (x0+x)*(E*(y0+y)+z0)%n==(-6)%n}
    translated = {(x,(gamma*pow(a+x,-1,n)-b)%n) for x in range(U+1)
                  if gcd(a+x,n)==1}
    assert direct=={(x,y) for x,y in translated if y<=V}=={(46,9),(57,12)}
    # The first inverse digit is literally zero, but its translated coordinate is a unit.
    assert y0+9==0 and gcd(b+9,n)==1
    n1,n2 = ceil_cube(n*U,V*V),ceil_cube(n*V,U*U)
    seen={}
    for j in range(n1*n2+1):
        key=((j*b%n)*n1//n, (j*a%n)*n2//n)
        if key in seen:
            t=j-seen[key]
            break
        seen[key]=j
    B,C=((z+n//2)%n-n//2 for z in (t*b,t*a))
    assert n1*abs(B)<=n and n2*abs(C)<=n
    for x,y in direct:
        v=t*x*y+B*x+C*y
        assert (v-t*(gamma-a*b))%n==0
        assert (t*x+C)*(t*y+B)==t*v+B*C!=0
    # A nonunit multiplier does not allow a converse implication.
    false_gamma=1+n//13
    assert gcd(false_gamma,n)==1 and (1-false_gamma)%n and 13*(1-false_gamma)%n==0
    return sorted(direct)


def parameter(target,residue,step):
    # NN*((3*y-CC)^2+y^2) <= target is equivalent to
    # (10*y-3*CC)^2 <= 10*target/NN-CC^2 on the chosen positive branch.
    upper=(3*CC+isqrt(10*target//NN-CC*CC))//10
    return upper-(upper-residue)%step


def top(y,sign):
    x=3*y-CC
    return AA*x-sign*BB*y, AA*y+sign*BB*x


def marked(q,Q,u,phase):
    # Solve on the determinant line first. Independently intersect the
    # phase/5 digits with a true anchor root on its integer shift.
    z0 = -6*pow(u,-1,Q)%Q
    w0,rem = divmod(6+u*z0,Q)
    assert rem==0
    A=Q*Q+u*u
    def norm(j):
        return A+(z0+j*Q)**2+(w0+j*u)**2-12
    digit=next(j for j in range(E) if (norm(j)%216,norm(j)%5)==(phase,3))
    r=next(j for j in range(q) if norm(j)*(norm(j)+24)%q==0)
    j,_=merge(digit,E,r,q)
    z,w=z0+j*Q,w0+j*u
    m=norm(j)
    assert Q*w-u*z==6 and (m%216,m%5,m*(m+24)%q)==(phase,3,0)
    assert m==(Q-w)**2+(u+z)**2 and m+24==(Q+w)**2+(u-z)**2


def fixture(w):
    # Fixed b=1/144 and beta=1/96. All powers below are integers.
    X,H,K=w**288,w**192,w**96
    gap=X//w**60  # exactly H*X^(1/8)
    residue,step=merge(656,E,1,CC)
    residue,step=merge(residue,step,0,NN)
    Q,u=top(parameter(X//16000,residue,step),1)
    A=Q*Q+u*u
    yp=parameter(A+gap//2,residue,step)
    Qp,up=top(yp,-1)
    Ap=Qp*Qp+up*up
    d=gcd(Q,Qp)
    assert d**100<X and (Qp-Q)**48>X**7
    assert F(49,100)*gap<Ap-A<=F(1,2)*gap
    assert X<10**6*A and 1000*Ap<X
    for a,b in ((Q,u),(Qp,up)):
        assert 0<b<a and gcd(a,b)==1 and (a%E,b%E)==(659,656)
    primes=[p for p in range(w*w,2*w*w) if p%4==1 and (Q*Qp)%p
            and all(p%divisor for divisor in range(2,isqrt(p)+1))]
    q,qp=primes[:2]
    for phase in (73,181):
        marked(q,Q,u,phase)
        marked(qp,Qp,up,phase)

    tau,taup=A+F(36,A)-12,Ap+F(36,Ap)-12
    center,delta=F(X,2),w**252
    ends=(center-F(delta,2),center+F(delta,2))
    assert X<3*ends[0] and ends[1]<X and w**7>288*w
    # Explicit adversarial narrow bands erase the nearest reduced slots. Their
    # lengths are below the prior P/(q sqrt(X)) with P=X^(22/288).
    budget=w**22
    left_block=budget*Q//(4*w**144)
    right_block=budget*Qp//(4*w**144)
    left_cut=(q*K-left_block,q*K+left_block)
    assert F(2*left_block,q*Q) <= F(budget,q*w**144)
    h=next(r for r in range(left_cut[1]+1,left_cut[1]+17)
           if r%q and r%(Q//d))
    assert h>left_cut[1]
    for i in (0,1):
        for ip in (0,1):
            t0,t0p=center+i*H-tau,center+ip*H-taup
            s=t0-t0p
            assert F(gap,3)<s<gap
            matched_square=F(h*qp,q)**2*Ap*t0p/(A*t0)
            floor_target=isqrt(matched_square.numerator//matched_square.denominator)
            assert floor_target**2<=matched_square<(floor_target+1)**2
            right_cut=(floor_target-right_block,floor_target+right_block)
            assert F(2*right_block,qp*Qp)<=F(budget,qp*w**144)
            hp=next(r for r in range(right_cut[1]+1,right_cut[1]+17)
                    if r%qp and r%(Qp//d))
            assert hp>right_cut[1] and abs(hp-floor_target)<w**24
            assert all(F(60,w**48)<f<F(230,w**48)
                       for f in (F(h,q*Q),F(hp,qp*Qp)))
            assert 2000*w**36<F(hp,qp)-F(h,q)<5000*w**36
            ratio_squared=F(A,Ap)*F(hp*q,h*qp)**2
            # Opposite frequencies on the same geometric edge. After
            # rationalizing the square-root ratio, both bounds below
            # are monotone (or linear-fractional), so the endpoints suffice.
            for Z in ends:
                t,tprime=Z+i*H-tau,Z+ip*H-taup
                assert t>F(X,3) and tprime>F(X,3)
                assert F(h*h,(2*E*q)**2*A*t)*H*H<1
                assert abs(1-ratio_squared*t/tprime)*delta/H<F(1,10**8)
    return (X.bit_length(),q,qp,d)


if __name__=="__main__":
    if len(sys.argv)>1:
        assert sha256(Path(sys.argv[1]).read_bytes()).hexdigest()==PIN
    print("Rectangular composite points:",rectangular())
    for w in (7,11,17):
        print("Native (bits, anchor pair, pivot gcd):",fixture(w))
    b=F(1,144)
    assert F(1,192)<b<F(1,96)<F(1,87)
    assert F(5,4)+F(1,12)==F(4,3)
    assert F(7,8)+F(1,12)-1-b==-F(1,24)-b
    assert 2*F(7,8)+F(1,8)-2==-F(1,8)
    print("PASS: exact rectangles and growing coherence after explicit band holes")
