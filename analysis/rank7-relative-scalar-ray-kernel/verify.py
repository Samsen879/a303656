from math import gcd, isqrt

def turn(v, h):
    q, r = divmod(sum(x*y for x,y in zip(v,h)), 3)
    assert r == 0
    return tuple(x-2*q*y for x,y in zip(v,h))

C, rem = divmod(3**540+5**270+7986363-3**113-5**200,
               441*39929)
assert rem == 0 and C.bit_length() == 832
N = C-2370**2
r = pow(2, (N-1)//4, N)
assert (r*r+1) % N == 0
a,b = N,r
while b*b > N:
    a,b = b,a%b
v = (b,isqrt(N-b*b),2370)
assert sum(x*x for x in v) == C and gcd(*v) == 1

z = turn(turn(v,(1,-1,1)),(1,1,1))[2]
x,y,u = turn(turn(v,(1,-1,-1)),(1,-1,1))
M = C-u*u
d,rem = divmod(z-u,1908)
assert rem == 0 and M == x*x+y*y and gcd(x,y) == 1
assert M%8 == 5 and M%53 == 0 and M%53**2 != 0 and M%25 == 20
m = M//53
assert gcd(C*d*d,2*M) == gcd(u*d,M) == 1
assert 72*u*d*pow(m,-1,53)%53 == 21
assert 4*pow(53,-1,5)%5 == 3 and -4*pow(53,-1,5)%5 == 2
assert not {2,3} & {x*x%5 for x in range(5)}

def crt(a,b):
    a %= m
    r = a+m*((b-a)*pow(m,-1,53)%53)
    return r if r%2 else r+M

a = u*d
rplus,rminus = crt(-a,a),crt(-a,-a)
s,t = crt(1,-1),crt(1,23)
assert gcd(rplus*rminus*s*t,2*M) == 1
assert rminus*pow(rplus,-1,M)%M == s%M == t*t%M
assert s*s%M == 1 and s%53 == 52
assert (rplus%53,rminus%53) == (31,22)
assert (pow(s,26,53),pow(s,13,53)) == (1,52)
print("literal relative",52,rplus%53,rminus%53,t%53,s%53,
      pow(s,26,53),pow(s,13,53))

M,m = 70013,1321
A,B = 1323,5
assert M == 53*m == 37**2+262**2
assert A*A-M*B*B == 4 and (A-2)%m == (A+2)%53 == 0
u,z,D = -9966,-8058,99391169
assert D == M+u*u == 1060**2+9913**2 and z-u == 1908
assert D-z*z == 379**2+5858**2

def line(a,b):
    assert a*a-M*b*b == 4*D and (a-b)%2 == 0
    V,r = divmod(18*(a+2*u),m)
    Y = 954*b
    assert r == 0 and (u*V+1908)**2+Y*Y == D*V*V
    return V

V = line(2*11287,40)
W = line(11287*A+20*M*B,11287*B+20*A)
assert (V,W) == (36,298602) and W%53 == 0
print("flip control",26,V,W)
