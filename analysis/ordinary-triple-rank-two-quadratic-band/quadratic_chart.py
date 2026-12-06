"""Exact rank-two pivot chart for a sorted triple of distinct shifts."""

from functools import lru_cache
from math import gcd, isqrt


def dot(v, w):
    return v[0]*w[0] + v[1]*w[1]


def det(v, w):
    return v[0]*w[1] - v[1]*w[0]


def canonical(v):
    return 0 <= v[0] <= v[1]


def companion(w):
    """Return q with det(w,q)=1 for the signed primitive vector w."""
    x, y = w
    a, b = abs(x), abs(y)
    u, v, next_u, next_v = 1, 0, 0, 1
    while b:
        k, rem = divmod(a, b)
        a, b = b, rem
        u, next_u = next_u, u-k*next_u
        v, next_v = next_v, v-k*next_v
    assert a == 1
    q = (-v if y >= 0 else v, u if x >= 0 else -u)
    assert det(w, q) == 1
    return q


@lru_cache(maxsize=256)
def factor(n):
    assert n >= 1
    out = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
        p = 3 if p == 2 else p+2
    if n > 1:
        out.append((n, 1))
    return tuple(out)


def odd_prime_sqrt(unit, p):
    """One unit square root modulo an odd prime, or None."""
    unit %= p
    if pow(unit, (p-1)//2, p) != 1:
        return None
    odd, e = p-1, 0
    while odd % 2 == 0:
        odd //= 2
        e += 1
    if e == 1:
        return pow(unit, (p+1)//4, p)
    z = 2
    while pow(z, (p-1)//2, p) != p-1:
        z += 1
    c = pow(z, odd, p)
    t = pow(unit, odd, p)
    r = pow(unit, (odd+1)//2, p)
    while t != 1:
        power, i = t, 0
        while power != 1:
            power = power*power % p
            i += 1
        assert i < e
        step = pow(c, 1 << (e-i-1), p)
        r = r*step % p
        c = step*step % p
        t = t*c % p
        e = i
    assert r*r % p == unit
    return r


def lift_simple_root(a, b, c, root, p, exponent):
    """Lift a root of a*x*x+b*x+c with unit derivative from p."""
    inverse = pow(2*a*root+b, -1, p)
    modulus = p
    for _ in range(1, exponent):
        value = a*root*root+b*root+c
        assert value % modulus == 0
        root += modulus*(-value//modulus*inverse % p)
        modulus *= p
    return root


def square_progressions(value, p, e):
    """Disjoint (residue,stride) for x*x=value modulo p**e."""
    unit = value
    v = 0
    while v < e and unit % p == 0:
        unit //= p
        v += 1
    if v == e:
        return [(0, p**((e+1)//2))]
    if v % 2:
        return []
    h = e-v
    scale = p**(v//2)
    if p == 2:
        roots, modulus = [1], 2
        for _ in range(1,h):
            roots = [a for r in roots for a in (r,r+modulus) if (a*a-unit) % (2*modulus) == 0]
            modulus *= 2
    else:
        root = odd_prime_sqrt(unit,p)
        if root is None:
            return []
        modulus = p**h
        r = lift_simple_root(1,0,-unit,root,p,h)
        roots = [r, (-r) % modulus]
    return [(scale*r, scale*modulus) for r in roots]


def primitive_local(a,b,c,p,e):
    modulus = p**e
    if a % p == 0:
        if b % p == 0:
            assert c % p != 0
            return []
        root = (-c*pow(b,-1,p)) % p
        return [(lift_simple_root(a,b,c,root,p,e),modulus)]
    if p == 2 and b % 2:
        return [(lift_simple_root(a,b,c,r,p,e),modulus)
                for r in (0,1) if (a*r*r+b*r+c) % 2 == 0]
    if p == 2:
        lead, shift, disc = a, b//2, (b//2)**2-a*c
    else:
        lead, shift, disc = 2*a, b, b*b-4*a*c
    return [((r-shift)*pow(lead,-1,stride) % stride, stride)
            for r,stride in square_progressions(disc,p,e)]


def quadratic_progressions(a,b,c,modulus):
    """Compressed disjoint progressions for a*x*x+b*x+c = 0 mod modulus."""
    assert a > 0 and modulus > 0
    content = gcd(a,b,c)
    m = modulus//gcd(content,modulus)
    a,b,c = a//content,b//content,c//content
    roots = [(0,1)]
    for p,e in factor(m):
        local = primitive_local(a,b,c,p,e)
        roots = [(r+k*((s-r)*pow(k,-1,l) % l), k*l)
                 for r,k in roots for s,l in local]
        if not roots:
            break
    return roots


def ceil_div(n,d):
    return -((-n)//d)


def ceil_sqrt(n):
    return isqrt(n-1)+1 if n else 0


def signed_bands(lo,hi):
    if lo > hi:
        return ()
    return ((-hi,-lo),(lo,hi)) if lo else ((-hi,hi),)


def norm_cut_bands(A,C,u,h2,b,lo,hi):
    """Exact a-intervals for the norm cut, conditional on an integral base."""
    dmax2 = A*hi-u*u
    if dmax2 < 0:
        return ()
    dmin = ceil_sqrt(max(0,A*lo-u*u))
    dmax = isqrt(dmax2)
    middle = A*h2+u*u-b*b
    center_offset = b*C+u
    out = []
    for l,r in signed_bands(dmin,dmax):
        bounds = (middle-2*b*l,middle-2*b*r)
        if max(bounds) < 0:
            continue
        ymin,ymax = ceil_sqrt(max(0,min(bounds))),isqrt(max(bounds))
        for x,y in signed_bands(ymin,ymax):
            left,right = ceil_div(x-center_offset,A),(y-center_offset)//A
            if left <= right:
                out.append((left,right))
    return tuple(sorted(out))


def intersect_disk(bands,A,C,b,T2):
    limit = 4*A*T2-b*b
    if limit < 0:
        return ()
    radical = isqrt(limit)
    left,right = ceil_div(-b*C-radical,A),(-b*C+radical)//A
    return tuple((max(l,left),min(r,right)) for l,r in bands if max(l,left) <= min(r,right))


def progression_hits(bands,progressions):
    for l,r in bands:
        for start,step in progressions:
            first = start+step*ceil_div(l-start,step)
            yield from range(first,r+1,step)


def pivot_points(shifts,left,right,w,g,bs,stats=None):
    """Yield (n,V,U1,U2,b) using the largest shift as base."""
    s,u_shift,t = shifts
    assert s < u_shift < t and gcd(*w) == 1 and g > 0
    h1,h2 = t-u_shift,t-s
    lo,hi = max(0,left.__floor__()-t+1),right.__floor__()-t
    if hi < lo or h1 % g:
        return
    A = dot(w,w)
    linear = h1//g-g*A
    if linear % 2 or linear*linear > 4*A*hi:
        return
    u = linear//2
    q = companion(w)
    C,D = dot(w,q),dot(q,q)
    assert A*D-C*C == 1
    for b in bs:
        assert b
        bands = norm_cut_bands(A,C,u,h2,b,lo,hi)
        bands = intersect_disk(bands,A,C,b,hi+h2)
        if not bands:
            continue
        roots = quadratic_progressions(A,linear,-h2,abs(b))
        if stats is not None:
            stats["band integers"] += sum(r-l+1 for l,r in bands)
            stats["nonempty bands"] += 1
            if not roots:
                stats["no modular root"] += 1
        for a in progression_hits(bands,roots):
            if stats is not None:
                stats["root candidates"] += 1
            polynomial = A*a*a+(linear+2*b*C)*a+b*b*D-h2
            if polynomial % (2*abs(b)):
                continue
            z = -polynomial//(2*b)
            v = q[1]*u-w[1]*z,w[0]*z-q[0]*u
            first = v[0]+g*w[0],v[1]+g*w[1]
            second = v[0]+a*w[0]+b*q[0],v[1]+a*w[1]+b*q[1]
            assert lo <= dot(v,v) <= hi
            assert dot(first,first)-dot(v,v) == h1 and dot(second,second)-dot(v,v) == h2
            if all(map(canonical,(v,first,second))):
                yield t+dot(v,v),v,first,second,b
