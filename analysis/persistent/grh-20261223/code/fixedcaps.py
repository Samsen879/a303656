"""Here: python3 -I -B -S code/fixedcaps.py many_48_12_50 tangent0_48_12_50 bonus_49_12_50
Optional further tags after the first three. Each price file comes from firsteight.py.
"""
from pathlib import Path
from math import ceil
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from three import a,root,limit,terms,up,bound
from past import V,cuts
from combinedparam import sigma
from slopeparam import sigma as slope
def table(path):
    rows=path.read_text().splitlines()
    k=next(i for i,r in enumerate(rows) if r.startswith('exclusive lower, inclusive upper'))
    z=[list(map(int,t.split())) for t in rows[k+1:k+len(cuts)]]
    assert len(z)==17 and [(r[0],r[1]) for r in z]==list(zip(cuts,cuts[1:]))
    return z
def run(tags):
    inp=terms()
    old=table(root/'past.txt')
    new=table(root/'pastfixed.txt')
    print('tag parity, W up, fixed O up, subtotal up x1e15, admissible R x1e4, lambda up, final up x1e15')
    for tag in tags:
        p=(root/('price'+tag+'.txt')).read_text().splitlines()
        raw=(root/(tag+'.txt')).read_text().splitlines()[0].split()
        name,j,u,b=raw[:4]
        assert f'_{j}_{u}_{b}' in tag and int(raw[4])==0
        if name in ('many','bonus') or name.startswith('tangent'):
            fn=slope
        else:
            assert name=='combined' or name.startswith(('clone','rect'))
            fn=sigma
        for r in p:
            if not r.startswith('pay '):continue
            J,K,c,w,h,g,u0,o,D,*_=map(int,r.split()[1:])
            assert J==int(j) and K<=J and c in (1,2,3)
            assert all(fn(t[0]+1)==fn(t[1]) for t in new)
            def value(z):return sum(F(t[6+c],V)*fn(t[1]) for t in z)
            assert up(value(old))==o
            paid=value(new)
            assert paid<=value(old)
            W=F(w,10**15)
            gross=F(w+h+g+u0+o,10**15)+F(2,5)*a
            assert 0<=gross-F(D,10**15)<F(5,10**15)
            cost=gross-F(o,10**15)+paid
            if c==2:
                m,v=limit(inp,W,cost)
                lam=bound(inp,F(max(0,m),10**4))[-1]
            else:
                m=ceil((F(1,25)-cost)*25000)-1
                lam=F(1)
                v=up(cost+F(max(0,m),25000))
            assert a+F(max(0,m),10**4)<F(1,5)
            print(tag,c,w,up(paid),up(cost),m if m>=0 else 'none',up(lam),v)
if __name__=='__main__':run(sys.argv[1:])
