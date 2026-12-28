"""Here: python3 -I -B -S code/exactcheck.py audit .work/anchor_0_226_256.exact
Alternative: python3 -I -B -S code/exactcheck.py rows 0 code/receipts/anchor_0_226_256.exact
"""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from math import ceil
from time import process_time
from resource import getrusage,RUSAGE_SELF
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exacttap import table,params,S,R,G,top,real,parse,stretch
from bycount import price_cap,data
from countcover import Z
from charged import mass,inv,out
from taprows import one
from tapcheck import read
from gapcost import New

root=Path(__file__).parent/'receipts'
def files(paths):
    seen=set()
    for source in paths:
        d={}
        p=Path(source)
        for row in p.read_text().splitlines():
            tag,*v=row.split()
            l,b,j,x,y,z=map(int,v)
            assert tag=='exact' and (l,b,j) not in seen and min(x,y,z)>=0 and y>=z
            seen.add((l,b,j));d[l,b,j]=x,y,z
        name=str(root/p.stem)
        a=read(name,'.rows')
        b=read(name,'.third')
        assert a.keys()==b.keys()==d.keys()
        yield name,a,b,d
def direct(j,l,B,pair):
    # Invert the order of subbands; evaluate each individual ramp.
    u,r,H,E=params(j,l,B)
    A,B1,C,D=table(B,u,r,H-1,E)
    m=[mass(l+5*t,l+5*(t+1)) for t in range(6)]
    costs=[0,0,0];n=0;excess=0
    # Keep denominator 3 throughout all recosting.
    for idx,part in enumerate(pair):
        for (a,b,t),weight in part.items():
            cap=min((u+8)*R,ceil(F(price_cap(B,a,b)*R,G)))
            for three in (0,1):
                k,w=data(B,a,b,three)
                if idx and three:excess+=sum(w)*max(1,t)*weight
                end=min(cap,(t or u+8)*R)
                for pos,val in enumerate(w[:max(0,end-k+1)],k):
                    if not val:continue
                    ramp=R if t==0 else max(0,t*R-pos)
                    upper=min(cap,pos+int(a>0)+b+4*min(b,pos//636))
                    v=weight*ramp*val
                    for s,(both,div) in enumerate(m):
                        h=max(0,upper-20+4*s)
                        if idx:
                            costs[0]+=v*div*(2*C[h] if three else 3*A[h])
                        else:
                            lo=max(0,h-50)
                            for i,f in [(1,B1),(2,D)]:
                                term=min(C[h],2*f[lo]) if three else f[h]
                                costs[i]+=v*3*(both-div)*term
                    n+=1
    return (tuple(top(t,3*Z*S*R) for t in costs),top(excess,Z*S),n)
def audit(paths):
    for base,_,_,d in files(paths):
        seen=set()
        checks=terms=0
        with Path(base+'.txt').open() as f:
            for (l,B,a,h,q),pair in parse(f):
                for j in range(a,h):
                    assert (l,B,j) not in seen
                    seen.add((l,B,j))
                    if j not in (a,h-1):continue
                    L=real(j,l)
                    u=params(j,L,B)[0]
                    w=stretch(pair,B,j*G-L,q,u)
                    (x,y,z),err,n=direct(j,L,B,w)
                    v,p,r=d[l,B,j]
                    assert (p,r)==(y,z) and x<=v<=x+err
                    checks+=1;terms+=n
        assert seen==d.keys()
        print(Path(base).name,'rows',len(d),'checked',checks,'terms',terms,'PASS',flush=True)
        print('cpu',round(process_time(),2),'RSS',getrusage(RUSAGE_SELF).ru_maxrss,file=sys.stderr)
def rows(paths,c,old=None):
    assert c in (0,4) # c=0 for the parity-10 surrogate only
    if old is None:old=New()
    before=after=cnt=0
    q0=q1=changes=0
    for base,a,b,d in files(paths):
        for (l,B,j),(x,y) in a.items():
            orig,was=one(l,B,j,x,y,old,b[l,B,j])
            m,n,z=d[l,B,j]
            v=(min(b[l,B,j][0],m),min(b[l,B,j][1],z if c==0 else n))
            o,new=one(l,B,j,x,y,old,v)
            assert o==orig and new<=was<=orig
            # Reconstruct the numerator from a convex combination of two
            # columns, without reusing the arithmetic in taprows.one.
            L=real(j,l)
            if new:
                allC,C3=mass(L,L+30)
                p0,p1=old.bounds(j,L,L+30,B)
                f0=old.base.bounds(j,L,L+30,B)[0]
                c0=min(p0*C3,x*C3,v[0]);c1=min(p1*(allC-C3),y*(allC-C3),v[1])
                K1=c0+c1;K2=min(f0,x)*allC
                alpha=F(515*inv(L),1000*S)
                charge=ceil(K1+alpha*(K2-K1))
                assert new==ceil(F(charge*1845500*out,j*693147*S*S))
            print('gain',l,B,j,orig,new,orig-new)
            before+=orig;after+=new;cnt+=int(orig>new)
            q0+=was;q1+=new;changes+=int(was>new)
        print('cpu',round(process_time(),2),'RSS',getrusage(RUSAGE_SELF).ru_maxrss,file=sys.stderr)
    print('old new improved',before,after,cnt)
    print('versus third',q0,q1,changes,file=sys.stderr)
if __name__=='__main__':
    if sys.argv[1]=='audit':audit(sys.argv[2:])
    elif sys.argv[1]=='rows':rows(sys.argv[3:],int(sys.argv[2]))
    elif sys.argv[1]=='both':
        # Here: python3 -I -B -S code/exactcheck.py both .work/ownrows .work/anchor_0_226_256.exact
        from contextlib import redirect_stdout
        old=New()
        for c in (0,4):
            with open(sys.argv[2]+str(c)+'.txt','w') as f, redirect_stdout(f):
                rows(sys.argv[3:],c,old)
    else:raise ValueError('mode')
