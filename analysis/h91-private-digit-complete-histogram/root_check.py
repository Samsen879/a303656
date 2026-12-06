"""Independent complete-period histograms for small private-digit cases."""
from math import lcm
from runpy import run_path
s=run_path('h91_private_digits_hit_histogram.py')
g=run_path('h91_finite_crt_tree.py')
for rows in [
    [[(1,0,1),(-1,0,8),(1,0,16)],[(1,0,1),(-1,1,2)],[(1,0,1),(-1,1,3),(1,4,9)]],
    [[(1,0,1),(-1,0,3),(1,0,9)],[(1,0,1),(-1,1,3)],[(1,0,1),(-1,2,3),(1,2,15)]]]:
    M,shared,private,projected,_=s['private_projection'](rows,g['powers'])
    assert M==lcm(*(m for row in rows for _,_,m in row))
    found=[0]*(len(rows)+1)
    for x in range(M):
        y=[sum(c for c,a,m in row if x%m==a%m) for row in rows]
        assert all(v in (0,1) for v in y)
        found[len(rows)-sum(y)]+=1
    answer,_,_=s['star_histogram'](g,shared,private,projected)
    assert answer==found
for caps in ((1,1,1,1,1,1),(7,5,3,1,3,5),(1,7,5,1,13,3)):
    coeff=s['analytic'](caps)
    assert len(coeff)==5 and all(c>0 for c in coeff) and sum(coeff)==1
print('PASS: exact toy histograms and mixed-cap positivity of complete frozen hit counts')
