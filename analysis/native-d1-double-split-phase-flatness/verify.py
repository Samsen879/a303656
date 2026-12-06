from pathlib import Path
from hashlib import sha256
from itertools import combinations

raw = Path("wave242_opp.py").read_bytes()
assert sha256(raw).hexdigest() == (
    "6c1aba2f5f73423c35024e587f3571ee2b580cfc201c5c102655d0d74f73bdb4"
)
setup, rest = raw.decode().split("\ndef join(ps,ls):", 1)
exec(setup)
exec("def decode(part,address):" +
     rest.split("\ndef decode(part,address):", 1)[1].split("\np = F[-2]\n", 1)[0])

primes = (16417,40801,149873,205633,651169,1155169,1326817,2084833)
at = {}
for q in primes:
    assert all(q%d for d in range(2,isqrt(q)+1))
    i, = [i for i,(g,e) in enumerate(Q) if g%q == 0]
    g,e = Q[i]
    assert e == 1 and g > q and gcd(q,g//q) == gcd(g,S0//g) == 1
    at[q] = i

families = defaultdict(list)
for q,r in combinations(primes,2):
    if at[q] == at[r]:
        assert Q[at[q]][0] != q*r
        continue
    if at[q] > at[r]:
        q,r = r,q
    families[at[q],at[r]].append((q,r))
assert len(families) == 15 and sum(map(len,families.values())) == 26

@cache
def stock(indices):
    rest = [row for i,row in enumerate(Q) if i not in indices]
    return rest[:10],rest[10:]

ps, ls = F[-2:], (17,19)
mod = prod(ps)
base_keys = []
for _,L,Ws in good.values():
    delta = 1 if L%128 == 68 else -1
    vals = [{delta*pow(w,l,p)%p for w in Ws[F.index(p)]}
            for p,l in zip(ps,ls)]
    base_keys.append({embed(v,ps) for v in product(*vals)})

count = 0
for indices,pairs in families.items():
    left,right = [menu(part,ps,ls) for part in stock(indices)]
    assert len(left)*len(right) == 786432
    inv = [pow(v,-1,mod) for v in left]
    right = set(right)
    for q,r in pairs:
        for x in (q*r, q*(Q[indices[1]][0]//r)):
            gamma = embed([chi(x)*pow(x,2*l,p)%p for p,l in zip(ps,ls)],ps)
            shift = pow(gamma,-1,mod)
            for keys in base_keys:
                count += len(keys)
                assert all(t*shift*v%mod not in right for t in keys for v in inv)
assert count == 3952 and 52*len(good)*786432 == 572522496

assert 85*(2*V-2*A) < 314*S
for q,i in at.items():
    for x in (q,Q[i][0]//q):
        den = 1 if chi(x) == 1 else 3
        while 9*den <= x:
            den *= 9
        assert den <= x < 9*den
        assert 17*x < 45*den or 5*x > 17*den

def control(code,i,j,multipliers,ks):
    a,L,_ = good[code]
    hh = stock((11,14))
    m = decode(hh[0],i)*decode(hh[1],j)
    out = []
    for z,k in zip(multipliers,ks):
        f = z*m
        assert S0%f == 0 and 0 < k < N
        par = int((1 if L%128 == 68 else -1)*chi(f) == -1)
        assert k in phase(f,par)
        out.append(verify(a,f*p3(k)))
    return m,out

q,r = 40801,651169
_,out = control(43598763,1359,223,(q*r,),(21619,))
assert out == [(3137886747,(29,956353),(),
    "122c716f740e964907d72c7506b57cd9c9cf25abe398a1b354afbe30e77fb7f6")]

z = (1,q,r,q*r)
ks,js = (22258,22248,22246,22236),(22256,22248,22244,22234)
m,out4 = control(43251087,1417,234,z,ks)
L = good[43251087][1]
for x,j in zip(z,js):
    f = m*x
    assert (-1)**j == (1 if L%128 == 68 else -1)*chi(f)
    assert (f*p3(j))**2 <= S < (f*p3(j+2))**2

def mixed(v):
    return v[3]-v[2]-v[1]+v[0]

assert mixed(js) == -2 and mixed(ks) == 0
assert [u for u,_,_,_ in out4] == [1234101851,1234735963,1274980699,182577243]
assert [p for _,p,_,_ in out4] == [(53,),(29,),(),()]
assert [bad for _,_,bad,_ in out4] == [
    ((23,1),),((11,1),(11,5)),(),((11,1),(11,5))]
print("Double-sector keys:",count,"matches: 0")
print(out,out4)
