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


def adverse(phase):
    n = 4321**2+1080**2
    base,step = 656,1080
    for r,mod in ((1,653),(0,n),(1,Q1),(1,Q2)):
        base,step = crt(base,step,r,mod),step*mod

    def a(y):
        return n*((2*y-653)**2+y*y)

    y1 = last_below(base,step,a,X//10000)
    p1 = gaussian_top(y1,1)[0]
    offset = H*V**12
    y2 = last_below(base,step,a,a(y1)+offset//2)
    for j in range(50):
        right_top = gaussian_top(y2+j*step,-1)
        d = gcd(p1,right_top[0])
        if d < V**8:
            break
    else:
        raise AssertionError("large common divisor in fixture")
    left = private_addresses(phase,gaussian_top(y1,1),Q1)[0]
    right = private_addresses(phase,right_top,Q2)[0]
    p2,a1,a2 = right[0],left[2],right[2]
    assert gcd(p1*p2,Q1*Q2) == 1 and p2-p1 > V**46
    assert F(49,100)*offset < a2-a1 < F(51,100)*offset

    center,length = F(X,2),V**84
    for t,tp in ((0,0),(0,1),(1,0)):
        h = next(Q1*k+t for k in range(K,K+4) if (Q1*k+t) % (p1//d))
        exact = F(h,Q1)**2 * F(a2*(center-right[3]),a1*(center-left[3]))
        k0 = isqrt(floor(exact))
        hp = next(Q2*k+tp for k in range(k0,k0+4) if (Q2*k+tp) % (p2//d))
        assert (h % Q1,hp % Q2) == (t,tp)
        assert F(V**12,10**6) < F(hp,Q2)-F(h,Q1) < 10**6*V**12
        assert all(F(50,V**16) < f < F(200,V**16)
                   for f in (F(h,Q1*p1),F(hp,Q2*p2)))
        ratio2 = F(hp*Q1,h*Q2)**2
        # The affine squared-derivative defect is maximized at an endpoint.
        for Z in (center-F(length,2),center+F(length,2)):
            assert F(X,3) < Z < X
            for i in (0,1):
                for ip in (0,1):
                    defect = a2*(Z+ip*H-right[3])-ratio2*a1*(Z+i*H-left[3])
                    assert abs(defect)*length < F(H*X*X,10**6)


assert F(7,30)+F(1,6) == F(2,5)
assert F(2,3)*F(2,5)-F(1,6) == F(1,10)
assert F(2,3)+F(1,2)+F(1,10) == F(19,15) == F(4,3)-F(1,15)
assert F(7,6)+F(1,87) < F(19,15)
for phase in (73,181):
    check_atom(phase)
    common_pivot_control(phase)
    adverse(phase)
    print(f"phase {phase}: exact atoms, active gcd deletion and all three neutral types")
print("PASS: neutral label multiplicities and farther-out curved endpoint controls")
