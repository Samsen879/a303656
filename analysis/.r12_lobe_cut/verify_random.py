from random import Random
from cut87 import join, oracle

rng = Random(87)
checked = cut = 0
for _ in range(1500):
    w = tuple(rng.randrange(7) for _ in range(rng.randrange(14)))
    A,B,*Q = ({None:set()} for _ in range(5))
    for i in range(len(w)):
        for R in (A,B,rng.choice(Q)):
            c = rng.randrange(4)
            if c:
                R.setdefault(c,set()).add(i)
    O = oracle(A,B,Q,w,True)
    for S in (None,((0,),(1,),(2,)),((0,1),(2,))):
        cap,fact,M = join(A,B,Q,w,S)
        assert cap==max(O.values())
        assert O==oracle(A,B,[dict(enumerate(T)) for T in M],w)
        cut += len(fact[4])
        checked += 1
assert (checked,cut)==(4500,3472)
print('seeded partitions',checked,'fixed-label solves',cut)
