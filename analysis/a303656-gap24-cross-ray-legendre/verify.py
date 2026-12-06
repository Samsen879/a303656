from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
SCALE = 8
X, H = V**(96*SCALE), V**(64*SCALE)
Q1, Q2 = 41, 73
# beta = 1/(96*SCALE) and b = 5/(768*SCALE).
assert Q2**8 < 2**8*V**5 < (2*Q1)**8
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



LO,HI=F(X-V**(84*SCALE),2),F(X+V**(84*SCALE),2)


def sq(v):
    return sum(x*x for x in v)


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def legs(row):
    Q,u,z,w=row
    return (Q-w,u+z),(Q+w,u-z)


def row_at(c,d,t,u):
    Q=c*u+d
    z,rz=divmod(t*Q+6*c,d)
    w,rw=divmod(t*u+6,d)
    assert (rz,rw)==(0,0)
    return Q,u,z,w


def field_row(c,d,t,u,q):
    Q=(c*u+d)%q
    inv=pow(d,-1,q)
    return Q,u,(t*Q+6*c)*inv%q,(t*u+6)*inv%q


def private(row,q):
    return all(sq(v)%q for v in legs(row))


def prod_norm(row):
    Q,u,z,w=row
    return (Q*Q+u*u)*(z*z+w*w)


