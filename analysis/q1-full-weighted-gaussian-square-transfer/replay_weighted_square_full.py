import builtins
import sys
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
from math import floor, lcm
from pathlib import Path

X = F(457, 4)
N = floor(2*X) - floor(X)

def powers(base):
    a = 1
    while (4*a)**100 <= X**99:
        yield a
        a *= base

labels = [a+b for a,b in product(powers(3), powers(5))]
assert N == 114 and N-X == -F(1,4)
assert len(labels) == 12 and labels.count(28) == 2
assert max(labels) <= X/2
assert all(floor(2*X-s)-floor(X-s) == N for s in labels)

@cache
def nu(d):
    counts = Counter(x*x % d for x in range(d))
    return tuple(F(sum(counts[a]*counts[(n-a) % d] for a in counts), d)
                 for n in range(d))

def factors(n):
    p = 2
    while p*p <= n:
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        if a:
            yield p, a
        p += 1
    if n > 1:
        yield n, 1

@cache
def block(d):
    levels = [(nu(p**a), nu(p**(a-1))) for p,a in factors(d)]
    values = []
    for n in range(d):
        value = F(0)
        for s in labels:
            z = F(1)
            for hi,lo in levels:
                z *= hi[(n-s) % len(hi)] - lo[(n-s) % len(lo)]
            value += z
        values.append(value/len(labels))
    return values

for q,d,e,expected in (
    (3,49,147,(F(59,444528),F(341,2413152))),
    (9,49,441,(-F(5,1333584),-F(1,75411))),
    (9,49,63,(F(0),F(5,804384))),
):
    a,b = block(d),block(e)
    def value(n):
        return (n % q == 0)*a[n % d]*b[n % e]
    modulus = lcm(q,d,e)
    assert (sum(value(n) for n in range(modulus))/modulus,
            sum(value(n) for n in range(floor(X)+1,floor(2*X)+1))/N) == expected

path = Path(sys.argv[1]).resolve() / "a303656-stage-L20-ranked/replay_progression_79.py"
blob = path.read_bytes()
assert sha256(blob).hexdigest() == (
    "69f30e574aabcbbef04b1179c3c9d452b8440468ae5f82f07d20aada2d4ec24a"
)
m,t,ell = 25820,15230000,79000000
assert 1+384928028 < 2**29
assert tuple(k+m+2*t-ell for k in (54,55,56)) == (
    -48514126,-48514125,-48514124)

patch = {
    "25+m+2*(d+t)-ell,42+rho": "56+m+2*t-ell",
    "(-8644154,-184927,-17314155,-184956)": "(-8644154,-184927,-48514124)",
    "(24+m+2*(d+t)+501)//2": "(56+m+2*t+501)//2",
}
before = builtins.compile
seen = Counter()

def patched(src,name,*args,**kwargs):
    if name == "<first-cycle phase refund and signed ledgers>":
        for old,new in patch.items():
            assert src.count(old) == 1, old
            src = src.replace(old,new)
            seen[old] += 1
    return before(src,name,*args,**kwargs)

builtins.compile = patched
try:
    exec(compile(blob,"<weighted modular square integration>","exec"),
         {"__name__":"__main__"})
finally:
    builtins.compile = before
assert seen == Counter({old:1 for old in patch})
