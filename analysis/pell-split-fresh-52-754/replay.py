from math import gcd, isqrt
I,T=(1,0,0,1),(4,3,5,4)
def check(ok):
    if not ok: raise ArithmeticError("certificate failed")
def mul(a,b,m):
    c=tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
    return tuple(x%m for x in c) if m else c
def power(k,m=0):
    a=T if k>=0 else (4,-3,-5,4)
    k,b=abs(k),I
    while k:
        if k&1: b=mul(b,a,m)
        a,k=mul(a,a,m),k//2
    return b
def orbit(j,m=0):
    a,b,c,d=power(j,m)
    return a+b,c+d
for s,c,a,b in ((34,10,1,3),(52,4,5,6),(754,10,19,15)):
    X,Y=3*(s-4),5*(s-32)
    check(gcd(X,Y)==c and X==c*b*b and Y==c*a*a)
    z=isqrt(15*(s-4)*(s-32))
    check(z*z==15*(s-4)*(s-32))
    for j in range(-100,101):
        u,v=orbit(j)
        check(orbit(-j-1)==(u,-v) and gcd(u,v)==1 and 5*u*u-3*v*v==2)
        check(2*(70*u*u+4-s)==c*(b*v-a*u)*(b*v+a*u))
j,D=347536890,89256597474000
check(power(j,30)==power(D,30)==I)
for s,p,w in ((2,47,13),(6,59,22),(10,251,191),(34,67,54),(52,11,10),(754,47,44)):
    check(p%4==3 and all(p%d for d in range(2,isqrt(p)+1)))
    m=p*p
    u,_=orbit(j,m)
    check(power(D,m)==I and 0<w<p and (70*u*u+4-s)%m==p*w)
print("603 split/reflect controls and six exact valuation-one witnesses: PASS")
