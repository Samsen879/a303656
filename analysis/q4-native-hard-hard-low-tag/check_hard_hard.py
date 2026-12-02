"""Exact two-hard-leg native window and alias checks."""
from collections import Counter
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd,isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
spec = spec_from_file_location("check_low_core", here/"check_low_core.py")
native = module_from_spec(spec)
spec.loader.exec_module(native)
previous = native.verify


def verify(phase, rows, M, mm, h, X, root, angles, extended,
           H,z0,z1,qL,qR,slopes,guard):
    previous(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard)
    p = 59
    e,f,jb = (3,2,1) if extended else (2,1,0)
    rc = {73:(3128,40857),181:(223,180673)}[phase][extended]
    m = mm[0]
    V = [b-a for a,b in zip(m,mm[1])]
    C = 2*angles[0]%M
    ep = angles[0]
    while any(gcd(a,l)**20>=X for (a,*_),l in zip(rows(0)[1],(ep,C-ep))):
        ep += M
    ell = ep,C-ep
    T = root(X**4,5)
    J = p*int(F(C*(m[1]+V[1]*T),p*m[1]))+2*p+jb
    lo = (J-F(1,2)-C)*m[1]/(C*V[1])
    r = -((-lo)//1)
    step = p**(e+1)
    r += (rc-r)%step

    def shifted(t):
        return tuple(a+t*b for a,b in zip(m,V))

    while gcd(*shifted(r))!=p**f:
        r += step
    q = shifted(r)
    assert T<=r<2*T<=X and round(F(C*q[1],m[1]))==J
    assert all(Q%p**s==0 and Q%p**(s+1) for Q,s in zip(q,(e,f)))
    W = min(q)//root(X,2)
    xi = [F(a*b,c) for a,b,c in zip(ell,q,m)]
    cuts = [((x-F(W,2)).__ceil__(),(x+F(W,2)).__floor__()) for x in xi]
    n = tuple(map(round,xi))
    width = W//(4*root(X**3,8))
    assert width>1
    for tag in (sum(n),sum(n)+width-1):
        assert all(a<=x<=b for (a,b),x in zip(cuts,(n[0], tag-n[0])))

    theta = F(1,q[0]*q[1])
    N = root(X,2)
    P0 = root(X**3,16)*isqrt(T)
    stretch = root(X,32)
    assert 1<N<P0<P0*stretch<min(q)//3
    assert theta*W*root(X**3,8)<1
    for ks in ((1,-1),(P0,-P0),(P0*stretch,-P0),(P0,-P0*stretch)):
        phases = [theta-F(k,Q) for k,Q in zip(ks,q)]
        a,b = cuts[0]
        c,d = cuts[1]
        u,v = phases
        corners = Counter()
        for i,sign_i in ((a,1),(b+1,-1)):
            for j,sign_j in ((c,1),(d+1,-1)):
                corners[(u*i+v*j)%1]+=sign_i*sign_j
        first = Counter()
        first[(u*a)%1]+=1
        first[(u*(b+1))%1]-=1
        second = Counter()
        second[(v*c)%1]+=1
        second[(v*(d+1))%1]-=1
        product = Counter()
        for x,coef_x in first.items():
            for y,coef_y in second.items():
                product[(x+y)%1]+=coef_x*coef_y
        assert all(corners[z]==product[z] for z in set(corners)|set(product))
        for i,(Q,k,end_phase) in enumerate(zip(q,ks,phases)):
            x = m[i]//3+(1-m[i]//3)%M
            y = x-M*k
            while gcd(y,Q)!=1:
                x += M
                y = x-M*k
            assert 0<x<m[i] and y and gcd(y,M)==1
            for end in (cuts[i][0], cuts[i][1]+1):
                assert end_phase*end == theta*end+F((y-x)*end,M*Q)
    print(phase,(e,f),"two literal hard legs, actual tags and three alias regimes passed")


native.verify = verify
native.main()
