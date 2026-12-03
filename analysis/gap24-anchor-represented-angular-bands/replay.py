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



PARAMS = {
    73: ((810,659,176312),(1417178970,772153139,308477074952)),
    181: ((810,659,64282),(708589890,507069299,56234669602)),
}
LO,HI = F(X-V**84,2),F(X+V**84,2)


def rvec(row):
    Q,u,z,w = row
    return Q-w,u+z


def svec(row):
    Q,u,z,w = row
    return Q+w,u-z


def norm2(vector):
    a,b = vector
    return a*a+b*b


def cross(a,b):
    return a[0]*b[1]-a[1]*b[0]


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]


def row_at(params,u):
    c,d,t = params
    Q = c*u+d
    z,rz = divmod(t*Q+6*c,d)
    w,rw = divmod(t*u+6,d)
    assert rz == rw == 0
    return Q,u,z,w


def place(params,q,branch,target):
    c,d,t = params
    assert d>2 and gcd(d,t)==gcd(d,1080)==1
    for sign in (-1,1):
        assert cross((c*d+sign*t,d-sign*c*t),
                     (d*d+sign*6,-sign*(d*t+6*c))) != 0
    base = crt(656,1080, -6*pow(t,-1,d) % d,d)
    step = 1080*d
    norm = lambda u: norm2(rvec(row_at(params,u)))
    roots = [k for k in range(q) if (norm(base+step*k)+branch)%q == 0]
    assert len(roots)==2
    base += step*roots[0]
    u = last_below(base,step*q,norm,target)
    assert norm(u) <= target < norm(u+step*q)
    return row_at(params,u)


def check(row,q,branch,phase):
    Q,u,z,w = row
    A = norm2((Q,u))
    m = norm2(rvec(row))
    assert (Q % 1080,u % 1080,m % 216,m % 5)==(659,656,phase,3)
    assert gcd(Q,u)==1 and u<Q and Q*w-u*z==6
    assert F(X,10**6)<A<F(X,1000) and norm2(svec(row))==m+24
    assert (m+branch)%q==0 and (m+24-branch)%q!=0
    assert LO<m-H<m<HI and A+F(36,A)-12+H<LO
    def norm(j):
        return (Q-w-j*u)**2+(u+z+j*Q)**2
    assert 0<F(Q*z+u*w,A)<450 and norm(-1000)>HI+H and norm(1000)>HI+H
    assert [j for j in range(-999,1000) if LO<=norm(j)<=HI+H]==[0]
    def active(Z):
        return disk_count(row,0,Z+H)-disk_count(row,0,Z)
    assert [active(t) for t in (m-H-F(1,2),m-H,m-F(1,2),m)]==[0,1,1,0]
    return A,m,optional_weight(Q,u,q)


for q in (Q1,Q2):
    omega = next(v for v in range(q) if (v*v+1)%q==0)
    for e in (0,24):
        for d in (0,24):
            c = (e-d)%q
            points = [(x,y) for x in range(q) for y in range(q) if norm2((x,y))%q==c]
            assert len(points) == (2*q-1 if c==0 else q-1)
            assert {(x+omega*y)%q for x,y in points}==set(range(int(c!=0),q))

for phase,(p1,p2) in PARAMS.items():
    c,d,t = p1
    cc,dd,tt = p2
    a,b = c*d-t,d+c*t
    assert cross((a,b),(cc*dd-tt,dd+cc*tt))==0
    assert F(tt,dd)>F(t,d) and (cc-c)%1080==0
    for branch in (0,24):
        i = place(p1,Q1,branch,X//2)
        aa,m,w = check(i,Q1,branch,phase)
        j = place(p2,Q2,24-branch,m+H//3)
        bb,mm,ww = check(j,Q2,24-branch,phase)
        assert H//4<mm-m<H//2 and abs(bb-aa)>X//10**8
        assert (i[0]-j[0])**2>X//10**9
        assert (i[2]%1080,i[3]%1080)==(j[2]%1080,j[3]%1080)
        left,right = rvec(i),rvec(j)
        assert V**12*abs(cross(left,right))<dot(left,right)
        for left,right in ((i[:2],j[:2]),(svec(i),svec(j))):
            assert dot(left,right)>0 and 10000*abs(cross(left,right))>dot(left,right)
        raw = H-(mm-m)
        assert w*ww*F(raw,HI-LO)>0
        # The same two literal cut atoms, with a separate exact clipping control.
        cut_lo,cut_hi = mm-H+F(1,2),m-F(1,2)
        clipped = max(F(0),min(cut_hi,m,mm)-max(cut_lo,m-H,mm-H))
        assert cut_lo<cut_hi and clipped==raw-1
    print(f"phase {phase}: both native hit branches, aligned represented leg, "
          "separated top and mate, exact one-bottom overlap passed")

assert F(1,2)-F(1,87)>0 and F(1,6)-F(1,174)>0
assert 17**2>8*6**2  # (3-2 sqrt(2))/3 > 1/18
print("PASS: anchor-local residues, both endpoint atoms and explicit angular exponent")
