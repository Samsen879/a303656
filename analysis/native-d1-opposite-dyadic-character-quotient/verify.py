from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

def pinned(name, digest):
    data = Path(__file__).resolve().with_name(name).read_bytes()
    assert sha256(data).hexdigest() == digest
    return data.decode()

src = pinned("five.py",
    "ff992f0f31527a463d5a54c302dadb8c058e197bf9f0bf71442cf49a2bdc7563")
exec(src.split("\nfor fixture in (", 1)[0])
src = pinned("six.py",
    "5025cd8048e52cbb49533010c15b0a5651a8829d650445c90248e631afc30801")
exec("@cache\ndef tonelli" +
     src.split("@cache\ndef tonelli", 1)[1].split("\ndef project", 1)[0])

N = 22610
A0, S0 = A//C, S//C
V = isqrt(2*B*B+25)
ar, sr = isqrt(A), isqrt(S)
assert A0%3 and S0%3 and A%32 == 16 and S%128 == 25
assert all(S%p for p in F)
assert all(4*(2*V-2*q) < 17*p for p,q in ((A,S),(S,A)))
assert prod(q**val(A0,q) for q in atoms) == A0

idx = (17,*range(27,70),71,72,73,74)
back = 2*prod(atoms[i] for i in idx)
move = [(i,q,val(A0,q)) for i,q in enumerate(atoms)
        if 1 <= i <= 16 and gcd(q,prod(F)) == 1]
G = prod(q**e for i,q,e in move)
assert gcd(G,back) == 1 and A0%(back*G) == 0
assert prod(e+1 for i,q,e in move) == 12288

def targets(L,p):
    S2 = pow(S,2,p)
    out = set()
    for sig in (2,-2):
        c = (sig-L)%p
        for r in roots(c*c-4*S2,p):
            w = (c+r)*pow(2,-1,p)%p
            if pow(w,(p-1)//2,p) == 1:
                out.add(w)
    return out

orders = (3,5,7,11,13,17,19)
assert all(pow(9,l,p) == p-1 and pow(9,2,p) != 1
           for p,l in zip(F,orders))
good, pick = {}, Counter()
tail = A//back
for js in product(*(range(e+1) for i,q,e in move)):
    m = prod(q**j for (_,q,_),j in zip(move,js))
    a = back*m
    if not ar//2 < a <= 2*ar+2:
        continue
    pick["window"] += 1
    if a%16 not in (2,14):
        continue
    pick["head"] += 1
    Ws = []
    for p in F:
        b0 = tail*pow(m,-1,p)%p
        w = targets((pow(a,2,p)+b0*b0)%p,p)
        if not w:
            break
        Ws.append(w)
        pick[p] += 1
    else:
        L = a*a+(A//a)**2
        if L+2*S <= 2*V:
            code = sum(j*3**i for (i,_,_),j in zip(move,js))
            good[code] = (a,L,Ws)
assert [pick[p] for p in F] == [99,76,51,40,32,21,17]
assert (pick["window"],pick["head"],len(good)) == (384,186,14)

Q = right[0]
assert right[1] == 1 and len(Q) == 21
assert prod(q**e for q,e in Q) == S0
parts = (Q[:11],Q[11:])

def chi(x):
    return 1 if x%8 in (1,7) else -1

for f in range(1,128,2):
    assert (f*f+pow(S*pow(f,-1,128),2,128))%128 == (
        114 if chi(f) == 1 else 50)

def embed(vs,ps):
    if len(ps) == 1:
        return vs[0]
    x,y = vs
    p,q = ps
    return x+p*((y-x)*pow(p,-1,q)%q)

def menu(part,ps,ls):
    m = prod(ps)
    out = [1]
    for q,e in part:
        z = embed([chi(q)*pow(q,2*l,p)%p for p,l in zip(ps,ls)],ps)
        out = [v*pow(z,k,m)%m for k in range(e+1) for v in out]
    return out

def join(ps,ls):
    m = prod(ps)
    x,y = [menu(part,ps,ls) for part in parts]
    assert (len(x),len(y)) == (3072,1024)
    left = [pow(v,-1,m) for v in x]
    right_map = defaultdict(list)
    for j,v in enumerate(y):
        right_map[v].append(j)
    indices = [F.index(p) for p in ps]
    for code,(a,L,Ws) in good.items():
        assert L%128 in (4,68)
        delta = 1 if L%128 == 68 else -1
        goals = [{delta*pow(w,l,p)%p for w in Ws[i]}
                 for i,p,l in zip(indices,ps,ls)]
        keys = {embed(v,ps) for v in product(*goals)}
        matches = {(i,j) for t in keys for i,g in enumerate(left)
                   for j in right_map.get(t*g%m,())}
        yield code,a,L,delta,len(keys),matches

both = list(join(F[-2:],orders[-2:]))
assert sum(n for _,_,_,_,n,_ in both) == 76
assert all(not matches for *_,matches in both)

def decode(part,address):
    f = 1
    for q,e in part:
        address,k = divmod(address,e+1)
        f *= q**k
    assert not address
    return f

@cache
def p3(k):
    return 3**k

def phase(f,par):
    limit = sr//f
    lo,hi = -1,N+1
    while hi-lo > 1:
        k = (lo+hi)//2
        if p3(k) <= limit:
            lo = k
        else:
            hi = k
    return [k for k in (lo,lo+1) if 0 < k < N and k%2 == par]

def verify(a,d):
    b,e = A//a,S//d
    assert a*b == A and d*e == S and (a-b)%2 == (d-e)%2 == 0
    x,y = (b-a)//2,(e-d)//2
    U = B+2*(x*x+y*y)
    assert 2*U == a*a+b*b+d*d+e*e and B < U <= V
    assert (U%64,U%3) == (27,2)
    assert sum(t*t for t in twice_mul(x,y,x+a,y+d)) == U*U-B*B
    assert sum(t*t for t in twice_mul(x+a,y,x,y+d)) == U*U-C*C
    rows = tuple(p for j,p in enumerate(F,1) if row(U,j,p))
    bad = tuple((p,j) for p in I for j,e in enumerate(E,1)
                if (U*U-pow(3,e,p))%p == 0)
    return U%2**32,rows,bad,sha256(format(U,"x").encode()).hexdigest()

p = F[-2]
raw_count, actual = 0, {}
for code,a,L,delta,_,matches in join((p,),(17,)):
    raw_count += len(matches)
    for i,j in matches:
        f = decode(parts[0],i)*decode(parts[1],j)
        t = S0//f
        for k in phase(f,int(delta*chi(f) == -1)):
            residue = (L+pow(f,2,p)*pow(9,k,p)+pow(t,2,p)*pow(9,N-k,p))%p
            if residue not in (2,p-2):
                continue
            d,e = f*p3(k),t*p3(N-k)
            if d <= e and 2*B < L+d*d+e*e <= 2*V:
                actual[code,i,j,k] = verify(a,d)
assert raw_count == 4920 and len(actual) == 12
assert all(p in rows for _,rows,_,_ in actual.values())
assert sum(not bad for _,_,bad,_ in actual.values()) == 1
assert actual[43251087,451,544,2266] == (
    4051297883,(956353,),(),
    "a59d3f0144f282a6c42cb4af075fdc76f548c6ce8f29a0a6758aa6e906ca1dd8")
assert actual[43251087,739,548,1450] == (
    109384795,(73,53,956353),((11,1),(11,5)),
    "dad31f8f5e00e27255081ababe3c07c4add8a473e4052cab728d9770eed0a2f7")
print(pick,len(good),raw_count,len(actual))
