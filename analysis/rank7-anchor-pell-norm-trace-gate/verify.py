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
assert r*r % N == N-1
a,b = N,r
while b*b > N:
    a,b = b,a%b
v = (b,isqrt(N-b*b),2370)
assert sum(x*x for x in v) == C and gcd(*v) == 1

P = turn(turn(v,(1,-1,1)),(1,1,1))
Q = turn(turn(v,(1,-1,-1)),(1,-1,1))
z,u = P[2],Q[2]
for x,y,w in (P,Q):
    assert C == x*x+y*y+w*w and gcd(x,y) == gcd(w,C) == 1
M,delta = C-u*u,z-u
d,rem = divmod(delta,1908)
assert rem == 0 and gcd(delta,M) == 53 and gcd(d,318) == 1
assert C%24 == 17 and z%12 == u%12 == 6 and M%8 == 5
assert delta%8 == 4 and delta%27 == 9 and M%53**2
m = M//53
assert gcd(u*d,M) == gcd(C,d) == 1
N = C*d*d
assert gcd(N,2*M) == 1
assert abs(d).bit_length() == 406 and N.bit_length() == 1643
assert 72*u*d*pow(m,-1,53)%53 == 21
print("literal", abs(d).bit_length(),N.bit_length(),gcd(N,2*M),21)

D,u,z,V,B = 28667153,6,1914,18,96354
M,delta = D-u*u,z-u
assert delta == 1908 and M == 694**2+5309**2
assert D-z*z == 1309**2+4826**2
A,T = 2*(M*V-u*delta)//1908,2*B//1908
assert (A,T) == (540877,101) and A*A-M*T*T == 4*D
m = M//53
assert (A+2*u)%m == 0
assert 18*(A+2*u)//m == V and 954*T == B
rho = -A*pow(u*T,-1,D)%D
assert (rho*rho+1)%D == (112-rho*5353)%D == 0
assert D == 112**2+5353**2
print("positive",D,A,T,rho)

D,u,z,M,a,b = 754862705,27474,25566,42029,27487,4
assert M == D-u*u == 205**2+4 == 53*13*61
assert D-z*z == 1357**2+9970**2 and z-u == -1908
assert gcd(D,u*(z-u)) == gcd(D,2*M) == 1
assert a*a-M*b*b == D and (205**2-M)//4 == -1
assert a*a > M*b*b and a > 0
m = M//53
assert (a%m,(-a)%m,u%m) == (525,268,512)
rho = -a*pow(u*b,-1,D)%D
assert (rho*rho+1)%D == (24241-rho*12932)%D == 0
assert D == 24241**2+12932**2
print("wrong orientation",D,(a%m,(-a)%m),u%m)
