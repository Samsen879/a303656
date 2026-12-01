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

split = {}
for q in (16417,40801,149873,205633,651169,1155169,1326817,2084833):
    i, = [i for i,(g,e) in enumerate(Q) if g%q == 0]
    split.setdefault(i,q)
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

Lmin = good[43251087][1]
assert Lmin == min(L for _,L,_ in good.values())
H = 2*V-Lmin
assert H < 9*S
fac, lam = [], []
for x,e in stock:
    h = int(chi(x) == -1)
    while p3(h+2) <= x:
        h += 2
    assert p3(h) <= x < p3(h+2)
    s, = [-j for j in (h,h+2) if S*(x*x+p3(j)**2) <= H*x*p3(j)]
    fac.append((x,e,s))
    lam.append(Fraction(x,p3(-s))**e)

J = N-sum(e*s for x,e,s in fac)
assert J == 92376
low = prod(min(z,1) for z in lam)
high = prod(max(z,1) for z in lam)
v0,v1 = (p3(46181)*high)**2,(p3(46195)*low)**2
assert v0 < S < v1 and v0*v0+S*S > H*v0 and v1*v1+S*S > H*v1

parts = fac[:13],fac[13:]
P = F[-2:]
M = prod(P)

def tables(mod, quotient=False):
    ans = []
    for part in parts:
        aa = [1]
        for x,e,s in part:
            if quotient:
                w = embed([chi(x)*pow(x,2*l,p)%p
                           for l,p in zip((17,19),P)],P)
            else:
                w = pow(x,2,mod)*pow(9,s,mod)%mod
            aa = [z*pow(w,j,mod)%mod for j in range(e+1) for z in aa]
        ans.append(aa)
    assert tuple(map(len,ans)) == (12288,16384)
    return ans

def finder(AA,mod):
    left,right = AA
    inv = [pow(u,-1,mod) for u in left]
    tab = defaultdict(list)
    for j,v in enumerate(right):
        tab[v].append(j)
    return lambda keys: {(i,j) for t in keys for i,u in enumerate(inv)
                         for j in tab.get(t*u%mod,())}

AA = tables(M)
exact = finder(AA,M)
legacy = finder(tables(M,True),M)
keys,cells,old = 0,0,{}
for code,(a,L,Ws) in good.items():
    parity = int(L%128 == 4)
    delta = (-1)**parity
    W0,W1 = Ws[-2:]
    terms = [{delta*pow(w,l,p)%p for w in ss}
             for ss,l,p in zip((W0,W1),(17,19),P)]
    hits = legacy({embed(v,P) for v in product(*terms)})
    if hits:
        assert len(hits) == 2
        i,j = min(hits)
        assert (12287-i,16383-j) in hits
        z = AA[0][i]*AA[1][j]%M
        req = [k for k in range(parity,646,2)
               if all(z*pow(9,k,p)%p in w for p,w in zip(P,(W0,W1)))]
        old[code] = (i,j,req)
    for phi in range(46182,46189):
        if phi%2 != parity:
            continue
        cells += 1
        KK = {embed([w*pow(9,-phi,p)%p for w,p in zip(v,P)],P)
              for v in product(W0,W1)}
        keys += len(KK)
        assert not exact(KK)
assert (cells,keys) == (52,276)
assert old == {43251087:(1330,15911,[406]),14907330:(3412,15847,[395])}

def decode_phase(part,index):
    f,s = 1,0
    for x,e,k in part:
        index,j = divmod(index,e+1)
        f *= x**j
        s += j*k
    assert not index
    return f,s

a,L,Ws = good[43251087]
phi,p = 46186,P[0]
T = prod(t*t for t in F)*prod(I)
assert gcd(S,T) == 1
LL,RR = tables(T)
hits = finder(([v%p for v in LL],[v%p for v in RR]),p)(
    {w*pow(9,-phi,p)%p for w in Ws[-2]})
assert len(hits) == 861
factor = pow(9,phi,T)
profiles = {}
for i,j in hits:
    z = LL[i]*RR[j]%T*factor%T

    def read(m):
        w = z%m
        return (L+w+pow(S,2,m)*pow(w,-1,m))*pow(2,-1,m)%m

    rr = tuple(t for n,t in enumerate(F,1) if row(read(t*t),n,t))
    bad = tuple((t,n) for t in I for n,e in enumerate(E,1)
                if (pow(read(t),2,t)-pow(3,e,t))%t == 0)
    profiles[i,j] = rr,bad
assert all(p in rows for rows,_ in profiles.values())

for i,j,k0,tag,expected in (
    (410,9909,862,1134487387,((29,956353),())),
    (5909,8884,3370,348296795,((53,956353),((11,1),(11,5)))),
):
    f0,s0 = decode_phase(parts[0],i)
    f1,s1 = decode_phase(parts[1],j)
    k = phi+s0+s1
    assert k == k0 and 0 < k < N and profiles[i,j] == expected
    got = verify(a,f0*f1*p3(k))
    assert got[:3] == (tag,*expected)
    print(i,j,k,got)

print("Address classes:",cells,"joint keys:",keys,"hits: 0","legacy:",old)
