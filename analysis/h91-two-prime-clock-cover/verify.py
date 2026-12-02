from math import isqrt, prod

S = 157081129293072600000
H = 199**2 * 6367**2 * S * 761 * 1523**2
B = (39480499,12484830)

def mul(a,b,m):
    x,y = a
    z,w = b
    return (x*z+10*y*w)%m,(x*w+y*z)%m

def power(a,n,m):
    b = (1,0)
    while n:
        if n & 1:
            b = mul(b,a,m)
        a,n = mul(a,a,m),n//2
    return b

# Primitive trace polynomials for orders 2 through 8 and resultant factors
rows = [
    ((1,2), {2:8,3:4,37:4,89:2}),
    ((1,1), {3:1,113:1,433:1,16547:1,41:1,1889:1}),
    ((1,0), {2:4,3:1,31:1,71:1,275881:1,2347:1}),
    ((1,1,-1), {5:4,96455561:1,2446478521:1,139:1,71261:1}),
    ((1,-1), {3:1,59:1,1307:1,10499:1,7:2,431:1}),
    ((1,1,-2,-1), {2003:1,17627:1,6742016147:1,60195131947:1,
                    69761:1,2796502351:1}),
    ((1,0,-2), {2:4,22543:1,1474159:1,44380033:1,7:1,145160777:1}),
]

def norm(poly,T,U):
    a,b = 0,0
    for c in poly:
        a,b = c-U*b,a+T*b
    return a*a+T*a*b+U*b*b

for poly,fac in rows:
    value = norm(poly,28164,49284**2-56332)*norm(poly,49284,28164)
    assert abs(value) == prod(r**e for r,e in fac.items())
    for r in fac:
        assert r >= 2 and all(r%d for d in range(2,isqrt(r)+1))
        if r%4 != 3 or r in (3,11,23,31) or pow(-11,(r-1)//2,r) != 1:
            continue
        step = power(B,2*H,r)
        assert step == (1,0) or all(power(step,k,r) != (1,0)
                                    for k in range(2,9))

j,n = 136817663614266234600099,10995679050515117110960
p,q = 199,6367

def Q(u,m):
    A = tuple(x*pow(31,-1,m)%m for x in (7969,2520))
    y = mul(power(A,j,m),power(B,n+S*u,m),m)[1]
    z = (y*pow(5,-1,m))**2 % m
    return (100*z*z+36*z+5)%m

assert power(B,2*S,p) == (1,0)
assert power(B,2*S,q) == (1489,546)
assert power(B,2*S*p,q) == (1,0)
assert power(B,2*S,p*p) != (1,0)
assert power(B,2*S*p,q*q) != (1,0)
assert Q(0,p**3) == 190*p*p and Q(1,p*p) == 49*p
assert Q(0,q*q) == 2015*q
assert (Q(p,q*q)-Q(0,q*q)) % (q*q) == 3950*q
assert Q(94525,p**3) == 182*p*p and Q(94525,q**3) == 3618*q*q
print('PASS: seven exact ratio resultants and the two-prime original-release survivor')
