"""Six-row re-selection; run after replay.py has built catalogue.tsv."""
from fractions import Fraction as F
from support import support, P0, Q0, W13
from extend193 import late_label

R,W,order,stage,remaining,stable,fresh = support()
rows = (9091,8731,7879,6791,6263,6163)
periods = [(4545,505),(4365,97),(3939,1313),(3395,679),(3131,3131),(3081,1027)]
assert list(zip(rows, periods)) == [(p,R[p][1:3]) for p in sorted(remaining,reverse=True)[:6]]
for p,(a,b) in zip(rows,periods):
    assert R[p][:3] == (p,a,b) and a%2 == b%2 == 1
    assert P0%a == Q0%b == 0
cost = sum(F(1,max(a,b)) for a,b in periods)
margin = F(5990395697,2250000000000)-F(1,1015)-cost
assert cost == F(3583960,2183349623)
assert margin == F(726162480472484957,20351937557250000000000) > 0
remain = set(remaining)-set(rows)
assert (len(R)-len(remain),len(remain),max(remain)) == (348437,74,6143)

# Frozen parent: reconstruct the remaining core by its divisibility
# footprint. Phase 00, baseline targets 0, extra targets 2.
H = {p for p, row in R.items() if p >= row[3]**2}
base = {p for p in H if P0 % R[p][1] == Q0 % R[p][2] == 0} | W13
assert len(base) == 7982+13
assert all(late_label(p,0,0,x,Q0,R[p][0]) != 0 for p in base for x in (0,1))
assert all(late_label(p,0,0,0,Q0,p) == 2 and late_label(p,0,0,1,Q0,p) != 2 for p in rows)
print('six new rows:',rows,'cost',cost,'margin',margin,'gaps',len(remain))
