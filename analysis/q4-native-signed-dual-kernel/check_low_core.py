"""Exact grid-translation checks on the original two phases."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
PINS = {
    "q-reciprocity-prefix.py": "0cb1d29c802a941ffd580c462369eec01ddb74f14ae7bcbd979d73e01c2d5339",
    "q-prefix-square-support.py": "a19a73ca1612dbc6ea2c3b05dc498e8842198f3e04feba7e26ff5c0ab3e5c681",
    "replay.py": "d5c45fa3363ec34a1575128bcaae83f98b6beb30c4dc30dd9103981539629d73",
}


def variant(s, extended):
    if not extended:
        return s
    marker = "p=J*N"
    assert s.count(marker) == 1
    line = "J += 29*force*((59**2-J)*pow(29*force,-1,59**3)%59**3)\n"
    return s.replace(marker, line+marker)


def verify(phase, rows, M, mm, h, X, root, angles, extended,
           H,z0,z1,qL,qR,slopes,guard):
    p = 59
    e, f, jb = (3,2,1) if extended else (2,1,0)
    rc = {73: (3128,40857), 181: (223,180673)}[phase][extended]
    m = mm[0]
    V = [b-a for a,b in zip(m,mm[1])]
    C = 2*angles[0]%M
    q0, physical = rows(0)
    assert X<32*q0<=2*X
    ep = angles[0]
    while any(gcd(a,l)**20>=X for (a,*_),l in zip(physical,(ep,C-ep))):
        ep += M
    ell = ep,C-ep
    for i,(a,*_) in enumerate(physical):
        for Z in (z0-H,z1-H,z0,z1):
            for Y in (Z,Z+H):
                _,hi,gl = slopes(a,isqrt(qL-a*a),Y)
                lo,_,gr = slopes(a,isqrt(qR-a*a),Y)
                assert abs(ell[i])-h*(hi+gl)>guard
                assert h*(lo-gr)-abs(ell[i])>guard
    T = root(X**4,5)
    J = p*int(F(C*(m[1]+V[1]*T),p*m[1])) + 2*p + jb
    lower = (J-F(1,2)-C)*m[1]/(C*V[1])
    r = -((-lower)//1)
    step = p**(e+1)
    r += (rc-r)%step

    def shifted(t):
        return tuple(a+t*b for a,b in zip(m,V))

    while gcd(*shifted(r))!=p**f:
        r += step
    q = shifted(r)
    assert T<=r<2*T<=X and round(F(C*q[1],m[1]))==J
    assert all(z%p**s==0 and z%p**(s+1) for z,s in zip(q,(e,f)))
    xi = tuple(F(l*Q,a) for l,Q,a in zip(ell,q,m))
    W = min(q)//root(X,2)
    n0,n1 = map(round,xi)
    # Centres and leg cuts are fixed before this loop over tags.
    for d in (0,W//8,W//4):
        tag = n0+n1+d
        assert abs(n0-xi[0])<W and abs(tag-n0-xi[1])<W

    for i in range(2):
        Q = q[i]
        base = m[i]//3+(1-m[i]//3)%M
        for k in (1,-2,2*(base//M)+3):
            x = base
            y = x-M*k
            while gcd(y,Q)!=1:
                x += M
                y = x-M*k
            assert x<m[i]//2 and y and gcd(x*y,M)==1
            if k>2:
                assert y<0
            l = ell[i]
            dq = F(1,m[i])-F(1,Q)
            A = 4*h*pow(x,-1,M)-l*x
            B = l*x-F(4*h,x)
            original = (F(pow(M,-1,Q)*l*x,Q)+B*dq/M
                        +F(A*(pow(m[i],-1,M)-pow(Q,-1,M)),M)
                        -F(4*h*pow(M*y,-1,Q),Q))
            frozen = B/(M*m[i])+F(A*pow(m[i],-1,M),M)
            moved = (frozen+F(4*h,M*Q)*(F(1,x)-F(1,y))
                     +F(4*h*pow(M*Q,-1,abs(y)),y))
            assert (original-moved).denominator==1

    def nu(p,i):
        a,b = (pow(M//p**2*row[i],-1,p*p) for row in (mm[1],m))
        assert (a-b)%p==0
        return ((a-b)%p**2)//p

    assert sum(F(2*(nu(p,0)-nu(p,1)),p) for p in (7,11))%1==F(53,77)
    print(phase,(e,f),"exact nonzero grid translations; fixed leg rectangles; 53/77")


def main():
    for name,digest in PINS.items():
        assert sha256((HERE/name).read_bytes()).hexdigest()==digest, name
    p = HERE/"q-reciprocity-prefix.py"
    s = p.read_text().replace("gcd(g*t,77)==1","gcd(g*t,77*59)==1")
    s = s.replace("    src=parent.read_text()","    src=variant(parent.read_text(),extended)")
    key = "    print(phase,'nonzero mod-77"
    assert s.count(key)==1
    hook = "    verify(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard)\n"
    for extended in (False,True):
        exec(compile(s.replace(key,hook+key),str(p),"exec"),
             dict(__name__="__main__",__file__=str(p),verify=verify,
                  variant=variant,extended=extended))


if __name__=="__main__":
    main()
