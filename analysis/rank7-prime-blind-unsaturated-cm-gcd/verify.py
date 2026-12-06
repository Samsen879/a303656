from hashlib import sha256
from math import comb, gcd, isqrt, prod

def Fval(n,p):
    a,b=n//2,n//4
    total=0
    while a:
        a,b=a//p,b//p
        total+=a-2*b
    return total

def observable(n):
    assert n%4==1 and n%3
    j=(n-1)//4
    k=(3*n-3)//4
    g0=gcd(n,comb(2*j,j))
    g=gcd(n,comb(2*k,k))
    return g0,g,n//gcd(n,g*g)

rows=[
    (49,((7,2),),(7,7,1)),
    (161,((7,1),(23,1)),(161,1,161)),
    (11857,((71,1),(167,1)),(11857,71,167)),
    (3953,((59,1),(67,1)),(3953,3953,1)),
    (5945,((5,1),(29,1),(41,1)),(5945,5945,1)),
]
for n,fac,want in rows:
    assert n%8==1 and n==prod(p**a for p,a in fac)
    assert all(p>1 and all(p%d for d in range(2,isqrt(p)+1))
               for p,a in fac)
    r=prod(p for p,a in fac
           if p%4==3 and a%2 and Fval(3*(n//p**a),p)==0)
    assert observable(n)==want and want[-1]==r
    print(n,*want)

assert 49==7**2 and 5945==4**2+77**2
assert 59<67 and 3*67<4*59
assert Fval(3*67,59)==Fval(3*59,67)==1

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832 and C%8==1 and C%3!=0
assert sha256(str(C).encode()).hexdigest()==(
    '1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2')
print("Literal C verified. Astronomical gcd not evaluated. C UNKNOWN.")

from collections import Counter
# Independent small exhaustive check against explicit norm construction.
limit=2400
sums={a*a+b*b for a in range(isqrt(limit)+1) for b in range(isqrt(limit)+1)}
checked=0
for n in range(1,limit+1,4):
    if not n%3: continue
    rem=n
    factors=Counter()
    for p in range(2,isqrt(n)+1):
        while rem%p==0:
            factors[p]+=1
            rem//=p
    if rem>1: factors[rem]+=1
    rr=observable(n)[-1]
    assert rr==prod(p for p,a in factors.items() if p%4==3 and a%2 and Fval(3*(n//p**a),p)==0)
    assert rr==1 or n not in sums
    checked+=1
print('exhaustive guarded controls:',checked)
