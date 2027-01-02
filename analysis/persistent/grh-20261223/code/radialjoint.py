"""Here after radialhaarreal.py: python3 -I -B -S code/radialjoint.py | cmp - code/receipts/radialjoint.txt"""
from collections import defaultdict,Counter
from fractions import Fraction as F
from functools import cache
from math import prod,ceil
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialhaar import D,psi,k,m,A,E,cheap,param,mat
from radialhaarreal import L,sample,DEN,read,local,parts,fac,combine
levels=(1,2,4,8,16)
unit=((1,1),)*len(levels)
@cache
def diag(l,z,h,H):
    x,i,t,U,s=param(l,z);c=F(3 if l<=31 else 7,2)
    a=cheap(l,z,h)*D(l,z,h)
    if h>H:return a
    rem=A(l,z,h)*U*x**h*(c*x)**(H+1-h)/((H+1+s)*(1-c*x))
    b=a-sum(E(l,z,h,j)*c**(j-h) for j in range(1,H+1))
    assert rem>0 and b>=0
    return E(l,z,h,h)+min(rem,b)
@cache
def r(l,z,h,a):
    return psi(l,z,h,a)*m(l,z,a)/D(l,z,h)
@cache
def block(l,z,a,b,H):
    x=r(l,z,0,a)*r(l,z,0,b)*D(l,z,0)
    x+=sum(r(l,z,h,a)*r(l,z,h,b)*diag(l,z,h,H)for h in range(1,min(a,b)+2))
    x+=sum(r(l,z,h,a)*r(l,z,j,b)*E(l,z,h,j)
           for h in range(1,min(a+1,H)+1) for j in range(1,min(b+1,H)+1) if h!=j)
    return x
@cache
def cell(l,z,a,b):
    scale=k(l,z,a,b)
    return tuple((block(l,z,a,b,H)/scale).as_integer_ratio()for H in levels)
@cache
def gap(a,b):
    ans=unit
    for l in L:
        if a<l<b:ans=combine(ans,cell(l,0,0,0))
    return ans
def check():
    count=0
    for l,z,H in product([3,5,11,31,37,43,101,239],range(2),levels):
        n=6
        for u in (0,1):
            G=[]
            for a in range(n):
                t=[]
                for b in range(n):
                    v=block(l,z,a,b,H)
                    t.append(mat(l,z,a,b)-v if u else v-k(l,z,a,b))
                G.append(t)
            for a in range(n):
                assert G[a][a]>=0 and isinstance(G[a][a],F)
                if not G[a][a]:
                    assert all(G[a][b]==0 for b in range(a+1,n));continue
                for b in range(a+1,n):
                    for c in range(a+1,n):
                        G[b][c]-=G[b][a]*G[a][c]/G[a][a]
            count+=1
    print('positive matrix differences',count)
def run():
    check()
    head,rows,_,_=read('.work/radialrows_1024_1025_3_1.csv')
    assert head==[1024,1025,3]
    stats=Counter();out=defaultdict(Counter)
    for q in (101,127,211,241):
        bad={}
        for p,h,g,s in rows[q]:
            M,ord0,_=local(p,h,g,q);u=M
            while u%q==0:u//=q
            assert u not in bad
            bad[u]=prod(l for l in fac(u)if M//ord0%l==0)
        for isdiag,par,u,j,g0,z,c,W in sample(q,rows[q],stats,False):
            if g0==1:continue
            zero=bad[u]*bad[j];x=fac(u);y=fac(j)
            a=0;vec=unit
            for l,t in parts(g0):
                if zero%l==0:continue
                for p in sorted(b for b in (x.keys()|y.keys()) if a<b<l):
                    vec=combine(combine(vec,gap(a,p)),cell(p,0,x.get(p,0),y.get(p,0)));a=p
                vec=combine(vec,gap(a,l));a=l
                val=combine(vec,cell(l,1,x[l]-1,y[l]-1))
                n,d=(W*t*(l if c%l==0 else -1)/(l+1)).as_integer_ratio()
                stats['terms']+=1
                vals=[n*b//(d*f)for b,f in val]
                for s in par:
                    for h,v in zip(levels,vals,strict=True):out[s,isdiag][h]+=v
                    out[s,isdiag][0]+=1
                vec=combine(vec,cell(l,0,x[l],y[l]))
    print('counts',sorted(stats.items()))
    old=Path('code/receipts/radialhaarreal.txt').read_text().splitlines()
    print('s H x1e27 floor ceiling (total,diag,off); upper/true x1e9 ceil')
    for s in (1,2,3):
        true,_,_,high=map(int,next(r.split()[3:7]for r in old if r.startswith(str(s)+' total ')))
        for H in levels:
            outv=[]
            for indices in ((True,False),(True,),(False,)):
                x=sum(out[s,j][H]for j in indices)
                n=sum(out[s,j][0]for j in indices)
                lo=x*10**27//DEN;hi=-(-(x+n)*10**27//DEN)
                assert hi-lo<=2
                outv.extend((lo,hi))
            assert outv[1]>=true and outv[0]<=high
            print(s,H,*outv,ceil(F(outv[1]*10**9,true)))
    print('PASS')
if __name__=='__main__':run()
