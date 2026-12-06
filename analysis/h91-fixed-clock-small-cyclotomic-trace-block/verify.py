from math import gcd, isqrt, lcm

p,q,ell,h = 199,6367,1523,761
S = 157081129293072600000
D,M = p*p*q*q*S,h*ell*ell
j = 136817663614266234600099+13*p*S*3976
n = 10995679050515117110960+150*p*S*3976+D*336788
G,B = (7969,2520),(39480499,12484830)

def mul(a,b,m=0):
    x,y = a
    u,v = b
    z,w = x*u+10*y*v,x*v+y*u
    return (z%m,w%m) if m else (z,w)

def pw(a,k,m=0):
    w = (1,0)
    while k:
        if k&1: w=mul(w,a,m)
        k//=2
        if k: a=mul(a,a,m)
    return w

def T(n0,m):
    a,y = mul(pw(G,j,m),pw(B,n0,m),m)
    x = a*a%m
    d = (x-10*y*y)%m
    return (x*(x+88*d)+3036*d*d)%m  # 625*V

assert G[0]**2-10*G[1]**2==31**2 and B[0]**2-10*B[1]**2==1
assert S==2**6*3**2*5**5*7*11*37*41**2*3797*4799
assert all(all(r%i for i in range(2,isqrt(r)+1)) for r in (3797,4799))
assert pw(B,2*D,4799)==(134,3852)
assert T(n,3)%3 and T(n,11)%11
for r,v in ((p,190),(q,4648),(ell,1487)):
    m = r**3
    assert pw(B,D*M,m)==(1,0)
    assert T(n,m)==625*pow(31,4*j,m)*v*r*r%m

C = gcd(D,lcm(1,2,3,4,5,6,8,10,12)*n)
assert gcd(D,n)==80 and C==4800 and n%C==3760
Y = pw(B,C)[1]
g = gcd(Y,T(n%C,Y))
assert Y.bit_length()==125924 and g==125
print('Small-trace clock index, exact prime-factor controls, bits and gcd:', C,Y.bit_length(),g)
