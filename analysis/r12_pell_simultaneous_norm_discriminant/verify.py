from math import gcd, isqrt, prod

def norm(z):
    return z[0]**2 + z[1]**2

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d, a*d+b*c

def conj(z):
    return z[0],-z[1]

def recover(t,E):
    if E <= 0 or E % 2 == 0:
        return None
    f = (1-5*E)//2
    K = E*(t+4)-f*f
    if K < 0 or isqrt(K)**2 != K:
        return None
    k = isqrt(K)
    r = k*pow(f,-1,E)%E
    a,b = (E,0),(r,-1)
    while b != (0,0):
        h = norm(b)
        q = tuple((2*c+h)//(2*h) for c in mul(a,conj(b)))
        c = mul(q,b)
        a,b = b,(a[0]-c[0],a[1]-c[1])
    assert norm(a)==E
    d = conj(a)
    v = mul((f,k),d)
    assert all(c%E==0 for c in v)
    x = tuple(c//E for c in v)
    y = tuple(c+5*j for c,j in zip(x,d))
    assert norm(x)==t+4 and norm(y)==t+9 and gcd(*d)==1
    return x,y

Z = 6
t = 500*Z**4+180*Z**2
assert recover(t,1) is None
print(t, recover(t,98881))

mods = (12,67,3559,479)
res = (1,-pow(5,-1,67),-pow(5,-1,3559),pow(5,-1,479))
M = prod(mods)
R = sum(a*(M//p)*pow(M//p,-1,p) for p,a in zip(mods,res))%M
assert (R,M,3*prod(mods[1:])) == (256670809,1370627844,342656961)
