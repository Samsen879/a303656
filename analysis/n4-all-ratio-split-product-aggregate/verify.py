from math import gcd, isqrt
W,a,s,t = 695533608,644012603,449674,922066
assert W==8*3**3*7*11*19*31*71
assert all(p%4==3 for p in (3,7,11,19,31,71))
X=10**21
u,b,p,q,r=13803919,23,40433,22950799760689,79
v=b*p*q
N=t+r*v
def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))
assert all(map(prime,(u,b,p,q)))
assert (u%4,b%4,p%4,q%4)==(3,3,1,1)
assert b<p<u and p<q<u*u
assert (v,N)==(21343302794650581751,1686120920777396880395)
assert (N%W,(N-s)%u,(N-t)%v)==(a,0,0)
assert gcd(u*v,W)==gcd(u,v)==1 and X<N<=2*X
assert all(X**lo<m**1000<=X**hi for m,lo,hi in ((u,340,341),(v,920,921),(b,50,70)))
assert N-1-t<r*v<=N-t and not N-t<r*v<=N+1-t
print("Exact ordered split-prime physical control passes.")
