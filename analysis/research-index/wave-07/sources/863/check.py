from math import prod, gcd

def power(z, n, D):
    a,b = 1,0
    x,y = z
    while n:
        if n & 1:
            a,b = a*x+D*b*y, a*y+b*x
        x,y = x*x+D*y*y, 2*x*y
        n //= 2
    return a,b

x,y = power((9,4),3990,5)
c,z = 408*x+5*182*y, 408*y+182*x
a,rem = divmod(z,13)
assert rem == 0 and a%10 == 4
D = 5*(a*a+1)
assert c*c-D*13**2 == -1
c3,b3 = power((c,13),3,D)
assert b3 == 13*(4*D*13**2-3)
assert c3*c3-5*(a*b3)**2 == 5*b3*b3-1
assert gcd(b3//13,65) == 1

rows = [(64,2,0,16),(27,5,0,2),(103,26,55,0),
        (127,57,26,73),(131,35,119,0),(151,15,75,0)]
L = prod(m for m,_,_,_ in rows)
B = (a*a+1)%L
assert B == 201369819077
P = prod((103,127,131,151))
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2), C//2-16

for m,s,k,N in rows:
    e = 2 if m == 64 else 1
    R = e*m
    M = G*e*R
    H,h1,h2 = [(pow(3,i,M)+pow(5,j,M))%M
               for i,j in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    d,t = d//G,t//G
    p = 2*pow(5,nu,e*R)%(e*R)
    A = 1+s*s
    f = (d+k*t+k*(k-1)*A)%(e*R)
    assert f%e == 0
    q = f//e*pow(p//e,-1,R)%R
    if e == 2:
        assert (q-p)%2 == (t-A)%2 == 0
        V,Cs = (q-p)//2,(t-A)//2
    else:
        inv = pow(2,-1,m)
        V,Cs = (q-p)*inv,(t-A)*inv
    assert ((Cs-s*(p+V)+A*k)**2+V*V)%m == N
    assert pow(5,146496,m)*B%m == A%m

print(B, b3.bit_length(), gcd(b3//13,65), "six marks PASS")
# 201369819077 33264 1 six marks PASS
