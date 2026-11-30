from math import gcd
from hashlib import sha256

A,T = 3**540-3**113+7986363,5**10
C,rem = divmod(T**27-T**20+A,441*39929)
assert rem == 0 and C.bit_length() == 832 and C%128 == 65
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
S = 5**35
d = 1-S*S
assert gcd(C,2*S*d) == 1 and (d*T**20-A)%C == 0

def mul(z,w,D,n):
    a,b = z
    c,e = w
    return (a*c+D*b*e)%n,(a*e+b*c)%n

def power(z,k,D,n):
    r = (1,0)
    while k:
        if k&1:
            r = mul(r,z,D,n)
        z = mul(z,z,D,n)
        k //= 2
    return r

def bases(n):
    u = pow(S,-1,n)
    return [(d,(u,u)),(-d,(S%n,1))]

def chain(n,m):
    out = []
    for D,z in bases(n):
        w = power(z,m,D,n)
        row = []
        for _ in range(6):
            x,y = w
            assert (x*x-D*y*y)%n == 1
            row.append(w)
            w = mul(w,w,D,n)
        out.append(row)
    return out

m = (C-1)//64
assert m%2 and C == 64*m+1
assert [[gcd(C,x) for x,y in row]
        for row in chain(C,m)] == [[1]*6,[1]*6]

end = []
for D,z in bases(C):
    row = []
    for k in (C-1,C+1):
        x,y = power(z,k,D,C)
        assert (x*x-D*y*y)%C == 1
        row.append(gcd(C,y))
    end.append(row)
assert end == [[1,1],[1,1]]
print("literal: two trace chains empty; endpoint gcds",end)

a,b = chain(17,1)
assert a[1] == (0,1) and b[2] == (0,4)
n = 17*97
a,b = chain(n,(n-1)//16)
assert gcd(n,a[1][0],b[2][0]) == 17
r = a[1][1]*pow(b[2][1],-1,17)%17
assert r == 13 and (r*r+1)%17 == 0 and 17 == 1**2+4**2
print("mixed-depth control:",n,"split block",17,"root",r)
