from pathlib import Path
from hashlib import sha256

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
    idx, = [i for i,(g,e) in enumerate(Q) if g%q == 0]
    g,e = Q[idx]
    assert e == 1 and g > q and gcd(q,g//q) == gcd(g,S0//g) == 1
    at[q] = idx
for i,q in enumerate(primes):
    for r in primes[:i]:
        if at[q] == at[r]:
            assert Q[at[q]][0] != q*r
assert [at[q] for q in primes] == [17,11,16,11,14,10,13,17]

def stock(q):
    i = at[q]
    factors = Q[:i]+Q[i+1:]
    return factors[:10],factors[10:]

def joined(q,ps,ls):
    mod = prod(ps)
    left,right = [menu(part,ps,ls) for part in stock(q)]
    assert len(left)*len(right) == 1572864
    inv = [pow(x,-1,mod) for x in left]
    tab = defaultdict(list)
    for j,x in enumerate(right):
        tab[x].append(j)
    gamma = embed([chi(q)*pow(q,2*l,p)%p for p,l in zip(ps,ls)],ps)
    shift = pow(gamma,-1,mod)
    for code,(a,L,Ws) in good.items():
        delta = 1 if L%128 == 68 else -1
        vals = [{delta*pow(w,l,p)%p for w in Ws[F.index(p)]}
                for p,l in zip(ps,ls)]
        keys = {embed(r,ps)*shift%mod for r in product(*vals)}
        hits = {(i,j) for t in keys for i,x in enumerate(inv)
                for j in tab.get(t*x%mod,())}
        yield code,a,L,len(keys),hits

for q in primes:
    result = list(joined(q,F[-2:],(17,19)))
    assert sum(n for *_,n,hits in result) == 76
    assert all(not hits for *_,hits in result)

def selected(L,f):
    delta = 1 if L%128 == 68 else -1
    t = S0//f
    for k in phase(f,int(delta*chi(f) == -1)):
        d,e = f*p3(k),t*p3(N-k)
        if 2*B < L+d*d+e*e <= 2*V:
            return d,k

q,p = 40801,F[-2]
parts = stock(q)
count,actual = 0,{}
for code,a,L,_,hits in joined(q,(p,),(17,)):
    count += len(hits)
    for i,j in hits:
        f = q*decode(parts[0],i)*decode(parts[1],j)
        hit = selected(L,f)
        if hit is None:
            continue
        d,k = hit
        if (L+pow(d,2,p)+pow(S//d,2,p))%p in (2,p-2):
            actual[code,i,j,k] = verify(a,d)
assert count == 1936 and len(actual) == 9
assert all(p in rows for _,rows,_,_ in actual.values())
assert sum(not bad for _,_,bad,_ in actual.values()) == 1

a,L,_ = good[43251087]
for i,j,k0,k1,lo0,lo1,old,new in (
    (995,555,924,914,923,914,1266452059,3763563099),
    (458,495,20652,20642,20652,20642,3503824731,4052198747),
):
    f = decode(parts[0],i)*decode(parts[1],j)
    assert 3**9 <= q < 3**10 and chi(q) == 1
    assert (f*p3(lo0))**2 <= S < (f*p3(lo0+1))**2
    assert (q*f*p3(lo1))**2 <= S < (q*f*p3(lo1+1))**2
    assert lo1 == lo0-9-int((q*f*p3(lo0-9))**2 > S)
    assert selected(L,f) == (f*p3(k0),k0)
    assert selected(L,q*f) == (q*f*p3(k1),k1)
    u0,u1 = verify(a,f*p3(k0)),actual[43251087,i,j,k1]
    assert (u0[0],u1[0]) == (old,new)
    print(i,j,lo0,lo1,u0,u1)
assert actual[43251087,995,555,914][2] == ()
assert actual[43251087,458,495,20642][2] == ((11,1),(11,5),(23,1))
print("Eight split sectors excluded; one-row controls verified.")
