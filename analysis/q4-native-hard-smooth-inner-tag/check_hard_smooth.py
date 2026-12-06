"""Native grid and hard-end controls for the hard/smooth increment."""
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, isqrt
from pathlib import Path

spec = spec_from_file_location("check_low_core", Path(__file__).with_name("check_low_core.py"))
native = module_from_spec(spec)
spec.loader.exec_module(native)
previous = native.verify


def verify(phase, rows, M, mm, h, X, root, angles, extended,
           H, z0, z1, qL, qR, slopes, guard):
    previous(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard)
    p = 59
    e, f, jb = (3,2,1) if extended else (2,1,0)
    rc = {73: (3128,40857), 181: (223,180673)}[phase][extended]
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

    def shifted(s):
        return tuple(a+s*b for a,b in zip(m,V))

    while gcd(*shifted(r))!=p**f:
        r += step
    qs = shifted(r)
    assert T<=r<2*T<=X and round(F(C*qs[1],m[1]))==J
    W = min(qs)//root(X,2)
    k = root(X**3,16)*isqrt(T)
    for i,Q in enumerate(qs):
        assert root(X,2)<k<Q//3
        x = m[i]//3+(1-m[i]//3)%M
        y = x-M*k
        while gcd(y,Q)!=1:
            x += M
            y = x-M*k
        assert x<m[i]//2 and y<0 and gcd(y,M)==1
        assert x-y==M*k
        xi = F(ell[i]*Q,m[i])
        A = (xi-F(W,2)).__ceil__()
        B = (xi+F(W,2)).__floor__()
        theta = F(1,2*Q)
        delta = theta-F(k,Q)
        assert F(k,2*Q) <= abs(delta) <= F(2*k,Q)
        for end in (A,B+1):
            assert delta*end==theta*end+F((y-x)*end,M*Q)

        # Two distinct x in the same native M-class, translated by one
        # common grid shift to small coprime-to-V residues.
        u = next(z for z in range(17,1000) if gcd(z,M*V[i])==1)
        v = u+M
        while gcd(v,M*V[i])!=1:
            v += M
        x0 = m[i]//3+(u-m[i]//3)%M
        k0 = (x0-u)//M
        x1 = v+M*k0
        assert 0<x0<x1<m[i] and x0-M*k0==u and x1-M*k0==v
        d = gcd(u,v)
        L = u*v//d
        assert gcd(L,V[i]*M)==1
        z = shifted(r)[i]
        while gcd(z,L)!=1:
            z += V[i]
        old = (F(4*h*pow(M*z,-1,u),u)
               -F(4*h*pow(M*z,-1,v),v))
        new = F(4*h*pow(M*z,-1,L)*(v//d-u//d),L)
        assert (old-new).denominator==1
    print(phase,(e,f),"native hard alias endpoints and signed translated correlation passed")


native.verify = verify
native.main()
