from itertools import product

def norm(g):
    return g[0]**2 + g[1]**2

def packet(x,u,v,Y,z,w):
    h1,h2 = u*u+z*z, v*v+w*w
    S,r = h1+h2, h2-h1
    q,p = 2*S-v*v, 2*S+v*v
    return ((Y*q+v*r, x*p),
            (4*x*v*Y-x*q, Y*q+v*r+4*x*x*v),
            (4*x*v*Y+x*q, Y*q+v*r-4*x*x*v))

# 两个恒等式的差在每个变量中次数至多六。
for x,u,v,Y,z,w in product(range(7), repeat=6):
    f0,f1,f2 = packet(x,u,v,Y,z,w)
    H,R = Y*Y+x*x, 16*x*x*v*v
    assert norm(f1)-norm(f0) == R*(H-u*u-z*z)
    assert norm(f2)-norm(f0) == R*(H-v*v-w*w)

C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*(127*103*131*151+1)//2
N,a,b = C//2,U//2,(U+W)//2
assert 4 <= a < b < K//4 and K+U < C
assert (C-K)//2-2*a >= 4 and 3**4 > 16

def coords(m):
    return (pow(3,N,m), pow(3,(K+U)//2,m), pow(3,K//2,m),
            pow(5,N,m), pow(5,a,m), pow(5,b,m))

x,u,v,Y,z,w = coords(3)
assert x == v == 0 and norm(packet(x,u,v,Y,z,w)[0])%3 == 1
x,u,v,Y,z,w = coords(5)
assert Y == z == w == 0 and 16*x*x*v*v%5 != 0
print("PASS full identity, native height, mod-5 and mod-3 vetoes")
