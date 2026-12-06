from hashlib import sha256
from pathlib import Path
from runpy import run_path
path=Path("components.py")
assert sha256(path.read_bytes()).hexdigest()=="7b108656d4e88a1e5e6aa019fe6cd0df460a8617b50cddf96ddc904d3c74c1a2"
globals().update({k:v for k,v in run_path(str(path)).items() if not k.startswith("__")})
from functools import lru_cache
from itertools import combinations
from math import comb

assert H == 10**12
assert digest(roots_log) == (
    "24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a")
assert digest([(C,sorted(U.items())) for C,U in components]) == (
    "b89395ad4881b092623ffd57f3f6491b3316b164d52c72493d1119daad8d68d3")

U = [u for _,u in components]
root = {p:(T,set(S)) for p,(T,S,_) in roots_log}
tests = [[(*root[p],rows[p]) for p in C] for C,_ in components]
tail = [[(a,m,c) for D in U[i:] for (a,m),c in D.items()]
        for i in range(len(U)+1)]

@lru_cache(maxsize=100000)
def hit(x,i):
    return sum(any(x%T in S and sum(c for a,m,c in row if x%m==a)
                   for T,S,row in C) for C in tests[i:])

@lru_cache(maxsize=100000)
def inv(m,n):
    return pow(m,-1,n)

S4 = 0
for i,j in combinations(range(len(U)),2):
    if j+2 >= len(U):
        continue
    for (a,m),c in mul(U[i],U[j]).items():
        if count(a,m) == 1:
            S4 += c*comb(hit(a,j+1),2)
            continue
        for k in range(j+1,len(U)-1):
            for (b,n),d in U[k].items():
                r = a+m*((b-a)*inv(m,n)%n)
                if r >= H:
                    continue
                q = m*n
                if r+q >= H:
                    S4 += c*d*hit(r,k+1)
                    continue
                for s,t,e in tail[k+1]:
                    if t >= H:
                        S4 += c*d*e*(s%q == r)
                    else:
                        y = r+q*((s-r)*(inv(m,t)*inv(n,t)%t)%t)
                        if y < H:
                            S4 += c*d*e*(1+(H-1-y)//(q*t))
assert S4 == 6797767
print("signed S4", S4)
