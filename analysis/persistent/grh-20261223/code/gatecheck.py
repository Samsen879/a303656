"""Here: python3 -I -B -S code/gatecheck.py 24 1 16 test
Here: python3 -I -B -S code/gatecheck.py 45 14 50
"""
from fractions import Fraction as F
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from math import prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firsteight import base,products,Y,check,S,root
keys=list(product(range(7),range(4),range(2)))
def marg(p,t,k):
    if t>=k:
        return F(4,3*p**k)*(k+1+F(1,p-1))
    return F(4*(p-1)*(t+1),3*p**(t+1)) if t else 1-F(4,3*p)
def full(key):
    return prod(marg(p,t,k) for p,t,k in zip(base,key,(6,3,1)))*prod(1+F(4,3*(p-1)) for p in base[3:])
def outside(g,t):
    out={}
    for key,(v,w) in g.items():
        gap=ceil(Y*full(key))-v
        assert gap>=0
        out[key]=(gap,w+ceil(F(gap*t,S)) if key[0] else 0)
    return out
def checkgate(j,u,b,tiny):
    suffix=f'{j}_{u}_{b}'+('_test' if tiny else '')
    f=Path('.work')/f'gate_{suffix}.txt'
    r=(Path('.work') if tiny else root)/f'combined_old_{suffix}.txt'
    stages=f.read_text().splitlines(True)
    assert ''.join([s for s in stages if not s.startswith('gate ')])==r.read_text()
    gates={}
    for s in stages:
        if s.startswith('gate '):
            i,v,w,a,bill=map(int,s.split()[1:])
            assert (i,v,w) not in gates and a>=0 and bill>=0 and (i or not bill)
            gates[i,v,w]=[a,bill]
    assert list(gates)==keys
    head,=[s.split() for s in stages if s.startswith('initial ')]
    n,visits,peak,cov,gap,t=map(int,head[1:])
    up,=[s.split() for s in stages if s.startswith('upper 2 ')]
    paid,upper=map(int,up[2:])
    assert sum(x[0] for x in gates.values())==cov and sum(x[1] for x in gates.values())==paid
    assert upper==paid+ceil(F(gap*t,S))
    got={k:[0,0] for k in keys}
    if tiny:
        buf=StringIO()
        with redirect_stdout(buf):check(r,gates=got)
        assert buf.getvalue()==(root/'oldtest.txt').read_text()
        assert got==gates
    else:
        den=prod(3*p for p in base)
        for d,k,w in products(b):
            x=d;i=l=0
            while x%3==0:i+=1;x//=3
            while x%5==0:l+=1;x//=5
            got[min(6,i),min(3,l),int(x%7==0)][0]+=Y*w*k//(den*d)
        assert all(got[k][0]==gates[k][0] for k in gates)
    assert sum(map(full,keys))==prod(1+F(4,3*(p-1)) for p in base)
    V=outside(gates,t)
    assert 0<=sum(x[0] for x in V.values())-gap<len(keys)
    print('gatecheck',suffix,'cases',n,'visits',visits,'peak',peak,'paid',paid,'upper',upper)
    print('tail',t,'unit',Y,'before x1e15',ceil(F(upper*10**15,Y)),'tiny',int(tiny))
    for key in keys:print('cell',*key,*gates[key],*V[key])
    print('sum',sum(v for x,v in V.values()))
if __name__=='__main__':
    checkgate(*map(int,sys.argv[1:4]),len(sys.argv)>4)
