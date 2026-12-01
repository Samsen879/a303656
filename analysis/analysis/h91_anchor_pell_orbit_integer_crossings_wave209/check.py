from decimal import Decimal, localcontext
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

a, b, H = 172, 181, 24244
A, B, C = 17600*b*b+2*a*b, a*(2*b-a), 356*a*b
P, J, Q = A*B, C*(A+B), (A-B)**2+C*C
D, N = 294454900555, 61631268920033516934134736384
assert P == 64*D and J % 16 == 0 and J*J-4*P*Q == 256*N
assert A+B+C == H*H and gcd(a,b) == 1 and 0 < a < 2*b
assert J < 2**53 and N < 2**96 and E > 40 and S > 0

factors = ((2,9),(3,3),(7,2),(43,1),(59,1),(181,1),
           (331,2),(1373,1),(36293,2))
assert N == prod(p**e for p,e in factors) and isqrt(N)**2 != N
assert all(all(p % j for j in range(2,isqrt(p)+1)) for p,e in factors)

def roots_mod(m):
    roots, modulus = [0], 1
    for p,e in factors:
        if m % p:
            continue
        local = [z for z in range(p) if (z*z-D) % p == 0]
        q = p
        for _ in range(1,e):
            if m % (q*p):
                break
            lifted = []
            for z in local:
                carry = (z*z-D)//q
                if 2*z % p:
                    digits = [-carry*pow(2*z,-1,p) % p]
                else:
                    digits = range(p) if carry % p == 0 else ()
                lifted.extend(z+q*d for d in digits)
            local, q = lifted, q*p
        inv = pow(modulus,-1,q)
        roots = [x+modulus*((z-x)*inv % q) for x in roots for z in local]
        modulus *= q
    assert modulus == m
    return roots

def convergents(z,m):
    # Complete quotients of (sqrt(D)-z)/m.
    p,q = -z,m
    prev,y = 1,0
    i,s = 0,isqrt(D)
    while True:
        digit = (s+p+(q<0))//q
        p = digit*q-p
        q = (D-p*p)//q
        prev,y = y,digit*y+prev
        i += 1
        yield y,q,i

v = next(y for y,q,i in convergents(0,1) if q == 1 and i % 2 == 0)
u = isqrt(1+D*v*v)
assert u*u-D*v*v == 1 and u.bit_length() == 41079

reps, count = set(), 0
for powers in product(*(range(e//2+1) for p,e in factors if e >= 2)):
    g = prod(p**j for p,j in zip((2,3,7,331,36293),powers))
    m = N//(g*g)
    limit = isqrt(m*(2*u+1))
    for z in roots_mod(m):
        count += 1
        for y,q,i in convergents(z,m):
            if y > limit:
                break
            # For convergent numerator r, (mr+zy)^2-Dy^2=(-1)^i*m*q.
            if q == (-1 if i % 2 else 1):
                x = isqrt(m+D*y*y)
                assert x*x-D*y*y == m
                if (x-z*y) % m == 0:
                    reps.add((g,x,y))
assert count == 432 and len(reps) == 216
digest = sha256("".join(f"{g:x}:{x:x}:{y:x}\n"
                       for g,x,y in sorted(reps)).encode()).hexdigest()
assert digest == "a5973bf2e8ee833c8e17d41fe1e87232e6ce2770220319590d283317e719f79c"

x0 = 16*D+J//16
g0 = gcd(x0,H*H)
assert x0*x0-D*H**4 == N
assert (g0,x0//g0,H*H//g0) in reps

l0,l1 = 1,0
for _ in range(10):
    l0,l1 = 19*l0+60*l1, 6*l0+19*l1
assert l0 > 2**50

def floors(n,m,a,b):
    out = 0
    while True:
        qa,a = divmod(a,m)
        qb,b = divmod(b,m)
        out += qa*n*(n-1)//2+qb*n
        q,r = divmod(a*n+b,m)
        if q == 0:
            return out
        n,b,m,a = q,r,a,m

assert all(floors(9,m,a,b) == sum((a*i+b)//m for i in range(9))
           for m in range(1,8) for a in range(-5,6) for b in range(-5,6))

with localcontext() as ctx:
    ctx.prec = 500
    def exact(x):
        d = Decimal(x)
        return d,d
    def span(a,b):
        return ctx.next_minus(a),ctx.next_plus(b)
    def add(a,b):
        return span(a[0]+b[0],a[1]+b[1])
    def sub(a,b):
        return span(a[0]-b[1],a[1]-b[0])
    def mul(a,b):
        assert min(a[0],b[0]) > 0
        return span(a[0]*b[0],a[1]*b[1])
    def div(a,b):
        assert min(a[0],b[0]) > 0
        return span(a[0]/b[1],a[1]/b[0])
    def log(a):
        return span(ctx.ln(a[0]),ctx.ln(a[1]))
    def sqrt(a):
        return span(ctx.sqrt(a[0]),ctx.sqrt(a[1]))

    rD = sqrt(exact(D))
    le = log(add(exact(u),mul(exact(v),rD)))
    ll = log(add(exact(l0),mul(exact(l1),sqrt(exact(10)))))
    base = add(add(mul(exact(E),ll),log(exact(16*D))),
               (Decimal("-1e-400"),Decimal("1e-400")))
    scale = 10**240
    def grid(interval):
        x,y = interval[0].as_integer_ratio()
        z,w = interval[1].as_integer_ratio()
        return scale*x//y, -((-scale*z)//w)

    s0,s1 = grid(div(mul(exact(S),ll),le))
    hits = 0
    for g,x,y in reps:
        lg = log(exact(g))
        lb = log(add(exact(x),mul(exact(y),rD)))
        for orientation in (lb,sub(log(exact(N//(g*g))),lb)):
            b0,b1 = grid(div(sub(base,add(lg,orientation)),le))
            size = 10**100+1
            count = floors(size,scale,s1,b1)-floors(size,scale,s0,b0-1)
            assert count >= 0
            hits += count
    assert hits == 0
    print("orbit candidates",len(reps),digest)
    print("n=0 control",x0,H*H,g0)
    print("through 10^100",hits)