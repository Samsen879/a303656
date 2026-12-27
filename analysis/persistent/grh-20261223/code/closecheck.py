"""Here: python3 -I -B -S code/closecheck.py | cmp - code/receipts/closecheck.txt
Option --test uses .work/close_15015_251_16_2 for a fresh tiny-table check.
"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairedsift import direct,ranges,S
from siftsum import read,sq,root
def exact(c):
    it=csv.reader((root/f'close_15015_251_16_{c}.csv').read_text().splitlines())
    assert next(it)==['sieve','15015','251','16',str(c),str(S)]
    rows={}
    for j,r in enumerate(it,38):
        z=list(map(int,r))
        assert z[0]==j and len(z)==12 and min(z[1:])>=0
        rows[j]=[F(h,S) for h in z[1:]]+[F(3610,10**12)]
        if j>38:assert all(x<=y for x,y in zip(rows[j],rows[j-1]))
    assert list(rows)==list(range(38,53))
    return rows
def close():
    x=read()
    for c in [1,2,3]:
        a=exact(c)
        for j,row in a.items():
            h=max(i for i in x[c] if i<=j)
            x[c][j]=[min(s,t) for s,t in zip(row,x[c][h])]
    x[0]={j:[F(0)]*12 for j in x[1]}
    return x
def check():
    ranges(root/'close_15015_251_16_2.txt')
    old=read();a=close()
    print('J parity rounded down J, old and new high norm x1e15, active minima')
    for j in range(38,53):
        for c in [1,2,3]:
            h=max(i for i in old[c] if i<=j)
            raw=exact(c)[j]
            expected=[min(s,t) for s,t in zip(raw,old[c][h])]
            assert all(x<=y for x,y in zip(a[c][j],expected))
            cost=lambda r:ceil(10**15*sq(sum(r[6:])))
            print(j,c,h,cost(old[c][h]),cost(a[c][j]),sum(x<y for x,y in zip(a[c][j],old[c][h])))
if __name__=='__main__':
    if len(sys.argv)>1:
        for r,u,c in [(15,2,1),(105,1,2),(15,2,3)]:
            direct('.work/close_15015_251_16_2',r,u,c)
    else:check()
