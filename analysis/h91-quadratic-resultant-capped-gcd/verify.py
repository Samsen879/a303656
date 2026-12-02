from math import gcd

G, B = (7969,2520), (39480499,12484830)

# Arithmetic with X^2 = s*X - t.
def mul(a,b,s,t,m=0):
    x,y = a
    z,w = b
    u,v = x*z-t*y*w, x*w+y*z+s*y*w
    return (u%m,v%m) if m else (u,v)

def power(a,e,s=0,t=-10,m=0):
    b = (1,0)
    while e:
        if e & 1:
            b = mul(b,a,s,t,m)
        e //= 2
        if e:
            a = mul(a,a,s,t,m)
    return b

def dickson(b):
    if b == 0:
        return (2,0),(0,1)
    u,v = dickson(b//2)
    x,y = mul(u,u,-356,49284)
    z,w = mul(u,v,-356,49284)
    a,c = mul(v,v,-356,49284)
    return ((z,w-1),(a-2,c)) if b & 1 else ((x-2,y),(z,w-1))

def certificate(p,H,j,n,z,b,k):
    E = n+H*z
    assert b > 0 and (b*E-k)%(H*p) == 0
    d = 31**(2*j*b)
    base = B if k >= 0 else (B[0],-B[1])
    trace = 2*mul(power(G,2*j*b),power(base,2*abs(k)),0,-10)[0]
    u,v = dickson(b)[0]
    u,v = d*u-trace,d*v
    K = u*u-356*u*v+49284*v*v
    assert K > 0 and K%31 != 0
    M = K*K

    m = p*M
    T = 2*power(B,H,m=m)[0]%m
    U = power((0,1),p,s=T,t=1,m=m)[1]
    assert U%p == 0
    c = gcd(M,U//p)

    t = 2*mul(power(G,2*j,m=c),power(B,2*E,m=c),0,-10,c)[0]
    d = pow(31,2*j,c)
    g = gcd(c,(t*t+356*t*d+49284*d*d)%c)
    return c,g,gcd(g,c//g)

def depth(x,q):
    v = 0
    while x%q == 0:
        x //= q
        v += 1
    return v

p,q,H = 7,223,14272
for n,z,k,want in ((84,1,588,(2,1,1)),
                    (84,0,588,(2,0,0)),
                    (14196,1,-532,(2,2,0))):
    assert tuple(depth(x,q) for x in certificate(p,H,1,n,z,7,k)) == want

S=157081129293072600000
j=136817663614266234600099+13*199*S*3976
assert 39*j>60_000_000_000_000_000_000_000_000_000 and 31**8>2**39
print('PASS: three shortened native-formula controls and literal height lower bound')
