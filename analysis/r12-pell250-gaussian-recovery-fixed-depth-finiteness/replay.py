from math import isqrt
from hashlib import sha256

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def mul(z, w, d=-1):
    x, y = z
    u, v = w
    return x*u+d*y*v, x*v+y*u

def power(z, e, d, mod=None):
    def step(a, b):
        out = mul(a, b, d)
        return out if mod is None else tuple(v % mod for v in out)
    a = (1, 0)
    while e:
        if e & 1:
            a = step(a, z)
        z = step(z, z)
        e //= 2
    return a

def norm(z):
    return sum(t*t for t in z)

def conj(z):
    return z[0], -z[1]

def divide(z, w, rounded=False):
    n = norm(w)
    a, b = mul(z, conj(w))
    if rounded:
        return (2*a+n)//(2*n), (2*b+n)//(2*n)
    if a % n == b % n == 0:
        return a//n, b//n

def ggcd(z, w):
    while norm(w):
        a, b = mul(w, divide(z, w, rounded=True))
        z, w = w, (z[0]-a, z[1]-b)
    return z

def recover(q, a):
    T, N, B = 5*a, 2*q-1, 5*q*q*a-4
    E = (q-1)*T-1
    delta = N*T*T+(N-5)*T-1
    L = isqrt(delta)
    assert E*E + delta == 5*a*B
    if L*L != delta:
        return None, set()
    pi = (-1, 2)
    gamma, = [(E, l) for l in (L, -L) if divide((E, l), pi) is not None]
    total = divide(gamma, pi)
    pair = tuple(3*q*t for t in total)
    assert norm(pair) == 9*q*q*a*B
    g = ggcd((a, 0), gamma)
    assert norm(g) == a
    pairs = set()
    for u in ((1,0), (0,1), (-1,0), (0,-1)):
        gz = mul(u, g)
        z, w = conj(gz), conj(divide(total, gz))
        x, y = z
        if w == (q*x+(10-2*q)*y, (2*q-2)*x+(q+4)*y):
            assert norm(z) == a and norm(w) == B
            pairs.add((z,w))
    return pair, pairs

pair, pairs = recover(201, 97)
assert pair == (-9353133, -24568632)
assert ((-9,-4), (-241,-4420)) in pairs and len(pairs) == 2
print("q=201: exact matrix and scalar coordinates")

q, N, D, seed, eps = 161, 321, 25285, (1763,98), (215,12)
assert eps[0]**2-N*eps[1]**2 == 1
assert seed[0]**2-N*seed[1]**2 == D == (q+2)**2-4*N
assert power(eps,2140,N,200*N) == (1,0)
assert [((q+2)*1763+j*2*N*98)%D for j in (-1,1)] == [22173,21580]
for j in (0,1):
    H,L = mul(seed,power(eps,2140*j,N),N)
    T,r = divmod(H-(q-3),N)
    assert r == 0 and T % 200 == 5
    assert L == isqrt(H*H//N) and H*H-N*L*L == D
    pair,pairs = recover(q,T//5)
    assert pair is not None and not pairs
print("q=161: exact scalar coordinates, no prescribed matrix pair")

beta = (39480499,2496966)
def pell(e,n):
    return power(beta,e,250,n)

assert beta[0]**2-250*beta[1]**2 == 1
assert pell(2*R,120)[1]%6 == 0 and pell(2*M,120) == (1,0)
p,h,ell = 79,330,6449
q = p**h
assert all(ell % j for j in range(2,isqrt(ell)+1))
assert (2*q-1)%ell == 0 and pell(2*M,ell) == (1,0)
y,z = pell(2*R,ell)
a = ((1+30*(z*pow(3,-1,ell))**2)*pow(q,-2,ell))%ell
assert (y,z,a) == (1183,3675,6026)
assert pow((25*a+1)%ell,(ell-1)//2,ell) == ell-1
# T > 2^R/(60*q*q) > q > (2*q-1)/2.
assert R > 21*h+8

n = p*q*q
inv75 = pow(75,-1,n)
def A79(point):
    return (point[0]**2+74)*inv75 % n
def advance(point,step,digit):
    return tuple(x%n for x in mul(point,power(step,digit,250,n),250))

point,step = pell(2*R,n),pell(2*M,n)
assert A79(point)%p == 0 and tuple(x%p for x in step) == (1,0)
assert (A79(advance(point,step,1))-A79(point))%(p*p) == 13*p
k,place = 0,1
for depth in range(1,2*h+1):
    num,rem = divmod(A79(point),p*place)
    assert rem == 0
    target = 54 if depth == 2*h else 0
    digit = (target-num)*pow(13,-1,p)%p
    k += place*digit
    point = advance(point,step,digit)
    step = power(step,p,250,n)
    place *= p
assert A79(pell(2*(R+M*k),n)) == 54*q*q
assert sha256(str(k).encode()).hexdigest() == (
    "8c3f9d70e90d1402adb998c675c0b5f4499e7703a108357a99433d937e891768"
)

e,n = 1209556,4259**2
assert R%e == 40 and M%e == 0 and pell(e,n) == (1,0)
z = pell(80,n)[1]
assert (2*(500*z**4+180*z*z)+73)%n == 4259*4017
print("native h=330: adjacent interval valid, Delta nonsquare; e=73 valuation one")
