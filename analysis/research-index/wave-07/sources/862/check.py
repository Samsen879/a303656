from math import prod, lcm, isqrt

rows = [(64,2,0,16), (27,5,0,2), (103,26,55,0),
        (127,57,26,73), (131,35,119,0), (151,15,75,0)]
mods = [row[0] for row in rows]

def mul(z, w, m):
    a,b = z
    c,d = w
    return ((a*c + 5*b*d) % m, (a*d + b*c) % m)

def unit(e, m):
    z,w = (1,0),(9,4)
    while e:
        if e & 1:
            z = mul(z,w,m)
        w = mul(w,w,m)
        e //= 2
    return z

assert 408**2 - 5*182**2 == 5*13**2 - 1
assert unit(70,65) == (1,0)
assert 408**2 - 985*13**2 == -1
assert all(isqrt(985*y*y-1)**2 != 985*y*y-1 for y in range(1,13))
periods = [8,6,52,64,13,5]
for mod, period in zip(mods, periods):
    assert next(i for i in range(1,period+1)
                if unit(70*i,mod) == (1,0)) == period
assert lcm(*periods) == 12480

L = prod(mods)
a = mul((408,182),unit(70*57,L),L)[1] * pow(13,-1,L) % L
B = (a*a+1) % L
P = prod((103,127,131,151))
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2), C//2-16

out = []
for mod,s,k,nmark in rows:
    # Keep both the physical factor of two and the half-coordinate digit.
    e = 2 if mod == 64 else 1
    R = e*mod
    M = G*e*R
    H,h1,h2 = [(pow(3,c,M)+pow(5,d,M)) % M
               for c,d in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M, (h1-h2)%M
    assert d%G == t%G == 0
    d,t = d//G,t//G
    p = 2*pow(5,nu,e*R) % (e*R)
    A = 1+s*s
    D,rem = divmod((d+k*t+k*(k-1)*A) % (e*R),e)
    assert rem == 0
    q = D*pow(p//e,-1,R) % R
    if e == 2:
        assert (q-p)%2 == (t-A)%2 == 0
        V,Cs = (q-p)//2,(t-A)//2
    else:
        inv2 = pow(2,-1,mod)
        V,Cs = (q-p)*inv2,(t-A)*inv2
    assert ((Cs-s*(p+V)+A*k)**2+V*V) % mod == nmark
    assert A % mod == pow(5,146496,mod)*B % mod
    out.append(A % mod)

print(B, lcm(*periods), out)
# 201369819077 12480 [5, 26, 59, 75, 47, 75]
