"""Exact native check for NOTE.md. Python standard library only."""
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


def variant(source, extended):
    if not extended:
        return source
    marker = "p=J*N"
    assert source.count(marker) == 1
    offset = "J += 29*force*((59**2-J)*pow(29*force,-1,59**3)%59**3)\n"
    return source.replace(marker, offset + marker)


def check(phase, rows, M, mm, h, X, H, root, angles, z0, z1,
          qL, qR, slopes, guard, extended):
    p = 59
    e, f, jb = (3, 2, 1) if extended else (2, 1, 0)
    rc = {73: (3128, 40857), 181: (223, 180673)}[phase][extended]
    m = mm[0]
    V = [b-a for a, b in zip(m, mm[1])]
    C = 2*angles[0] % M
    ep = angles[0]
    physical_q, physical_rows = rows(0)
    assert X < 32*physical_q <= 2*X
    while any(gcd(a, ell)**20 >= X
              for (a, *_), ell in zip(physical_rows, (ep, C-ep))):
        ep += M
    ell = ep, C-ep
    for i, (a, *_) in enumerate(physical_rows):
        for Z in (z0-H, z1-H, z0, z1):
            for Y in (Z, Z+H):
                _, hi, gl = slopes(a, isqrt(qL-a*a), Y)
                lo, _, gr = slopes(a, isqrt(qR-a*a), Y)
                assert abs(ell[i])-h*(hi+gl)>guard
                assert h*(lo-gr)-abs(ell[i])>guard

    T = root(X**4, 5)
    J = p*int(F(C*(m[1]+V[1]*T), p*m[1])) + 2*p + jb
    left = (J-F(1, 2)-C)*m[1]/(C*V[1])
    r = -((-left)//1)
    step = p**(e+1)
    r += (rc-r) % step

    def shifted(t):
        return tuple(a+t*b for a,b in zip(m,V))

    while gcd(*shifted(r)) != p**f:
        r += step
    q = shifted(r)
    assert T <= r < 2*T <= X and round(F(C*q[1],m[1])) == J
    assert all(N%p**s==0 and N%p**(s+1) for N,s in zip(q,(e,f)))
    xi = [F(a*b,c) for a,b,c in zip(ell,q,m)]
    W = min(q)//root(X,2)
    R = W*root(X,20)
    L = max(1,root(X,100)//4)
    centre = round(sum(xi))
    n_near = round(xi[0])
    for start in (centre, centre+R):
        # Both endpoints of a literal integer label interval. The
        # corresponding fixed near point belongs to the same leg cut.
        for J_label in (start, start+L-1):
            n_other = J_label-n_near
            assert abs(n_near-xi[0]) < W
            if start == centre:
                assert abs(n_other-xi[1]) < W
            else:
                assert F(R,2) < n_other-xi[1] < 2*R
                assert abs(n_other-xi[1]) < q[1]//2

    for Q, s in zip(q, (e,f)):
        N = p**s
        a = pow(M*(Q//N),-1,N)
        b = -4*h*a
        d = N//p
        # Signed Ramanujan value -d, using Phi_(p^s) in exponent counts.
        hist = [0]*N
        for x in range(1,N):
            if x%p:
                hist[(a*d*x)%N] += 1
        hist[0] += d
        assert all(len(set(hist[j::d]))==1 for j in range(d))
        # Genuine t=1 forces y=x-inv(a), including the unit restrictions.
        c = pow(a,-1,N)
        x = next(x for x in range(1,p) if (x-c)%p)
        y = (x-c)%N
        assert (a*(x-y)-1)%N==0 and gcd(x*y,N)==1
        lhs = F(a*d*x+b*pow(x,-1,N)-b*pow(y,-1,N),N)
        rhs = F(a*d*x+b*(pow(x,-1,N)-pow(x-c,-1,N)),N)
        assert (lhs-rhs).denominator==1

    def nu(l,i):
        a,b = (pow(M//l**2*row[i],-1,l*l) for row in (mm[1],m))
        assert (a-b)%l==0
        return ((a-b)%l**2)//l

    assert sum(F(2*(nu(l,0)-nu(l,1)),l) for l in (7,11))%1==F(53,77)
    print(phase, (e,f), "literal dual-near/mixed windows and signed local lag passed")


def main():
    for name, digest in PINS.items():
        assert sha256((HERE/name).read_bytes()).hexdigest() == digest, name
    driver = HERE / "q-reciprocity-prefix.py"
    source = driver.read_text()
    assert source.count("gcd(g*t,77)==1") == 1
    source = source.replace("gcd(g*t,77)==1", "gcd(g*t,77*59)==1")
    marker = "    src=parent.read_text()"
    assert source.count(marker) == 1
    source = source.replace(marker, "    src=variant(parent.read_text(),extended)")
    marker = "    print(phase,'nonzero mod-77"
    assert source.count(marker) == 1
    hook = ("    check(phase,rows,M,mm,h,X,H,root,angles,z0,z1,qL,qR,"
            "slopes,guard,extended)\n")
    for extended in (False,True):
        code = compile(source.replace(marker,hook+marker),str(driver),"exec")
        exec(code, dict(__name__="__main__",__file__=str(driver),check=check,
                        variant=variant,extended=extended))


if __name__=="__main__":
    main()
