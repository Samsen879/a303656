"""Here: python3 -I -B -S code/tapcheck.py .work/anchor_0_226_256
Compare recalculations made with a separate loop for every ramp and every C subinterval.
"""
from pathlib import Path
from math import ceil
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from counttap import parse,real,stretch
from bycount import data,price_cap,R,S,G,top
from countcover import Z
from fineprice import params,table
from charged import mass,endpoint
def read(path,name):
    d={}
    for v in Path(path+name).read_text().splitlines():
        tag,*w=v.split()
        l,b,j,x,y=map(int,w)
        assert (l,b,j) not in d
        d[l,b,j]=x,y
    return d
def exact(j,l,B,pair):
    u,r,H,E=params(j,l,B)
    x,y=table(B,u,r,H,E)
    a,b=table(B,u,r,H-1,E)
    m=[mass(l+5*t,l+5*(t+1)) for t in range(6)]
    # Numerators with uniform denominator 3.
    ans=[];steps=0
    for signed,d in ((True,pair[0]),(False,pair[1])):
        cost=tight=0
        for (c,e,t),weight in d.items():
            high=(u+8 if t==0 else t)*R
            cap=min((u+8)*R,ceil(F(price_cap(B,c,e)*R,G)))
            for z in range(2):
                k,w=data(B,c,e,z)
                for i,f in enumerate(w,k):
                    if not f or i>min(cap,high):continue
                    q=R if not t else max(0,R*t-i)
                    upper=min(cap,i+int(c>0)+e+4*min(e,i//636))
                    cost+=(x if signed and not z else y)[upper]*weight*f*q
                    aa=0
                    for g,(s1,s3) in enumerate(m):
                        pos=max(0,upper-20+4*g)
                        if signed:
                            f1=a[pos] if not z else min(b[pos],2*a[max(0,pos-50)])
                            aa+=3*(s1-s3)*f1
                        else:aa+=s3*b[pos]*(3-int(z))
                    tight+=aa*weight*f*q
                    steps+=1
        norm=Z*S*R
        # A separate ceiling on 2/3 of the mass-weighted price per upper cell
        # can increase the scaled sum by at most the same sum of unweighted multipliers.
        ans.append((top(cost,norm),top(tight,3*norm)))
    return ans,steps
def test(path):
    from thirdprice import weighted
    d,t=read(path,'.rows'),read(path,'.third')
    assert d.keys()==t.keys()
    seen=set();count=terms=0
    with Path(path+'.txt').open() as f:
        for (l,B,v,h,q),pair in parse(f):
            for j in range(v,h):
                assert (l,B,j) not in seen
                seen.add((l,B,j))
                if j not in (v,h-1):continue
                L=real(j,l)
                u,r,H,E=params(j,L,B)
                w=stretch(pair,B,j*G-L,q,u)
                ((y,s),(x,a)),n=exact(j,L,B,w)
                assert (min(x,2*y),min(x,y))==d[l,B,j]
                p,z=t[l,B,j]
                assert s==z and p>=a
                # Independent upper allowance for rounding: total mass is at most
                # the unweighted support volume computed by the first loop below.
                total=0
                for (i,k,t0),c in w[1].items():
                    lo,q1=data(B,i,k,1)
                    total+=sum(q1)*max(t0,1)*c
                assert p-a<=top(total,Z*S)
                count+=1;terms+=n
    assert seen==set(d)
    print(Path(path).name,'unique',len(seen),'direct rows',count,'terms',terms,'PASS')
if __name__=='__main__':
    for p in sys.argv[1:]:test(p)
