from hashlib import sha256
from math import gcd, isqrt

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out

def add(a, b):
    out = [0]*max(len(a), len(b))
    for f in (a, b):
        for i, x in enumerate(f):
            out[i] += x
    return out

def norm(a, b):
    return add(mul(a,a),mul(b,b))

def square_unit(x,p):
    return pow(x%p,(p-1)//2,p)==1

t = 5**10
A = 3**540-3**113+7986363
N = t**27-t**20+A
delta = 27*t**26-20*t**19
C,r = divmod(N,441*39929)
assert r==0 and C.bit_length()==832
assert gcd(C,441*39929)==1 and gcd(N,delta)==1
assert 39929==100**2+173**2 and gcd(100,173)==1

# Fixed auxiliary polynomials, in ascending powers of d=X-t.
U = [501228532251972,7584175557,22030,73357241204652567645542560]
V = [1005558538971546,1956284379,2214,-258332181548692548]
W = [6212112102,316809549,79153767]
Z = [6849037377,354927825,161030268]
J = add(norm(U,V),[0]+norm(W,Z))
assert sha256(",".join(map(str,J)).encode()).hexdigest()==(
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a"
)
K = isqrt(J[-1])
assert K*K==J[-1] and gcd(C,J[0]*K)==1
assert gcd(U[0],V[0])==2*21**8
assert gcd(U[3],V[3])==4*863

for p in (3,7):
    assert N%p**2==0 and square_unit(N//p**2,p)
    assert K%p and square_unit(delta*(U[2]**2+V[2]**2),p)
    assert U[0]%p**8==V[0]%p**8==0
    assert square_unit(J[0]//p**16,p)
    assert U[1]%p**5==V[1]%p**5==0
    assert all(x%p**4==0 for f in (W,Z) for x in f)
    assert square_unit((W[0]**2+Z[0]**2)//p**8,p)

p=863
assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
assert N%p and K%p==0 and K%p**2
assert (W[2]**2+Z[2]**2)%p

# Negative control: even constant valuation, nonsquare depth-one unit.
assert not square_unit(5,7)
assert (49+5*7+7**3)%49==35
print("same J; all 3/7 coefficient conditions; 863 closed; negative control")
