from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, prod

V = 337
X, H, K = V**96, V**64, V**32
Q1, Q2, E = 29, 37, 1080
# beta = 1/96 and b = 1/176 put both anchors in [X^b, 2 X^b).
assert Q2**11 < 2**11*V**6 < (2*Q1)**11
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2,isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    i = 0
    while p**(2**(i+1)) <= V:
        i += 1
    BINS[i].append(p)


def crt(base, step, value, modulus):
    return base+step*((value-base)*pow(step,-1,modulus) % modulus)


def last_below(base, step, value, target):
    lo, hi = 0, 1
    assert value(base) <= target
    while value(base+hi*step) <= target:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if value(base+mid*step) <= target:
            lo = mid
        else:
            hi = mid
    return base+lo*step


def optional_weight(s, t, q):
    a = s*s+t*t
    roots = {p: 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
             for p in PRIMES}
    y = {p: F(p+1,2*p-1) for p in PRIMES}
    variables = {p: y[p]*F(roots[p],p) for p in PRIMES}
    upper, correction = {}, {}
    for i, primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*i-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for r in range(cap,0,-1):
                    e[r] += variables[p]*e[r-1]
        upper[i] = sum((-1)**(r+marked)*e[r] for r in range(cap))
        correction[i] = e[cap]
    brun = prod(upper.values())-sum(
        value*prod(u for k,u in upper.items() if k != i)
        for i,value in correction.items()
    )
    assert brun < 0
    return -y[q]*brun*(1-F(roots[q],q))


def address(phase, top, bottom, q):
    s,t = top
    z,w = bottom
    a = s*s+t*t
    m = (s-w)**2+(t+z)**2
    assert gcd(s,t) == 1 and s*w-t*z == 6
    assert (s % 1080,t % 1080,m % 216,m % 5,m*(m+24) % q) == (659,656,phase,3,0)
    assert m+24 == (s+w)**2+(t-z)**2
    assert F(X,10**6) <= a <= F(X,1000)
    assert optional_weight(s,t,q) > 0
    a0 = a+F(36,a)-12
    disp = F((s*z+t*w)**2,a)
    assert disp == m-a0
    assert int(disp <= m-a0)-int(disp <= m-H-a0) == 1
    assert int(disp <= m+H-a0)-int(disp <= m-a0) == 0
    return s,t,a,a0,m,z % E,(z-z % E)//E


def affine_row(phase, q, other, target):
    j = {73:370,181:100}[phase]
    def top(k):
        return 11+216*k,8+216*k
    def norm(k):
        s,t = top(k)
        return s*s+t*t+(2+j*s)**2+(2+j*t)**2-12
    base, step = 3,5
    for r,mod in (
        (next(k for k in range(13) if top(k)[0] % 13 == 0),13),
        (next(k for k in range(q) if norm(k) % q == 0 and top(k)[0] % q),q),
        (0,other),
    ):
        base,step = crt(base,step,r,mod),step*mod
    k = last_below(base,step,norm,target)
    s,t = top(k)
    return address(phase,(s,t),(2+j*s,2+j*t),q)


