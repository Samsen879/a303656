from math import gcd,isqrt
P=[p for p in range(3,1500,4) if all(p%d for d in range(2,isqrt(p)+1))]
def cost(p,m):
    e=0
    while m%p==0:
        e+=1; m//=p
    return p**(2*(e//2)+1)
def local(u,m):
    sq={x*x%m for x in range(m)}
    return any((u-a)%m in sq for a in sq)
def menu(u,m):
    assert local(u,m)
    a=sorted((cost(p,m),p) for p in P)[:4]
    assert a[-1][0]<1500
    return [{p,q} for i,(x,p) in enumerate(a) for y,q in a[i+1:] if x*y<=u]
def disjoint(a,b):
    return any(not (x&y) for x in a for y in b)
n=223
u,v=n-3**0-5**1,n-3**0-5**2
assert (u,v,gcd(u,v))==(217,197,1)
assert disjoint(menu(u,9),menu(v,9))
a,b=menu(u,1089),menu(v,9)
assert a and b and all(7 in p for p in a+b)
assert 197==1**2+14**2 and 217==7*31
n=231
u,v=n-3**4-5**0,n-3**0-5**0
assert (u,v,gcd(u,v))==(149,229,1)
pr={7:2,11:1,19:1,23:0}
m=[min(sum(pr[p] for p in a) for a in menu(z,9)) for z in (u,v)]
assert m==[3,2] and sum(m)>sum(pr.values())
assert 149==7**2+10**2 and 229==2**2+15**2
print('PASS')
