"""Exact endpoint-gluing control on the native short-label fixtures."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location("check_short_labels",
                               Path(__file__).with_name("check_short_labels.py"))
native = module_from_spec(spec)
spec.loader.exec_module(native)

native_check = native.check


def jumps(a, b):
    """Discrete first difference of the inclusive integer interval [a,b]."""
    return Counter({a: 1, b+1: -1})


def add(c, d, factor=1, shift=0):
    for k, v in d.items():
        c[k+shift] += factor*v


def shift_difference(a, b, d):
    c = jumps(a, b)
    add(c, jumps(a, b), -1, d)
    return c


def assert_equal(c, d):
    assert all(c[k] == d[k] for k in set(c) | set(d))


def check(phase, rows, M, mm, h, X, H, root, angles, z0, z1,
          qL, qR, slopes, guard, extended):
    native_check(phase, rows, M, mm, h, X, H, root, angles, z0, z1,
                 qL, qR, slopes, guard, extended)
    p = 59
    e, f, jb = (3, 2, 1) if extended else (2, 1, 0)
    rc = {73: (3128, 40857), 181: (223, 180673)}[phase][extended]
    m = mm[0]
    V = [b-a for a,b in zip(m,mm[1])]
    C = 2*angles[0]%M
    ep = angles[0]
    while any(gcd(a,ell)**20>=X
              for (a,*_),ell in zip(rows(0)[1],(ep,C-ep))):
        ep += M
    T = root(X**4,5)
    J = p*int(F(C*(m[1]+V[1]*T),p*m[1]))+2*p+jb
    lower = (J-F(1,2)-C)*m[1]/(C*V[1])
    r = -((-lower)//1)
    step = p**(e+1)
    r += (rc-r)%step

    def shifted(t):
        return tuple(a+t*b for a,b in zip(m,V))

    while gcd(*shifted(r)) != p**f:
        r += step
    q = shifted(r)
    assert T<=r<2*T<=X and round(F(C*q[1],m[1]))==J
    xi = [F(a*b,c) for a,b,c in zip((ep,C-ep),q,m)]
    W = min(q)//root(X,2)
    R = W*root(X,20)
    L = max(1,root(X,100)//4)
    count = 9
    assert count*L > root(X,100)
    n0 = round(xi[0])
    for start in (round(sum(xi)), round(sum(xi))+R):
        finish = start+count*L-1
        for j in (start,finish):
            n = j-n0
            assert abs(n0-xi[0])<W
            if start == round(sum(xi)):
                assert abs(n-xi[1])<W
            else:
                assert F(R,2)<n-xi[1]<2*R and abs(n-xi[1])<q[1]//2
        for d in (-11*L,-L,-1,0,1,L,11*L):
            joined = Counter()
            for k in range(count):
                add(joined,shift_difference(start+k*L,start+(k+1)*L-1,d))
            assert_equal(joined,shift_difference(start,finish,d))
            if d>0:
                edges = jumps(start,start+d-1)
                add(edges,jumps(finish+1,finish+d),-1)
                assert_equal(joined,edges)
    print(phase,(e,f),"exact gluing at the two original tag ends")


native.check = check
native.main()
