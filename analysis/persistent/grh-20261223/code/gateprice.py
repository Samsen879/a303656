"""Here: python3 -I -B -S code/gateprice.py 16 45 3 38 -1 -1
Here: python3 -I -B -S code/gateprice.py mid 16 45 3 38
Here: python3 -I -B -S code/gateprice.py 256 45 14 50 27 27
"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nativeprice import setup,scheme,tables,norm,root
from gatecheck import Y,keys
from kernel3 import sq
N=10**15
def local():
    old={}
    for line in (root/'threeoutside.txt').read_text().splitlines():
        r=line.split()
        if r[0]!='three':continue
        m=int(r[1]);v=list(map(int,r[3:]))
        old[m]=list(map(max,v,old.get(m,[0]*10)))
    e={}
    for line in (root/'linefive.txt').read_text().splitlines():
        r=line.split()
        if r[0]!='five':continue
        m=int(r[1]);v=int(r[8])
        e[m]=min(e.get(m,N),v)
    assert [e[m] for m in (3,9,27)]==[65058777227951,42637072424596,0]
    n5=int((root/'fivefront.txt').read_text().split()[-1])
    assert n5==1231246738
    return old,e,n5
def ratios(r,h,T,B,ctx):
    old,e,n5=ctx
    a=b=()
    if r<2:return (h,)*3,(h,)*3
    for m in (3,9):
        assert B<=F(27119576843381,N)
        base=F(3,4)
        p=base/(1-F(old[m][r-2],N)-B)
        q=base*(1-F(e[m],3*N))/(1-F(old[m][r+3],N)-B)
        c=m*F(n5,N)+base*sq(F(m,3))*(F(38860+1276043,10**9)+T)
        aj=min(h,p)
        bj=min(aj,max(F(19,20)*aj,q+c))
        assert base<=bj<=aj<=h<=1
        a+=(aj,);b+=(bj,)
    return a+(h,),b+(h,)
def charge(fr,ctx):
    t={}
    for line in fr.read_text().splitlines():
        r=line.split()
        if r[0]=='cell':
            i,j,k,_,_,_,w=map(int,r[1:])
            t[i,j,k]=F(w,Y)
    assert list(t)==keys
    v=[[sum(w for (i,j,k),w in t.items() if min(3,i)==d and min(j,1)==u) for u in (0,1)] for d in range(4)]
    assert v[0]==[0,0]
    for d in (1,2,3):print('cell',d,*(ceil(x*N) for x in v[d]))
    def gate(W,r,h,T,B):
        a,b=ratios(r,h,T,B,ctx)
        z=F(0)
        for t0,(v0,v1) in enumerate(v[1:3]):
            A=(3*a[t0]-a[t0+1])/2
            J=(3*b[t0]-b[t0+1])/2
            g=(15*A-4*J)/11
            assert min(J,g)>=F(39,88)
            z+=g*v0+J*v1
        z+=h*sum(v[3])
        # Both estimates are upper bounds for exactly the same actual W.
        return min(h*W,z)
    return gate
def run(m,j,u,b,*trial,kind='gate'):
    assert len(trial) in (0,2)
    tag=f'combined_old_{j}_{u}_{b}'
    ctx=local()
    x=charge(root/f'{kind}check_{j}_{u}_{b}.txt',ctx)
    I=setup(10,1000000)
    z=norm(15015,128)
    _,_,cases=tables(2)
    print('tag',tag,'split',m,'directional',len(cases),flush=True)
    scheme(I,2,j,tag,m,cases,dict(zip((0,6),trial)) if trial else None,native_cap=z,gate=x)
if __name__=='__main__':
    mid=sys.argv[1]=='mid'
    run(*map(int,sys.argv[1+mid:]),kind='mid' if mid else 'gate')
