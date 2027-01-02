"""Here: python3 -I -B -S code/deepprice.py mid 16 44 9 50
Here: python3 -I -B -S code/deepprice.py mid 256 44 9 50 1 1
Here: python3 -I -B -S code/deepprice.py gate 16 45 14 50
"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gateprice import Y,N,keys,setup,scheme,tables,norm,root,local,sq
S=195312500
M=(3,9,27,81)
def prepare():
    old,_,n5=local()
    fac={}
    for line in (root/'deepfive.txt').read_text().splitlines():
        a,*v=line.split()
        m,*w=map(int,v)
        if a=='unit':assert m==S and len(w)==0
        elif a=='min':
            assert len(w)==3 and 0<w[0]<=w[1]<=w[2]<=3*S//4
            fac[m]=w
    assert list(fac)==list(M)
    _,_,cases=tables(2)
    ctx={}
    for r in range(2,7):
        s,d=cases[r]
        for m in M:
            p=s-F(3,4)*d
            q=s-F(9,16)*d
            if m in old:
                p=min(p,F(old[m][r-2],N))
                q=min(q,F(old[m][r+3],N))
            parts=[]
            for i,lo in enumerate(fac[m],1):
                L=F(3,4)*(1-F(lo,3*S))
                z=max(F(3,4)*sq(F(m*i,3)),F(3*m,20))
                assert z>=0
                parts.append((L,z))
            ctx[r,m]=(p,q,parts)
    return ctx,F(n5,N)
def ratios(r,h,T,B,ctx):
    a=[];b=[]
    if r<2:return [h]*5,[h]*5
    base=F(3,4)
    A=F(31,10**6)+T
    assert B<=F(27119576843381,N)
    cost,n5=ctx
    for m in M:
        p,q,parts=cost[r,m]
        aj=min(h,base/(1-p-B))
        v=min(L/(1-q-B)+F(4,3)*(m*n5+z*A) for L,z in parts)
        bj=min(aj,max(F(19,20)*aj,v))
        assert base<=bj<=aj<=h<=1
        a.append(aj);b.append(bj)
    return a+[h],b+[h]
def charge(path,ctx):
    d={}
    for line in path.read_text().splitlines():
        r=line.split()
        if r[0]=='cell':
            i,j,k,_,_,_,w=map(int,r[1:])
            d[i,j,k]=F(w,Y)
    assert list(d)==keys
    v=[[sum(w for (i,j,k),w in d.items() if (min(5,i),int(j>0))==(t,l))
        for l in (0,1)] for t in range(6)]
    assert v[0]==[0,0]
    for t,col in enumerate(v[1:],1):print('cell',t,*(ceil(x*N) for x in col))
    @lru_cache(None)
    def gate(W,r,h,T,B):
        a,b=ratios(r,h,T,B,ctx)
        z=h*sum(v[5])
        for i,(v0,v1) in enumerate(v[1:5]):
            A=(3*a[i]-a[i+1])/2
            J=(3*b[i]-b[i+1])/2
            g=(15*A-4*J)/11
            assert min(J,g)>=F(39,88)
            z+=g*v0+J*v1
        return min(h*W,z)
    return gate
def run(kind,m,j,u,b,*trial):
    assert len(trial) in (0,2) and kind in ('gate','mid')
    tag=f'combined_old_{j}_{u}_{b}'
    ctx=prepare()
    x=charge(root/f'{kind}check_{j}_{u}_{b}.txt',ctx)
    I=setup(10,1000000)
    z=norm(15015,128)
    _,_,cases=tables(2)
    print('tag',tag,'split',m,'directional',len(cases),flush=True)
    scheme(I,2,j,tag,m,cases,dict(zip((0,6),trial)) if trial else None,native_cap=z,gate=x)
if __name__=='__main__':run(sys.argv[1],*map(int,sys.argv[2:]))
