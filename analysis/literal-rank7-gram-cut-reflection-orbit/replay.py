from hashlib import sha256
from itertools import combinations, permutations
from math import gcd, isqrt

def dot(v,w):
    return sum(a*b for a,b in zip(v,w))

def det(v,w,u):
    return sum(v[i]*(w[(i+1)%3]*u[(i+2)%3]
                     -w[(i+2)%3]*u[(i+1)%3]) for i in range(3))

def val(U,z,e):
    j = 0
    while (U+2*e*z)%3 == (z-e*U)%3 == 0:
        U,z = (U+2*e*z)//3,(z-e*U)//3
        j += 1
    return j

def point(v,j,e):
    x,y,z = v
    L,U = x+y,x-y
    if e:
        U = -U
    s = 1 if j > 0 else -1
    for _ in range(abs(j)):
        a,b = U+4*s*z,z-2*s*U
        assert a%3 == b%3 == 0
        U,z = a//3,b//3
    assert (L+U)%2 == 0
    w = ((L+U)//2,(L-U)//2,z)
    assert dot(w,w) == dot(v,v)
    return w

def chart(n,V):
    a,b,c,d = V
    assert all(gcd(n,dot(x,y)) == 1 for x,y in combinations(V,2))
    t = det(a,b,c)*dot(a,d)*pow(det(a,b,d)*dot(a,c),-1,n)%n
    assert (t*t*dot(a,c)*dot(b,d)-dot(a,d)*dot(b,c))%n == 0
    return t

v = (2,5,6)
V = [point(v,*g) for g in ((-3,0),(-2,0),(-1,0),(-1,1))]
t = chart(65,V)
assert t == 17 and (t*t-29)%65 == 0
X = t-65*((t*t-29+65)//65)*pow(2*t,-1,65)
assert (X*X-29+65)%65**2 == 0
assert 6*pow(t,-1,65)%65 == 8 and 8**2+1 == 65

v = (1,4,12)
V = [point(v,j,e) for e,lo,hi in ((0,-1,2),(1,-2,1))
                    for j in range(lo,hi+1)]
assert (10,-5,6) in V and (-4,9,-8) in V
assert gcd(161,dot((10,-5,6),(-4,9,-8))) == 7
assert 161%49 == 14

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832 and gcd(C,3) == 1
z = 2370
N = C-z*z
a,b = N,pow(2,(N-1)//4,N)
assert (b*b+1)%N == 0
while b*b > N:
    a,b = b,a%b
x,y = b,isqrt(N-b*b)
v0 = (x,y,z)
assert dot(v0,v0) == C
assert (val(x-y,z,1),val(x-y,z,-1)) == (4,1)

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
assert A*H-B*B == C and gcd(A,C) == 1

I = [(j,0) for j in range(-4,2)] + [(j,1) for j in range(-1,5)]
P = {g:point(v0,*g) for g in I}
assert len(set(P.values())) == 12
assert all(gcd(C,dot(a,b)) == 1 for a,b in combinations(P.values(),2))

def canonical(S):
    # Left translate each possible anchor to the identity.
    return min(tuple(sorted(((-1 if e else 1)*(k-j),e^f)
                            for k,f in S)) for j,e in S)

classes = {}
for S in combinations(I,4):
    classes.setdefault(canonical(S),S)
assert len(classes) == 155

product = 1
for S in classes.values():
    a,b,c,d = map(P.get,S)
    F = (dot(a,b)*dot(c,d),dot(a,c)*dot(b,d),dot(a,d)*dot(b,c))
    for u,v in permutations(F,2):
        product = product*(u-A*v)%C
assert gcd(product,C) == 1
assert sha256(str(product).encode()).hexdigest() == (
    "c26eaab2d84b6862231580f2d108dce5b299c806595ee3e1215be170db3f4e44"
)
print("65: seed t=17; 161: odd inert divisor 7")
print("literal: 12 integral points, 155 classes, cut product gcd=1; C UNKNOWN")
