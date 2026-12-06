from math import gcd, isqrt, prod

certs={
 13804831:(3,[2,3,3,3,3,3,5,13,19,23]),
 1617918611592243881:(3,[2,2,2,5,19042571,2124081107]),
 917008366169828021:(2,[2,2,5,11,11,41,269,36241,948029])
}
def prime(n):
    if n not in certs:
        return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
    g,fs=certs[n]
    return prod(fs)==n-1 and all(map(prime,set(fs))) and pow(g,n-1,n)==1 and all(gcd(pow(g,(n-1)//p,n)-1,n)==1 for p in set(fs))

W,a,s,t=695533608,644012603,449674,922066
X,u=10**21,13804831
assert prime(u) and u%4==3
assert gcd(a-s,W)==gcd(a-t,W)==gcd(a-s,t-s)==1
for b,r,q,N,w in (
 (13,53,1617918611592243881,1114745923387056956075,-1),
 (23,67,917008366169828021,1413109892267705902427,1)
):
    v=b*q
    assert prime(b) and prime(q)
    assert (b%4,q%4)==((-w)%4,1)
    assert b>5 and b<q and gcd(u*v,W)==gcd(u,v)==1
    assert N==t+r*v and N%W==a and (N-s)%u==0 and X<N<=2*X
    assert all(X**lo<m**1000<=X**hi for m,lo,hi in ((u,340,341),(v,920,921),(b,50,70)))
    assert (N-1-t)<r*v<=N-t and not (N-t<r*v<=N+1-t)
print("Both literal controls pass.")
