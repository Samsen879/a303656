from math import gcd, isqrt
from fractions import Fraction as Q

D = (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)
E = tuple(range(-31,90,4))
forms = [(1,d) for d in D] + [(2,e) for e in E]

# (c,d,p,r,N): m=r mod N, beta^N=1 mod p^2,
# and v_p(c*t+d)=1.
ROWS = [
 (1,32,2467,144,3041811), (1,34,563,2,158203),
 (1,36,443,106,97903), (1,37,2143,160,4594592),
 (1,40,463,16,214832), (1,41,283,2,13301),
 (2,1,487,216,237656), (2,5,307,72,46971),
 (2,9,163,18,13203), (2,13,331,96,109892),
 (2,17,479,102,114481), (2,25,151,6,2265),
 (2,29,643,12,206403), (2,37,227,23,25651),
 (2,41,467,74,108811), (2,45,787,33,309291),
 (2,49,1051,276,1105652), (2,53,751,6,56325),
 (2,61,431,8,18533), (2,65,359,36,64261),
 (2,73,4259,40,1209556), (2,81,347,20,60031),
 (2,85,211,28,44732), (2,89,587,35,171991)
]

def mul(x,y,q):
    return ((x[0]*y[0]+250*x[1]*y[1])%q,
            (x[0]*y[1]+x[1]*y[0])%q)

def power(n,q):
    a,b = (1,0),(39480499%q,2496966%q)
    while n:
        if n&1:
            a = mul(a,b,q)
        b = mul(b,b,q)
        n //= 2
    return a

def val(n,p):
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e

R,M = 0,25034856
for c,d,p,r,N in ROWS:
    assert p%4 == 3
    assert all(p%j for j in range(2,isqrt(p)+1))
    assert power(N,p*p) == (1,0)
    y,w = power(r,p*p)
    z = 2*y*w
    f = 500*z**4+180*z*z
    assert (c*f+d)%p == 0 and (c*f+d)%(p*p) != 0
    g = gcd(M,N)
    assert (r-R)%g == 0
    R += M*((r-R)//g*pow(M//g,-1,N//g)%(N//g))
    M *= N//g
    R %= M

assert 0 < R < M and R%2 == M%2 == 0
for p in (3,7,11,19,23,31):
    assert power(R,p*p) == power(M,p*p) == (1,0)

covered = {(c,d) for c,d,_,_,_ in ROWS}
for c,d in forms:
    if (c,d) in covered:
        continue
    e = val(d,2)
    if d//2**e%4 == 3 and e+2 <= 6:
        covered.add((c,d))
        continue
    assert any(val(d,p)%2 == 1 and val(d,p) < 4
               for p in (3,7,11,19,23,31))
    covered.add((c,d))
assert covered == set(forms)

def coordinates(y,w):
    z = 2*y*w
    U = -60*w*w+(9+16*y)*Q(1,25)
    V = 80*w*w+(-12+12*y)*Q(1,25)
    C,D = 200*w*w+2,-100*w*w+3
    return {
      0:(20*z*z-6*z,10*z*z+12*z),
      5:(20*z*z-4*z+2,10*z*z+8*z+1),
      17:(20*z*z+4,10*z*z+1),
      18:(20*z*z+3,10*z*z+3),
      26:(20*z*z+5,10*z*z-1),
      29:(20*z*z+2,10*z*z+5),
      1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
      16:(1400*w**3*y-40*w*w-4,
          200*w**3*y+20*w*y+280*w*w),
      13:(U*C-V*D,U*D+V*C)
    }

# w=2s/h, y=(1+250s^2)/h, h=1-250s^2.
# Coordinates have denominator dividing 25*h^4
# and numerator degree <=8. Norm differences have
# numerator degree <=16, so 17 exact points suffice.
for s in range(17):
    h = 1-250*s*s
    w,y = Q(2*s,h),Q(1+250*s*s,h)
    z = 2*y*w
    t = 500*z**4+180*z*z
    assert all(u*u+v*v == t+a
               for a,(u,v) in coordinates(y,w).items())

assert 39480499**2-250*2496966**2 == 1
assert 2496966%2 == 0 and 39480499%25 == 24
assert (9+16)%25 == (-12+12)%25 == 0
# m even => y=1 mod25, hence all coordinates integral.
# w even => 4|z => 64|t; protected 3,7 => 28224|t.
print("PASS: 9 integer identities +47 coprime negative blocks")
print("R =",R)
print("M =",M)
print("Actual 16/43 remains UNKNOWN")
