from math import gcd, isqrt

def mul(a,b):
    x,y = a
    u,v = b
    return x*u+10*y*v, x*v+y*u

def power(n,b):
    a = (1,0)
    while n:
        if n & 1:
            a = mul(a,b)
        b = mul(b,b)
        n //= 2
    return a

u,v = power(12001,(4443,1405))
x,y = mul((u,v),(u,v))  # x + y sqrt(10) = beta**12001
assert y%5 == 0
Z = 2*x*(y//5)
assert Z%60 == 48
n = 15*2**((u.bit_length()-1)//100000)
H = 1000*n*n+200*n+1448
B = 10**4*9*H*H
assert (n,H) == (30,907448) and u >= B**1000

a,b = 6*(Z+n)+3,2*(Z+n)-7
D = a*a+b*b
assert gcd(a,b) == 1 and D%40 == 2 and D <= 100*Z*Z
coef = [(1,0),(0,0),(0,-(20*n+2)),(0,0),(H,0),
        (0,0),(0,20*n+2),(0,0),(1,0)]
acc = (0,0)
for c,d in reversed(coef):
    r,s = mul(acc,(x,y))
    acc = r+c,s+d
r,s = power(4,(x,y))
assert acc == (25*D*r,25*D*s)
F = D*(200*Z*Z+36+11*D)-16
assert isqrt(F)**2 != F
