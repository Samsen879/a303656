from pathlib import Path
from runpy import run_path
globals().update({k:v for k,v in run_path(str(Path(__file__).with_name("base_controls.py"))).items() if not k.startswith("__")})
from math import gcd, isqrt, prod

a, b = g*Q, 13*H*E
mods = (11,23,37,61)
allowed = {}
for p, count in zip(mods, (4,8,12,12)):
    roots = {t: [] for t in range(p)}
    for x in range(p):
        roots[x*x % p].append(x)
    assert a*b % p
    values = set()
    for t in range(p):
        if all(roots[x % p] for x in (t,t+4*a*b,C-t,C+52*A-t)):
            values.update((y-x)*pow(2*b,-1,p)%p
                          for x in roots[t] for y in roots[(t+4*a*b)%p])
    direct = set()
    for u in range(1,p):
        T = (a*pow(u,-1,p)-b*u)%p
        if roots[(C-T*T)%p] and roots[(C+52*A-T*T)%p]:
            direct.add(u)
    assert values == direct and len(values) == count
    allowed[p] = values

D, L, U = 279072, 616035366399731492266849, 629284043240904691815553
classes, step = [131329], D
for p in mods:
    inv = pow(step,-1,p)
    classes = [r+step*((s-r)*inv%p) for r in classes for s in allowed[p]]
    step *= p
assert (step,len(classes)) == (159355972512,4608)
assert sum((U-L-(r-L)%step)//step+1 for r in classes) == 383103952250862

step0 = D*11*23*61
for low, length, cap in [(296728557121,11,8),(isqrt(L-1)+1,4,4)]:
    assert (U-L)//(low*step0)+1 == length
    assert max(sum((r+j*s)%37 in allowed[37] for j in range(length))
               for r in range(37) for s in range(1,37)) == cap

primes = [p for p in range(5,182)
          if p != 17 and all(p%d for d in range(2,isqrt(p)+1))]
bad = {p for p in primes if any(leg(x,p) != 1 for x in delta)}
assert bad == {11,23,29,31,37,43,53,59,61,73,97,103,107,109,
               127,137,139,157,163,167,173,179,181}
x = [i for i in range(1,182) if i%17]
y = [i for i in range(1,485) if i%17]
assert sum(any(gcd(c,d)%p == 0 for p in bad) for c in x for d in y) == 1194
assert sum(all(c%p for p in bad) for c in x) == 106
print("PASS: four exact trace masks, literal endpoint partner bounds, and 1194 multiplier exclusions")
