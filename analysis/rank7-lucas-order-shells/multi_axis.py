from math import gcd, isqrt

def L3(a,d):
    return 3*a*a-d

def L5(a,d):
    return 5*a**4-10*a*a*d+d*d

def R(d,e):
    return (d+e)**2-20*d*e

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M = C-u*u
r = pow(2,(M-1)//4,M)
assert not rem and (r*r+1)%M == 0
a,x = M,r
while x*x > M:
    a,x = x,a%x
y = isqrt(M-x*x)
assert x*x+y*y+u*u == C
assert [gcd(C,x+y+j*u) for j in range(3)] == [1,1,1]
assert gcd(C,2*3*5*11*19) == 1

assert (R(2,3),R(2,6)) == (-95,-176)
assert pow(2,9,19) == 18
assert gcd(121,L5(5,2),L5(5,6)) == 11
assert gcd(11,(25+2)*(25+6)) == 1

assert 253 == 3**2+10**2+12**2 == 11*23
assert gcd(253,170*3) == 1 and L3(13,1) == 2*253
assert 253%12 == 1

N = 23*47
assert N == 8**2+21**2+24**2
for j,(d,a) in enumerate(((2,19),(3,1),(6,87))):
    assert gcd(N,(a*a+d)*d*(29+j*24)) == 1
    assert L3(a,d)%N == 0
assert N%12 == 1
print("literal resultants verified; +1 controls", 253, N)
