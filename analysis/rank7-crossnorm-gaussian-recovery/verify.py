from math import gcd

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def bar(z):
    return z[0],-z[1]

def norm(z):
    return z[0]**2+z[1]**2

def divrem(z,w):
    a,b = mul(z,bar(w))
    N = norm(w)
    q = (2*a+N)//(2*N),(2*b+N)//(2*N)
    t = mul(q,w)
    return q,(z[0]-t[0],z[1]-t[1])

def ggcd(z,w):
    while w != (0,0):
        z,w = w,divrem(z,w)[1]
    return z

def recover(M,u,k,b,sign):
    assert gcd(M,2*u)==1 and (k-b)%2==0
    assert b*b==M*k*k+sign*4*u*k-4
    scale = 1 if k%2 else 2
    if scale==2:
        assert k%4==2 and b%4==0
    n,c = k//scale,2//scale
    d = M*n+sign*2*c*u
    w = sign*c,b//scale
    G = ggcd((n,0),w)
    H,r = divrem(w,G)
    assert r==(0,0) and norm(G)==n and norm(H)==d
    A = u*H[0]+M*G[0],u*H[1]-M*G[1]
    out,r = divrem(A,bar(H))
    assert r==(0,0) and norm(out)==M+u*u
    return out

assert recover(941,6,1,31,1)==(-4,31)
assert recover(53,6,2,16,1)==(-5,8)

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M = C-u*u
assert r==0 and M%24==5 and gcd(M,2*u)==1
i0 = pow(2,(M-1)//4,M)
assert i0*i0%M==M-1
q = lambda a: pow(a%M,(M-1)//4,M)
assert tuple(map(q,(5,4740,-4740,9480,-9480)))==(1,1,M-1,i0,M-i0)
assert u==2*3*5*79 and 948%3==0 and 948%8==4
print("odd/even recovery verified; literal classes: 1, 1, -1, i, -i")

