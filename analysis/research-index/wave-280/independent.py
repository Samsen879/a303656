
"""Independent exact checks for the H91 and D13 Wave 280 audit."""
from ast import Assign, Name, literal_eval, parse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
fixture = (here / "sources/2345/sources/h91_crossphase.py").read_bytes()
assert sha256(fixture).hexdigest() == "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
frozen = {}
for node in parse(fixture).body:
    if isinstance(node, Assign) and isinstance(node.targets[0], Name):
        key = node.targets[0].id
        if key in {"E", "S", "BASE", "negative"}:
            frozen[key] = literal_eval(node.value)
E, S = frozen["E"], frozen["S"]
g = frozen["BASE"]


def pell(n, m=None):
    # Use the recurrence of twice the trace with a one-step transition,
    # keeping both adjacent terms, separately for each coordinate.
    def doubled(a, b, idx):
        sq = a * a
        cross = a * b
        next_sq = b * b
        if idx == 0:
            return 2 * cross - 2*g[0]*sq, next_sq - sq
        return next_sq - sq, 2*g[0]*next_sq - 2*cross

    a, b = 0, 1
    for digit in bin(n)[2:]:
        # U_n is the Chebyshev sine sequence with U_0=0, U_1=1.
        a, b = doubled(a, b, int(digit))
        if m is not None:
            a, b = a % m, b % m
    x, z = b - g[0]*a, g[1]*a
    return (x, z) if m is None else (x % m, z % m)


def W(z):
    return 100*z**4 + 36*z*z + 5


def N(z):
    return 5*W(z)-25


def val(n, p):
    assert n != 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


