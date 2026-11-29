from math import isqrt

rows = [(2,211,103,114),(4,19,9,4),(8,251,103,180),
        (9,11,1,5),(10,139,20,65),(20,131,13,21),(25,179,2,166)]

def mul(u,v,m):
    y,w = u
    Y,W = v
    return (y*Y+250*w*W)%m, (y*W+w*Y)%m

def power(u,k,m):
    a = (1,0)
    while k:
        if k%2:
            a = mul(a,u,m)
        u,k = mul(u,u,m),k//2
    return a

def conic(s,m):
    d = pow(1-250*s*s,-1,m)
    return (1+250*s*s)*d%m, 2*s*d%m

def T(u):
    z = 2*u[0]*u[1]
    return 500*z**4+180*z*z

for a,p,s,k in rows:
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert p%8 == 3 and pow(250,(p-1)//2,p) == p-1
    assert (T(conic(s,p*p))+a)%(p*p) == p*k != 0
assert (T(power(conic(87,121),2,121))+9)%121 == 55
p,beta = 4259,(39480499,2496966)
assert power(beta,1209556,p*p) == (1,0)
assert (2*T(power(beta,40,p*p))+73)%(p*p) == p*4017
print("PASS")

from verify_nine import power as inherited_power, R, M
for a,p,s,witness in rows:
    q=p*p
    rr=next(w for w in range(p) if (250*w*w+1)%p==0)
    r=next(rr+p*j for j in range(p) if (250*(rr+p*j)**2+1)%q==0)
    z=(0,r)
    assert power(z,4,q)==(1,0) and power(z,2,q)==(q-1,0)
    for j in range(4):
        assert (T(mul(power(z,j,q),conic(s,q),q))+a)%q==p*witness
assert (T(inherited_power(R+47*M,79**3))+9)%79**2==0
assert (T(inherited_power(R+47*M,79**3))+9)%79**3!=0
assert (T(inherited_power(R+47*M,83))+9)%83!=0
assert (T(inherited_power(R+47*M,11))+9)%11!=0
print("torsion for all seven primes and original finite controls")
