# Replay here: python3 -I -B -S code/lowexception_price.py
# All charges are nonnegative rational upper bounds, with optional small-owner rebates.
from math import prod,gcd
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path("code").resolve()))
import lowexception_near as near
from lowexception_low import Q,P,R,A,root,ceil
from lowexception_smooth import read
import lowexception_rebate
from lowexception_tail import V,S
T=1<<48
B=1<<68
def value(k,x):
    # 2^(-48) times the upward-rounded root.
    d,n=x.denominator,x.numerator
    e=n*k
    if e%d==0:return 1<<(e//d+48)
    a=1<<(e+48*d)
    l,h=1<<(e//d+48),1<<(e//d+49)
    while l+1<h:
        m=(l+h)//2
        if m**d>=a:h=m
        else:l=m
    assert (h-1)**d<a<=h**d
    return h
def allcaps(expo,alpha):
    # Round 2^(j*expo) before multiplying by the rational alpha.
    return {j:F(value(j,expo),T)*alpha for j in range(41,256)}
def floor(x):
    return x.numerator//x.denominator
def row(file,prefix):
    return next(s for s in (R/file).read_text().splitlines() if s.startswith(prefix))
def initial():
    base=0
    for line in (R/"lowdirect_low.txt").read_text().splitlines():
        base+=int(line.split()[-3])
    x=list(map(int,row("lowexception_lowprice.txt","group 37 241 ").split()[3:]))
    u,k,_,N=map(int,row("lowexception_axis_run.txt","axis ").split()[1:])
    newroot=F(x[-2],A)+N*root(F(2*u*u,37*(1<<k)))
    print("root",ceil(A*newroot))
    y=5*F(base,1<<54)
    z=5*F(x[5],A)
    axis=F(10*N*u,1<<k)
    e,h,groups=near.read()
    nearfull=5*F(sum(data[-2] for data in groups.values()),near.S)
    windows={j:F(sum(groups[q,j][-1] for q in Q),near.S) for j in range(e+1,h+1)}
    print("initial",e,h,*(ceil(t*A) for t in (y,z,axis,nearfull,y+z+axis+nearfull)))
    return y+z+axis+nearfull,e,h,windows
def rough_prefix():
    z=prod(P);u=[0]
    for w in range(1,1<<16):
        u.append(u[-1]+(-(-B//w) if w>1 and w%2 and gcd(w,z)==1 else 0))
    return u
def data(e):
    config,rows=read(R/"lowexception_smooth_full.txt")
    R0,U,E,lo,hi,G=config
    assert (R0,U,E,lo,hi)==(15015,32,241,47,95)
    H={k:{lo+j:F(a,G) for j,a in enumerate(v)} for (t,k),v in rows.items() if t=="rough"}
    rebate=F(0)
    for q in Q:
        v=list(map(int,row("lowdirect_floor.txt",f"floor {q} ").split()[2:]))
        rebate+=F(v[47-q.bit_length()],10**18*q)
    W=[F(int(s),V) for s in row("lowexception_tail.txt","mass ").split()[1:]]
    assert len(W)==256
    W0=F(int(row("lowexception_tail.txt","budget 22 ").split()[4]),S)
    base=H[1][47]
    print("owner_old",ceil(5*A*base),int(5*A*rebate),ceil(5*A*(base-rebate)))
    if len(sys.argv)==1:
        raw,discounted,extra,stats=lowexception_rebate.inputs()
        assert sorted(discounted)==sorted(H)
        rebate=max(rebate,F(extra,G))
        # Keep the old composite allocation above an optional cutoff 2^t.
        conf,d=lowexception_rebate.parse(R/"lowexception_rebate_17_23.txt")
        assert conf[:6]==(17,23,32,241,47,95)
        first=base-rebate
        retained=first
        for t in range(46,e+1):
            m=H[1][t+1]-F(max(d[1][t-46],0),G)
            assert m>=0
            retained=min(retained,m)
            print("carry",t,ceil(5*A*retained),floor(5*A*(first-retained)))
        H={w:{lo+j:F(a,G) for j,a in enumerate(v)} for w,v in discounted.items()}
    print("owner",ceil(5*A*base),int(5*A*rebate),ceil(5*A*(base-rebate)))
    return H,W,base-rebate,W0
def evaluate(cap,e,h,window,H,W,U,early=0):
    assert all(cap[j]>=1 and cap[j]>=cap[j-1] for j in range(42,256))
    assert cap[46]<251 and cap[95]<16384
    assert all(cap[j]<1<<(j-1) for j in range(96,256))
    sm=sum((cap[j]-1)*v for j,v in window.items())
    sf=sum((cap[j]-(1 if j==h+1 else cap[j-1]))*H[1][j] for j in range(h+1,96))
    val=0
    for w,values in H.items():
        if w==1:continue
        first=53 if w<=early else 47
        for j,z in values.items():
            if j>=first and cap[j]>=w:
                val+=((cap[j] if j==first or cap[j-1]<w else cap[j]-cap[j-1])*z/w)
    hi_s=hi_r=0
    for j in range(96,256):
        delta=cap[j]-cap[j-1]
        hi_s+=delta*W[j-1]
        f,a=floor(cap[j]),floor(cap[j-1])
        for k in range(7,f.bit_length()):
            if k<=15:
                lo,hi=(1<<k)-1,(1<<(k+1))-1
                i=min(hi,max(lo,a));t=min(hi,f)
                weight=(delta*(U[i]-U[lo])+cap[j]*(U[t]-U[i]))/B
            else:
                weight=cap[j]*F(347,1000)
            hi_r+=weight*W[j-k-2]
    return tuple(5*z for z in (sm,sf,val,hi_s,hi_r))
def cutoffs():
    tier={}
    for q in Q:
        d,_,*w=map(int,row("lowexception_tail.txt",f"tier {q} ").split()[2:])
        assert len(w)==d-18 and w==sorted(w)
        tier[q]=[-5]*18+w+[999]*(256-d)
    for lo,hi in [(37,97),(101,149),(151,199),(211,241),(37,241)]:
        C=[min(tier[q][i] for q in Q if lo<=q<=hi) for i in range(256)]
        H=[]
        for mu in (F(1,8),F(1,6),F(1,5),F(1,4),F(13,50)):
            failures=[j for j in range(41,256) if C[floor((1-mu)*j)-1]<ceil(mu*j)]
            H.append(1+max(failures,default=40))
        G=[]
        for nu in (F(0),F(1,8),F(1,6),F(1,4),F(1,3)):
            failures=[b for b in range(18,255) if C[b]<ceil(255-(1-nu)*b)]
            G.append(1+max(failures,default=17))
        print("limits",lo,hi,*H,*G)
def main():
    print("scale",A)
    z,e,h,window=initial()
    early=0
    if len(sys.argv)==1:
        early,_,_,_,add=map(int,row("lowexception_earlyprice.txt","early ").split()[1:])
        assert 251<=early<=503 and 52<=e<=56
        print("early",early,add)
        z+=F(add,A)
    else:
        assert sys.argv[1:]==["preliminary"]
    H,W,owner,budget=data(e);U=rough_prefix()
    n,d=map(int,row("lowexception_height.txt","height ").split()[1:])
    height=F(n,d)
    index=F(int(row("lowexception_index.txt","price ").split()[-1]),S)
    rough=F(int(row("lowexception_rough.txt","allow 20 ").split()[2]),S)
    p=z+5*owner
    unowned=z+5*(sum(window.values())+H[1][h+1])
    print("nocarry",ceil((unowned-z)*A),floor((p-unowned)*A))
    print("base",ceil(p*A),ceil(unowned*A),ceil(budget*A),ceil(height*A),ceil(index*A),ceil(rough*A))
    for b in (220,222,224,226,228):
        charge=F(int(row("lowexception_tail.txt",f"all {b} ").split()[-1]),S)
        print("extend",b,ceil(A*charge))
    extra=budget+height+index+rough
    print("rate alpha premium_near premium_sieved rough_sieved smooth_after95 rough_after95 owner_sum tier_sum plain_sum height_sum index_sum full_sum")
    cases=[(F(1,10),F(1)),(F(1,9),F(1)),(F(23,200),F(1))]
    cases+=[(F(1,8),k) for k in [F(1,8),F(1,4),F(1,2),F(3,4),F(1),F(5,4),F(3,2),F(2)]]
    cases+=[(F(1,7),F(1))]
    for exponent,alpha in cases:
        cap=allcaps(exponent,alpha)
        v=evaluate(cap,e,h,window,H,W,U,early)
        a=p+sum(v)
        print("price",exponent,alpha,*(ceil(A*x) for x in (*v,a,a+budget,unowned+sum(v),a+budget+height,a+extra-rough,a+extra)))
    for kind in ("fixed","mixed"):
        high=allcaps(F(1,8),F(1))
        for x in [1,3,5,7,15,31,63,127,191,241,251,257,263,271,281,293,307]:
            cap={j:F(min(x,241) if j<=46 else x) for j in range(41,256)}
            if kind=="mixed":
                if x<=63:continue
                cap={j:max(v,high[j]) for j,v in cap.items()}
            v=evaluate(cap,e,h,window,H,W,U,early)
            a=p+sum(v)
            print(kind,x,*(ceil(A*t) for t in (a,a+budget,a+budget+height,a+extra-rough,a+extra)))
    cutoffs()
if __name__=="__main__":
    assert __debug__
    main()
