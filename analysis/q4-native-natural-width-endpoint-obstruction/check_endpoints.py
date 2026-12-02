"""Exact native checks for the natural-width endpoint Fourier argument."""
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from math import gcd, isqrt, lcm
from pathlib import Path

spec = spec_from_file_location("native", Path(__file__).with_name("check_low_core.py"))
native = module_from_spec(spec)
spec.loader.exec_module(native)
previous = native.verify


def crt(a,n,b,m):
    return (a+n*((b-a)*pow(n,-1,m)%m))%(n*m)


def valuation_power(n,p):
    power = 1
    while n%p==0:
        power *= p
        n //= p
    return power


def enclose_sqrt(value,scale):
    n = isqrt(value.numerator*scale*scale//value.denominator)
    return F(n,scale),F(n+1,scale)


def verify(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard):
    previous(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard)
    p0 = 59
    e,f,jb = (3,2,1) if extended else (2,1,0)
    residue = {73:(3128,40857),181:(223,180673)}[phase][extended]
    m = mm[0]
    V = tuple(b-a for a,b in zip(m,mm[1]))
    assert all(v>0 and gcd(a,v)==1 for a,v in zip(m,V))
    assert abs(F(V[0],V[1])-1)<F(1,100)
    C = 2*angles[0]%M
    T = root(X**4,5)
    N = root(X,2)
    P = root(X**3,16)*isqrt(T)
    W = T//root(X,4)
    assert F(P,N)>100 and F(W,min(V)*T)<F(1,100)
    U = min(V)*T
    assert (F(P,U)+F(1,W))*isqrt(T)<F(1,100)
    target = p0*int(F(C*(m[1]+V[1]*T),p0*m[1]))+2*p0+jb
    lower = (target-F(1,2)-C)*m[1]/(C*V[1])
    start = -((-lower)//1)
    d = p0**(e+1)

    def q_at(r):
        return tuple(a+v*r for a,v in zip(m,V))

    p = next(p for p in (17,19,23,29,31,37,41,43,47,53)
             if gcd(p,M*h*V[0]*V[1])==1)
    good = next(t for t in range(p) if all(q%p for q in q_at(t)))
    r = start+(crt(residue,d,good,p)-start)%(d*p)
    while gcd(*q_at(r))!=p0**f:
        r += d*p
    q = q_at(r)
    assert T<=r<2*T and r%d==residue
    assert round(F(C*q[1],m[1]))==target
    for Q,s in zip(q,(e,f)):
        assert valuation_power(Q,p0)==p0**s
        assert gcd(Q,M)==1

    c0 = -pow(p,-1,M)%M
    while c0%p==0:
        c0 += M
    shift = p*c0
    assert shift%M==M-1 and valuation_power(shift,p)==p
    y = M*P+(crt(1,M,p*p,p**3)-M*P)%(M*p**3)
    while gcd(y,c0*V[0]*q[0]*d)>1 or gcd(2*y+shift,V[1]*q[1]*d)>1:
        y += M*p**3
    ys = y,2*y+shift
    assert gcd(*ys)==p and tuple(valuation_power(z,p) for z in ys)==(p*p,p)
    S = lcm(*(z//gcd(z,d*v) for z,v in zip(ys,V)))
    assert S==ys[0]*ys[1]//p and S>T*root(X,4)
    x = tuple(z//3+(1-z//3)%M for z in m)
    k = tuple((a-b)//M for a,b in zip(x,ys))
    assert tuple(a-M*b for a,b in zip(x,k))==ys
    assert abs(F(k[0],P)+1)<F(1,100) and abs(F(k[1],P)+2)<F(1,100)
    assert all(2*abs(t)<Q for t,Q in zip(k,q))

    # Each p-local CRT piece plus its own complementary piece recovers
    # the original signed inverse character on the actual admissible row.
    for i,(y,Q) in enumerate(zip(ys,q)):
        power = valuation_power(y,p)
        other = y//power
        coeff = (1-2*i)*4*h
        lpart = F(coeff*pow(M*Q*other,-1,power),power)
        rpart = F(coeff*pow(M*Q*power,-1,other),other)
        direct = F(coeff*pow(M*Q,-1,y),y)
        assert (direct-lpart-rpart).denominator==1

    ep = angles[0]
    q_phys, physical = rows(0)
    assert X<32*q_phys<=2*X and qR<q_phys
    while any(gcd(a,l)**20>=X for (a,*_),l in zip(physical,(ep,C-ep))):
        ep += M
    lam = F(ep,m[0]),F(C-ep,m[1])
    xi = tuple(a*Q for a,Q in zip(lam,q))
    tag = sum(xi)
    low,high = tag-F(W,8),tag+F(W,8)
    jlo,jhi = low.__ceil__(),high.__floor__()
    assert F(W,5)<jhi-jlo+1<F(W,3)
    nplus = round(xi[0])
    for label in (jlo,jhi):
        assert abs(nplus-xi[0])<=F(W,2)
        assert abs(label-nplus-xi[1])<=F(W,2)
    offsets = tuple(product((-F(W,2),F(W,2)),repeat=2))
    betas = [(-k[0]*bp,k[1]*bm) for bp,bm in offsets]
    differences = betas + [(a-c,b-d0) for (a,b),(c,d0) in combinations(betas,2)]
    small_mass = max(F(a,v*T) for a,v in zip(m,V))
    A = F(P*W,U)
    assert A>100
    for beta in differences:
        terms = tuple(b/v for b,v in zip(beta,V))
        leading = abs(sum(terms))
        assert leading>F(1,10)*A*T
        assert 3*small_mass*sum(map(abs,terms))<leading/10
    theta = F(1,128*W)
    edges = (-F(1,root(X,40)),F(1,root(X,40)))
    width = d*(edges[1]-edges[0])
    assert 0<width<F(1,4) and T*width>100
    assert theta*(jhi-jlo+1)<F(1,64)
    for (bp,bm),(bp0,bm0) in zip(offsets,betas):
        p_end,m_end = xi[0]+bp,xi[1]+bm
        ip = p_end.__ceil__() if bp<0 else p_end.__floor__()+1
        im = m_end.__ceil__() if bm<0 else m_end.__floor__()+1
        assert abs(ip-p_end)<=1 and abs(im-m_end)<=1
        assert theta*abs(p_end+m_end-tag)<=F(1,64)
        for edge in edges:
            for t in (-theta,theta):
                fp,fm = t-F(k[0],q[0]),-t-F(k[1],q[1])
                left = fp*p_end-fm*m_end-t*tag+(F(53,77)-edge)*r
                right = (t*(bp+bm)-k[0]*lam[0]+k[1]*lam[1]
                         +bp0/q[0]+bm0/q[1]+(F(53,77)-edge)*r)
                assert left==right
                assert abs(fp*(ip-p_end)-fm*(im-m_end))<F(5*P,min(q))

    base = 9*q_phys-12+F(4,q_phys)
    scale = 1<<(2*X.bit_length())
    for Z in (z0-H,z1-H,z0,z1):
        ulo,_ = enclose_sqrt(4*(Z-base)/q_phys,scale)
        vlo,_ = enclose_sqrt(4*(Z+H-base)/q_phys,scale)
        assert 0<ulo<vlo
        assert F(1,100)<root(X,40)*(ulo+vlo)<100
        omega_upper = 4*H/(q_phys*(ulo+vlo))
        assert abs(h)*omega_upper*root(X**13,120)<100*(864*65)
    print(phase,(e,f),"p =",p,
          "natural hard tag, genuine p^2/p aliases, all four corners and both edges passed")


native.verify = verify
native.main()
