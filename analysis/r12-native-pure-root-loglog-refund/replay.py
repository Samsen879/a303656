from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X, J, B = 2**18, 432, 220
Z = isqrt(isqrt(isqrt(X**5)))
s, t = 3**3+5**3, 3**3+5**7
ps = (7,19,31,67)
m, h = prod(ps), (t-s)//4

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

good = [p for p in range(7,Z+1,4) if prime(p) and gcd(p,J*h)==1]
assert set(ps+(11,23)) <= set(good)
g = {1:F(1)}
for p in good:
    for d,v in list(g.items()):
        if d*p<=Z:
            g[d*p] = v*F(2,p-2)
V = sum(g.values())
targets = list(range(B+J*((X-B)//J+1),2*X+1,J))
N = len(targets)

def lam(d, fs):
    if d>Z:
        return F(0)
    fac = prod(F(-p,p-2) for p in fs if d%p==0)
    return fac*sum(v for e,v in g.items() if e<=Z//d and gcd(e,d)==1)/V

def block(c):
    fs = ps+(() if c==1 else (c,))
    rows = list(product((0,1),repeat=len(fs)))
    ds = [prod(p for p,b in zip(fs,row) if b) for row in rows]
    pairs = [(d,e) for d in ds for e in ds
             if max(d,e)<=Z and lcm(d,e)==m*c]
    W = sum(lam(d,fs)*lam(e,fs) for d,e in pairs)
    hits = {}
    for row in rows:
        a,P = B,J
        for p,b in zip(fs,row):
            a += P*(((s,t)[b]-a)*pow(P,-1,p)%p)
            P *= p
        literal = [n for n in targets
                   if all((n-(s,t)[b])%p==0 for p,b in zip(fs,row))]
        assert len(literal)==(2*X-a)//P-(X-a)//P
        if literal:
            hits[row] = literal

    assert all(len(set(row[:4]))>1 for row in hits)
    pure_rows = 2*(1 if c==1 else 2)
    pure = -F(N*pure_rows,m*c)*W
    mixed = W*(sum(map(len,hits.values()))
               - F(N*(len(rows)-pure_rows),m*c))
    print(c,len(pairs),*(v*10**9//1 for v in (W,pure,mixed)),hits)
    return W,pure,mixed

W0,R0,S0 = block(1)
W1,R1,S1 = block(11)
W2,R2,S2 = block(23)
assert W0>0>W1 and R0<0<R1 and W0+W1>0
assert 23*m>Z**2 and W2==R2==S2==0
print("W11+W1",(W0+W1)*10**9//1)
print("combined",(R0+R1)*10**9//1,(R0+R1+S0+S1)*10**9//1)

