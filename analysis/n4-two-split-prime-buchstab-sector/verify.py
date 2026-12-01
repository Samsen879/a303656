from math import gcd, isqrt, prod

certs = {
    13804831: (3, {2:1, 3:5, 5:1, 13:1, 19:1, 23:1}),
    404121657171977: (3, {2:3, 50515207146497:1}),
    50515207146497: (3, {2:10, 49331256979:1}),
    49331256979: (2, {2:1, 3:1, 8221876163:1}),
    8221876163: (2, {2:1, 13669:1, 300749:1}),
}

def prime(n):
    if n not in certs:
        return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))
    a, factors = certs[n]
    return (prod(p**e for p,e in factors.items()) == n-1
            and all(prime(p) for p in factors)
            and pow(a,n-1,n) == 1
            and all(gcd(pow(a,(n-1)//p,n)-1,n) == 1 for p in factors))

W,a,s,t = 695533608,644012603,449674,922066
X,u,b,p,q,r = 10**21,13804831,23,2357,404121657171977,83
v, N = b*p*q, t+r*b*p*q
assert all(map(prime, (u,b,p,q)))
assert (u%4,b%4,p%4,q%4) == (3,3,1,1) and b < p < q
assert (N%W,(N-s)%u,(N-t)%v) == (a,0,0)
assert gcd(u*v,W) == gcd(u,v) == 1 and X < N <= 2*X
for n,lo,hi in ((u,340,341),(v,920,921),(b,50,70),(p,160,161)):
    assert X**lo < n**1000 <= X**hi
assert N-1-t < b*p*r*q <= N-t
assert not (N-t < b*p*r*q <= N+1-t)
