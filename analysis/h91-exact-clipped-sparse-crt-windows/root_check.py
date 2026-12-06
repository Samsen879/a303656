"""A second CRT reconstruction of the earliest point, and cyclic tests."""
from fractions import Fraction as F
from itertools import product
from math import prod
from runpy import run_path
def CRT(rows):
    M=prod(m for _,m in rows)
    return sum(a*(M//m)*pow(M//m,-1,m) for a,m in rows)%M,M
rows=[((88,197),(166,197)),((90,197),(164,197)),((1725,13*197),)]
hits=[]
for a,b,c in product((3043,3975),(3013,5656),(92,341)):
    for block in rows:
        for fourth in block:
            hits.append(CRT(((a,5039),(b,10079),(c,761),fourth)))
assert len(set(hits))==40 and min(hits)==(107671037103,7613996739277)
h=run_path('h91_first_joint_odd_veto.py')
assert tuple(h['v_unit'](hits_t,p)[0] for p in (10079,161263,1523,3547,13003,66587) for hits_t in (min(hits)[0],))==(1,1,1,0,1,0)
q=run_path('h91_six_row_clipped_windows.py')
words={(0,2,7):-3,(0,5,7):2,(0,6,7):5,(0,1,13):-2,(0,10,13):3}
for lo in range(27):
    for n in (1,7,12,13,14,89,91,92,157):
        v,mu,b=q['query'](q['grouped'](words),lo,lo+n-1,0)
        assert v==[sum(c for t in range(lo,lo+n) for (_,a,m),c in words.items() if t%m==a)]
        assert abs(v[0]-n*mu[0])<=b[0]
assert 105103641246+2560048912+7343266+3679==107671037103
assert 105103641030+2560049128+7343266+3679==107671037103
print('PASS: 40 independently joined parent cells, literal earliest four-hit, and 243 cyclic span controls')
