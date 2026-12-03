#!/usr/bin/env python3
"""Rebuild #3202 from the frozen Pell constants, using only the standard library."""
from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, gcd, isqrt, lcm, prod
from pathlib import Path
import re
import sys

NATIVE_SHA = "d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
a, stride = 1175107921, 36516630239
P, q, unit_prime = 10079, 1439, 161263
rows = (1523, 3547, 13003, 66587)
anchors = (P, q, *rows, unit_prime)


def crt(left, right):
    x, m = left
    y, n = right
    g = gcd(m, n)
    if (y - x) % g:
        return None
    n //= g
    digit = (y - x) // g * pow(m // g, -1, n) % n
    return x + m * digit, m * n


def row_orbit(start, step, p):
    point, roots = start, []
    for u in range(2 * p + 2):
        if W(point[1]) % p == 0:
            roots.append(u)
        x,z = point
        point = ((step[0]*x+step[1]*z)%p, (step[2]*x+step[3]*z)%p)
        if point == start:
            return u + 1, roots
    raise ValueError("orbit failed to close")


def mul(x, y, m):
    return tuple(sum(x[2*i+k] * y[2*k+j] for k in (0, 1)) % m
                 for i in (0, 1) for j in (0, 1))


def mpower(x, n, m):
    result = (1, 0, 0, 1)
    for digit in bin(n)[2:]:
        result = mul(result, result, m)
        if digit == "1":
            result = mul(result, x, m)
    return result


def W(z):
    return 100*z**4 + 36*z**2 + 5


