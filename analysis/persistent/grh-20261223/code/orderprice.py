"""Here: python3 -I -B -S code/orderprice.py 17 8"""
from fractions import Fraction as F
from math import isqrt,ceil
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mainterm import prices
from allowance import price_bounds
from compare import prefix,sqhi
from jointprice import select
from complement import loglo

@lru_cache(None)
def data(damp):
    if damp:
        from damp import values
        x,y=values()
    else:x,y=prices('code/receipts/calibrated.csv',True)
    f,g=price_bounds()
    return [sqhi(a) for a in x],[sqhi(b)*F(41,16*5159) for b in y],[c+d for c,d in zip(f,g)]
def components(stage,mixstop,factor,growth,damp,n=128,panels=0):
    assert stage in (17,20,35) and 0<=mixstop<=min(stage,20)
    u,v,f=data(damp)
    if panels:
        from finalprice import panel
        assert 1<=panels<=3 and factor==F('1.004') and growth==1
        f=f[:]
        for i in range(panels):f[i+1]+=panel(i)
    alpha=F('1.846')*factor/(38*loglo(2))
    raw=prefix(stage)
    grp=select(n,mixstop)
    norm=[alpha*(a+b)+growth*c for a,b,c in zip(u,v,f)]
    if stage==35:
        raw=raw[:12]+[sum(raw[12:])]
        norm=norm[:12]+[sqhi(sum(z*z for z in norm[12:]))]
    else:raw.extend([F()]*(len(norm)-len(raw)))
    return sequence(raw,grp,u,v,f,norm,alpha,growth)
def sequence(raw,grp,u,v,f,norm,alpha,growth):
    a=r=F();moves=[]
    for i,(p,b) in enumerate(zip(raw,norm)):
        y=sqhi(p)
        if i<len(grp):
            h=sqhi(grp[i][0]);y=min(y,h)
            c=alpha*min(h*u[i],grp[i][1])+h*(alpha*v[i]+growth*f[i])
            s=y*y+2*c+b*b;t=h*h+2*c+b*b
            alt=(b+y)**2
            if s<alt:moves.append((max(0,t-alt)/(alt-s),i,s-alt,t-alt))
        a+=(b+y)**2;r+=(b+y)**2
    # Every returned point independently suffices. No optimization claim needed.
    options=[(a,r,())]
    for _,i,x,y in sorted(moves):
        q,b,c=options[-1];options.append((q+x,b+y,tuple(sorted((*c,i)))))
    return options
def value(option,allowance):
    a,r,ix=option
    A=ceil(a*10**15);R=ceil(r*10**15)
    assert A<=R
    cap=(F(1,5)-allowance)**2
    # Use a 1e-12 upper for sqrt(R).
    z=1+isqrt(R*10**9)
    def paid(t):
        e=F(t,10**9)
        return F(A,10**15)+2*F(z,10**12)*e+e*e
    assert paid(0)<cap
    l=0;h=200000000
    while h>l+1:
        t=(l+h)//2
        if paid(t)<cap:l=t
        else:h=t
    d=(l//100000)*100000
    amt=1+isqrt(int(10**24*paid(d)))+ceil(10**12*allowance)
    assert amt<2*10**11
    return l,d,A,R,amt,ix

def simple(stage,mixstop,n=128,rate=F('.0698'),paid=F()):
    # Complete finite rational comparison, no model class, target masks or growth term.
    from damp import values
    xs=[sqhi(x) for x in values()[0]]
    raw=prefix(stage)
    groups=select(n,mixstop)
    alpha=rate
    nm=[alpha*x for x in xs]
    if stage==35:
        raw=raw[:12]+[sum(raw[12:])]
        nm=nm[:12]+[sqhi(sum(t*t for t in nm[12:]))]
    else:raw.extend([F()]*(len(nm)-len(raw)))
    zero=[F()]*len(nm)
    opts=sequence(raw,groups,xs,zero,zero,nm,alpha,F())
    return max(value(u,paid) for u in opts)
def rows(stage,mixstop,damp=0,n=128):
    print('prefix',stage,'mixstop',mixstop,'damp',damp,'blocks',n)
    for s,z,cap in (('1.004',1,'0.001642'),('.996',0,'0.001642'),('.996',0,'0')):
        a=F(s);g=F(z)
        options=components(stage,mixstop,a,g,damp,n)
        vals=[value(u,F(cap)) for u in options]
        print(s,z,cap,*max(vals))
    if damp:print("simple",*simple(stage,mixstop,n))
def suite(stage,count):
    # Final groups. For (220) the charged panels must match the omitted candidates.
    assert stage in (20,35) and 0<=count<=3
    a=F('.001642')
    print('stage',stage,'maximum allowed in 1e-9, chosen in 1e-9, squares up x1e15, total norm up x1e12, mixed group indices')
    for m in range(count+1):
        options=components(stage,20,F('1.004'),F(1),1,panels=m)
        v=max(value(u,a) for u in options)
        print('centered',m,*v)
    for flag in ('G','U'):
        v=simple(stage,20,paid=a if flag=='G' else F())
        print('clipped',flag,*v)
def rational():
    for stage,d,A,R,y in ((17,47800000,22619941245245,24917478663242,199988750948),
                          (20,47100000,22840627945309,25138165363305,199986166072)):
        v=simple(stage,14)
        assert v[1:]==(d,A,R,y,(0,2,3,4,5,6,7,8,9))
        print(stage,*v)
if __name__=='__main__':
    if sys.argv[1]=='rational':rational()
    elif sys.argv[1]=='suite':suite(*map(int,sys.argv[2:]))
    else:rows(*map(int,sys.argv[1:]))
