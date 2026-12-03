from collections import Counter, defaultdict
from fractions import Fraction as F
from math import floor, gcd, isqrt, prod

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

def gaussian_top(y, sign):
    x = 2*y-653
    return 4321*x-sign*1080*y, 4321*y+sign*1080*x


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


def common_pivot_control(phase):
    stride = 1080*Q1*Q2
    d = V**16-((V**16-1) % stride)
    n = (V**48//(100*d))-((V**48//(100*d)-659) % 1080)
    while gcd(n*(n+1080),Q1*Q2) != 1:
        n += 1080
    p1,p2 = d*n,d*(n+1080)
    assert gcd(p1,p2) == d and p2-p1 == 1080*d
    assert V**16//2 < d <= V**16
    left = [private_addresses(phase,(p1,p1-3),q) for q in (Q1,Q2)]
    right = private_addresses(phase,(p2,p2-3),Q2)
    assert 0 < right[0][2]-left[0][0][2] < H*100

    mark = left[0][0]
    t1,t2 = left[0][0][-1],left[0][1][-1]
    t_other = left[1][0][-1]
    assert t1 % p1 == t2 % p1 == t_other % p1
    prefix = threshold(mark, X//2)
    k = n+1
    assert (F(k*(t1-prefix),p1)-F(k*(t_other-prefix),p1)).denominator == 1
    assert F(k*(t2-t1),p1).denominator == 1
    assert F((Q1*k+1)*(t2-t1),Q1*p1).denominator == Q1
    assert k % n and (Q1*k) % n and (Q2*k) % n

    # Both inclusion-exclusion deletions are active in real critical bands.
    for q in (Q1,Q2):
        for center, kind in ((q*n,0),((q+1)*n,1)):
            low,high = center-2*q,center+2*q
            assert F(1,2*V**16) < F(low,q*p1) < F(high,q*p1) < F(4,V**16)
            exact = lambda g: high//g-(low-1)//g
            neutral = [h for h in range(low,high+1) if h % q == 0 and h % n]
            other = [h for h in range(low,high+1) if h % q and h % n]
            assert len(neutral) == exact(q)-exact(q*n)
            assert len(other) == exact(1)-exact(q)-exact(n)+exact(q*n)
            assert center % n == 0 and (center % q != 0) == bool(kind)
            assert center not in neutral+other

    # Two true anchor labels can charge one shared physical norm.
    base = t1 % p1
    shift1,shift2 = (t1-base)//p1,(t_other-base)//p1
    t_both = base+p1*crt(shift1 % Q1,Q1,shift2 % Q2,Q2)
    z = mark[5]+E*t_both
    w = (6+(p1-3)*z)//p1
    m = (p1-w)**2+(p1-3+z)**2
    assert p1*w-(p1-3)*z == 6 and (m % 216,m % 5) == (phase,3)
    assert m*(m+24) % (Q1*Q2) == 0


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


def accepted_tile(x,y,ratio2,eta):
    assert 0 <= x < 4 and 0 <= y < 4
    a,b,width = F(0),F(0),F(4)
    while width >= eta:
        sign = tile_sign(a,b,width,ratio2,8*width)
        if sign:
            return a,b,width,sign
        width /= 2
        if x >= a+width:
            a += width
        if y >= b+width:
            b += width
    return None


def discrete_abel_control():
    # Unequal signed sides with holes and a nonseparable reciprocal multiplier.
    left,right = [2,0,-3,1,5],[-1,4,0,-2]
    n,m = len(left),len(right)
    ps = [sum(left[:i+1]) for i in range(n)]
    qs = [sum(right[:j+1]) for j in range(m)]
    def f(i,j):
        return F(1,17+2*i-3*j) if i < n and j < m else F(0)
    direct = sum(left[i]*right[j]*f(i,j) for i in range(n) for j in range(m))
    completed = sum(ps[i]*qs[j]*(f(i,j)-f(i+1,j)-f(i,j+1)+f(i+1,j+1))
                    for i in range(n) for j in range(m))
    assert direct == completed != 0


def native_tiles(phase):
    gauss = 4321**2+1080**2
    base,step = 656,1080
    for residue,mod in ((1,653),(0,gauss),(1,Q1),(1,Q2)):
        base,step = crt(base,step,residue,mod),step*mod

    def norm(y):
        return gauss*((2*y-653)**2+y*y)

    y1 = last_below(base,step,norm,X//10000)
    p1 = gaussian_top(y1,1)[0]
    y2 = last_below(base,step,norm,2*norm(y1))
    for j in range(50):
        right_top = gaussian_top(y2+j*step,-1)
        d = gcd(p1,right_top[0])
        if d < V**8:
            break
    else:
        raise AssertionError("large pivot gcd")
    left = private_addresses(phase,gaussian_top(y1,1),Q1)[0]
    right = private_addresses(phase,right_top,Q2)[0]
    p2,a1,a2 = right[0],left[2],right[2]
    assert gcd(p1*p2,Q1*Q2) == 1 and p2-p1 > V**46
    assert F(199,100) < F(a2,a1) < F(201,100)
    center,length = F(X,2),V**84
    starts = (center-F(length,2),center+F(length,2))
    assert F(X,3) < starts[0] < starts[1] < X
    lam = F(1,V**4)
    critical_low,critical_high = F(60,V**16),F(105,V**16)
    h = Q1*(91*p1//V**16)+1
    hp = Q2*(91*p2//V**16)+1
    assert h % Q1 and hp % Q2 and h % (p1//d) and hp % (p2//d)
    assert critical_low < F(h,Q1*p1) < critical_high
    assert critical_low < F(hp,Q2*p2) < critical_high
    x,y = F(h,Q1*K),F(hp,Q2*K)
    assert F(1,10) < abs(x-y) < 2
    assert abs(F(h,Q1*p1)-F(hp,Q2*p2)) < F(1,V**40)

    # A literal optional bin with the length allowed by #3155.
    for q,pivot,chosen in ((Q1,p1,h),(Q2,p2,hp)):
        center_xi = F(100,V**16)
        width = F(1,q*V**42)
        deleted = floor(center_xi*q*pivot)
        assert abs(F(deleted,q*pivot)-center_xi) < width/2
        assert abs(F(chosen,q*pivot)-center_xi) > width/2

    for i in (0,1):
        for ip in (0,1):
            tau,taup = left[3]-i*H,right[3]-ip*H
            assert F(X,20000) < taup-tau < F(X,5000)

            def r2(z):
                return F(a1*(z-tau),a2*(z-taup))

            mid = r2(center)
            e0,e1 = (r2(z) for z in starts)
            assert min(mid,e0,e1) > F(1,16)
            # r+r_* > 1/2 throughout the true interval.
            eta = max(lam,F(length)*(taup-tau)/X**2,2*abs(e0-mid),2*abs(e1-mid))
            tile = accepted_tile(x,y,mid,eta)
            assert tile is not None
            a,b,width,sign = tile
            assert eta <= width and a <= x < a+width and b <= y < b+width
            assert all(tile_sign(a,b,width,rr,width) == sign for rr in (e0,e1))

            # Match the actual curved derivative on the same native pair.
            kstar = isqrt(floor(F(h,Q1)**2/mid))
            hp_match = next(Q2*k+1 for k in range(kstar,kstar+4)
                            if (Q2*k+1) % (p2//d))
            ym = F(hp_match,Q2*K)
            assert hp_match % Q2 and hp_match % (p2//d)
            assert critical_low < F(hp_match,Q2*p2) < critical_high
            assert F(1,10) < abs(x-ym) < 2
            assert ge_linear(x,ym,-lam/10,mid) and le_linear(x,ym,lam/10,mid)
            assert accepted_tile(x,ym,mid,eta) is None


discrete_abel_control()
assert F(1,6) > F(1,24) and F(11,60) > F(2,24)
b,sigma = F(1,176),F(1,1000)
p = F(1,12)-2*b-sigma
assert 2*p+b < F(1,6) and 2*p+2*b < F(11,60)
for phase in (73,181):
    check_atom(phase)
    common_pivot_control(phase)
    native_tiles(phase)
    print(f"phase {phase}: sharp atoms, true deletions, macroscopic tiles and wide stationary exclusion")
print("PASS: exact two-variable summation and all four native endpoint pairs")
