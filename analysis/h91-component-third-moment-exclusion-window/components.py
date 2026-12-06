from hashlib import sha256
from pathlib import Path
from runpy import run_path
path = Path("moments.py")
assert sha256(path.read_bytes()).hexdigest() == "69b52a47db68b093644636f8b7e8fd0b1e3000adc432a21dfaebbda054a97d17"
globals().update({k:v for k,v in run_path(str(path)).items() if not k.startswith("__")})
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import ceil, gcd

def digest(x):
    return sha256(repr(x).encode()).hexdigest()

assert H == 10**12
assert digest(roots_log) == (
    "24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a")
scope = {p:p*T for p,(T,_,_) in roots_log}

def add(A,B):
    D = Counter(A)
    D.update(B)
    return {r:c for r,c in D.items() if c}

def mul(A,B):
    D = defaultdict(int)
    for (a,m),c in A.items():
        for (b,n),d in B.items():
            r = join(a,m,b,n)
            if r is not None and count(*r):
                D[r] += c*d
    return {r:c for r,c in D.items() if c}

def obs(A):
    return sum(c*count(a,m) for (a,m),c in A.items())

left = set(rows)
components = []
while left:
    C = {min(left)}
    while True:
        D = C | {p for p in left
                 if any(gcd(scope[p],scope[q])>1 for q in C)}
        if D == C:
            break
        C = D
    left -= C
    keep = {(0,1):1}
    for p in sorted(C):
        keep = mul(keep,add({(0,1):1},{(a,m):-c for a,m,c in rows[p]}))
    U = add({(0,1):1},{r:-c for r,c in keep.items()})
    components.append((sorted(C),U))

assert digest([(C,sorted(U.items())) for C,U in components]) == (
    "b89395ad4881b092623ffd57f3f6491b3316b164d52c72493d1119daad8d68d3")
U = [u for _,u in components]
assert (len(U),sum(map(len,U)),max(map(len,U))) == (92,558,21)

@lru_cache(maxsize=50000)
def inverse(m,n):
    return pow(m,-1,n)

S1 = sum(map(obs,U))
S2 = S3 = pair_terms = 0
for i,j in combinations(range(len(U)),2):
    pair = mul(U[i],U[j])
    pair_terms += len(pair)
    S2 += obs(pair)
    tail = [(b,n,d) for u in U[j+1:] for (b,n),d in u.items()]
    for (a,m),c in pair.items():
        if m >= H:
            S3 += c*sum(d for b,n,d in tail if a%n == b)
        else:
            for b,n,d in tail:
                r = a+m*((b-a)*inverse(m,n)%n)
                if r < H:
                    S3 += c*d*(1+(H-1-r)//(m*n))

assert pair_terms == 59156
assert (S1,S2,S3) == (126540713949,7408503009,268463815)
bounds = ceil(S1-S2+F(3*S3,len(U))), S1-S2+S3
assert bounds == (119140965195,119400674755)
print(bounds)
