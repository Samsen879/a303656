from math import gcd, isqrt

def B(Z, u, v):
    a,b = u
    c,d = v
    return (4*Z*Z+1)*a*c-3*Z*(a*d+b*c)+(25*Z*Z+5)*b*d

def Wof(Z):
    return 100*Z**4+36*Z*Z+5

def ceiling(Z):
    x = 12*Z*Z+2
    d = isqrt(x)
    return 10*Z*Z+3-d-(d*d < x)

def xgcd(a,b):
    u,v,s,t = 1,0,0,1
    while b:
        d,r = divmod(a,b)
        a,b = b,r
        u,s = s,u-d*s
        v,t = t,v-d*t
    return (a,u,v) if a > 0 else (-a,-u,-v)

def primitive(a,b,H):
    d = gcd(a,b)
    assert H % d == 0
    return a//d,b//d,H//d

def from_witness(Z,x,y):
    A,B0 = 10*Z*Z+1,4*Z
    W = Wof(Z)
    assert x*x+y*y == W
    H = W-A*x-B0*y
    b = x-A
    a = 2*(y-B0)+5*Z*b
    assert B(Z,(a,b),(a,b)) == H*H
    return primitive(a,b,H)

def descend(Z,P):
    a,b,H = P
    u = (a,b)
    assert Z > 0 and Z % 4 == 0 and gcd(a,b) == 1 and H % 2
    assert B(Z,u,u) == H*H
    _,x,y = xgcd(a,b)
    v = (-y,x)

    def vec(t):
        i,j = t
        return i*a+H*j*v[0],i*b+H*j*v[1]

    def dot(s,t):
        return B(Z,vec(s),vec(t))

    s,t = (1,0),(0,1)
    while True:
        if dot(t,t) < dot(s,s):
            s,t = t,s
        a0,c0 = dot(s,s),dot(s,t)
        if 2*abs(c0) <= a0:
            break
        k = (2*c0+a0)//(2*a0)
        t = t[0]-k*s[0],t[1]-k*s[1]

    gram = tuple(n//H for n in (dot(s,s),dot(t,t),dot(s,t)))
    A,B0,C = gram
    assert A*B0-C*C == Wof(Z)
    pairs = (s,t,(s[0]+t[0],s[1]+t[1]),(s[0]-t[0],s[1]-t[1]))

    def height(p):
        h,r = divmod(dot(p,p),H)
        assert r == 0
        return h//2 if h % 2 == 0 else h

    i,j = min(pairs,key=height)
    X,Y = j*v[0],j*v[1]
    q = B(Z,(X,Y),(X,Y))-i*i
    k = B(Z,u,(X,Y))+H*i
    out = (q*a-2*k*X,q*b-2*k*Y,q*H+2*k*i)
    assert out[2] == dot((i,j),(i,j))//H
    assert height((i,j)) <= ceiling(Z)
    a,b,H = primitive(*out)
    assert B(Z,(a,b),(a,b)) == H*H and H <= ceiling(Z)
    assert abs(a) <= 5*Z-2 and abs(b) <= 2*Z-1
    return (a,b,H),gram

for Z,x,y in ((4,159,-30),(60,8671,34942)):
    before = from_witness(Z,x,y)
    after,gram = descend(Z,before)
    assert isqrt(1+250*Z*Z)**2 != 1+250*Z*Z
    c,d = 2*x-y,x+2*y
    assert c*c+d*d == 500*Z**4+180*Z*Z+25
    print(Z,before,gram,after,ceiling(Z))
