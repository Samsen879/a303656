from hashlib import sha256
from itertools import product
from math import gcd, prod
from pathlib import Path
from struct import pack
from sys import argv

path = Path(argv[1])
prefix, marker, _ = path.read_text().partition("\nmods = (32,13,73,53)\n")
assert marker
old = {}
exec(compile(prefix, str(path), "exec"), old)
for name in "F E A B G L H R e X Y packets exact read".split():
    globals()[name] = old[name]

P, Q = F[-2:]
M = P*Q
assert (len(X), len(Y)) == (196608, 262144)
assert all(A%p == 0 and A%(p*p) for p in (P,Q))
assert all(gcd(x,M) == 1 for x in X+Y)
for p in (P,Q):
    j = F.index(p)+1
    assert all((pow(3,h,p)==1) == bool((i&j).bit_count()%2)
               for i,h in enumerate(E,1))

Y = sorted(Y)
xp, yp = [x%M for x in X], [y%M for y in Y]
right = set(yp)
assert len(right) == len(Y)
inv = [pow(x,-1,M) for x in xp]
stock = prod(v**t for v,t in packets)

# In each pair the signs of 26U are ordered (-26,+26).
roots = {P: ((445424,510929),(305889,650464)),
         Q: ((65227,5236306),(2631673,2669860))}
for p in (P,Q):
    assert all(p%d for d in range(2,1+__import__("math").isqrt(p)))
    for s,pair in zip((-26,26),roots[p]):
        assert len(set(pair)) == 2 and all(0<h<p for h in pair)
        assert all(h*h%p == (s-R)%p for h in pair)

def menu(K,T,p):
    if K%p:
        assert T%p == 0
        v = pow(13*K,-1,p)
        return sorted(h*v%p for pair in roots[p] for h in pair)
    assert T%p
    return sorted(T*pow(h,-1,p)%p for pair in roots[p] for h in pair)

def digest(seq):
    return sha256(b"".join(pack("<Q",z) for z in seq)).hexdigest()

assert digest(xp) == "15d63e3563254b665dba9e0267452f9b658b16ee6f54f54b53334e1d67dc7a83"
assert digest(yp) == "0294b66b3cf4d394c78c173ad3235ade288065e4ff362403555e3fecf97fe466"
targets_all = []
size = 0
pinv = pow(P,-1,Q)
for bits in product((0,1),repeat=3):
    i,j,k = bits
    K = exact(G,Q**(1-j))*P**i*73**k
    T = exact(A,K)
    assert T%stock == 0 and K%3 and (K&-K) == 8
    assert all((K%p==0)==bool(v) and stock%p
               for p,v in zip((P,Q,73),bits))
    targets = sorted(a+P*((b-a)*pinv%Q)
                     for a,b in product(menu(K,T,P),menu(K,T,Q)))
    assert len(set(targets)) == 16
    hits = sum(z*v%M in right for v in inv for z in targets)
    assert hits == 0
    targets_all.extend(targets)
    size += len(X)*len(Y)
    print(bits, len(targets), hits, digest(targets))
assert size == 412316860416
assert digest(targets_all) == "01cb131d2fe06ba5332586c1ec870e7804ddd32d35d050d0e64923666ded0fee"

controls = (
 (145700,99817,1212777243,5702,P,576885518541,5265059858311,14187,
  "0a65506b68beeb6d9555a839178374e8fd9e621d5280c6ecfdc27160fd60237e"),
 (149464,124131,1512115227,13607,Q,253257657399,16445026670953,13873,
  "7af278e202954491a6799736a36ec6f533222387733b8b90b5e820fc988b1fea"),
)
for ix,iy,tag,tr,p,uP,uQ,h,sha in controls:
    a = (G//Q)*X[ix]*Y[iy]
    b = exact(A,a)
    assert L<=a<=H and b%13==8*e%13
    U,ok,bad = read(a)
    assert (U%2**32,U%13**4,ok,bad) == (tag,tr,(p,),())
    assert (U%P**2,U%Q**2) == (uP,uQ)
    assert U*U%(Q if p==P else P) != 1
    assert 10000*(25+U*U)//(25+B*B) == h
    assert sha256(format(U,"x").encode()).hexdigest() == sha
print("joint base exclusion and both literal controls verified")