def produce(data):
    source = data.decode()
    E, S = (int(re.search(r"^"+k+r" = (\d+)$", source, re.M)[1]) for k in ("E","S"))
    x, z = (int(i) for i in re.search(r"^GAMMA = \((\d+),(\d+)\)$", source, re.M).groups())
    assert x*x - 250*z*z == 1
    gamma = (x, 250*z, z, x)
    identity = (1, 0, 0, 1)

    def motion(p, e, step=1):
        return mpower(gamma, S*stride*step, p**e)

    def point(u, p, e):
        return mpower(gamma, E+S*(a+stride*u), p**e)

    def value(u, p, e):
        return W(point(u,p,e)[2]) % p**e

    def lift(u, step, p, e):
        pe = p**e
        m = p * pe
        move = motion(p, e+1, step)
        assert tuple(j % pe for j in move) == tuple(i % pe for i in identity)
        fixed = point(u,p,e+1)
        v = W(fixed[2]) % m
        assert v % pe == 0
        # Compute the derivative from the linearized displacement, not
        # a difference of two author-provided W reads.
        dz = (move[2]//pe * fixed[0] + (move[3]-1)//pe * fixed[2]) % p
        slope = (400*fixed[2]**3 + 72*fixed[2]) * dz % p
        assert slope
        digit = (-v//pe * pow(slope, -1, p)) % p
        child = u + step*digit
        assert value(child,p,e+1) == 0
        return child, slope

    def depth(u, p):
        e = 0
        while not value(u,p,e+1):
            e += 1
        return e

    for p in anchors:
        assert all(p%d for d in range(2,isqrt(p)+1))
    for p in (P,q):
        assert pow(11,(p-1)//2,p) == p-1
    assert crt((6982058,5039*P),(205,719)) == (a,stride)
    fixed = point(0,unit_prime,1)
    assert motion(unit_prime,1) == identity and W(fixed[2]) % unit_prime
    bad_p, slope_p = lift(0,1,P,2)
    bad_q, slope_q = lift(0,1,q,1)
    assert (bad_p,slope_p,bad_q,slope_q) == (3543,5995,596,545)
    print("guard normalized intercepts:", value(0,P,3)//P**2, value(0,q,2)//q)
    print("guard slopes and digits:", slope_p,bad_p,slope_q,bad_q)
    print("step coefficients:", [(p,motion(p,e+1)[0],motion(p,e+1)[2]//p**e)
                                  for p,e in ((P,2),(q,1))])
    print("fixed 161263 unit:", W(fixed[2])%unit_prime)

    base = {}
    for p in rows:
        fixed = point(0,p,1)
        move = motion(p,1)
        # The first matrix column is the native pair (x,z).
        d, rr = row_orbit((fixed[0],fixed[2]),move,p)
        base[p] = d, rr
    assert base == {1523:(761,[308,596]),3547:(197,[11,119]),
                    13003:(197,[135,192]),66587:(2561,[80])}, base
    common = sorted(r%197 for p in rows[1:] for r in base[p][1])
    independent = (761*1523,197*13*3547*13003*66587,P,q)
    assert all(gcd(k,d)==1 for i,k in enumerate(independent) for d in independent[:i])
    assert common == [11,80,119,135,192]
    def gap(rr,d):
        return min(v-u for u,v in zip(rr,rr[1:]+[rr[0]+d]))
    assert gap(base[1523][1],761) == 288 and gap(common,197) == 16

    r1,_ = lift(0,1,q,1)
    # Select the particular base classes that produce the native gap.
    d,roots = base[1523]
    r2 = (92-a)*pow(stride,-1,d*1523)%(d*1523)
    d2,_ = base[3547]
    r3 = (88-a)*pow(stride,-1,d2*3547)%(d2*3547)
    assert r2%d in roots and r3%d2 in base[3547][1]
    assert depth(r2,1523)==depth(r3,3547)==1
    joint = (0,1)
    for rr,m in ((bad_p,P),(r1-1,q),(r2-2,d*1523),(r3-3,d2*3547)):
        joint = crt(joint,(rr,m))
    g, modulus = joint
    assert (g,modulus) == (9305238331747107675,11746005879080656637)
    expected = [
        (2,1,0,0,0,0,0), (3,1,0,0,0,0,0), (2,2,0,0,0,0,0),
        (2,1,1,0,0,0,0), (2,1,0,1,0,0,0), (2,1,0,0,0,0,0),
    ]
    assert [tuple(depth(u,p) for p in anchors) for u in range(g-1,g+5)] == expected
    print("native gap and projected roots:", g, base)
    left, right = a+stride*(g-1), a+stride*(g+4)
    assert right-left == 5*stride and 0 <= a < stride
    print("empty t boundary control:", left+1,right-1,"length",right-left-1)

    # Generate genuinely native depth-3 and depth-5 points that separate
    # the finite cap semantics from the original all-unit condition.
    for e in (3,5):
        p = 3547
        d,r = d2,r3%d2
        step = d
        for lev in range(1,e):
            r,_ = lift(r,step,p,lev)
            step *= p
        child,_ = lift(r,step,p,e)
        u0 = r if child != r else r+step
        assert depth(u0,p)==e
        u,m = crt((u0,step*p),(0,P))
        u,m = crt((u,m),(0,q))
        u,m = crt((u,m),(0,761))
        vals = tuple(depth(u,s) for s in anchors)
        assert vals==(2,1,0,e,0,0,0)
        print("native nonunit cap control:", u,vals)

    def shells(p, cap):
        d, rr = base[p]
        for root in rr:
            r, m = root,d
            for e in range(1,cap+1):
                child,_ = lift(r,m,p,e)
                if e%2:
                    yield (r,m),-1
                    yield (child,m*p),1
                r,m = child,m*p

    def multiply(left,right):
        out = Counter()
        for x,c in left.items():
            for y,d in right.items():
                j = crt(x,y)
                if j is not None:
                    out[j] += c*d
        return {key:v for key,v in out.items() if v}

    def bounds(mod, coeff):
        offsets = sorted(coeff)
        # On each interval of constancy of the strict prefix, check
        # the first and last permitted lattice positions.
        prefix = [0]
        for u in offsets:
            prefix.append(prefix[-1]+coeff[u])
        total = prefix[-1]
        g = gcd(mod,197)
        lo, hi = [None]*g,[None]*g
        for k,r in enumerate([-1]+offsets):
            upper = offsets[k] if k<len(offsets) else mod-1
            for tag in range(g):
                lower = r+1+(tag-r-1)%g
                top = upper-(upper-tag)%g
                if lower>top:
                    continue
                for x in (lower,top):
                    assert prefix[k] == prefix[bisect_left(offsets,x)]
                    value = mod*prefix[k]-total*x
                    lo[tag] = value if lo[tag] is None else min(lo[tag],value)
                    hi[tag] = value if hi[tag] is None else max(hi[tag],value)
        return lo,hi

    C = (0,1)
    n = 10**7
    for cap,expected in ((1,(123,9759488)),(3,(437,9759175))):
        group = {C:1}
        for p in rows[1:]:
            for key,c in shells(p,cap):
                group[key]=c
        tab = multiply({C:1,**dict(shells(rows[0],cap))},group)
        tab = multiply(tab,{C:1,(bad_p,P):-1})
        tab = multiply(tab,{C:1,(bad_q,q):-1})
        M = lcm(*(m for r,m in tab))
        l0,l1 = [0]*197,[0]*197
        bymod = defaultdict(dict)
        for (r,m),c in tab.items():
            bymod[m][r] = c
        for m,coeff in bymod.items():
            lo,hi = bounds(m,coeff)
            for j in range(197):
                l0[j] += (M//m)*lo[j%len(lo)]
                l1[j] += (M//m)*hi[j%len(hi)]
        rho = sum(F(c,m) for (r,m),c in tab.items())
        mass = [F(len(rr),d)*sum(F(p-1,p**j) for j in range(1,cap+1,2))
                for p,(d,rr) in base.items()]
        assert rho == (1-mass[0])*(1-sum(mass[1:]))*F(P-1,P)*F(q-1,q)
        linked = min(l0[(j+n)%197]-l1[j] for j in range(197))
        uniform = F(max(l1)-min(l0),M)
        lower = n*rho + F(linked,M)
        assert (ceil(uniform),ceil(lower))==expected
        print("long cap / period ratio / ceiling / linked lower / count:",
              cap,rho,ceil(uniform),lower,ceil(lower))
        def exact(lo,hi):
            return sum(c*((hi-r)//m-(lo-1-r)//m) for (r,m),c in tab.items())
        assert [exact(*w) for w in ((g,g+3),(g-1,g+3),(g,g+4),(0,4))] == [0,1,1,5]
        assert exact(31,M+30) == rho*M
        print("sample 10M counts (start 0, start g-63):",exact(0,n-1),exact(g-63,g+n-64))


if __name__ == "__main__":
    assert len(sys.argv) == 2, "supply the pinned h91_first_joint_odd_veto.py"
    data = Path(sys.argv[1]).read_bytes()
    assert sha256(data).hexdigest() == NATIVE_SHA
    produce(data)
