from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent


def read_fixture(pr, name):
    with redirect_stdout(StringIO()):
        return run_path(str(ROOT / "sources" / str(pr) / name))


def vu(x, p):
    x = Fraction(x)
    if not x:
        return 10**6, 0
    a, b, order = x.numerator, x.denominator, 0
    while a % p == 0:
        a //= p
        order += 1
    while b % p == 0:
        b //= p
        order -= 1
    return order, a * pow(b, -1, p) % p


def polynomial(f, r):
    out = 0
    for c in reversed(f):
        out = r*out+c
    return out


def jacobi(a, n):
    sign = 1
    a %= n
    while a:
        lo = a & -a
        if (lo.bit_length()-1) % 2 and n % 8 in (3,5):
            sign = -sign
        a //= lo
        sign *= -1 if a % 4 == n % 4 == 3 else 1
        n, a = a, n % a
    return sign if n == 1 else 0


def first_nonzero_layers(N, coeff):
    blocks = []
    # One power with exponent >= every prime multiplicity captures all depths.
    exponent = N.bit_length()
    for a in coeff:
        carry = gcd(N, pow(a, exponent, N))
        blocks.append(N // carry)
        N = carry
    assert N == 1
    return blocks


def lift(f, p, digits):
    roots = [u for u in range(p) if polynomial(f,u) % p == 0]
    assert 0 in roots
    r, m = 0, p
    for _ in range(1,digits):
        slope = f[1] % p
        value = polynomial(f,r)
        assert value % m == 0 and slope
        r += (-value//m * pow(slope,-1,p) % p)*m
        m *= p
    assert polynomial(f,r) % m == 0
    return r, m


def directed_checks():
    s = read_fixture(1706,"verify.py")
    q, J, g, C = (s[key] for key in ("q","J","g","C"))
    A = J[0]*g[1]
    B = lcm(*(a.denominator for a in q))
    b = [int(a*B) for a in q]
    assert gcd(*b)==1
    assert first_nonzero_layers(C,b)==[1,1,C]+[1]*14
    assert jacobi(A,C)==-1 and jacobi(A,C//gcd(B,C))==1
    factors=[(3,5),(5,4),(13,1)]
    N=prod(p**e for p,e in factors)
    count=0
    for c in product(range(15),repeat=2):
        coeff=(*c,1)
        expected=[1,1,1]
        for p,e in factors:
            m=next(i for i,a in enumerate(coeff) if a%p)
            expected[m]*=p**e
        assert first_nonzero_layers(N,coeff)==expected
        count+=1

    def compare(f,p,qpoly):
        r,_=lift(f,p,6)
        rv=vu(r,p)[0]
        bval,bunit=vu(polynomial(qpoly,r),p)
        # Each evaluation changes only beyond the recorded valuation.
        stable=min(vu(a,p)[0]+(i-1)*rv+6 for i,a in enumerate(qpoly) if i and a)
        assert stable>bval and rv<6
        combined=vu(-J[0]*g[0]*r*polynomial(qpoly,r),p)
        assert combined[0]%2==0 and pow(combined[1],(p-1)//2,p)==1
        return p,rv,*combined

    simple=[compare((g,J)[which],p,q) for p,which in
            ((3,0),(7,0),(5,1),(13,1),(17,1),(39929,0),(39929,1))]
    simple.append(compare(J[::-1],863,q[::-1]))
    curve_scores=[3*vu(a,7)[0]+8*i for i,a in enumerate(J)]
    assert [i for i,v in enumerate(curve_scores) if v==min(curve_scores)]==[1,4]
    assert (-vu(J[1],7)[1]*pow(vu(J[4],7)[1],-1,7))%7==1
    support_scores=[3*vu(a,7)[0]+8*i for i,a in enumerate(q)]
    assert min(support_scores)==support_scores[4]==-4 and support_scores.count(-4)==1
    assert (3*vu(J[0]*g[0],7)[0]+8+min(support_scores))%2==0
    assert pow((-vu(J[0]*g[0],7)[1]*vu(q[4],7)[1])%7,3,7)==1
    print("1706: layer m=2, old/new +1/-1; small saturation",count,"near/far evaluations",simple)


def crt(pairs):
    mod=prod(m for _,m in pairs)
    return sum(a*(mod//m)*pow(mod//m,-1,m) for a,m in pairs)%mod,mod


def label(i,j,m):
    return (pow(9,i,m)+pow(25,j,m))%m


def order(a,p):
    x=a%p
    n=1
    while x!=1:
        x=x*a%p
        n+=1
    return n


def native_checks():
    n,Q=crt([(71,216),(2,49),(2,121),(45,1849),(66,947)])
    assert (n,Q)==(2118637869119,2242446505992)
    primes=(7,11,43,947)
    depths={}
    periods=[1,1]
    pair_orders={}
    for q in primes:
        pair_orders[q]=[order(a,q) for a in (9,25)]
    for q in primes:
        ds=[]
        for j,a in enumerate((9,25)):
            own_order=pair_orders[q][j]
            w,e=1,max(vu(pair_orders[t][j],q)[0] for t in primes if t!=q)
            while pow(a,own_order,q**(w+1))==1:
                w+=1
            ds.append((w,e,own_order))
        D=min(w+e for w,e,_ in ds)
        depths[q]=D
        for j,(w,_,o) in enumerate(ds):
            periods[j]=lcm(periods[j],o*q**max(0,D-w))
        h=(n-label(16555,0,q**D))%q**D
        assert not h or vu(h,q)[0]%2==0
    assert tuple(depths.values())==(2,2,2,1) and periods==[49665,49665]
    assert prod(periods)==2466612225
    # Lift a single exponent in the reported CRT class, independently of bucket backtracking.
    cap=4
    digits=[]
    for q in primes:
        modulus=q**cap
        k=next(k for k in range(q**2) if
               (lambda h:h and vu(h,q)[0]%2==0)((n-label(16555+periods[0]*k,0,modulus))%modulus))
        digits.append((k,modulus))
    k,_=crt(digits)
    completed=16555+periods[0]*k
    valuations=[vu((n-label(completed,0,p**cap))%p**cap,p)[0] for p in primes]
    assert all(v<cap and v%2==0 for v in valuations)
    assert vu((n-label(3,0,49))%49,7)[0]==1
    assert vu((n-label(0,0,49))%49,7)[0]>=2
    grids=[]
    for x in range(49):
        live=sum((lambda h: h==0 or h%7!=0)((x-label(i,j,49))%49)
                 for i,j in product(range(21),repeat=2))
        pinned=((x-label(3,0,49))%49 in (0,)) or (x-label(3,0,49))%7!=0
        grids.extend((live>0,pinned))
    assert len(grids)==98 and sum(grids)==92
    print("1709: direct CRT, exact lifted valuations",valuations,"and small oracle",len(grids),sum(grids))


def shadow_checks():
    data=read_fixture(1708,"verify_frozen.py")
    prime=1439
    m=prime**3
    def times(a,b):
        return ((a[0]*b[0]+250*a[1]*b[1])%m,
                (a[0]*b[1]+a[1]*b[0])%m)
    def pell(k):
        v=(1,0)
        for bit in bin(k)[2:]:
            v=times(v,v)
            if bit=="1":
                v=times(v,(39480499,2496966))
        return v[1]
    z,zz=[pell(2*(data["R"]+data["M"]*(data["K"]+j*data["T"]))) for j in (1010400,915614)]
    assert z%prime==905
    def W(v):
        return (10*v*v+Fraction(9,5))**2+Fraction(44,25)
    assert all(vu(W(v),prime)[0]==2 for v in (z,zz))
    roots=lambda v: [y for y in range(prime) if (22*y*y+100*v*v+18)%prime==0]
    assert roots(z)==[413,1026] and not roots(zz)
    slopes=[(2017,10228,5576),(2017,11252,3016),(2017,11528,1676),
            (2017,11596,1112),(2297,12768,1710),(2297,12882,0),
            (2297,11704,5054),(3061,16472,6106)]
    squares={x*x%prime for x in range(1,prime)}
    outcomes=[]
    for B,A,C in slopes:
        N=A*A+C*C
        L=isqrt(N*(11*N+100*B*B))
        assert L**2==N*(11*N+100*B*B)
        values=[(9*pow(100,-1,prime)-z*z*pow(2,-1,prime)
                 -y*z*L*pow(5*N,-1,prime))%prime for y in roots(z)]
        outcomes.append(sum(v in squares for v in values))
    assert outcomes==[1,1,1,1,1,1,0,1]
    print("1708: independent Pell, two shadow roots, synchronized outcomes",outcomes)


if __name__=="__main__":
    directed_checks()
    native_checks()
    shadow_checks()

