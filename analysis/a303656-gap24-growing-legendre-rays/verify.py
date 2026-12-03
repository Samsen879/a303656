from collections import defaultdict
from fractions import Fraction as F
from itertools import product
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


def ell(row):
    Q,u,z,w=row
    return Q*z+u*w


def vorder(n, p):
    assert n
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def isprime(n):
    return n > 1 and all(n % p for p in range(2, isqrt(n)+1))

def rays(c, j):
    lo = 120000
    for d in range(lo + (659-656*c-lo) % 1080, 2*lo, 1080):
        if not isprime(d):
            continue
        center = F((4*j-1)*d,4)
        t_min = (center-F(d,100)).__floor__()+1
        for t in range(t_min + (d*j+2-2*c-t_min) % 1080,
                       (center+F(d,100)).__ceil__(), 1080):
            assert abs(F(t,d)-(j-F(1,4))) < F(1,100)
            yield c,d,t

def own_hit(ray, anchor, branch):
    if ray[1] % anchor == 0:
        return None
    fields = [field_row(*ray, u, anchor) for u in range(anchor)]
    w = omega(anchor)
    def marked(row):
        v = legs(row)[branch//24]
        return v[0]%anchor != 0 and (v[1]-w*v[0])%anchor == 0
    roots = [row for row in fields if marked(row)]
    if len(roots) != 1 or roots[0][0] == 0 or prod_norm(roots[0]) % anchor == 0:
        return None
    return roots[0][1]

def progression(ray, p, root):
    c,d,t = ray
    u0 = crt(656,1080,-6*pow(t,-1,d)%d,d)
    u0 = crt(u0,1080*d,root,p)
    return u0,1080*d*p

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

def fixture(phase, first, second, wanted_sign):
    q,p = Q1,Q2
    branch = 24 if phase == 73 else 0
    uq,up = own_hit(first,q,0),own_hit(second,p,branch)
    if uq is None or up is None or second[1] % q == 0:
        return None
    f0,fstep = progression(first,q,uq)
    def source_at(n):
        return row_at(*first,f0+fstep*n)
    i0 = previous_index(lambda n: sq(legs(source_at(n))[0]),X//2)
    source = next((source_at(i0-k) for k in range(p*17)
                   if source_at(i0-k)[0]%p
                   and private(source_at(i0-k),p)
                   and prod_norm(source_at(i0-k))%p),None)
    if source is None:
        return None
    A,ls,m,weight_i = check(source,q,0,phase)
    D_source = ls*ls+36
    assert gcd(D_source,p*q)==1
    c,d,t = second
    u0,step = progression(second,p,up)
    lam = step//d
    def partner_at(n):
        return row_at(*second,u0+step*n)
    def Qpoly(n):
        return ell(partner_at(n))-ls
    a2 = t*(c*c+1)*d*lam**2
    a1 = lam*(2*t*(c*c+1)*u0+2*t*c*d+6*(c*c+1))
    assert Qpoly(1)-Qpoly(0)==a1+a2
    assert Qpoly(2)-2*Qpoly(1)+Qpoly(0)==2*a2
    assert a2%d==0 and a1%d==(-6*(c*c+1)*lam)%d!=0
    assert Qpoly((-Qpoly(0)*pow(a1,-1,d))%d)%d==0
    # Multiplication by the varying d loses this entire good digit.
    assert (d*Qpoly(0))%d==(d*Qpoly(1))%d==0
    period,offset,D_good = 1,0,D_source
    high_v = False
    for pi in (2,3,5,13):
        f = vorder(6*(c*c+1),pi)
        e = 1+vorder(2,pi)+vorder(c*c+1,pi)+2*vorder(1080,pi)+f
        if vorder(t,pi)>f:
            high_v = True
            assert vorder(a1+a2,pi)==vorder(1080,pi)+f<e
        else:
            assert vorder(2*a2,pi)<e
        mod = pi**e
        selected = next(k for k in (0,1,2) if Qpoly(k)%mod)
        offset = crt(offset,period,selected,mod)
        period *= mod
        while D_good%pi==0:
            D_good //= pi
    assert gcd(step*period,q)==1
    field_factors = []
    for u in range(q):
        v = legs(field_row(*second,u,q))[branch//24]
        field_factors.append((v[0]+omega(q)*v[1])%q)
    field_step = (field_factors[1]-field_factors[0])%q
    if not field_step:
        return None
    assert len(set(field_factors))==q
    def target_at(i):
        return partner_at(offset+period*i)
    top = previous_index(lambda i: sq(legs(target_at(i))[0]),m+H//4)
    v_source = legs(source)[0]
    for k in range(4*q):
        index = top-k
        target = target_at(index)
        v_target = legs(target)[branch//24]
        sign = chi(det(v_source,v_target),q)*chi(det(v_source,v_target),p)
        if (target[0]%q and private(target,q) and sign==wanted_sign
                and gcd(D_good,Qpoly(offset+period*index))==1):
            break
    else:
        return None
    A2,lt,n,weight_j = check(target,p,branch,phase)
    assert H//5<=n-m<=H//3 and abs(A2-A)>X//10**8
    assert gcd(Qpoly(offset+period*index),D_source)<=period
    Z = F(m)-F(H,3)+F(1,7)
    def active(m0,start):
        return LO<=start<=HI and start<m0<=start+H
    assert active(m,Z) and active(n,Z)
    assert all(active(n,cut)==want for cut,want in
               ((n-H-F(1,7),False),(n-H,True),(n-F(1,7),True),(n,False)))
    assert abs(sign*weight_i*weight_j)==weight_i*weight_j>0
    # The exact centered weight for a single pair, with both supports interior.
    cov = sign*weight_i*weight_j*(F(H-(n-m),HI-LO)-F(H,HI-LO)**2)
    assert (cov>0)==(sign>0)
    singleton(target,n)
    return high_v

def singleton(row,n):
    c = 6
    Q,u,z,w = row
    d,t = Q-c*u,z-c*w
    g = gcd(d,t)
    assert d*w-t*u==6 and 6%g==0
    assert abs(d)**9 > X**2
    spacing = abs(d)//g
    assert spacing**6 > (10**5)**6*X
    # The nearest integral neighbours are already outside the exact window.
    for du in (-spacing,spacing):
        neighbour = row_at(c,d,t,u+du)
        assert abs(sq(legs(neighbour)[0])-n)>H

def main():
    for phase,j,k in ((73,270,370),(181,100,540)):
        used = [set(),set()]
        candidates = [list(rays(2,j)),list(rays(5,k))]
        for sign in (1,-1):
            for r0,r1 in product(*candidates):
                if r0[1] in used[0] or r1[1] in used[1]:
                    continue
                high = fixture(phase,r0,r1,sign)
                if high is not None:
                    used[0].add(r0[1])
                    used[1].add(r1[1])
                    print(f"phase {phase}, sign {sign:+d}, rays {r0}, {r1}")
                    break
            else:
                raise AssertionError("native ray fixture exhausted")
        assert all(len(u)==2 for u in used)
    # A genuine high valuation at the fixed bad prime 13, on an additional ray.
    wide = (5,726379,268574462)
    assert isprime(wide[1]) and wide[1]%1080==619
    assert wide[2]%1080==(wide[1]*370-8)%1080
    assert abs(F(wide[2],wide[1])-(370-F(1,4)))<F(1,100)
    assert vorder(wide[2],13)>vorder(156,13)
    assert fixture(73,(2,123547,33326368),wide,1)
    print(f"phase 73, high 13-adic branch, partner ray {wide}")
    b = F(1,87)
    theta = F(1,8)
    assert theta+2*b<F(1,6)
    assert -F(1,2)+F(2,9)+F(2,9)==-F(1,18)
    print("PASS: coupled ray sieve, full Brun weights, sharp atoms, singleton obstruction")

if __name__ == "__main__":
    main()
