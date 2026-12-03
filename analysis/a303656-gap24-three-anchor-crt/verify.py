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

def packet_setup(j,branch,p):
    q = Q1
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


def choose_source(phase,j,partners):
    q = Q1
    c,d = 2,123547
    t = {270:33326368,100:12324458}[j]
    root = next(u for u in range(q)
                if on_line(field_row(c,d,t,u,q),0,q))
    base = crt(656,1080,-6*pow(t,-1,d)%d,d)
    base = crt(base,1080*d,root,q)
    step = 1080*d*q
    def row(n):
        return row_at(c,d,t,base+step*n)
    i = previous_index(lambda n: sq(legs(row(n))[0]),X//2)
    for k in range(2*max(partners)):
        v = row(i-k)
        Q,u,_,_ = v
        A = Q*Q+u*u
        if all(Q%p and private(v,p) and A%p not in (0,6,p-6) for p in partners):
            _,_,m,weight = check(v,q,0,phase)
            assert on_line(v,0,q)
            return v,m,weight
    raise AssertionError("source progression exhausted")

def choose_partner(phase,j,branch,p,opposite,target):
    r,h,u,w,Q0,step = packet_setup(j,branch,p)
    def row(n):
        Q = Q0+step*n
        z,rem = divmod(Q*w-6,u)
        assert rem==0
        return Q,u,z,w
    end = previous_index(lambda n: sq(legs(row(n))[0]),target)
    for k in range(5*max(Q1,opposite)):
        v = row(end-k)
        if all(v[0]%q and private(v,q) for q in (Q1,opposite)):
            _,_,m,weight = check(v,p,branch,phase)
            assert on_line(v,branch,p)
            return v,m,weight
    raise AssertionError("partner progression exhausted")

def local_arrays(i,prime,source_branch):
    Q,u,z,w = i
    A = Q*Q+u*u
    assert Q%prime and A%prime not in (0,6,prime-6)
    sig = 1 if source_branch==0 else -1
    omega_p = omega(prime)
    def row(n):
        shift = 1080*Q1*n
        return Q,u,z+Q*shift,w+u*shift
    def lin(row0):
        x,y = leg(row0,source_branch)
        return (x+omega_p*y)%prime
    coeffs = [lin(row(n)) for n in range(prime)]
    a = (coeffs[1]-coeffs[0])%prime
    root = (-coeffs[0]*pow(a,-1,prime))%prime
    assert all(v==(coeffs[0]+a*n)%prime for n,v in enumerate(coeffs))
    raw = [chi(x,prime) for x in coeffs]
    kept = [raw[n] if private(row(n),prime) else 0 for n in range(prime)]
    assert sum(raw)==0 and sum(x!=y for x,y in zip(raw,kept))<=4
    a_s = (u-omega_p*Q)%prime
    inv = pow(A,-1,prime)
    hole = -chi(2*omega_p*a_s,prime)*(
        1+chi(1-6*sig*inv,prime)+chi(-6*sig*inv,prime))
    assert sum(kept)==hole and abs(hole) in (1,3)
    return raw,kept,root,chi(a,prime)

def verify_projection(data,data2,p,p2):
    raw,kept,r,c = data
    raw2,kept2,r2,c2 = data2
    M = p*p2
    n0 = crt(r,p,r2,p2)
    base = [x*y for x,y in ((chi(n,p),chi(n,p2)) for n in range(M))]
    coefficients = [raw[n%p]*raw2[n%p2] for n in range(M)]
    live = [kept[n%p]*kept2[n%p2] for n in range(M)]
    assert all(coefficients[n]==c*c2*base[(n-n0)%M] for n in range(M))
    mu,mu2 = F(sum(kept),p),F(sum(kept2),p2)
    # Exact CRT projection at both zero axes and the unit complement.
    for n,val in enumerate(live):
        x,y = kept[n%p],kept2[n%p2]
        unit = (x-mu)*(y-mu2)
        assert val == mu*mu2 + mu*(y-mu2) + (x-mu)*mu2 + unit
    cutoff = isqrt(M)
    while (cutoff+1)**24<=M**13:
        cutoff += 1
    assert cutoff>isqrt(M) and cutoff**24<=M**13
    hits=0
    for h in range(1,cutoff+1):
        # Fourier polynomials in a formal M-th root of unity.
        raw_coefs, live_coefs = [0]*M,[0]*M
        for n in range(M):
            e=(-h*n)%M
            raw_coefs[e] += coefficients[n]
            live_coefs[e] += live[n]
        if gcd(h,M)==1:
            expect = c*c2*base[(-h)%M]
            shift = (-h*n0)%M
            assert all(raw_coefs[e]==expect*base[(e-shift)%M] for e in range(M))
            assert sum(abs(x-y) for x,y in zip(raw_coefs,live_coefs))<=4*(p+p2)
            hits += 1
        else:
            assert not any(raw_coefs)
        # Direct exponent histogram vs independently completed local product.
        def hist(vals,s):
            bins=[0]*s
            for n,x in enumerate(vals):
                bins[(-h*n)%s] += x
            return bins
        left,right=hist(kept,p),hist(kept2,p2)
        assert all(live_coefs[e]==left[e%p]*right[e%p2] for e in range(M))
    assert hits>isqrt(M)
    return cutoff,hits

def centered_triangle(rows,norms,weights,sign):
    D=HI-LO
    m,n,t=norms
    def overlap(*xs):
        return max(0,H-(max(xs)-min(xs)))
    cent = (F(overlap(m,n,t),D)
            -F(H*(overlap(m,n)+overlap(m,t)),D**2)+F(H**3,D**3))
    cuts=sorted({m-H,m,n-H,n,t-H,t,LO,HI})
    assert cuts[0]==LO and cuts[-1]==HI
    piece=F(0)
    for left,right in zip(cuts,cuts[1:]):
        Z=F(left+right,2)
        act=[support(r,Z) for r in rows]
        piece+=F(right-left,D)*act[0]*(act[1]-F(H,D))*(act[2]-F(H,D))
    for r,m0 in zip(rows,norms):
        assert [support(r,cut) for cut in
                (m0-H-F(1,7),m0-H,m0-F(1,7),m0)]==[False,True,True,False]
    assert sign*prod(weights)*cent == sign*prod(weights)*piece != 0

def run(phase,j_source,j_partner,branch):
    q,p,p2 = Q1,73,53
    assert p2**8 < 2**8*V**5 < (2*p2)**8
    i,m0,w0 = choose_source(phase,j_source,(p,p2))
    j,m1,w1 = choose_partner(phase,j_partner,branch,p,p2,m0+H//4)
    k,m2,w2 = choose_partner(phase,j_partner,branch,p2,p,m0+2*H//5)
    assert m0<m1<m2<m0+H
    vi,vj,vk = leg(i,0),leg(j,branch),leg(k,branch)
    d1,d2 = det(vi,vj),det(vi,vk)
    actual = chi(d1,q)*chi(d1,p)*chi(d2,q)*chi(d2,p2)
    common = chi((vj[0]+omega(q)*vj[1])*(vk[0]+omega(q)*vk[1]),q)
    c = common * chi(omega(p)*vj[0],p) * chi(omega(p2)*vk[0],p2)
    local,local2 = local_arrays(i,p,0),local_arrays(i,p2,0)
    assert actual==c*local[1][0]*local2[1][0] and actual in (-1,1)
    cutoff,hits=verify_projection(local,local2,p,p2)
    centered_triangle((i,j,k),(m0,m1,m2),(w0,w1,w2),actual)
    print(f"phase {phase} anchors {q}/{p}/{p2}, local sums "
          f"{sum(local[1]):+d}/{sum(local2[1]):+d}, {hits} primitive modes in 1..{cutoff}")

def main():
    run(73,270,370,24)
    run(181,100,540,0)
    assert F(13,24)*F(3,4)+F(1,12)-F(1,2)==-F(1,96)
    assert F(13,24)<F(7,12)
    print("PASS: distinct native anchors, exact CRT holes, primitive interval, and centered time atoms")

if __name__=="__main__":
    main()
