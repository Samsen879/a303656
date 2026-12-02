"""Exact shared CRT, physical rows and stationary endpoint controls for #2472."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

def support(x, L):
    u=x
    while (g:=gcd(u,L))>1:
        u//=g
    return x//u

def compare(a,b,c,e,L,h):
    assert gcd(a,b)==1 and a*e-b*c==4
    f=support(a,L)
    u=a//f
    t=8*b-5*a
    if not t:
        assert (a,b)==(8,5)
        return 0
    M=abs(t)
    sig=t//M
    s=support(M,L)
    o=M//s
    assert gcd(u,L*M)==1 and gcd(L*s,o)==1
    assert M*c+32*sig==sig*f*u*(8*e-5*c)
    gate=f*L
    cf=c%gate
    assert (4+b*cf)%f==0 and ((4+b*cf)//f-e*u)%L==0
    for k in (-2,0,3):
        r=cf+k*gate
        num=M*r+32*sig
        assert num%f==0
        Q=num//f
        assert (f*Q-32*sig)%o==0 and gcd(Q,o)==1
        # Rational arguments are equal in Q/Z, with no floating evaluation.
        restored=F(h*Q*pow(u,-1,L*M),L*M)-F(32*sig*h,a*L*M)
        assert (F(h*c,a*L)-restored).denominator==1
        # Split the reduced character again, retaining the exact shared period.
        left=F(h*Q*pow(o*u,-1,L*s),L*s)
        right=F(h*Q*pow(L*s*u,-1,o),o)
        assert (left+right-F(h*Q*pow(u,-1,L*M),L*M)).denominator==1
        for shift in (-1,3):
            v=u+8*L*s*shift
            assert (pow(v,-1,L*s)-pow(u,-1,L*s))%(L*s)==0
    return sig

signs=set()
total=0
for L,a in product((8,24,80,392,864*65),(1,8,23,2**5*5**3*31,25*19,3**4*13**2*29)):
    for b in range(5*a//8-37,5*a//8+38):
        if gcd(a,b)!=1:
            continue
        c=-4*pow(b,-1,a)+a*7
        e=(4+b*c)//a
        for h in (-864,0,1,13,2035):
            signs.add(compare(a,b,c,e,L,h))
            total+=1
assert signs=={-1,0,1}
print("generic exact CRT tests",total,"signed cases",sorted(signs))

def combine(eq):
    r,m=0,1
    for s,n in eq:
        r+=m*((s-r)*pow(m,-1,n)%n)
        m*=n
    return r,m

def lift(lower, conditions):
    r,m=combine(conditions)
    return r+m*(-((r-lower)//m))

def iroot(n,k):
    lo,hi=0,2**((n.bit_length()+k-1)//k)
    assert hi**k>n
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**k<=n:
            lo=mid
        else:
            hi=mid
    return lo

L=864*65
for j,(phase,t8) in product((2,25),((73,3),(181,1))):
    f=5**j
    t5=(f*(2 if j==2 else 1)-8)*pow(2,-1,5*f)%(5*f)
    t=lift(10**60,((t8,8),(2,27),(t5,5*f),(13**2,13**3)))
    C=lift(t**19//10**8,((11,64),(0,27),(2,5*f),(7,13)))
    assert (5*C+1)%8==0
    E=(5*C+1)//8
    a,b,c,e=8+t*C,5+t*E,4*C,4*E
    q=a*a+b*b
    m=(3*a-e//2)**2+(3*b+c//2)**2
    assert (3*a+e//2)**2+(3*b-c//2)**2==m+24
    assert m==9*q+4*(C*C+E*E)-12 and m%216==phase
    assert m*(m+24)%65==0 and support(a,L)==f
    assert gcd(t,L)==13 and support(t,L)==169
    x=iroot(25*a*a,3)
    X,H=x**3,x*x
    S=iroot(X**9,20)
    assert 13**2000<=X<17**2000 and (f**1000<=X**7)==(j==2)
    assert X<32*q<=2*X and t<S
    h=L*(3*iroot(X,5)//4)+864
    assert h%4==0 and gcd(h,65)==1
    assert L**5*X<(2*h)**5<(2*L)**5*X
    assert compare(a,b,c,e,L,h)==1
    # The unchanged gate sees distinctions invisible modulo the shared f.
    gates=[]
    for u in range(5):
        v=(a*u-4)*pow(b,-1,5*f)%(5*f)
        D=36*q+v*v+u*u-48
        gates.append((v%f,D*(D+96)%5==0))
    assert len({r for r,_ in gates})==1
    assert [ok for _,ok in gates]==[True,False,True,True,False]
    w=prod(1-F(p+1,2*p-1) for p in (5,13))
    assert w==F(11,75)

    def slope_terms(y,Y):
        Q=a*a+y*y
        D=F(Y-9*Q+12)-F(4,Q)
        assert X<32*Q<=2*X and D>0
        assert 3**20*X**19<(100*D)**20<6**20*X**19
        # Differentiate 4*y/Q + a*sqrt(4D/Q), with the top coordinate a fixed.
        dQ=2*y
        dD=(-9+F(4,Q*Q))*dQ
        gamma=F(4,Q)-F(4*y*dQ,Q*Q)
        z=4*D/Q
        B=-a*(4*dD/Q-4*D*dQ/Q**2)/2
        assert B>0
        return gamma,z,B

    def slope_cmp(y,Y,target):
        gamma,z,B=slope_terms(y,Y)
        T=gamma-F(target,h)
        delta=z*T*T-B*B
        return -1 if T<=0 else (delta>0)-(delta<0)

    gamma,z,B=slope_terms(b,m)
    scale=1<<(4*X.bit_length())
    lower=F(isqrt(z.numerator*scale**2//z.denominator),scale)
    assert lower>0 and lower**2<=z
    ell=(h*(gamma-B/lower)+F(1,2)).__floor__()
    assert slope_cmp(b,m,F(ell)-F(1,2))>=0
    assert slope_cmp(b,m,F(ell)+F(1,2))<0
    while gcd(a,ell)>1: ell+=1
    assert 0<abs(ell)<a
    d=S//1000
    margin=L*iroot(X,6)
    assert all(abs(8*y-5*a)<=S for y in (b-d,b+d))
    for start,sign in ((m-H,1),(m,-1)):
        assert X<=3*start and start+H<=X
        up,down=m==start+H,m==start
        atom=w*F(up-down,2)
        assert atom==F(11*sign,150)
        exact=w*(start<m<=start+H)
        assert exact==w*(start<m<start+H)+w*F(up+down,2)+atom
        for height in (start,start+H):
            assert slope_cmp(b-d,height,ell+margin)>0
            assert slope_cmp(b+d,height,ell-margin)<0
    print("literal phase",phase,"f=5^"+str(j),"both hard endpoints and stationary signs",F(11,150),-F(11,150))
