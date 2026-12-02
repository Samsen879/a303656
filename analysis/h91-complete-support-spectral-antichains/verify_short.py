from math import gcd

p, eps = 8566145281, 2397345324
qs = (2,3,5,7,11,29,37)
assert p-1 == 20736*5*7*11*29*37
assert pow(19,p-1,p)==1 and all(pow(19,(p-1)//q,p)!=1 for q in qs)
N = 10368*37555
assert (eps-3)**2%p==10
assert pow(eps*eps,N,p)==1
assert all(pow(eps*eps,N//q,p)!=1 for q in qs if N%q==0)

def D(n,m):
    a,b=2,38
    for bit in bin(n)[2:]:
        z=(a*b-38)%m
        a,b=(z,(b*b-2)%m) if bit=="1" else ((a*a-2)%m,z)
    return a

m=p*p
assert gcd(m,D(N//6,m)-1)==p
assert all(gcd(p,D(N//6-1,p)-c)==1 for c in (-2,-1,0,1,2))
a,b=D(N//4+1,m),D(N//4-1,m)
assert gcd(m,a+b)==p and gcd(m,a-b)==1