def check(row,q,offset,phase):
    Q,u,z,w=row
    ell=Q*z+u*w
    a,B=(Q,u),(-w,z)
    A=sq(a)
    m=sq(legs(row)[0])
    assert Q*w-u*z==6 and gcd(Q,u)==1 and 0<u<Q
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,3)
    assert F(X,10**6)<A<F(X,1000)
    assert sq(legs(row)[1])==m+24 and (m+offset)%q==0
    assert any(x%q for x in legs(row)[offset//24])
    assert LO<m-H<m<HI and A+F(36,A)-12+H<LO
    assert 0<F(ell,A)<600
    def norm_at(j):
        return (Q-w-j*u)**2+(u+z+j*Q)**2
    assert norm_at(-1500)>HI+H and norm_at(1500)>HI+H
    assert [j for j in range(-1499,1500) if LO<=norm_at(j)<=HI+H]==[0]
    def act(Y):
        return disk_count(row,0,Y+H)-disk_count(row,0,Y)
    assert [act(t) for t in (m-H-F(1,2),m-H,m-F(1,2),m)]==[0,1,1,0]
    return A,ell,m,optional_weight(Q,u,q)



def omega(p):
    return next(z for z in range(p) if (z*z+1)%p==0)


def chi(x,p):
    a=pow(x%p,(p-1)//2,p)
    return 0 if not a else (1 if a==1 else -1)




def isprime(n):
    return n > 1 and all(n % d for d in range(2,isqrt(n)+1))

def previous_index(f, end):
    lo,hi = 0,1
    assert f(lo) <= end
    while f(hi) <= end:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if f(mid) <= end:
            lo = mid
        else:
            hi = mid
    return lo

def leg(row, branch):
    return legs(row)[branch//24]

def on_line(row, branch, p):
    x,y = leg(row,branch)
    return x%p != 0 and (y-omega(p)*x)%p == 0

def source(phase,j):
    q,p = Q1,Q2
    c,d = 2,123547
    t = {270:33326368,100:12324458}[j]
    root = next(u for u in range(q)
                if on_line(field_row(c,d,t,u,q),0,q))
    base = crt(656,1080,-6*pow(t,-1,d)%d,d)
    base = crt(base,1080*d,root,q)
    step = 1080*d*q
    def row(n):
        return row_at(c,d,t,base+step*n)
    i = previous_index(lambda n: sq(legs(row(n))[0]), X//2)
    for k in range(p):
        r = row(i-k)
        if r[0]%p and private(r,p):
            _,_,m,weight = check(r,q,0,phase)
            assert on_line(r,0,q)
            return r,m,weight
    raise AssertionError("source progression exhausted")

def packet_setup(j,branch):
    q,p = Q1,Q2
    E = 1080
    for r in range(50000+(41-50000)%E, 150000, E):
        if not isprime(r):
            continue
        u = 16*r
        U = u//2
        h_min = (-F(26,100)*U).__floor__()+1
        h_max = (-F(24,100)*U).__ceil__()
        for h in range(h_min+(1-h_min)%E,h_max,E):
            if h%r == 0:
                continue
            w = j*u+2*h
            if gcd(u*(u*u+w*w),q*p)>1:
                continue
            if (u*u+w*w+(6 if branch else -6))%p==0:
                continue
            def field(Q):
                return Q,u,(Q*w-6)*pow(u,-1,p)%p,w
            root = [Q for Q in range(p) if on_line(field(Q),branch,p)]
            if len(root)!=1 or root[0]==0:
                continue
            step = E*U
            Q0 = (3+u)*pow(h,-1,step)%step
            Q0 = crt(Q0,step,root[0],p)
            step *= p
            return r,h,u,w,Q0,step
    raise AssertionError("partner fibres exhausted")

def support(row, start):
    Q,u,_,_ = row
    A = Q*Q+u*u
    return (LO <= start <= HI
            and A+F(36,A)-12+H <= start
            and disk_count(row,0,start+H)-disk_count(row,0,start)==1)

def large_minor_singleton(row,m):
    Q,u,z,w = row
    g = gcd(u,w)
    assert 6%g==0 and u**9>X**2
    step = u//g
    for pivot in (Q-step,Q+step):
        z_near,rem = divmod(pivot*w-6,u)
        assert rem==0 and pivot>0
        nearby=(pivot,u,z_near,w)
        assert sq(legs(nearby)[0]) < m-H or sq(legs(nearby)[0]) > m+H


def run(phase,j_source,j_partner,branch):
    q,p = Q1,Q2
    first,m0,_ = source(phase,j_source)
    large_minor_singleton(first,m0)
    first_leg = legs(first)[0]
    r,h,u,w,Q0,step = packet_setup(j_partner,branch)
    def row(n):
        Q = Q0+step*n
        z,rem = divmod(Q*w-6,u)
        assert rem==0
        return Q,u,z,w
    def m(n):
        return sq(legs(row(n))[0])
    hi = previous_index(m,m0+H//4)
    selected = range(hi-q+1,hi+1)
    Qset, rayset, coordinates = set(),set(),set()
    matrix = defaultdict(F)
    unsigned,signed = F(0),F(0)
    active_rows = []
    Z = m0-F(H,3)+F(1,7)
    assert support(first,Z)
    for n in selected:
        partner = row(n)
        Q,u0,z,w0 = partner
        assert (u,w)==(u0,w0)
        assert (Q%1080,u%1080,z%1080,w%1080)==(
            659,656,(j_partner*Q+2)%1080,(j_partner*u+2)%1080)
        assert Q*h%(1080*(u//2))==(3+u)%(1080*(u//2))
        assert 0<u<Q and gcd(Q,u)==1
        assert support(partner,Z)
        for c in (2,5):
            old_d=Q-c*u
            assert old_d**9>X**2
        Qset.add(Q%q)
        rayset.add(Q-5*u)
        second_leg = leg(partner,branch)
        Y = (second_leg[0]+omega(q)*second_leg[1])%q
        coordinates.add(Y)
        if not private(partner,q) or Q%q==0:
            continue
        _,_,mm,weight = check(partner,p,branch,phase)
        assert F(H,5)<=mm-m0<=F(H,3)
        assert on_line(partner,branch,p)
        assert [support(partner,cut) for cut in
                (mm-H-F(1,7),mm-H,mm-F(1,7),mm)]==[False,True,True,False]
        sign = chi(det(first_leg,second_leg),q)*chi(det(first_leg,second_leg),p)
        assert sign in (-1,1)
        matrix[second_leg[0]%p,Y] += weight
        signed += sign*weight
        unsigned += weight
        active_rows.append((n,sign,weight))
    assert len(Qset)==len(rayset)==len(coordinates)==q
    assert len(active_rows)>=q-5
    const = chi(-omega(q)*first_leg[0],q)*chi(
        omega(p)*(first_leg[0]+omega(p)*first_leg[1]),p)
    recovered = const*sum(chi(x,p)*chi(y,q)*wt for (x,y),wt in matrix.items())
    assert recovered==signed
    assert abs(signed)*2<unsigned
    # The same sharp window also contains a native, deliberately single-column
    # packet. Three distinct old singleton rays then carry one fixed sign.
    i,sign0,_ = active_rows[0]
    same_column = [row(i-q*j) for j in range(3)]
    assert all(support(v,Z) and private(v,q) for v in same_column)
    assert len({v[0]-5*u for v in same_column})==3
    for partner in same_column:
        v = leg(partner,branch)
        assert chi(det(first_leg,v),q)*chi(det(first_leg,v),p)==sign0
    column_weights = [(optional_weight(v[0],v[1],p), sign0) for v in same_column]
    assert abs(sum(wt*s for wt,s in column_weights))==sum(wt for wt,_ in column_weights)
    print(f"phase {phase}, r={r}, h={h}, {len(active_rows)}/{q} private columns, "
          "weighted signed mass < half the unsigned mass")

def main():
    run(73,270,370,24)
    run(181,100,540,0)
    b,alpha = F(1,87),F(1,8)
    assert b<alpha<F(1,6)-F(3,2)*b
    assert F(1,6)-F(3,2)*b-alpha>b/2
    assert alpha-F(1,2)==-F(3,8)
    print("PASS: native cross-ray columns, exact Brun weights, both real atoms, fixed-sign and large-minor singleton controls")

if __name__=="__main__":
    main()
