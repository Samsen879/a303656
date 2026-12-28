"""Here: python3 -I -B -S code/autoaudit.py autocap 256 246 236 226
For the first comparison use: python3 -I -B -S code/autoaudit.py autoearly 236
"""
import sys
from pathlib import Path
from functools import cache
from fractions import Fraction as F
from math import ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from flataudit import root,base,pre,A,Z,schur,sqrtup,grid
from stoprows import inputs
from shortcheck import budget
@cache
def cells(j,y):
    lines=(root/f'autocells_{j}_{y}.txt').read_text().splitlines()
    assert lines[0]==f'autocells J y grid threshold {j} {y} 8 54 {Z}'
    v={}
    for i,s in enumerate(lines[5:],144):
        w,z,*c=s.split()
        assert int(w)==i and len(c)==len(z)==57-4*y
        v[i]=list(map(int,c))
    assert len(v)==289
    return v
def independent(j,b,B,plan,s):
    a=r=0
    for k in range(144,8*b+1):
        # If k=8b, the actual q can be <=2^b; assign it the last included height.
        i=min(k//8+1,b)
        t=next(t for v,t in zip(B,plan) if v>=i)
        u=min(9,t//4)
        p=min(ceil(grid(j,y)[k][t-4*y]*Z) for y in range(5,u+1))
        q=min(cells(j,y)[k][t-4*y] for y in range(5,min(u,s)+1))
        r+=p;a+=min(p,q)
    return F(a,Z),F(r,Z)
def verify(name,jset,source=inputs):
    data=(root/f'{name}.txt').read_text().splitlines()
    rows=[j for j,x in enumerate(data) if x.startswith('b ')]+[len(data)]
    checked=set()
    for a,e in zip(rows,rows[1:]):
        p=data[a:e]
        v=p[0].split()
        b,end,s=int(v[1]),int(v[3]),int(v[5])
        assert s in range(5,10)
        q=F(int(v[-1]),10**12)
        assert q>=schur(b)
        j=int(p[1].split()[1]);assert (j,b) not in checked
        checked.add((j,b))
        B=list(map(int,p[2].split()[1:]));plan=list(map(int,p[3].split()[1:]))
        Y,edges,R,m,late=source(j,end)
        assert edges==B and b in B[:-1] and len(B)==len(plan)
        assert m==40 and Y[-1]==56-(256-j)//10
        assert sorted(plan)==plan and all(20<=t<=Y[-1] for t in plan)
        assert all(t==Y[-1] for i,t in zip(B,plan) if not i or i>b)
        strips=0
        for k,r in zip(Y[:-1],R,strict=True):
            L=[i for i,v in enumerate(plan) if v<=k]
            if L:strips+=min(r[max(L):])
        sq,prev=independent(j,b,B,plan,s)
        assert sq<=prev
        f=sqrtup(F(base(j)[plan[0]-20],Z))+F(strips+late,Z)+F(1,10**15)+F(1,10**24)
        h=sqrtup(sq+q*q)
        w=list(map(int,p[4].split()[-7:]))
        assert w[1]==ceil(F(strips*10**12,Z))
        assert f<=F(w[4]+1,10**12) and h<=F(w[5]+50,10**12)
        room=F(1,5)-F('.000369633')-A-f
        d=budget(j)
        slack=F(1)
        assert len(p)%2==1
        count=0
        for i in range(5,len(p),2):
            u=p[i].split();v=p[i+1].split()
            assert u[:2]==['cap',str(j)] and v[:2]==['finite',u[2]] and int(v[3])==d
            n,sig=map(int,u[2:4])
            T=list(map(int,u[5:9]))
            assert [k-d for k in T]==list(map(int,v[5:]))
            for (P,H),t in zip(pre(n,sig),T,strict=True):
                gap=room-F(t,10**8)
                val=P+2*H*h+h*h
                assert gap>0 and gap*gap>val
                slack=min(slack,gap-sqrtup(val));count+=1
        assert slack>0
        print('direct',j,b,'through',end,'s',s,'strips',strips,'squares x1e12',ceil(sq*10**12),ceil(prev*10**12),
             'strict',count,'slack floor x1e16',slack*10**16//1,flush=True)
    assert checked=={(j,b) for j in jset for b in range(44,55,2)}
if __name__=='__main__':verify(sys.argv[1],set(map(int,sys.argv[2:])))
