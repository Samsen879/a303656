from math import gcd, isqrt

def ggcd(a,b):
    while b != (0,0):
        x,y = a
        u,v = b
        N = u*u+v*v
        q = (2*(x*u+y*v)+N)//(2*N)
        s = (2*(y*u-x*v)+N)//(2*N)
        a,b = b,(x-q*u+s*v,y-q*v-s*u)
    return a

def recover(n,A,rho,P):
    assert n%2 == 1 and gcd(A,n) == 1 and (rho*rho+A)%n == 0
    a,b,c = P
    g = gcd(n,a,b,c)
    d = isqrt(g)
    if d*d != g or (c-A*a)%n:
        return None
    M = n//g
    if M == 1:
        return d,0
    a,b,c = a//g,b//g,c//g
    h = gcd(M,a*c-b*b)
    D = h
    while D != M:
        E = gcd(M,D*D)
        if E == D:
            return None
        D = E
    assert gcd(a*b,M) == 1
    r = rho*a*pow(b,-1,h)%h
    assert (r*r+1)%h == 0
    while h != M:
        E = gcd(M,h*h)
        r = (r-(r*r+1)*pow(2*r,-1,E))%E
        h = E
    x,y = ggcd((M,0),(r,1))
    assert x*x+y*y == M
    return d*x,d*y

assert recover(29057,17,27302,(49,3381,233289)) == (-161,56)
assert 161**2+56**2 == 29057 == 49*593
assert pow(17,3,7) == 6

P = (49,0,637)
assert gcd(343,*P) == 49 and P[2] == 13*P[0]
assert (P[0]*P[2])%7**4 == 0 and (P[0]*P[2])%7**5 != 0
assert recover(343,13,141,P) is None
assert 343 == 7**3 and 7%4 == 3

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832 and isqrt(C)**2 != C
z = 2370
N = C-z*z
a,b = N,pow(2,(N-1)//4,N)
assert (b*b+1)%N == 0
while b*b > N:
    a,b = b,a%b
x,y = b,isqrt(N-b*b)
assert x*x+y*y+z*z == C

def dot(v,w):
    return sum(a*b for a,b in zip(v,w))

def det(v,w,u):
    return sum(v[i]*(w[(i+1)%3]*u[(i+2)%3]
                     -w[(i+2)%3]*u[(i+1)%3]) for i in range(3))

a,b,r,s,u,v = x,y,1,0,0,1
while b:
    q,t = divmod(a,b)
    a,b,r,s,u,v = b,t,u,v,r-q*u,s-q*v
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

v0 = (x,y,z)
V = [v0]
for e in (1,-1):
    normal = (1,-1,e)
    q,rem = divmod(dot(v0,normal),3)
    assert rem == 0
    V.append(tuple(a-2*q*b for a,b in zip(v0,normal)))
V.append((y,x,z))
a,b,c,d = V
assert all(dot(v,v) == C for v in V)
t = det(a,b,c)*dot(a,d)*pow(det(a,b,d)*dot(a,c),-1,C)%C
assert gcd(C,t*t-A) == 1
assert recover(C,A,rho,(C,C*t,C*t*t)) is None

print("29057: recovered (-161,56); 343: false at low precision")
print("literal: entire scaled chart excluded; C UNKNOWN")
