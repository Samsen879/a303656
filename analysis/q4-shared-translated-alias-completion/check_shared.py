"""Native shared translated powers. All phase checks use exact arithmetic."""
from collections import Counter
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, isqrt, lcm
from pathlib import Path

spec = spec_from_file_location("native", Path(__file__).with_name("check_low_core.py"))
native = module_from_spec(spec)
spec.loader.exec_module(native)
previous = native.verify


def crt(a, n, b, m):
    return (a + n*((b-a)*pow(n,-1,m) % m)) % (n*m)


def prime_power(n, p):
    power = 1
    while n%p == 0:
        n //= p
        power *= p
    return power


def local(m, v, h, M, y, sign, p, common):
    power = prime_power(abs(y),p)
    period = power//gcd(power,v)
    coeff = sign*(1 if y>0 else -1)*4*h*pow(M*(abs(y)//power),-1,power)
    values = []
    for r in range(period):
        q = m+v*r
        values.append(None if q%p==0 else common//power*(coeff*pow(q,-1,power)%power))
    return values


def fourier(values,t,common):
    step = common//len(values)
    return Counter((z+step*t*r)%common for r,z in enumerate(values) if z is not None)


def convolution_check(m,V,h,M,ys,p):
    common = max(prime_power(abs(y),p) for y in ys)
    a,b = (local(m[i],V[i],h,M,ys[i],1-2*i,p,common) for i in range(2))
    if len(a)<len(b):
        a,b = b,a
    large,small = len(a),len(b)
    assert common%large==large%small==0
    assert large == lcm(*(prime_power(abs(y),p)//gcd(prime_power(abs(y),p),v)
                          for y,v in zip(ys,V)))
    prod = [None if z is None or b[r%small] is None else (z+b[r%small])%common
            for r,z in enumerate(a)]
    assert any(z is not None for z in prod)
    for t in (0,1,p,large-1):
        diff = Counter()
        for u in range(small):
            left = fourier(a,t-u*(large//small),common)
            right = fourier(b,u,common)
            for i,v in left.items():
                for j,w in right.items():
                    diff[(i+j)%common] += v*w
        for i,v in fourier(prod,t,common).items():
            diff[i] -= small*v
        # Phi_(p^a) = sum_{j=0}^{p-1} z^(j p^(a-1)).
        step = common//p
        assert all(diff[i]==diff[i+j*step] for i in range(step) for j in range(p))
    return large,small


def verify(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard):
    previous(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard)
    p0 = 59
    e,f,jb = (3,2,1) if extended else (2,1,0)
    residue = {73:(3128,40857),181:(223,180673)}[phase][extended]
    m = mm[0]
    V = tuple(b-a for a,b in zip(m,mm[1]))
    delta = m[0]*V[1]-m[1]*V[0]
    assert all(gcd(a,v)==1 for a,v in zip(m,V)) and delta
    C = 2*angles[0]%M
    T = root(X**4,5)
    J = p0*int(F(C*(m[1]+V[1]*T),p0*m[1]))+2*p0+jb
    lower = (J-F(1,2)-C)*m[1]/(C*V[1])
    start = -((-lower)//1)
    step = p0**(e+1)

    def Q(r):
        return tuple(a+r*v for a,v in zip(m,V))

    def pick(res=0,mod=1):
        class_mod = step*mod
        rr = start+(crt(residue,step,res,mod)-start)%class_mod if mod>1 else (
              start+(residue-start)%step)
        while gcd(*Q(rr))!=p0**f:
            rr += class_mod
        q = Q(rr)
        assert T<=rr<2*T and round(F(C*q[1],m[1]))==J
        assert all(prime_power(z,p0)==p0**s for z,s in zip(q,(e,f)))
        return rr

    r0 = pick()
    P = root(X**3,16)*isqrt(T)
    x = tuple(z//3+(1-z//3)%M for z in m)

    def lifts(ys):
        k = tuple((a-y)//M for a,y in zip(x,ys))
        assert tuple(a-M*b for a,b in zip(x,k))==ys
        assert all(P//2<abs(t)<2*P for t in k)
        return k

    def balanced(p,a,forbid,offset=0,reverse=False):
        mod = p**(a+1)
        y = M*P
        y += (crt(1,M,p**a,mod)-y)%(M*mod)
        while True:
            ys = (y,y+offset)
            if reverse:
                ys = ys[::-1]
            if all(gcd(z,q)==1 for z,q in zip(ys,forbid)):
                lifts(ys)
                return ys
            y += M*mod

    p = next(prime for prime in (17,19,23,29,31,37,41,43,47,53,61,67)
             if gcd(prime,h*M*delta*V[0]*V[1]*(V[0]-V[1]))==1)
    A = p*p
    same = (m[1]-m[0])*pow(V[0]-V[1],-1,A)%A
    other = next((same+t)%A for t in range(1,p)
                 if all(q%p for q in Q(same+t)))
    r_same,r_other = pick(same,A),pick(other,A)
    qc,qn = Q(r_same),Q(r_other)
    assert (qc[0]-qc[1])%A==0 and (qn[0]-qn[1])%p!=0
    assert gcd(p,qc[0]*qc[1]*qn[0]*qn[1])==1

    shared = balanced(p,2,tuple(a*b for a,b in zip(qc,qn)))
    assert shared[0]==shared[1]
    n = shared[0]
    assert lcm(*(n//gcd(n,v) for v in V))<=n<T
    xp,xm = (local(m[i],V[i],h,M,n,1-2*i,p,A) for i in range(2))
    assert (xp[r_same%A]+xm[r_same%A])%A==0
    assert (xp[r_other%A]+xm[r_other%A])%p!=0

    ys = balanced(p,2,qn,offset=M*p)
    assert gcd(*ys)==p and tuple(prime_power(y,p) for y in ys)==(p*p,p)
    whole_period = lcm(*(y//gcd(y,v) for y,v in zip(ys,V)))
    assert whole_period>T
    assert convolution_check(m,V,h,M,ys,p)==(p*p,p)
    a,b = (local(m[i],V[i],h,M,ys[i],1-2*i,p,A) for i in range(2))
    assert (a[r_other%A]+b[r_other%p])%p!=0

    # Here the 59-unit slopes are proportional through 59^f. The common
    # inverse can merge off the pole, and the true 59-gated row is removed.
    D = p0**f
    assert gcd(V[0]*V[1],D)==1 and delta%D==0
    lam = V[1]*pow(V[0],-1,D)%D
    shared59 = balanced(p0,f,(1,1))[0]
    aa,bb = (local(m[i],V[i],h,M,shared59,1-2*i,p0,D) for i in range(2))
    assert aa[r0%D] is None and bb[r0%D] is None
    z,z1loc = Q(r0+1)
    assert gcd(z*z1loc,D)==1 and (z1loc-lam*z)%D==0
    merged = (4*h*pow(M*(shared59//D),-1,D)*
              (1-pow(lam,-1,D))*pow(z,-1,D))%D
    assert (aa[(r0+1)%D]+bb[(r0+1)%D])%D==merged

    # Original angular selector and endpoints are already checked by
    # the pinned runner. Replay the real carrier of the new alias pair.
    ep = angles[0]
    while any(gcd(a,l)**20>=X for (a,*_),l in zip(rows(0)[1],(ep,C-ep))):
        ep += M
    rates = F(ep,m[0]),F(C-ep,m[1])
    k = lifts(ys)
    theta = F(1,qn[0]*qn[1])
    B = min(qn)//root(X,2)//2
    for bp in (-B,B):
        for bm in (-B,B):
            for edge in (-F(1,root(X,40)),F(1,root(X,40))):
                frequencies = theta-F(k[0],qn[0]),-theta-F(k[1],qn[1])
                qp,qm = rates[0]*qn[0]+bp,rates[1]*qn[1]+bm
                lhs = frequencies[0]*qp-frequencies[1]*qm+(F(53,77)-edge)*r_other
                zeta = F(53,77)-edge+theta*sum(a*v for a,v in zip(rates,V))
                constant = (theta*sum(a*z for a,z in zip(rates,m))
                            -k[0]*rates[0]+k[1]*rates[1]+theta*(bp+bm))
                rhs = zeta*r_other+constant-F(k[0]*bp,qn[0])+F(k[1]*bm,qn[1])
                assert lhs==rhs
                err = frequencies[0]*(round(qp)-qp)-frequencies[1]*(round(qm)-qm)
                assert abs(err)<=F(4*P,min(qn))

    if phase==73 and not extended:
        p1 = 73
        assert gcd(V[1],p1*p1)==p1 and gcd(V[0],p1)==1
        rr = pick(next(t for t in range(p1) if all(z%p1 for z in Q(t))),p1)
        zs = balanced(p1,2,Q(rr),offset=M*p1,reverse=True)
        assert convolution_check(m,V,h,M,zs,p1)==(p1,p1)
        print("native 73^2/73 shared slope: both time periods 73")
    print(phase,(e,f),"shared translated p =",p,
          "unequal full powers, exact convolution, short diagonal and 59 gates")


native.verify = verify
native.main()
