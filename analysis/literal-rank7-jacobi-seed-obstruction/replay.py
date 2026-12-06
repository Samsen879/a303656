from math import gcd, isqrt

def jacobi(a,n):
    a %= n
    s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3,5):
                s = -s
        if a % 4 == n % 4 == 3:
            s = -s
        a,n = n % a,a
    return s if n == 1 else 0

def ggcd(a,b):
    while b != (0,0):
        x,y = a
        u,v = b
        N = u*u+v*v
        q = (2*(x*u+y*v)+N)//(2*N)
        s = (2*(y*u-x*v)+N)//(2*N)
        a,b = b,(x-q*u+s*v,y-q*v-s*u)
    return a

def block(n,A,rho,t):
    assert n % 8 == 1 and (rho*rho+A) % n == 0
    assert jacobi(rho,n) == -1 and jacobi(t,n) == 1
    d = gcd(n,t*t-A)
    if d == 1:
        return 1,(1,0)
    r = rho*pow(t,-1,d) % d
    while True:
        e = gcd(n,d*d)
        if e == d:
            break
        r = (r-(r*r+1)*pow(2*r,-1,e)) % e
        d = e
    assert 1 < d < n and gcd(d,n//d) == 1 and (r*r+1) % d == 0
    xy = ggcd((d,0),(r,1))
    assert sum(x*x for x in xy) == d
    return d,xy

n,A,rho = 242537,17,186226
assert 436**2+229**2 == n
assert block(n,A,rho,81) == (409,(-20,-3))
r = -436*pow(229,-1,n) % n
t = rho*pow(r,-1,n) % n
assert (t*t-A) % n == 0 and jacobi(t,n) == -1
h = (t*t-A+n)//n
X = t-n*h*pow(2*t,-1,n)
assert (X*X-A+n) % (n*n) == 0

assert 161 == 7*23 and 161 % 49 == 14 and 7 % 4 == 3
assert (12*12+17) % 161 == 0 and jacobi(12,161) == -1
assert pow(17,3,7) == 6

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832 and C % 8 == 1
assert isqrt(C)**2 != C

z = 2370
N = C-z*z
a,b = N,pow(2,(N-1)//4,N)
assert (b*b+1) % N == 0
while b*b > N:
    a,b = b,a % b
x,y = b,isqrt(N-b*b)
assert x*x+y*y+z*z == C and gcd(z,C) == 1

def dot(v,w):
    return sum(a*b for a,b in zip(v,w))

a,b,r,s,u,v = x,y,1,0,0,1
while b:
    q,t = divmod(a,b)
    a,b,r,s,u,v = b,t,u,v,r-q*u,s-q*v
assert r*x+s*y == 1
a,b = (y,-x,0),(-z*r,-z*s,1)
while True:
    if dot(a,a) > dot(b,b):
        a,b = b,a
    A,B,H = dot(a,a),dot(a,b),dot(b,b)
    q = (2*B+A)//(2*A)
    if not q:
        break
    b = tuple(w-q*u for u,w in zip(a,b))
rho = (x*a[1]-y*a[0])*pow(z,-1,C) % C
assert A*H-B*B == C and (rho*rho+A) % C == 0
assert jacobi(rho,C) == -1
assert all(jacobi(t,C) == 1 for t in (A,B,H,x,z,2,5,7,13))
for t in (B*pow(H,-1,C)%C,x*pow(z,-1,C)%C):
    assert block(C,A,rho,t) == (1,(1,0))

print("positive block 409; negative v_7=1")
print("literal Jacobi(rho,C)=-1; both native gcds=1; C UNKNOWN")
