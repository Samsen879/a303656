"""Here: python3 -I -B -S code/schuraudit.py schurmix"""
import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from chargeplan import outer,pre,A,Z,files
from schurmix import label,root

def sqrtup(x):
    y=x*10**48
    return F(isqrt(y.numerator//y.denominator)+1,10**24)
def decimal(x):
    a,b=x.split('p')
    h,l=a.split('.')
    n=int(h+l,16)
    return n*F(2)**(int(b)-4*len(l))
@cache
def grid(y):
    lines=(root/f'linegrid_{label(y)}.txt').read_text().splitlines()
    m={int(s[0]):list(map(decimal,s[1:])) for s in [q.split() for q in lines[1:]]}
    assert len(m)==497 and min(m)==144 and max(m)==640
    return m
def square(b,B,plan):
    # Re-sum from raw hexadecimal entries, with no floating point.
    v=F()
    for i in range(19,b+1):
        t=plan[next(k for k,u in enumerate(B) if u>=i)]
        row=range(8*(i-1),8*i+(i==b))
        v+=min(sum(grid(y)[k][t-4*y] for k in row) for y in range(5,min(10,t//4)+1))
    return v
def audit(b,sch,B,plan,fees,checks):
    Y,ends,Q,m,late=files(256,True,'lift')
    assert ends==B and b in B[:-1] and len(B)==len(plan)
    assert sorted(plan)==plan and all(t in Y for t in plan)
    assert all(t==56 for i,t in zip(B,plan) if not i or i>b)
    price=0
    for h,row in enumerate(Q,20):
        s=[i for i,t in enumerate(plan) if t<=h]
        if s:price+=min(row[max(s):])
    lo=outer0()[plan[0]-Y[0]]
    x=sqrtup(F(lo,Z))
    f=x+F(price+late,Z)+F(1,10**15)+F(1,10**24)
    h=sqrtup(square(b,B,plan)+sch**2)
    assert f<=F(fees[4]+1,10**12) and h<=F(fees[5]+50,10**12)
    remaining=F(1,5)-F('.000369633')-A-f
    smallest=F(1)
    for n,end,limits in checks:
        for (P,H),t in zip(pre(n,end),limits,strict=True):
            gap=remaining-F(t,10**8)
            assert gap>0 and gap*gap>P+2*H*h+h*h
            smallest=min(smallest,gap-sqrtup(P+2*H*h+h*h))
    assert smallest>0
    print('direct',b,'tail',late,'strips',price,'slack floor x1e16',smallest*10**16//1,flush=True)
@cache
def outer0():
    return outer(256,list(range(20,57)),40)[0]
def verify(name):
    data=(root/f'{name}.txt').read_text().splitlines()
    rows=[j for j,x in enumerate(data) if x.startswith('b ')]+[len(data)]
    for a,e in zip(rows,rows[1:]):
        v=data[a:e]
        b=int(v[0].split()[1]);sch=F(int(v[0].split()[-1]),10**12)
        B=list(map(int,v[2].split()[1:]))
        plan=list(map(int,v[3].split()[1:]))
        fees=list(map(int,v[4].split()[-7:]))
        checks=[]
        for line in v[5:]:
            s=line.split()
            if s[0]=='cap':
                n,end=int(s[2]),int(s[3])
                limits=list(map(int,s[5:9]))
                checks.append((n,end,limits))
            if s[0]=='finite':
                assert int(s[1])==n and int(s[3])==113208
                assert list(map(int,s[5:]))==[t-113208 for t in limits]
        assert len(checks)==5
        audit(b,sch,B,plan,fees,checks)
if __name__=='__main__':verify(sys.argv[1])
