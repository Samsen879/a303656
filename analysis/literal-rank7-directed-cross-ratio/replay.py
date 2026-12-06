from itertools import combinations
from math import gcd, isqrt

def dot(v,w):
    return sum(x*y for x,y in zip(v,w))

def det(v,w,u):
    return sum(v[i]*(w[(i+1)%3]*u[(i+2)%3]
                     -w[(i+2)%3]*u[(i+1)%3]) for i in range(3))

def jacobi(a,n):
    a %= n
    s = 1
    while a:
        while a%2 == 0:
            a //= 2
            if n%8 in (3,5):
                s = -s
        if a%4 == n%4 == 3:
            s = -s
        a,n = n%a,a
    return s if n == 1 else 0

def chart(n,V):
    a,b,c,d = V
    assert all(dot(v,v) == n for v in V)
    assert all(gcd(dot(v,w),n) == 1 for v,w in combinations(V,2))
    D = dot(a,c)*dot(b,d)
    t = det(a,b,c)*dot(a,d)*pow(det(a,b,d)*dot(a,c),-1,n)%n
    assert (t*t*D-dot(a,d)*dot(b,c))%n == 0
    assert ((1-t)**2*D-dot(a,b)*dot(c,d))%n == 0
    return t

def ggcd(a,b):
    while b != (0,0):
        x,y = a
        u,v = b
        N = u*u+v*v
        q = (2*(x*u+y*v)+N)//(2*N)
        s = (2*(y*u-x*v)+N)//(2*N)
        a,b = b,(x-q*u+s*v,y-q*v-s*u)
    return a

V = [(2,5,6),(-6,-5,-2),(-6,-2,5),(-5,6,2)]
n,A,rho = 65,29,6
t = chart(n,V)
assert t == 22 and jacobi(t,n) == -1
assert (t*t-A)%n == (rho*rho+A)%n == 0
X = t-n*((t*t-A+n)//n)*pow(2*t,-1,n)
assert (X*X-A+n)%(n*n) == 0
r = rho*pow(t,-1,n)%n
assert sorted(map(abs,ggcd((n,0),(r,1)))) == [4,7]

V = [(1,4,12),(-12,-4,-1),(-12,-4,1),(-12,-1,-4)]
t = chart(161,V)
assert t == 12 and jacobi(t,161) == -1 and gcd(t*t-17,161) == 1
assert 161%49 == 14

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832 and C%8 == 1
z = 2370
N = C-z*z
a,b = N,pow(2,(N-1)//4,N)
assert (b*b+1)%N == 0
while b*b>N:
    a,b = b,a%b
x,y = b,isqrt(N-b*b)
v = (x,y,z)
assert dot(v,v) == C

a,b,r,s,u,w = x,y,1,0,0,1
while b:
    q,t = divmod(a,b)
    a,b,r,s,u,w = b,t,u,w,r-q*u,s-q*w
assert r*x+s*y == 1
a,b = (y,-x,0),(-z*r,-z*s,1)
while True:
    if dot(a,a)>dot(b,b):
        a,b = b,a
    A,B,H = dot(a,a),dot(a,b),dot(b,b)
    q = (2*B+A)//(2*A)
    if not q:
        break
    b = tuple(w-q*u for u,w in zip(a,b))
rho = (x*a[1]-y*a[0])*pow(z,-1,C)%C
assert A*H-B*B == C and (rho*rho+A)%C == 0
assert jacobi(rho,C) == -1

V = [v]
for e in (1,-1):
    normal = (1,-1,e)
    q,rem = divmod(dot(v,normal),3)
    assert rem == 0
    V.append(tuple(a-2*q*b for a,b in zip(v,normal)))
V.append((y,x,z))
t = chart(C,V)
six = (t,1-t,pow(t,-1,C),pow(1-t,-1,C),
       t*pow(t-1,-1,C)%C,(t-1)*pow(t,-1,C)%C)
assert [(jacobi(u,C),gcd(u*u-A,C)) for u in six] == [(-1,1)]*4+[(1,1)]*2
print("65: complete certificate; 161: v_7=1; literal: four sign passes, all gcds 1")
