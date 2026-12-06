from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
SCALE = 8
X, H = V**(96*SCALE), V**(64*SCALE)
Q1, Q2 = 29, 41
# beta = 1/(96*SCALE) and b = 1/(176*SCALE) put both anchors in [X^b, 2 X^b).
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



D0, C0, C1 = 427, 2, 5
LO, HI = F(X-V**(84*SCALE),2), F(X+V**(84*SCALE),2)
D1 = 619
while (D1*1081)**25 <= X**8:
    D1 *= 1081


def ray(c,d,t,u,exact=False):
    coordinates = (c*u+d,u,F(t*(c*u+d)+6*c,d),F(t*u+6,d))
    if exact:
        assert all(k.denominator==1 for k in map(F,coordinates))
        return tuple(map(int,coordinates))
    return coordinates


def legs(row):
    Q,u,z,w = row
    return (Q-w,u+z),(Q+w,u-z)


def norm2(v):
    x,y = v
    return x*x+y*y


def cross(v,w):
    return v[0]*w[1]-v[1]*w[0]


def dot(v,w):
    return v[0]*w[0]+v[1]*w[1]


def norm(c,d,t,u):
    return norm2(legs(ray(c,d,t,u))[0])


def roots(c,d,t,q,branch):
    out = []
    for u in range(q):
        Q = c*u+d
        z = (t*Q+6*c)*pow(d,-1,q)%q
        w = (t*u+6)*pow(d,-1,q)%q
        if (norm2((Q-w,u+z))+branch)%q == 0:
            out.append(u)
    return out


def last_true(lo,hi,test):
    assert lo<hi and test(lo) and not test(hi)
    while hi-lo>1:
        mid = (lo+hi)//2
        if test(mid):
            lo = mid
        else:
            hi = mid
    return lo


def check_row(row,phase,q,branch):
    Q,u,z,w = row
    A = Q*Q+u*u
    r,s = legs(row)
    m = norm2(r)
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,3)
    assert gcd(Q,u)==1 and 0<u<Q and Q*w-u*z==6
    assert F(X,10**6)<A<F(X,1000) and norm2(s)==m+24
    assert (m+branch)%q==0 and (m+24-branch)%q!=0
    a0 = A+F(36,A)-12
    assert LO<m-H<m<HI and a0+H<LO
    def norm_at(j):
        return (Q-w-j*u)**2+(u+z+j*Q)**2
    assert 0<F(Q*z+u*w,A)<450 and norm_at(-1000)>HI+H and norm_at(1000)>HI+H
    assert [j for j in range(-999,1000) if LO<=norm_at(j)<=HI+H]==[0]
    def active(Z):
        return disk_count(row,0,Z+H)-disk_count(row,0,Z)
    assert [active(t) for t in (m-H-F(1,2),m-H,m-F(1,2),m)]==[0,1,1,0]
    return A,m,optional_weight(Q,u,q)


def synchronized(phase,j,branch):
    t0 = D0*j-2
    u0 = last_true(0,isqrt(X),lambda u: norm(C0,D0,t0,u)<=X//2)
    source = lambda u: norm(C0,D0,t0,u)
    t_star = last_true(0,700*D1,lambda t: norm(C1,D1,t,u0)-source(u0)<=F(H,3))
    base_t = crt((2-2*C1+j*D1)%1080,1080,1,619*1081)
    step_t = 1080*619*1081
    def first_roots(t):
        return set(roots(C0,D0,t0,Q1,branch))-set(roots(C1,D1,t,Q1,0)+roots(C1,D1,t,Q1,24))
    def second_roots(t):
        return set(roots(C1,D1,t,Q2,24-branch))-set(roots(C0,D0,t0,Q2,0)+roots(C0,D0,t0,Q2,24))
    for p,test in ((Q1,first_roots),(Q2,second_roots)):
        k = next(k for k in range(p) if test(base_t+k*step_t))
        base_t += k*step_t
        step_t *= p
    t1 = base_t+step_t*((t_star-base_t)//step_t)
    assert gcd(t1,D1)==1
    difference = lambda u: norm(C1,D1,t1,u)-source(u)
    U_star = last_true(u0-V**(36*SCALE),u0+V**(36*SCALE),lambda u: difference(u)>=F(H,3))
    base,step = 656,1080
    for p,t in ((D0,t0),(D1,t1)):
        base = crt(base,step,-6*pow(t,-1,p)%p,p)
        step *= p
    for p,rr in ((Q1,first_roots(t1)),(Q2,second_roots(t1))):
        assert rr
        base = crt(base,step,min(rr),p)
        step *= p
    u = base+step*((U_star-base)//step)
    i,jj = ray(C0,D0,t0,u,True),ray(C1,D1,t1,u,True)
    a,m,w = check_row(i,phase,Q1,branch)
    aa,mm,ww = check_row(jj,phase,Q2,24-branch)
    assert (mm*(mm+24))%Q1!=0 and (m*(m+24))%Q2!=0
    assert H//4<mm-m<H//2 and aa-a>X//10**7
    assert (i[0]-jj[0])**2>X//10**7 and i[1]==jj[1]
    for v,k in [(i[:2],jj[:2])]+[(v,k) for v in legs(i) for k in legs(jj)]:
        assert 10*abs(cross(v,k))>abs(dot(v,k))
    A = i[:2]
    B = (-i[3],i[2])
    AA = jj[:2]
    BB = (-jj[3],jj[2])
    p = AA[0]-A[0]
    h = BB[1]-B[1]
    qv = BB[0]-B[0]
    v = (1,0)
    D = norm2(v)
    N = dot(A,v)*dot(B,v)-h*cross(v,A)
    assert p>0 and h!=0 and h*h>X//10**7
    assert (D*p+dot(A,v))*(D*qv+dot(B,v))==N!=0
    assert N != dot(A,v)*dot(B,v)   # Dropping the transverse term fails.
    assert m+H>mm and w*ww*F(H-(mm-m),HI-LO)>0
    assert min(m-F(1,2),HI)-max(mm-H+F(1,2),LO)==H-(mm-m)-1


for phase,j in ((73,270),(181,100)):
    for branch in (0,24):
        synchronized(phase,j,branch)
    print(f"phase {phase}: both private-anchor branches, fixed minor top, "
          "separated physical legs and interior sharp overlap passed")

# A purely finite h=0 factor control accompanying the native h!=0 check.
assert dot((2,1),(-4,2)) == dot((4,1),(-2,2)) == -6
assert (4*(-2)) == (2*(-4)) != 0
assert F(8,25)>F(5,16) and F(8,25)+F(1,87)<F(1,3)
assert F(1,2)+3*F(1,18)==F(2,3)
print("PASS: two-vector factorization, both physical atoms and the short-direction exponent")
