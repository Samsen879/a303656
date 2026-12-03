from collections import Counter, defaultdict
from fractions import Fraction as F
from math import floor, gcd, isqrt, prod

V = 337
X, H, K = V**96, V**64, V**32
E, PRIME_SHARED, Q1, Q2 = 1080, 13, 29, 37
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % t for t in range(2, isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    i = 0
    while p**(2**(i+1)) <= V:
        i += 1
    BINS[i].append(p)


def top(k):
    return 11+216*k, 8+216*k


def norm(k, j):
    s, u = top(k)
    return s*s+u*u+(2+j*s)**2+(2+j*u)**2-12


def select(j, q, other, target):
    base, stride = 3, 5
    local = ((next(k for k in range(PRIME_SHARED) if top(k)[0] % PRIME_SHARED == 0),
              PRIME_SHARED),
             (next(k for k in range(q) if norm(k,j) % q == 0 and top(k)[0] % q), q),
             (0, other))
    for r, modulus in local:
        base += stride*((r-base)*pow(stride,-1,modulus) % modulus)
        stride *= modulus
    lo, hi = 0, 1
    while norm(base+hi*stride,j) <= target:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if norm(base+mid*stride,j) <= target:
            lo = mid
        else:
            hi = mid
    return base+lo*stride


def actual_weight(k, q):
    a = sum(v*v for v in top(k))
    roots = {p: sum(norm(k,j)*(norm(k,j)+24) % p == 0 for j in range(p))
             for p in PRIMES}
    assert all(roots[p] == 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
               for p in PRIMES)
    y = {p: F(p+1,2*p-1) for p in PRIMES}
    t = {p: y[p]*F(roots[p],p) for p in PRIMES}
    upper, correction = {}, {}
    for i,primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*i-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for r in range(cap,0,-1):
                    e[r] += t[p]*e[r-1]
        upper[i] = sum((-1)**(r+marked)*e[r] for r in range(cap))
        correction[i] = e[cap]
    signed = prod(upper.values())-sum(
        value*prod(v for k0,v in upper.items() if k0 != i)
        for i,value in correction.items()
    )
    assert signed < 0
    return -y[q]*signed*(1-F(roots[q],q))


def address(phase, j, k, q):
    pivot,u = top(k)
    z,w = 2+j*pivot,2+j*u
    a,m = pivot*pivot+u*u,norm(k,j)
    assert pivot*w-u*z == 6 and gcd(pivot,u) == 1
    assert (m % 216,m % 5,m % q) == (phase,3,0)
    assert m == (pivot-w)**2+(u+z)**2 and m+24 == (pivot+w)**2+(u-z)**2
    assert actual_weight(k,q) > 0
    assert F(X,10**6) <= a <= F(X,1000)
    z0,zeta = z % E,(z-z % E)//E
    assert zeta % pivot == (-6*pow(u,-1,pivot)-z0)*pow(E,-1,pivot) % pivot
    assert (E*(zeta % q)+z0) % q == z % q
    a0 = a+F(36,a)-12
    disp = F((pivot*z+u*w)**2,a)
    assert disp == m-a0 and a0+H < m-H
    def disk(y):
        return int(disp <= y-a0)
    assert disk(m)-disk(m-H) == 1 and disk(m+H)-disk(m) == 0
    return pivot,u,a,m,z0,zeta


def prefix_threshold(row, Y):
    pivot,u,a,_,z0,_ = row
    radius = isqrt(pivot*pivot*(a*(Y+12-a)-36))
    return ((radius-6*u)//a-z0)//E


def normalized_phase(h, q, row, threshold):
    pivot,_,_,_,_,zeta = row
    return F(h*(zeta-threshold),q*pivot)


def native_fixture(phase):
    j = {73:370,181:100}[phase]
    k1 = select(j,Q1,Q2,X//2)
    left = address(phase,j,k1,Q1)
    k2 = select(j,Q2,Q1,left[3]+H//2)
    right = address(phase,j,k2,Q2)
    p1,p2 = left[0],right[0]
    d = gcd(p1,p2)
    assert gcd(p1*p2,Q1*Q2) == 1 and p2-p1 > V**14
    assert F(49,100)*H < right[3]-left[3] <= H//2
    assert F(H,10**6) < right[2]-left[2] < H
    i1 = prefix_threshold(left,right[3])
    i2 = prefix_threshold(right,right[3])
    assert i2 == right[-1]  # the literal upper disk includes this atom

    r,rp = 1,2
    for k in range(K//4,K//4+4):
        h,hp = Q1*k+r,Q2*k+rp
        if h % (p1//d) and hp % (p2//d):
            g = F(left[-1]-i1,p1)-F(right[-1]-i2,p2)
            private = normalized_phase(r,Q1,left,i1)-normalized_phase(rp,Q2,right,i2)
            direct = normalized_phase(h,Q1,left,i1)-normalized_phase(hp,Q2,right,i2)
            assert direct == k*g+private
            assert h % Q1 and hp % Q2
            assert F(30,V**16) < F(h,Q1*p1) < F(300,V**16)
            print(f'phase {phase}: native signed grouping, private digits, complement and both atoms')
            return
    raise AssertionError('no complementary index')


def inverse_box_control():
    n, U, W = 13*17*19, 1400, 35
    unit = -6*pow(E,-1,n) % n
    pairs = [(x,(unit*pow(U+x,-1,n)) % n)
             for x in range(W+1) if gcd(U+x,n) == 1]
    candidates = sorted(y for _,y in pairs)
    V0 = next(y for y,y1 in zip(candidates,candidates[1:]) if y1-y <= W)
    box = [(x,y-V0) for x,y in pairs if V0 <= y <= V0+W]
    assert len(box) >= 2
    grid = 1
    while (grid+1)**3*W <= n:
        grid += 1
    seen = {}
    for i in range(grid*grid+1):
        key = (grid*(i*U % n)//n,grid*(i*V0 % n)//n)
        if key in seen:
            t = i-seen[key]
            break
        seen[key] = i
    def signed_residue(a):
        return (a+n//2) % n-n//2
    b,c = signed_residue(t*V0),signed_residue(t*U)
    assert abs(b)*grid <= n and abs(c)*grid <= n
    for x,y in box:
        value = t*x*y+b*x+c*y
        assert (value-t*(unit-U*V0)) % n == 0
        assert (t*x+c)*(t*y+b) == t*value+b*c


def signed_frequency_control():
    # Exact histograms of characters, no approximate complex arithmetic.
    modulus = 13
    balanced = Counter((3*k) % modulus for k in range(modulus))
    coincident = Counter(0*k for k in range(modulus))
    assert balanced == {h:1 for h in range(modulus)}
    assert coincident == {0:modulus}


inverse_box_control()
signed_frequency_control()
native_fixture(73)
native_fixture(181)
assert F(19,15)+F(2,87) < F(4,3)
print('PASS: shared-integer grouping, composite inverse boxes and native atoms')
