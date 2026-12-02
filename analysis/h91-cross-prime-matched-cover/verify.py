from math import isqrt

S = 157081129293072600000
D = 199**2 * 6367**2 * S
H = D * 761 * 1523**2
j = 136817663614266234600099 + 13*199*S*3976
n = 10995679050515117110960 + 150*199*S*3976 + D*336788
B, one = (39480499,12484830), (1,0)
assert S == 2**6*3**2*5**5*7*11*37*41**2*3797*4799

def mul(a,b,m):
    x,y = a
    z,w = b
    return (x*z+10*y*w)%m, (x*w+y*z)%m

def power(a,k,m):
    b = one
    while k:
        if k & 1:
            b = mul(b,a,m)
        a,k = mul(a,a,m),k//2
    return b

def anchor(m):
    A = tuple(x*pow(31,-1,m)%m for x in (7969,2520))
    return mul(power(A,2*j,m),power(B,2*n,m),m)

def F(t):
    return t*t+356*t+49284

for r in (2,3,5,7,11,37,41,199,6367,1523,761,3797,4799,2399,109,83,331):
    assert all(r%d for d in range(2,isqrt(r)+1))
for r,k in ((199,190),(6367,4648),(1523,1487)):
    assert power(B,2*H,r**3) == one
    assert F(2*anchor(r**3)[0]) % r**3 == (10000*k*r*r)%r**3
assert pow(-11,3,7) == 6
for r,l in ((4799,2399),(2399,109)):
    assert power(B,2*H,r) != one and power(B,2*H*l,r) == one
assert power(B,2*H*2399,4799**2) == one
assert power(B,2*H*2399,4799**3) != one

p,q = 83,331
assert power(B,2*H,p) == one and F(2*anchor(p)[0])%p == 68
step,w = power(B,2*H,q),anchor(q)
assert step == (150,219) and power(step,p,q) == one
assert w == (181,219) and power(w,p,q) == (330,0)
rho = (34,287)
assert (rho[0]**2-10*rho[1]**2)%q == 1 and F(2*rho[0])%q == 0
assert power(rho,p,q) == one
t = 238
assert F(t)%q == 0
assert pow((t*t-4)*pow(40,-1,q)%q,(q-1)//2,q) == q-1
print('PASS: literal stock guards and native (83,331) anchor-coset mismatch')
