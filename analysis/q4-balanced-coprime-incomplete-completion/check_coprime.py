"""Exact CRT and nonunit-slope controls on the pinned native Q4 samples."""
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, isqrt
from pathlib import Path

spec = spec_from_file_location("native", Path(__file__).with_name("check_low_core.py"))
native = module_from_spec(spec)
spec.loader.exec_module(native)
previous = native.verify


def crt(a, n, b, m):
    return (a + n*((b-a)*pow(n,-1,m) % m)) % (n*m)


def coset_control(m, v, M, h, p):
    n = p*p
    assert gcd(v,n)==p and gcd(m*M,p)==1
    w = pow(v//p,-1,p)
    image = {(m+v*r)%n for r in range(p)}
    assert image == set(range(m%p,n,p))
    for t in (0,1,p-1):
        direct = {}
        expanded = {}
        for r in range(p):
            z = (m+v*r)%n
            inverse = 4*h*pow(M*z,-1,n)
            direct[z] = (p*t*r+inverse)%n
        # Check each cyclotomic projector exactly. Outside its coset all
        # p-th roots occur once. Inside it all p roots coincide.
        for z in range(n):
            if gcd(z,n)!=1:
                continue
            first = (t*w*(z-m)+4*h*pow(M*z,-1,n))%n
            if z in image:
                expanded[z] = first
                assert p*(z-m)%n==0
            else:
                assert {(k*p*(z-m))%n for k in range(p)}==set(range(0,n,p))
        assert direct==expanded


def verify(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard):
    previous(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard)
    p = 59
    e,f,jb = (3,2,1) if extended else (2,1,0)
    residue = {73:(3128,40857),181:(223,180673)}[phase][extended]
    m = mm[0]
    V = tuple(b-a for a,b in zip(m,mm[1]))
    assert all(gcd(a,v)==1 for a,v in zip(m,V))
    C = 2*angles[0]%M
    T = root(X**4,5)
    J = p*int(F(C*(m[1]+V[1]*T),p*m[1]))+2*p+jb
    lower = (J-F(1,2)-C)*m[1]/(C*V[1])
    r = -((-lower)//1)
    step = p**(e+1)
    r += (residue-r)%step

    def Q(t):
        return tuple(a+t*v for a,v in zip(m,V))

    while gcd(*Q(r))!=p**f:
        r += step
    q = Q(r)
    assert T<=r<2*T and round(F(C*q[1],m[1]))==J
    assert all(z%p**s==0 and z%p**(s+1) for z,s in zip(q,(e,f)))
    P = root(X**3,16)*isqrt(T)
    y = M*P+1
    while gcd(y,h*V[0]*q[0])>1 or gcd(y+M,h*V[1]*q[1])>1:
        y += M
    n,mn = y,y+M
    S = n*mn
    assert gcd(n,mn)==1 and S>T*root(X,4)
    assert gcd(n*mn,M)==1
    x = tuple(z//3+(1-z//3)%M for z in m)
    k = tuple((u-den)//M for u,den in zip(x,(n,mn)))
    assert tuple(u-M*t for u,t in zip(x,k))==(n,mn)
    assert all(P//2<abs(t)<2*P and 2*abs(t)<q[i] for i,t in enumerate(k))
    b = crt(m[0]*pow(V[0],-1,n),n,m[1]*pow(V[1],-1,mn),mn)
    A = crt(4*mn*pow(M*V[0],-1,n),n,-4*n*pow(M*V[1],-1,mn),mn)
    assert gcd(A,S)==1
    for rr in (r,r+step,r+2*step,(-b)%n):
        qp,qm = Q(rr)
        both_units = gcd(qp,n)==gcd(qm,mn)==1
        assert both_units==(gcd(rr+b,S)==1)
        if not both_units:
            continue
        actual = F(4*h*pow(M*qp,-1,n),n)-F(4*h*pow(M*qm,-1,mn),mn)
        merged = F(h*A*pow(rr+b,-1,S),S)
        for t in (-13,0,19):
            assert (actual+F(t*rr,S)-merged-F(t*(rr+b)-t*b,S)).denominator==1

    ep = angles[0]
    while any(gcd(a,l)**20>=X for (a,*_),l in zip(rows(0)[1],(ep,C-ep))):
        ep += M
    rates = F(ep,m[0]),F(C-ep,m[1])
    theta = F(1,q[0]*q[1])
    B = min(q)//root(X,2)//2
    for bplus in (-B,B):
        for bminus in (-B,B):
            for edge in (-F(1,root(X,40)), F(1,root(X,40))):
                jp = rates[0]*q[0]+bplus
                jm = rates[1]*q[1]+bminus
                lhs = ((theta-F(k[0],q[0]))*jp-(-theta-F(k[1],q[1]))*jm
                       +(F(53,77)-edge)*r)
                slope = F(53,77)-edge+theta*sum(a*v for a,v in zip(rates,V))
                constant = (theta*sum(a*z for a,z in zip(rates,m))
                            -k[0]*rates[0]+k[1]*rates[1]+theta*(bplus+bminus))
                rhs = slope*r+constant-F(k[0]*bplus,q[0])+F(k[1]*bminus,q[1])
                assert lhs==rhs
                integer_end = ((theta-F(k[0],q[0]))*round(jp)
                               -(-theta-F(k[1],q[1]))*round(jm)
                               +(F(53,77)-edge)*r)
                assert abs(integer_end-lhs)<=F(4*P,min(q))
    if phase==73 and not extended:
        coset_control(m[1],V[1],M,h,73)
        print("native nonunit slope: complete 73^2 coset passed")
    print(phase,(e,f),"coprime CRT gates and full phase; S/T > X^(1/4)")


native.verify = verify
native.main()
