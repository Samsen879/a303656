from hashlib import sha256
from math import comb, gcd, prod

def factval(n,p):
    v=0
    while n:
        n//=p
        v+=n
    return v

def fval(n,p):
    return factval(n//2,p)-2*factval(n//4,p)

def ratio(n,p):
    return fval(n,p)-fval(3*n,p)

def saturated(n,g):
    g=gcd(n,g)
    while (h:=gcd(n,g*g))!=g:
        g=h
    return g

controls = [
    (49,((7,2),),7,49),
    (65,((5,1),(13,1)),5,5),
    (161,((7,1),(23,1)),161,161),
    (5041,((71,2),),71,5041),
    (11857,((71,1),(167,1)),11857,11857),
]
for n,fac,raw,full in controls:
    assert n==prod(p**a for p,a in fac) and n%8==1
    k=n//4
    b=comb(2*k,k)
    assert gcd(n,b)==raw and saturated(n,b)==full
    for r in (1,2,3):
        m=n**r
        for p,a in fac:
            e=r*a
            q=m//p**e
            assert fval(m,p)-fval(q,p)==((e+1)//2 if p%4==3 else 0)
            assert ratio(m,p)-ratio(q,p)==(e%2 if p%4==3 else -e)
    print(n,raw,full)

assert 9385==13**2+96**2 and 273%49==28
for n,p,raw,tail in ((9385,5,2,3),(273,7,0,-1)):
    assert n%p==0 and n%(p*p)!=0
    assert (ratio(n,p),ratio(n//p,p))==(raw,tail)
    print("ratio",n,p,raw,tail,raw-tail)

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832 and C%8==1
assert gcd(C,2*3*5*7)==1
assert sha256(str(C).encode()).hexdigest()==(
    '1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2')
print("literal C verified, UNKNOWN")
