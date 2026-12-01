from fractions import Fraction
from hashlib import sha256
from pathlib import Path

raw = Path("wave242_opp.py").read_bytes()
assert sha256(raw).hexdigest() == (
    "6c1aba2f5f73423c35024e587f3571ee2b580cfc201c5c102655d0d74f73bdb4"
)
setup, rest = raw.decode().split("\ndef join(ps,ls):", 1)
exec(setup)
exec("def decode(part,address):" +
     rest.split("\ndef decode(part,address):", 1)[1].split("\np = F[-2]\n", 1)[0])

splitters = (16417,40801,149873,205633,651169,1155169,1326817,2084833)
split = {}
for x in splitters:
    i, = [i for i,(g,e) in enumerate(Q) if g%x == 0]
    split.setdefault(i,x)

stock = []
for i,(g,e) in enumerate(Q):
    if i in split:
        q = split[i]
        assert e == 1 and gcd(q,g//q) == 1
        stock.extend(((q,1),(g//q,1)))
    else:
        stock.append((g,e))
assert len(stock) == 27 and prod(x**e for x,e in stock) == S0
assert all(gcd(x,y) == 1 for i,(x,_) in enumerate(stock) for y,_ in stock[:i])

a,L,_ = good[43251087]
assert L%128 == 68
H = 2*V-L

def lifts(x, L):
    h = int(chi(x) == -1)
    n = p3(h)
    while 9*n <= x:
        n *= 9
        h += 2
    assert n <= x < 9*n
    H = 2*V-L
    out = []
    for k,v in ((-h,n),(-h-2,9*n)):
        if S*(x*x+v*v) <= H*x*v:
            out.append((k,Fraction(x,v)))
    return out

assert 85*(2*V-2*A) < 314*S  # In particular R < 9.
steps = []
for x,e in stock:
    (s,lam), = lifts(x,L)
    steps.append((x,e,s,lam))
J = N-sum(e*s for _,e,s,_ in steps)
assert J == 92376

lower = prod(min(lam**e,1) for _,e,_,lam in steps)
upper = prod(max(lam**e,1) for _,e,_,lam in steps)
lo,hi = (p3(46181)*upper)**2,(p3(46195)*lower)**2
assert lo < S < hi
assert lo*lo+S*S > H*lo and hi*hi+S*S > H*hi

q,r = 16417,651169
x = q*r
assert [code for code,(_,Li,_) in good.items() if len(lifts(x,Li)) == 2] == [
    57573747,14435091,43598763,43605144,43302852,43251087,57572940]
assert [k for k,_ in lifts(x,L)] == [-20,-22]

def address(f,k):
    for x,e,s,_ in steps:
        n = 0
        while f%x == 0:
            f //= x
            n += 1
        assert n <= e
        k -= n*s
    assert f == 1
    return k

def physical(f):
    t = S0//f
    assert f*t == S0
    for k in phase(f,int(chi(f) == -1)):
        d,e = f*p3(k),t*p3(N-k)
        if 2*B < L+d*d+e*e <= 2*V:
            return k,verify(a,d)
    return None

pool = [item for i,item in enumerate(Q) if i not in (14,17)]
parts = pool[:10],pool[10:]

def control(i,j,ks,tags,profiles,addresses):
    m = decode(parts[0],i)*decode(parts[1],j)
    for z,k,tag,rows,t0 in zip((1,q,r,x),ks,tags,profiles,addresses):
        f = z*m
        got = physical(f)
        if k is None:
            assert got is None
            continue
        assert got[0] == k and got[1][:3] == (tag,rows,())
        assert address(f,k) == t0
        assert address(S0//f,N-k) == J-t0
        print(i,j,z,k,t0,got[1])

control(199,256,(4680,4672,4668,4660),
        (4054205019,3866806875,624595803,1988950875),
        ((),(),(),(73,)),(46186,)*4)
control(859,285,(1042,None,None,1020),
        (2275890523,None,None,1069621595),
        ((),None,None,()),(46188,None,None,46186))
