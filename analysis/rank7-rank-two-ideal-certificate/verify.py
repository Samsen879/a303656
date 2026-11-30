from math import gcd
from hashlib import sha256

A,T = 3**540-3**113+7986363, 5**10
G = lambda z: z**27-z**20+A
n = G(T)
C,rem = divmod(n,441*39929)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
assert gcd(n,27*T**26-20*T**19) == 1

q,Q = 17,289
assert gcd(q,n*A*(27**27*A**7-7**7*20**20)) == 1
assert [r for r in range(q) if G(r)%q == 0] == [5,16]
i,i2 = 4,38
assert i2%q == i and (i2*i2+1)%Q == 0
K = sum(1<<j for j in (0,7,14,17,24))
masks = (108673009,112475864,125335408,129400409)

def data(r):
    rr, = (r+q*j for j in range(q) if G(r+q*j)%Q == 0)
    h = [(pow(r,26-j,q)-(pow(r,19-j,q) if j<=19 else 0))%q
         for j in range(27)]
    fac = pow((27*r**26-20*r**19)%q,-1,q)
    e = [fac*x%q for x in h]
    assert all(e)
    ell = [pow(rr,j,Q) for j in range(27)]
    return rr,e,ell+[i2*x%Q for x in ell]

def min_row(e,ell,a,parity=None):
    res = [a*v%q for v in e]+[i*a*v%q for v in e]
    off = sum(x*y for x,y in zip(res,ell))
    assert off%q == 0
    need = (-off//q)%q
    dp = {0:(0,())}
    for j,(b,s) in enumerate(zip(res,ell)):
        row = []
        for k in range(q):
            x,m = b+q*k,Q
            if parity is not None:
                x += Q*((x-parity[j])%2)
                m *= 2
            if 2*x > m:
                x -= m
            row.append((k*s%q,x))
        nxt = {}
        for st,(cost,path) in dp.items():
            for h,x in row:
                v,c = (st+h)%q,cost+x*x
                if v not in nxt or c<nxt[v][0]:
                    nxt[v] = c,path+(x,)
        dp = nxt
    cost,vec = dp[need]
    assert sum(x*y for x,y in zip(vec,ell))%Q == 0
    assert [x%q for x in vec] == res
    if parity is not None:
        assert tuple(x%2 for x in vec) == parity
    return cost

for r,want in [
    (5,(39,1360,[3893,4301,3893,4301])),
    (16,(118,969,[4505,4709,4505,4709])),
]:
    rr,e,ell = data(r)

    # Pivot lift in the integer kernel of ell.
    v = e+[i*x%q for x in e]
    pivot = next(j for j in range(1,54) if v[j])
    inv = pow(v[pivot],-1,q)
    b = [0]+[v[j]*inv%q for j in range(1,54)]
    b[0] = -sum(b[j]*ell[j] for j in range(1,54))
    assert b[pivot] == 1
    assert sum(x*y for x,y in zip(b,ell)) == 0
    assert [x%q for x in b] == [x*inv%q for x in v]

    plain = min(min_row(e,ell,a) for a in range(1,q))
    vals = []
    for m in masks:
        parity = tuple(z>>j&1 for z in (m,m^K) for j in range(27))
        vals.append(min(min_row(e,ell,a,parity) for a in range(1,q)))
    assert (rr,plain,vals) == want
    print(r,rr,plain,vals)
