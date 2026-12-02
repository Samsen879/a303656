"""Exact common-base projection for a canonical rank-two triple."""

from math import gcd,isqrt


def dot(v, w):
    return v[0]*w[0]+v[1]*w[1]


def det(v, w):
    return v[0]*w[1]-v[1]*w[0]


def canonical(v):
    return 0 <= v[0] <= v[1]


def ceil_div(x, m):
    return -((-x)//m)


def ceil_sqrt(x):
    return isqrt(x-1)+1 if x else 0


def companion(w):
    """A Bezout companion q with det(w,q)=1."""
    x,y = w
    a,b = abs(x),abs(y)
    u,v = 1,0
    pu,pv = 0,1
    while b:
        k,r = divmod(a,b)
        a,b = b,r
        u,pu = pu,u-k*pu
        v,pv = pv,v-k*pv
    assert a == 1
    q = (-v if y>=0 else v,u if x>=0 else -u)
    assert det(w,q) == 1
    return q


def unproject(w, q, x, y):
    A,C = dot(w,w),dot(w,q)
    d = x-C*y
    if d % A:
        return None
    a = d//A
    return (a*w[0]+y*q[0],a*w[1]+y*q[1])


def projection_ordinates(A, C, u, low, high):
    """Enumerate det(w,V) on the exact cut."""
    max_square = A*high-u*u
    if max_square < 0:
        return
    lo = ceil_sqrt(max(0,A*low-u*u))
    hi = isqrt(max_square)
    if lo > hi:
        return
    bands = ((-hi,-lo),(lo,hi)) if lo else ((-hi,hi),)
    residue = (-C*u) % A
    for left,right in bands:
        first = residue+A*ceil_div(left-residue,A)
        yield from range(first,right+1,A)


def norm_rows(low, high):
    """Direct-address table of canonical representations, starting at low."""
    assert low >= 0
    if high < low:
        return []
    rows = [[] for _ in range(high-low+1)]
    for y in range(isqrt(high)+1):
        start = ceil_sqrt(max(0,low-y*y))
        end = min(y,isqrt(high-y*y))
        for x in range(start,end+1):
            rows[x*x+y*y-low].append((x,y))
    return rows


def norm_row(k):
    """On-demand alternative using one coordinate and integer square roots."""
    if k<0:
        return
    for x in range(isqrt(k//2)+1):
        y = isqrt(k-x*x)
        if x*x+y*y == k:
            yield x,y


def available(shifts, L, U):
    t = shifts[2]
    return max(0,L.__floor__()-t+1),U.__floor__()-t


def pivot_points(shifts,L,U,w,g,representations=norm_row,q=None,stats=None):
    """Yield (n,V,U1,U2,b). The shift tuple is sorted in increasing order."""
    s,u_shift,t = shifts
    assert s<u_shift<t and gcd(*w)==1 and g>0
    low,high = available(shifts,L,U)
    h1,h2 = t-u_shift,t-s
    if high<low or h1%g:
        return
    A = dot(w,w)
    L1 = h1//g-g*A
    if L1%2:
        return
    u0 = L1//2
    q = companion(w) if q is None else q
    assert det(w,q)==1
    C,D = dot(w,q),dot(q,q)
    assert A*D-C*C==1
    for rho in projection_ordinates(A,C,u0,low,high):
        if stats is not None:
            stats["base ordinates"] += 1
        V = unproject(w,q,u0,rho)
        k = (u0*u0+rho*rho)//A
        assert V is not None and dot(V,V)==k and low<=k<=high
        U1 = V[0]+g*w[0],V[1]+g*w[1]
        if not canonical(V) or not canonical(U1):
            continue
        if stats is not None:
            stats["canonical bases"] += 1
        for U2 in representations(k+h2):
            if stats is not None:
                stats["third norm candidates"] += 1
            x,y = dot(w,U2),det(w,U2)
            assert x*x+y*y==A*(k+h2) and unproject(w,q,x,y)==U2
            b = y-rho
            if b:
                yield t+k,V,U1,U2,b


def large_sector(shifts,L,U,min_norm_sq,min_abs_b):
    """Scan a large-pivot sector using an interval table for the third norm."""
    s,u,t = shifts
    low,high = available(shifts,L,U)
    assert min_norm_sq>=1 and min_abs_b>=1
    if high<low:
        return
    T2 = high+t-s
    start = low+t-s
    table = norm_rows(start,T2)

    def lookup(k):
        return table[k-start]

    edge = 2*isqrt(T2)+1
    for x in range(-edge,edge+1):
        for y in range(-edge,edge+1):
            w = x,y
            A = dot(w,w)
            if not min_norm_sq<=A<=4*T2 or gcd(x,y)!=1:
                continue
            for g in range(1,min(t-u,isqrt((4*T2)//A))+1):
                if (t-u)%g==0:
                    for n,V,U1,U2,b in pivot_points(shifts,L,U,w,g,lookup):
                        if abs(b)>=min_abs_b:
                            yield n,V,U1,U2,w,g,b
