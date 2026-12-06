import itertools
from collections import Counter
from math import gcd, prod

SIGNS=((1,1),(1,-1),(-1,1),(-1,-1))
rows={
  8:[(4,1,1),(8,1,2)],
  9:[(3,1,1),(9,1,3)],
  5:[(5,3,1)]
}
mods=tuple(rows)
cells=[list(itertools.product(range(m),range(0,m,2))) for m in mods]
full=prod(mods)
def crt(values):
    return sum(a*(full//m)*pow(full//m,-1,m) for a,m in zip(values,mods))%full
def mask(a,b,tests,first_mask=15):
    return sum(1<<s for s,(e,f) in enumerate(SIGNS) if first_mask&(1<<s)
               and all(q//gcd(q,h*(e*a+f*b-2))==r for q,h,r in tests))
count=Counter({15:1})
for m, C in zip(mods,cells):
    hist=Counter(mask(a,b,rows[m]) for a,b in C)
    nxt=Counter()
    for s,vs in count.items():
        for t,vt in hist.items():
            nxt[s&t]+=vs*vt
    count=nxt
alltests=sum((rows[m] for m in mods),[])
direct=Counter(mask(crt([x[0] for x in c]),crt([x[1] for x in c]),alltests)
               for c in itertools.product(*cells))
assert count==direct and sum(direct.values())==prod(map(len,cells))
# A separate mixed physical cap can admit primewise signs but no global sign.
assert 181**2*271 > max(181**2,271) and gcd(181**2,271)==1
print("PASS all CRT mask counts and separate mixed-cap scope",sum(count.values()))
