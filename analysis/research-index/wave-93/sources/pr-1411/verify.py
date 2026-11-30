from math import gcd, isqrt

def bil(Z, a, b, c, d):
    return ((4*Z*Z+1)*a*c - 3*Z*(a*d+b*c)
            + (25*Z*Z+5)*b*d)

def Q(Z, p):
    return bil(Z, *p, *p)

def bezout(a, b):
    x,y,u,v = 1,0,0,1
    while b:
        q,r = divmod(a,b)
        a,b = b,r
        x,u = u,x-q*u
        y,v = v,y-q*v
    return (a,x,y) if a > 0 else (-a,-x,-y)

def primitive(a,b,H):
    d = gcd(a,b)
    assert d and H % d == 0
    return a//d,b//d,H//d

def start(Z,x,y):
    A,B = 10*Z*Z+1,4*Z
    W = A*A+B*B+4
    assert x*x+y*y == W
    H = W-A*x-B*y
    b = x-A
    a = 2*(y-B)+5*Z*b
    assert H > 0 and Q(Z,(a,b)) == H*H
    return primitive(a,b,H)

def descend(Z,P):
    a,b,H = P
    W = 100*Z**4+36*Z*Z+5
    assert gcd(a,b) == 1 and Q(Z,(a,b)) == H*H
    if H*H <= W:
        return P

    _,x,y = bezout(a,b)
    c,d = -y,x
    assert a*d-b*c == 1

    def vec(s):
        i,j = s
        return i*a+H*j*c,i*b+H*j*d

    def dot(s,t):
        return bil(Z,*vec(s),*vec(t))

    def shortest(u,v):
        while True:
            if dot(v,v) < dot(u,u):
                u,v = v,u
            n,b = dot(u,u),dot(u,v)
            if 2*abs(b) <= n:
                return u
            k = (2*b+n)//(2*n)
            v = v[0]-k*u[0],v[1]-k*u[1]

    def weight(s):
        i,j = s
        return 2 if (Q(Z,(j*c,j*d))-i*i) % 2 == 0 else 1

    u = shortest((1,0),(0,1))
    v = shortest((2,0),(Q(Z,(c,d)) % 2,1))
    i,j = min((u,v), key=lambda s: dot(s,s)*(2//weight(s)))
    s,t,h = j*c,j*d,-i
    q = Q(Z,(s,t))-h*h
    k = bil(Z,a,b,s,t)-H*h
    out = q*a-2*k*s,q*b-2*k*t,q*H-2*k*h
    w = weight((i,j))
    assert out[2]*H == dot((i,j),(i,j))
    assert out[2] > 0 and out[2] % w == 0 and (out[2]//w)**2 <= W
    out = primitive(*out)
    assert Q(Z,out[:2]) == out[2]**2
    return out

for Z,x,y,hmin in ((4,159,-30,51),(60,8671,34942,15241)):
    before = start(Z,x,y)
    after = descend(Z,before)
    W = x*x+y*y
    hs = []
    for a in range(1-5*Z,5*Z):
        for b in range(1-2*Z,2*Z):
            if gcd(a,b) == 1:
                n = Q(Z,(a,b))
                h = isqrt(n)
                if n <= W and h*h == n:
                    hs.append(h)
    assert after[2] == min(hs) == hmin
    assert isqrt(1+250*Z*Z)**2 != 1+250*Z*Z
    print(Z,before,after)
