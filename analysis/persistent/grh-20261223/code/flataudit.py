"""Here: python3 -I -B -S code/flataudit.py flatcap
Also: python3 -I -B -S code/flataudit.py intervalcap
"""
import sys
from fractions import Fraction as F
from functools import cache
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from schuraudit import decimal,sqrtup,pre,A,Z,outer,root
from schurprice import odd,U
from bothprice import price
from shifttable import inputs as original
@cache
def grid(j,y):
    lines=(root/f'linegrid_{j}_40_{y}_8_16_4_2.txt').read_text().splitlines()
    assert list(map(int,lines[0].split()[-8:]))==[j,40,y,8,16,4,2,57-4*y]
    m={int(s[0]):list(map(decimal,s[1:])) for s in [q.split() for q in lines[1:]]}
    assert sorted(m)==list(range(144,641))
    return m
def square(j,b,B,plan):
    ans=F()
    for i in range(19,b+1):
        t=plan[next(k for k,u in enumerate(B) if u>=i)]
        row=range(8*(i-1),8*i+(i==b))
        ans+=min(sum(grid(j,y)[k][t-4*y] for k in row) for y in range(5,min(9,t//4)+1))
    return ans
@cache
def base(j):
    return outer(j,list(range(20,57)),40)[0]
@cache
def schur(b):
    q=(root/'flatbands.txt').read_text().splitlines()
    high=list(map(int,q[1].split()[1:]))
    rows=[list(map(int,r.split()[2:])) for r in q if r.startswith('band '+str(b)+' ')]
    assert len(high)==27 and len(rows)==4 and all(len(w)==27 for w in rows)
    k=F()
    for a,t in enumerate(high):
        x,y=odd(a)
        k+=sqrtup(F(x*y*(t+min(v[a] for v in rows)),U**3))
    return k
def verify(name):
    if name in ('intervalcap','walkcap'):
        from fullinterval import inputs as get
        def inputs(k):return get(k,name[:-3])
    else:
        assert name=='flatcap'
        inputs=original
    data=(root/f'{name}.txt').read_text().splitlines()
    rows=[j for j,x in enumerate(data) if x.startswith('b ')]+[len(data)]
    pairs=set()
    for a,e in zip(rows,rows[1:]):
        v=data[a:e]
        b=int(v[0].split()[1]);sch=F(int(v[0].split()[-1]),10**12)
        assert sch>=schur(b)
        j=int(v[1].split()[1]);assert (j,b) not in pairs
        pairs.add((j,b))
        B=list(map(int,v[2].split()[1:]))
        plan=list(map(int,v[3].split()[1:]))
        fees=list(map(int,v[4].split()[-7:]))
        Y,ends,Q,m,late=inputs(j)
        assert ends==B and b in B[:-1] and len(B)==len(plan)
        assert m==40 and Y[-1]==56-(256-j)//10
        assert sorted(plan)==plan and all(20<=t<=Y[-1] for t in plan)
        assert all(t==Y[-1] for i,t in zip(B,plan) if not i or i>b)
        strips=0
        for k,r in zip(Y[:-1],Q,strict=True):
            s=[i for i,t in enumerate(plan) if t<=k]
            if s:strips+=min(r[max(s):])
        f=sqrtup(F(base(j)[plan[0]-20],Z))+F(strips+late,Z)+F(1,10**15)+F(1,10**24)
        h=sqrtup(square(j,b,B,plan)+sch**2)
        assert f<=F(fees[4]+1,10**12) and h<=F(fees[5]+50,10**12)
        budget=F(1,5)-F('.000369633')-A-f
        d=price(j,1000);count=0;slack=F(1)
        for line in v[5:]:
            s=line.split()
            if s[0]=='cap':
                assert int(s[1])==j
                n,end=int(s[2]),int(s[3])
                limits=list(map(int,s[5:9]))
                for (P,H),t in zip(pre(n,end),limits,strict=True):
                    gap=budget-F(t,10**8)
                    r=P+2*H*h+h*h
                    assert gap>0 and gap*gap>r
                    slack=min(slack,gap-sqrtup(r))
                    count+=1
            else:
                assert s[0]=='finite' and int(s[1])==n and int(s[3])==d
                assert list(map(int,s[5:]))==[t-d for t in limits]
        assert count==20 and slack>0
        print('direct',j,b,'tail',late,'strips',strips,'slack floor x1e16',slack*10**16//1,flush=True)
    assert pairs=={(j,b) for j in (256,246,236,226) for b in range(44,55,2)}
if __name__=='__main__':verify(sys.argv[1])
