from math import gcd, isqrt

def compare(n,A,B,H,v,w):
    x,y = v
    z,t = w
    def Q(x,y):
        return A*x*x + 2*B*x*y + H*y*y
    q = Q(x,y)
    assert A*H-B*B == n and gcd(A*q,n) == 1 and Q(z,t) == q
    h = A*x*z + B*(x*t+y*z) + H*y*t
    d = x*t-y*z
    assert q*q-h*h == n*d*d
    g = gcd(q+h,d)
    r = (q+h)//g if g else 0
    L,R = A*x+B*y,A*z+B*t
    plus,minus = gcd(n,L+R),gcd(n,L-R)
    assert plus == gcd(n,r) and plus*minus == n and gcd(plus,minus) == 1
    return r,plus,minus

assert 65 == 1**2+8**2
assert compare(65,1,0,65,(9,0),(-4,1)) == (5,5,13)
assert compare(161,17,3,10,(15,0),(-11,17)) == (7,7,23)
assert 161 % 49 == 14 and 7 % 4 == 3

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832 and C%8 == 1
z = 2370
N = C-z*z
a,b = N,pow(2,(N-1)//4,N)
assert (b*b+1)%N == 0
while b*b > N:
    a,b = b,a%b
x,y = b,isqrt(N-b*b)
assert x*x+y*y+z*z == C

a,b,r,s,u,v = x,y,1,0,0,1
while b:
    q,t = divmod(a,b)
    a,b,r,s,u,v = b,t,u,v,r-q*u,s-q*v
assert r*x+s*y == 1
v,w = (y,-x,0),(-z*r,-z*s,1)

def dot(v,w):
    return sum(a*b for a,b in zip(v,w))

while True:
    if dot(v,v) > dot(w,w):
        v,w = w,v
    A,B,H = dot(v,v),dot(v,w),dot(w,w)
    k = (2*B+A)//(2*A)
    if k == 0:
        break
    w = tuple(b-k*a for a,b in zip(v,w))
assert A*H-B*B == C and gcd(A,C) == 1
assert 0 < 2*abs(B) < A < H

for r,expected in ((1,(1,1,C)),(C,(C,C,1))):
    g = gcd(r*r-C,2*r,r*r+C)
    v = ((r*r+C)//g,0)
    w = ((r*r-C-2*r*B)//g,2*r*A//g)
    assert compare(C,A,B,H,v,w) == expected

print("controls: 5/13 and 7/23; literal: no unimodular equal-norm pair")
print("literal rotations: 1/C and C/1; C UNKNOWN")