def threshold(row, endpoint):
    s,t,a,_,_,z0,_ = row
    radius = isqrt(s*s*(a*(endpoint+12-a)-36))
    return ((radius-6*t)//a-z0)//E

def private_addresses(phase, top, q):
    s,u = top
    k = (6-2*(s-u))//216
    c = -k*pow(u,-1,s) % s
    b = (k+u*c)//s
    c0,b0 = 2+216*c,2+216*b
    a = s*s+u*u

    def norm(j):
        return a+(c0+j*s)**2+(b0+j*u)**2-12

    start = {73:46,181:100}[phase]
    start = next(j for j in range(start,start+540,108) if norm(j) % 5 == 3)
    rows = [address(phase,top,(c0+j*s,b0+j*u),q)
            for j in range(start,start+E*q,E)
            if norm(j)*(norm(j)+24) % q == 0]
    assert len(rows) == 4-2*(a % q == 0)-((a-6) % q == 0)-((a+6) % q == 0)
    assert len({(row[5],row[6] % (q*s)) for row in rows}) == len(rows)
    return rows


def check_atom(phase):
    row = affine_row(phase,Q1,Q2,X//2)
    m,j = row[4],row[-1]
    assert X//3 < m-H < m < X
    assert threshold(row,m) == j
    assert threshold(row,m-1) == j-1
    assert threshold(row,m-H) < j <= threshold(row,m)
    upper = int(j <= threshold(row,m))-int(j <= threshold(row,m-H))
    lower = int(j <= threshold(row,m+H))-int(j <= threshold(row,m))
    assert (upper,lower) == (1,0)
    # At equality the included prefix is j and the excluded prefix is j-1.
    assert int(j <= j)-int(j <= j-1) == 1

    modulus = Q1*row[0]
    k = row[0]//V**16
    for h in (Q1*k,Q1*k+1):
        a,b = j-3,j
        product = Counter()
        for t in range(a,b+1):
            product[(h*(1-t)) % modulus] += 1
            product[(-h*t) % modulus] -= 1
        edges = Counter()
        edges[(-h*(a-1)) % modulus] += 1
        edges[(-h*b) % modulus] -= 1
        assert +product == +edges and -product == -edges

def ge_linear(x, y, threshold, ratio2):
    # Compare x - sqrt(ratio2)*y with threshold for y >= 0.
    shifted = x-threshold
    return shifted >= 0 and shifted**2 >= ratio2*y*y


def le_linear(x, y, threshold, ratio2):
    shifted = x-threshold
    return shifted <= 0 or shifted**2 <= ratio2*y*y


def tile_sign(a,b,width,ratio2,margin):
    if ge_linear(a,b+width,margin,ratio2):
        return 1
    if le_linear(a+width,b,-margin,ratio2):
        return -1
    return 0


def rejected_leaf(x,y,ratio2,eta):
    assert 0 <= x < 4 and 0 <= y < 4
    a,b,width = F(0),F(0),F(4)
    while True:
        if tile_sign(a,b,width,ratio2,8*width):
            return None
        if width < 2*eta:
            assert width >= eta
            return a,b,width
        width /= 2
        if x >= a+width:
            a += width
        if y >= b+width:
            b += width


def multiple_count(lo,hi,m):
    return hi//m-(lo-1)//m if lo <= hi else 0


def remaining(lo,hi,q,n):
    return (multiple_count(lo,hi,1)-multiple_count(lo,hi,q)
            -multiple_count(lo,hi,n)+multiple_count(lo,hi,q*n))


def nonneutral_interval(a,width,q):
    return ceil(a*q*K),ceil((a+width)*q*K)-1


def active_leaf(phase):
    d_stride = 1080*Q1*Q2
    d = V**16-((V**16-1) % d_stride)
    n_seed,n_stride = crt(659,1080,1,659),1080*659
    target = V**48//(100*d)
    n = n_seed+((target-n_seed)//n_stride)*n_stride
    while gcd(n*(2*n-659),Q1*Q2) != 1:
        n += n_stride
    np = 2*n-659
    p1,p2 = d*n,d*np
    assert gcd(p1,p2) == d and gcd(p1*p2,Q1*Q2) == 1
    assert V**16//2 < d <= V**16 and p2-p1 > V**46

    left = private_addresses(phase,(p1,p1-3),Q1)[0]
    right = private_addresses(phase,(p2,p2-3),Q2)[0]
    a1,a2 = left[2],right[2]
    S0 = a2-a1
    assert F(5*X,10000) < S0 < F(7*X,10000)
    midpoint,length = F(X,2),V**84
    early,late = midpoint-F(length,2),midpoint+F(length,2)
    assert F(X,3) < early < late < X
    lam = F(1,V**6)

    h_deleted = (Q1+1)*n
    x = F(h_deleted,Q1*K)
    assert h_deleted % Q1 and h_deleted % n == 0
    for i in (0,1):
        for ip in (0,1):
            tau,taup = left[3]-i*H,right[3]-ip*H
            offset = taup-tau
            assert abs(offset-S0) < 2*H

            def r2(z):
                return F(a1*(z-tau),a2*(z-taup))

            r_mid = r2(midpoint)
            r_edges = (r2(early),r2(late))
            assert min(r_mid,*r_edges) > F(1,16)
            motion_upper = max(2*abs(r-r_mid) for r in r_edges)
            assert max(F(length)*abs(offset)/X**2,motion_upper) < lam

            ideal = F(h_deleted,Q1)**2/r_mid
            k0 = isqrt(floor(ideal))
            hp = next(Q2*k+1 for k in range(k0,k0+4) if (Q2*k+1) % np)
            y = F(hp,Q2*K)
            assert F(1,1000) < abs(x-y) < F(1,10)
            assert hp % Q2 and hp % np
            assert ge_linear(x,y,-lam/10,r_mid) and le_linear(x,y,lam/10,r_mid)
            leaf = rejected_leaf(x,y,r_mid,lam)
            assert leaf is not None
            u,v,width = leaf
            assert u <= x < u+width and v <= y < v+width
            lo,hi = nonneutral_interval(u,width,Q1)
            lop,hip = nonneutral_interval(v,width,Q2)
            assert lo <= h_deleted <= hi and lop <= hp <= hip
            assert multiple_count(lo,hi,n)-multiple_count(lo,hi,Q1*n) == 1
            assert F(9,10*V**16) < F(lo,Q1*p1) <= F(hi,Q1*p1) < F(6,5*V**16)
            assert F(9,10*V**16) < F(lop,Q2*p2) <= F(hip,Q2*p2) < F(6,5*V**16)

            # One physical #3155 band inside the left leaf, away from h_deleted.
            a,b = lo+(hi-lo)//4,lo+3*(hi-lo)//4
            band_mid = max((a,b),key=lambda h: abs(h-h_deleted))
            xi_width = F(1,Q1*V**42)
            h_half_width = xi_width*Q1*p1/2
            blo,bhi = ceil(band_mid-h_half_width),floor(band_mid+h_half_width)
            assert lo < blo <= bhi < hi and not blo <= h_deleted <= bhi
            clipped = remaining(blo,bhi,Q1,n)
            assert clipped > V**5
            left_count = remaining(lo,hi,Q1,n)-clipped
            right_count = remaining(lop,hip,Q2,np)
            assert left_count > Q1*K*width/3 and right_count > Q2*K*width/3
            assert left_count*right_count > Q1*Q2*K*K*width**2/9

    # Exact endpoint cancellation in the sharp disk prefix at both phases.
    check_atom(phase)


gamma = F(1,16)
assert F(7,30)+F(1,6) == F(2,5)
assert F(2,3)*F(2,5)-F(1,6) == F(1,10)
assert F(19,15)+F(2,5)*gamma+F(1,24) == F(4,3)
assert F(7,6)+gamma < F(19,15)+F(2,5)*gamma
for phase in (73,181):
    active_leaf(phase)
    print(f"phase {phase}: four macroscopic rejected leaves with active quotient and old-band deletions")
print("PASS: original sharp atoms, marked Brun signs and surviving integer packets")
