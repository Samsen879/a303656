from collections import defaultdict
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
    assert (s % 1080,t % 1080,m % 216,m % 5,m % q) == (659,656,phase,3,0)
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


def growing_group(phase):
    left = affine_row(phase,Q1,Q2,X//2)
    right = affine_row(phase,Q2,Q1,left[4]+H//2)
    p1,p2 = left[0],right[0]
    d = gcd(p1,p2)
    assert gcd(p1*p2,Q1*Q2) == 1 and p2-p1 > V**14
    assert F(H,10**6) < right[2]-left[2] < H
    a,b = threshold(left,right[4]),threshold(right,right[4])
    assert b == right[-1]
    shift, r, rp = V**4,1,2
    for k in range(K//4,K//4+4):
        h,hp = Q1*k+r,Q2*(k+shift)+rp
        if h % (p1//d) and hp % (p2//d):
            x,y = left[-1]-a,right[-1]-b
            grouped = k*(F(x,p1)-F(y,p2))+F(r*x,Q1*p1)-F((Q2*shift+rp)*y,Q2*p2)
            assert grouped == F(h*x,Q1*p1)-F(hp*y,Q2*p2)
            assert F(V**4)-1 < F(hp,Q2)-F(h,Q1) < F(V**4)+1
            return
    raise AssertionError('no complementary growing-difference index')


def gaussian_top(y, sign):
    x = 2*y-653
    return 4321*x-sign*1080*y, 4321*y+sign*1080*x


def private_address(phase, top, q):
    s,t = top
    k = (6-2*(s-t))//216
    c = -k*pow(t,-1,s) % s
    b = (k+t*c)//s
    c0,b0 = 2+216*c,2+216*b
    a = s*s+t*t
    def norm(j):
        return a+(c0+j*s)**2+(b0+j*t)**2-12
    j0 = {73:46,181:100}[phase]
    j0 = next(j for j in range(j0,j0+540,108) if norm(j) % 5 == 3)
    j = next(j for j in range(j0,j0+540*q,540) if norm(j) % q == 0)
    return address(phase,top,(c0+j*s,b0+j*t),q)


def adverse(phase):
    n = 4321**2+1080**2
    base,step = 656,1080
    for r,mod in ((1,653),(0,n),(1,Q1),(1,Q2)):
        base,step = crt(base,step,r,mod),step*mod
    def a(y):
        return n*((2*y-653)**2+y*y)
    y1 = last_below(base,step,a,X//10000)
    left = private_address(phase,gaussian_top(y1,1),Q1)
    s_scale = H*V**12
    y2 = last_below(base,step,a,left[2]+s_scale//2)
    for t in range(50):
        right_top = gaussian_top(y2+t*step,-1)
        d = gcd(left[0],right_top[0])
        if d < V**8:
            break
    else:
        raise AssertionError('large common divisor in finite fixture')
    right = private_address(phase,right_top,Q2)
    p1,p2,a1,a2 = left[0],right[0],left[2],right[2]
    assert gcd(p1*p2,Q1*Q2) == 1 and p2-p1 > V**46
    assert F(49,100)*s_scale < a2-a1 < F(51,100)*s_scale

    center, length = F(X,2),V**84
    h = next(Q1*k+1 for k in range(K,K+3) if (Q1*k+1) % (p1//d))
    ideal2 = F(h*Q2,Q1)**2 * F(a2*(center-right[3]),a1*(center-left[3]))
    base = isqrt(floor(ideal2))
    hp = next(m for m in range(base,base+5) if m % Q2 and m % (p2//d))
    assert F(V**12,10**6) < F(hp,Q2)-F(h,Q1) < 10**6*V**12
    assert all(F(50,V**16) < f < F(200,V**16)
               for f in (F(h,Q1*p1),F(hp,Q2*p2)))
    ratio2 = F(hp*Q1,h*Q2)**2
    for Z in (center-F(length,2),center+F(length,2)):
        assert F(X,3) < Z < X
        for i in (0,1):
            for ip in (0,1):
                defect = a2*(Z+ip*H-right[3])-ratio2*a1*(Z+i*H-left[3])
                assert abs(defect)*length < F(H*X*X,10**6)
    print(f'phase {phase}: farther-out private marks and all four slow endpoint controls')


def ceil_cube(ratio):
    x = 1
    while x**3 < ratio:
        x += 1
    return x


def rectangular_control():
    n,U,V0,W1,W2 = 13*17*19,1400,0,53,13
    unit = -6*pow(E,-1,n) % n
    pairs = [(x,unit*pow(U+x,-1,n) % n) for x in range(W1+1) if gcd(U+x,n)==1]
    ordered = sorted(y for _,y in pairs)
    V0 = next(y for y,y1 in zip(ordered,ordered[1:]) if y1-y <= W2)
    points = [(x,y-V0) for x,y in pairs if V0 <= y <= V0+W2]
    n1,n2 = ceil_cube(F(n*W1,W2**2)),ceil_cube(F(n*W2,W1**2))
    seen = {}
    for k in range(n1*n2+1):
        key = n1*(k*V0 % n)//n,n2*(k*U % n)//n
        if key in seen:
            t = k-seen[key]
            break
        seen[key] = k
    def signed(r):
        return (r+n//2) % n-n//2
    b,c = signed(t*V0),signed(t*U)
    assert len(points) >= 2 and abs(b)*n1 <= n and abs(c)*n2 <= n
    for x,y in points:
        f = t*x*y+b*x+c*y
        assert (f-t*(unit-U*V0)) % n == 0
        assert (t*x+c)*(t*y+b) == t*f+b*c


rectangular_control()
for phase in (73,181):
    growing_group(phase)
    adverse(phase)
assert F(5,4)+F(2,87)+F(1,24) < F(4,3)
assert F(5,4)+F(2,87)+F(2,40) < F(4,3)
print('PASS: asymmetric inverse boxes, growing differences and native slow controls')
