from hashlib import sha256
from math import comb, gcd

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out

def add(a, b):
    out = [0]*max(len(a),len(b))
    for f in (a,b):
        for i,x in enumerate(f):
            out[i] += x
    return out

def shift(f, c, step=1):
    return [step**i*sum(comb(j,i)*f[j]*c**(j-i)
                       for j in range(i,len(f)))
            for i in range(len(f))]

def square(a, p):
    return pow(a%p,(p-1)//2,p) == 1

t = 5**10
G = [3**540-3**113+7986363]+[0]*26+[1]
G[20] = -1
Gt = shift(G,t)
N,der = Gt[:2]
C,r = divmod(N,441*39929)
assert r == 0 and C.bit_length() == 832 and gcd(C,21) == 1
assert (N%27,N%343,der%3,der%7) == (9,98,1,5)

def first(lam,p):
    return square(der*(1+lam*lam),p)

assert [l for l in range(21) if first(l,3) and first(l,7)] == [3,9,12,18]
assert first(2,7) and not first(2,3)
assert first(0,3) and not first(0,7)

U = [501228532251972,7584175557,22030,73357241204652567645542560]
V = [1005558538971546,1956284379,2214,-258332181548692548]
W = [6212112102,316809549,79153767]
Z = [6849037377,354927825,161030268]
J = add(add(mul(U,U),mul(V,V)),[0]+add(mul(W,W),mul(Z,Z)))
assert J[-1] == 73357241204652568100409148**2
assert J[0] > 0 and gcd(J[0],C) == 1
assert sha256(",".join(map(str,J)).encode()).hexdigest() == (
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a"
)

for p in (3,7):
    assert U[0]%p**8 == V[0]%p**8 == 0
    assert square((U[0]//p**8)**2+(V[0]//p**8)**2,p)
    assert U[1]%p**5 == V[1]%p**5 == 0
    assert square(der*(U[2]**2+V[2]**2),p)
    assert square(J[-1],p)
    assert all(x%p**4 == 0 for f in (W,Z) for x in f)
    assert square((W[0]//p**4)**2+(Z[0]//p**4)**2,p)

    # Independent checks of every first-shell off-center disk.
    for u in range(1,p):
        F = mul(shift(J,p*u,p*p),shift(Gt,p*u,p*p))
        assert all(x%p**5 == 0 for x in F)
        assert all(x%p**6 == 0 for x in F[1:])
        assert square((F[0]//p**5)*pow(u,-1,p),p)

P = [485,168,1007,102,646,960,462,15,817,524,511,621,343,542,218,681,156]
Q = [935,516,479,258,306,636,202,543,89,1002,153,411,995,522,924,300,997]
D = [308,608,781,300,452,484,888,992,792,684,40,976,113,72,80,877,316]
left = add(add(mul(P,P),mul(Q,Q)),mul([-t,1],mul(D,D)))
right = mul(shift(J,-t),G)
assert len(left) == len(right) == 34
assert all((x-y)%2048 == 0 for x,y in zip(left,right))
assert tuple(sum((x&1)<<i for i,x in enumerate(f))
             for f in (D,P,Q)) == (36868,40325,73093)
print("joint classes: 3, 9, 12, 18 mod 21")
print("integer fixture: mod 2^11 passes; both off-center families pass; gcd(J(t),C)=1")
