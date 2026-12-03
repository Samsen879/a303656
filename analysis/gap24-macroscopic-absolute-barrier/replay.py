from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
X, H = V**96, V**64
Q1, Q2 = 29, 41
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

def disk_count(row, j, y):
    Q, u, z0, w0 = row
    z, w = z0+j*Q, w0+j*u
    a = Q*Q+u*u
    a0 = a+F(36,a)-12
    return int(F((Q*z+u*w)**2,a) <= y-a0)


def ray(row_id, n):
    c,d = 2+1080*row_id,427
    u = d*n+3
    return c*u+d,u,-2*c*n-2,-2*n


def norm(row, j):
    Q,u,z0,w0 = row
    return (Q-w0-j*u)**2+(u+z0+j*Q)**2


def hit(row, j, q):
    m = norm(row,j)
    return m*(m+24) % q == 0

def check_address(row, j, phase, q):
    Q,u,z0,w0 = row
    z,w = z0+j*Q,w0+j*u
    a = Q*Q+u*u
    m = norm(row,j)
    a0 = a+F(36,a)-12
    assert 0 < u < Q and gcd(u,Q) == 1 and (Q % 1080,u % 1080) == (659,656)
    assert F(X,10**6) <= a <= F(X,1000)
    assert Q*w-u*z == 6 and (Q+w)**2+(u-z)**2 == m+24
    assert u % 2 == w % 2 == 0 and gcd(3,u//2) == 1
    assert (Q*(w//2)-3) % (u//2) == 0
    assert not any((Q*(w//2+k)-3) % (u//2) == 0 for k in (-2,-1,1,2))
    assert (m % 216,m % 5) == (phase,3) and hit(row,j,q)
    assert m == a0+F((Q*z+u*w)**2,a)
    assert disk_count(row,j,m)-disk_count(row,j,m-H) == 1
    assert disk_count(row,j,m+H)-disk_count(row,j,m) == 0
    assert disk_count(row,j,m-1)-disk_count(row,j,m-H-1) == 0
    wq = optional_weight(Q,u,q)
    assert wq > 0
    return a,m,Q*z+u*w,wq


def physical_list(row, j_bound, lo, hi):
    Q,u,z0,w0 = row
    assert -(Q*Q+u*u) < Q*z0+u*w0 < Q*Q+u*u
    # Monotonicity on the two outside rays certifies exhaustive enumeration.
    assert norm(row,-j_bound) > hi and norm(row,j_bound) > hi
    return [j for j in range(-j_bound+1,j_bound)
            if lo <= norm(row,j) <= hi]


def centered_overlap(m1,m2,w1,w2,lo,hi):
    left1,right1 = max(lo,m1-H),min(hi,m1)
    left2,right2 = max(lo,m2-H),min(hi,m2)
    d = hi-lo
    n1,n2 = max(0,right1-left1),max(0,right2-left2)
    intersection = max(0,min(right1,right2)-max(left1,left2))
    return w1*w2*(F(intersection,d)-F(n1*n2,d*d))



DELTA = V**84
WIDTH = V**77
SIGMA = F(1,V**24)
LO,HI = F(X-DELTA,2),F(X+DELTA,2)


def native_progression(ray_id,j,q):
    roots = [n for n in range(q) if norm(ray(ray_id,n),j) % q == 0]
    assert len(roots) == (1 if (ray_id,j,q)==(0,270,29) else 2)
    good = [n for n in roots if ray(ray_id,n)[0] % q]
    assert good
    return crt(1079,1080,good[0],q),1080*q


def place(ray_id,j,q,target):
    base,step = native_progression(ray_id,j,q)
    polynomial = lambda u: norm(ray(ray_id,u),j)
    u = last_below(base,step,polynomial,target)
    assert polynomial(u) <= target < polynomial(u+step)
    return ray(ray_id,u)


def check_window(row,j,m):
    assert LO < m-H < m < HI
    def active(z):
        return disk_count(row,j,z+H)-disk_count(row,j,z)
    assert [active(t) for t in (m-H-F(1,2),m-H,m-F(1,2),m)] == [0,1,1,0]


def example(phase,j1,j2,source_target,q,qp,second_ray,positive):
    row = place(0,j1,q,source_target)
    a,m,_,w = check_address(row,j1,phase,q)
    ray2 = place(second_ray,j2,qp,m+(F(7,24) if positive else F(31,24))*H)
    aa,mm,_,ww = check_address(ray2,j2,phase,qp)
    assert physical_list(row,j1+2,LO,HI+H) == [j1]
    assert physical_list(ray2,j2+2,LO,HI+H) == [j2]
    for r,j,n in ((row,j1,m),(ray2,j2,mm)):
        check_window(r,j,n)
    s = mm-m
    if positive:
        assert F(H,4) <= s <= F(H,3)
    else:
        assert F(5*H,4) <= s <= F(4*H,3)
    cov = centered_overlap(m,mm,w,ww,LO,HI)
    assert cov == w*ww*(F(max(0,H-s),DELTA)-F(H**2,DELTA**2))
    assert (cov>0) == positive and cov != 0
    assert (ray2[0]-row[0])**2 > X//10**10 and abs(aa-a)>X//10**8
    delta_slope = abs(F(row[1],row[0])-F(ray2[1],ray2[0]))
    if second_ray:
        assert delta_slope>F(2,5)
    else:
        assert delta_slope<SIGMA/2
    k1,k2 = j1-F(2,427),j2-F(2,427)
    nominal_bin_center = (1/(1+k2*k2)-1/(1+k1*k1))*source_target
    assert abs(aa-a-nominal_bin_center) < WIDTH//20
    return aa-a,cov,w*ww*F(max(0,H-s),DELTA),w*ww*F(H**2,DELTA**2)


def poly_determinant(c,j):
    d = 427
    p,r = d*(c-j)+2, 3*c+d-3*j
    s,t = d+c*(j*d-2), 1+j*(3*c+d)
    return p*t-r*s


# An actual small-prime degeneracy outside the sufficiently-large assertion.
assert [n for n in range(37) if norm(ray(0,n),100) % 37 == 0] == [5]

for phase,j1,j2 in ((73,270,370),(181,100,540)):
    assert poly_determinant(2,j1) and poly_determinant(1082,j2)
    assert poly_determinant(2,j2)
    centers = []
    for k in (0,1,2):
        target = X//2+10**6*k*WIDTH
        a,cov,sharp,mean = example(phase,j1,j2,target,29,41,1,True)
        b,ncov,nsharp,nmean = example(phase,j1,j2,target,29,41,1,False)
        assert abs(a-b) < WIDTH//10 and nsharp == 0
        assert cov+ncov == sharp-mean-nmean
        assert abs(cov)+abs(ncov) == sharp+mean+nmean-2*mean
        centers.append(a)
    assert all(abs(a-b)>WIDTH for a,b in zip(centers,centers[1:]))
    example(phase,j1,j2,X//2,29,41,0,True)
    print(f"phase {phase}: true marked rays, three macroscopic bins with both signs, "
          "aligned and separated angles, sharp endpoints passed")

assert F(5,6)+F(1,6)-F(1,9)==F(8,9)
assert F(8,9)-F(2,3)==F(2,9)
assert F(5,9)-F(2,3)==-F(1,9)
assert F(1,4)-F(2,9)==F(1,36)
assert F(77,96)>F(2,3)+F(1,9) and F(77,96)<F(7,8)
assert F(215,112) == 1+F(103,112) < 2
assert 1-F(9,448)>F(103,112)
print("PASS: angular incidence exponents and exact centered-overlap controls")
