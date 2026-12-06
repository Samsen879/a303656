from random import Random
from math import prod
from rank86 import check

rng = Random(8600)
runs = pruned = 0
for k in range(2500):
    w = tuple(rng.randrange(8) for _ in range(rng.randrange(12)))
    A,B,*Q = ({None:set()} for _ in range(5))
    for i in range(len(w)):
        for R in (A,B,rng.choice(Q)):
            c = rng.randrange(4)
            if c:
                R.setdefault(c,set()).add(i)
    cap,info,stat,_ = check(A,B,Q,w)
    assert stat[0]+stat[1]==prod(s[2] for s in info if s[0]=='rank')
    pruned += stat[1]
    runs += 1
assert pruned>0
print('seeded oracle controls',runs,'cutoff leaves',pruned)
