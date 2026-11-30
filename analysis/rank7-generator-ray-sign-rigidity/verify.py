from math import gcd, isqrt

def turn(v, h):
    q, r = divmod(sum(x*y for x,y in zip(v,h)),3)
    assert r == 0
    return tuple(x-2*q*y for x,y in zip(v,h))

C, rem = divmod(
    3**540+5**270+7986363-3**113-5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832
N = C-2370**2
r = pow(2,(N-1)//4,N)
assert (r*r+1)%N == 0
a,b = N,r
while b*b > N:
    a,b = b,a%b
v = (b,isqrt(N-b*b),2370)
assert sum(x*x for x in v) == C and gcd(*v) == 1

z = turn(turn(v,(1,-1,1)),(1,1,1))[2]
x,y,u = turn(turn(v,(1,-1,-1)),(1,-1,1))
M = C-u*u
m = M//53
d,rem = divmod(z-u,1908)
assert rem == 0 and M == x*x+y*y and gcd(x,y) == 1
assert M%8 == 5 and M%53 == 0 and M%53**2 != 0
assert M%25 == 20 and m%5 == 0 and gcd(C*d*d,2*M) == 1
assert 72*u*d*pow(m,-1,53)%53 == 21
assert 4*pow(53,-1,5)%5 == 3
assert -4*pow(53,-1,5)%5 == 2
assert {x*x%5 for x in range(5)} == {0,1,4}
print("literal", M%25, m%5, 21)

def line(M,u,A,B):
    D,m = M+u*u,M//53
    assert (A-B)%2 == 0 and A*A-M*B*B == 4*D
    V,r = divmod(18*(A+2*u),m)
    assert r == 0
    Y = 954*B
    assert (u*V+1908)**2+Y*Y == D*V*V
    assert gcd(D,Y) == 1
    return V,Y

M,u,z = 7685,-6738,-4830
D = M+u*u
assert z-u == 1908 and M == 17**2+86**2 and gcd(17,86) == 1
assert D-z*z == 1727**2+4370**2 and gcd(1727,4370) == 1
assert M == 53*5*29 and M%8 == 5
assert line(M,u,2*6883,2*16) == (36,30528)
assert D == 848**2+6685**2
print("rigid control",D,36,30528)

M,u,z = 70013,-9966,-8058
D = M+u*u
assert z-u == 1908 and M == 37**2+262**2 and gcd(37,262) == 1
assert D-z*z == 379**2+5858**2 and gcd(379,5858) == 1
assert M == 53*1321 and 1323**2-M*5**2 == 4
assert (1323-2)%1321 == (1323+2)%53 == 0
first = line(M,u,2*11287,2*20)
# Multiply the first generator by (1323+5*sqrt(M))/2.
second = line(M,u,11287*1323+M*20*5,11287*5+20*1323)
assert first == (36,38160) and second == (298602,79081830)
assert first[0]%53 == 36 and second[0]%53 == 0
assert D == 1060**2+9913**2
print("flip control",D,first,second)