assert pell(0) == (1, 0) and pell(1) == g
assert g[0]**2-250*g[1]**2 == 1
assert E%12 == S%12 == 0 and E-21 > 4*10**229 and S>0
assert pell(12, 11) == (1, 0) and pell(2, 25)[0] == 1
assert pell(E, 4)[1] == pell(S, 4)[1] == 0
assert pell(E//2, 25) == (1, 4) and pell(S//2, 25) == (1, 0)
assert g[0]+15*g[1] > 2**26

forms = {(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,d) for d in range(-31,90,4)}
periodic = set()
for c,d,p,r,period in frozen["negative"]:
    assert p%4 == 3 and all(p % q for q in range(2,isqrt(p)+1))
    assert (E//2-r)%period == (S//2)%period == 0
    assert pell(period,p*p) == (1,0)
    z = pell(E,p*p)[1]
    assert z == pell(2*r,p*p)[1]
    assert val((c*N(z)+d) % (p*p),p) == 1
    periodic.add((c,d))
small = (3,7,11,19,23,31)
for p in small:
    assert pell(E//2,p*p) == pell(S//2,p*p) == (1,0)
unallocated, dyadic, small_rows = [], [], []
for c,d in sorted(forms-periodic):
    e2 = val(d,2)
    if e2<=4 and (d//2**e2)%4==3:
        dyadic.append((c,d))
    elif any(val(d,p) in (1,3) for p in small):
        small_rows.append((c,d))
    else:
        unallocated.append((c,d))
p=4259
assert all(p%q for q in range(2,isqrt(p)+1))
z = pell(E,p*p)[1]
assert len(forms)==47 and periodic <= forms and not unallocated
assert (len(periodic),len(dyadic),len(small_rows))==(24,9,14)
assert (2*N(z)+73)%(p*p)==17108403==4017*p
print("H91 47 negative gates independently: 24 periods, 9 dyadic, 14 small inert")
print("H91 e73 literal residue: 17108403 mod 18139081")

# Polynomial interpretation: after parameterizing the conic all nine
# residuals clear with (1-250t^2)^8 and have degree <=16.
# Seventeen distinct rational points establish the polynomial identities.
for t in (F(i,37) for i in range(-8,9)):
    h=1-250*t*t
    y,z0=(1+250*t*t)/h,2*t/h
    z=2*y*z0
    assert y*y-250*z0*z0==1
    u=-60*z0*z0+(9+16*y)/25
    v=80*z0*z0+(-12+12*y)/25
    c,d=200*z0*z0+2,3-100*z0*z0
    points = {
        0:(20*z*z-6*z,10*z*z+12*z),
        1:(20000*z0**4+280*z0*z0,10000*z0**4-360*z0*z0-1),
        5:(20*z*z-4*z+2,10*z*z+8*z+1),
        13:(u*c-v*d,u*d+v*c),
        16:(1400*z0**3*y-40*z0*z0-4,200*z0**3*y+20*z0*y+280*z0*z0),
        17:(20*z*z+4,10*z*z+1),
        18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1),
        29:(20*z*z+2,10*z*z+5),
    }
    for offset,(u1,v1) in points.items():
        assert u1*u1+v1*v1==N(z)+offset
print("H91 nine identities by exact degree-16 rational parametrization")

p=179
y,t=F(1001,999),F(4,999)
assert all(p%q for q in range(2,isqrt(p)+1))
assert y*y-250*t*t==1
w=W(2*y*t)
assert w.numerator%(p*p)==24*p and w.denominator%p==156
assert 11 not in {k*k%p for k in range(p)}
assert 251*11**2+200**2+2*200+1==70772
width_check = 0
for n in (152,158,168,180,192):
    x,z=pell(n)
    m=isqrt(isqrt(2**(n-21)))
    assert m**4 <= 2**(n-21) < (m+1)**4
    assert x*x-250*z*z==1 and z>2**(26*n-6)
    assert 1210000*m**4<2**n and 70772*m**4<z
    samples = ((0,m),(m,0),(m,m),(m,-m),(m,-isqrt(m*m//10)))
    vals = set()
    for a,b in samples:
        assert max(abs(a),abs(b))**8>2**n
        linear=(a*a+10*b*b)*x+100*a*b*z-a*a
        for sign, r in ((1,linear+2),(-1,linear+8+200*z*z//11)):
            if sign==-1 and n%12:
                continue
            assert r>0 and r%10==(2*sign)%10 and r not in vals
            assert (0<r<z*z if sign==1 else 200*z*z<11*r and r<19*z*z)
            rr=11*r*r+sign*(200*z*z+36)*r-16
            assert 9*r*r<=50*W(z)-16 and rr>0
            assert isqrt(rr)**2<rr<(isqrt(rr)+1)**2
            vals.add(r)
            width_check += 1
print(f"H91 p=179 odd valuation and nonsplit norm checked; {width_check} new-range native signed controls")


def divisors(n):
    small = tuple(d for d in range(1,isqrt(n)+1) if n%d==0)
    return set(small)|{n//d for d in small}


def box(A,S,V,x,J,K,Y):
    assert x*K==A and J*Y==13*S
    B=A+S
    T=x*J
    Z=13*T-Y*K
    P0=(13*x)**2+Y*Y
    Q0=J*J+K*K
    assert P0*Q0==(13*B)**2+Z*Z
    M=V*V-(A*A+S*S)
    D=M*M-4*(A*S)**2
    d=isqrt(D)
    direct=(13*B)**2+Z*Z<=(13*V)**2
    assert direct==(abs(2*T*T-M)<=d)
    assert direct==((T*T-A*S)**2<=T*T*(V*V-B*B))
    return direct,P0,Q0


A,S=432,31017
B=A+S
V=isqrt(25+2*B*B)
assert V==44475 and V*V<=25+2*B*B<(V+1)**2
assert not ((V-1)**2<=25+2*B*B<V*V)  # inward mutation
assert box(A,S,V,6,637,72,633)[0]
assert not box(A,S,V,24,13,18,31017)[0]  # overheight mutation
count=pass_count=rows=0
for x,J in product(sorted(divisors(A)),sorted(divisors(13*S))):
    K,Y=A//x,13*S//J
    ok,left,right=box(A,S,V,x,J,K,Y)
    count += 1
    pass_count += ok
    if not ok:
        continue
    for D,E in product((d for d in divisors(left) if left%(d*d)==0),
                       (e for e in divisors(right) if right%(e*e)==0)):
        a,s,d,t = F(E*x,D), F(D*K,E), F(D*J,13*E), F(E*Y,D)
        L,R=left//(D*D),right//(E*E)
        U=((13*a)**2+s*s+(13*d)**2+t*t)/26
        assert 26*U==D*D*R+E*E*L and a*s==A and d*t==S
        if U.denominator==1 and B<U<=V:
            assert D*D<26*V and E*E<26*V
            l,r=gcd(13*x,Y),gcd(J,K)
            if gcd(D,l)==gcd(E,r)==1:
                assert (r*D)**2+(l*E)**2<=26*V and l*r*D*E<=13*V
            rows += 1
print(f"D13 toy positive allocations: {count}, determinant passes: {pass_count}, integral physical traces: {rows}")

B,C=3**92378,3**22610
A,S=(B-C)//2,(B+C)//2
assert A+S==B and S-A==C and A%C==S%C==0 and B>=78*C*C
assert A%169==52 and S%13==9
V=isqrt(25+2*B*B)
for i,j in ((0,0),(0,22610),(22610,0),(22610,22610),(1,22609),(11305,11304)):
    p,q=3**i,3**j
    assert A%p==S%q==0
    x,J,K,Y=p,13*q,A//p,S//q
    assert 6*x*J<=B and not box(A,S,V,x,J,K,Y)[0]
    x,J,K,Y=A//p,13*(S//q),p,q
    assert 3*B<=2*x*J and not box(A,S,V,x,J,K,Y)[0]
assert 22611**2==511257321
print("D13 literal powers and twelve actual endpoint-box samples checked; 511257321 index pairs per box by count")

