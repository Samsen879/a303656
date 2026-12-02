#!/usr/bin/env python3
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from math import gcd
import sys

split_archive=Path(sys.argv[1]).read_bytes()
assert sha256(split_archive).hexdigest()=="28b1531ace15a163ca8397391399d2b0db9757a4156af555df8cd1aa7cbd8bac"
with ZipFile(BytesIO(split_archive)) as archive:
    parent_bytes=archive.read("D13_fixed_U_qp2_singleton_low.zip")
    source=archive.read("verify_qp2_low_prime_split.py").decode()
source=source[:source.index("\ndef check_residue(row):")]
needle="\nsource_file=Path(sys.argv[1]).read_bytes()\n"
assert source.count(needle)==1
exec(source.replace(needle,"\nsource_file=parent_bytes\n"))
assert FROZEN_REPOSITORY=="Samsen879/a303656"
assert FROZEN_MAIN=="21ca85cc4eb2058ea165ceedabeb60425532a54d"

def vp(x,p):
    assert x!=0
    n=0
    while x%p==0:
        x//=p;n+=1
    return n
def prime_support(n):
    out=[]
    d=2
    while d*d<=n:
        if n%d==0:
            out.append(d); n//=d
            while n%d==0:n//=d
        d+=1
    if n>1:out.append(n)
    return tuple(out)
def trace_at(e,p,h=1):
    m=p**h
    r=vp(e,p)
    assert r<=vp(N,p)
    return ((g%m)*((N//p**r)%m)*pow(e//p**r,-1,m)-13*(H%m)*e)%m
def rad_at(e,p,a=0,b=0):
    m=p**(1+max(a,b))
    rr=trace_at(e,p,1+max(a,b))
    left=(sigma-rr*rr)%m
    right=(sigma+52*A-rr*rr)%m
    assert left%p**a==right%p**b==0
    return (left//p**a%p,right//p**b%p)
def square0(v,p):
    return v%p==0 or pow(v%p,(p-1)//2,p)==1
def units(v,p):
    return all(x and square0(x,p) for x in v)
def signature(e,p):
    if p==17:
        a,b=(0,2) if vp(e,p)==1 else (0,0)
    else:
        a,b=0,0
    return (a,b),rad_at(e,p,a,b)

# Replay the two literal square equations over every stride prime.
rows_table={
 (17,31):(480,(17,19),1,(9,2),(11,11)),
 (193,30):(240,(19,),None,None,(1,1)),
 (289,31):(480,(17,19),2,(13,4),(4,4)),
 (769,29):(240,(17,),0,(8,16),None),
 (769,30):(240,(19,),None,None,(16,16)),
 (769,31):(480,(17,19),0,(8,16),(16,16)),
 (769,32):(160,(17,),0,(8,16),None),
 (769,33):(160,(19,),None,None,(16,16)),
 (769,35):(240,(17,19),0,(8,16),(16,16)),
 (3281,29):(240,(17,),1,(9,1),None),
 (3281,32):(160,(17,),1,(9,1),None),
 (6529,30):(240,(19,),None,None,(4,4)),
 (6529,33):(80,(19,),None,None,(4,4)),
 (13073,29):(240,(17,),1,(9,9),None),
 (13073,30):(240,(19,),None,None,(16,16)),
 (13073,32):(80,(17,),1,(9,9),None),
 (13073,33):(80,(19,),None,None,(16,16)),
}
assert set(rows_table)==set(after)
assert tuple(x%32 for x in (g*N,13*H,sigma,sigma+52*A))==(25,13,20,20)
assert vp(A,2)==4 and vp(A,3)==22610
assert vp(N,17)==2 and (sigma+52*A)%17**3==17**2
assert (vp(N,2),vp(N,3),vp(N,11),vp(N,13),vp(N,19),vp(N,41))==(0,0,0,0,0,0)
assert sigma%13==(sigma+52*A)%13==0
assert vp(52*A,13)==2
rect_B=3**92378
rect_C=3**22610
rect_U=rect_B+sigma//26
assert sigma%26==0 and 2*A==rect_B-rect_C and 2*g*H*N==rect_B+rect_C
# Independent ordered-real endpoint control.  Between these endpoints R decreases.
M0=g*N
assert 0<M0-13*H*EU**2
assert (M0-13*H*EL**2)**2<sigma*EL**2

def lift_roots(v,p,depth):
    roots=[0]
    m=1
    for _ in range(depth):
        roots=[r+m*j for r in roots for j in range(p)
               if ((r+m*j)**2-v)%(m*p)==0]
        m*=p
    return roots

def signed_coordinates(e,p,expected_j):
    # Construct a local finite-precision original-axis solution with a guard digit.
    depth=7 if p in (2,3) else 4
    m=p**depth
    h=depth+2
    rr=trace_at(e,p,h)
    left=(sigma-rr*rr)%p**h
    upper=(sigma+52*A-rr*rr)%p**h
    ls,ms=lift_roots(left,p,h),lift_roots(upper,p,h)
    if p==13:
        ls=[x for x in ls if (x+5*rr)%13==0]
        ms=[x for x in ms if (x+5*rr)%13==0]
    ll,mm=ls[0],ms[0]
    if p==3:
        assert vp(ll,p)==vp(mm,p)==expected_j
    def div_exact(x,d):
        vv=vp(d,p)
        assert x%p**vv==0
        return x//p**vv*pow(d//p**vv,-1,m)%m
    def plus(a,b):
        return ((a[0]+b[0])%m,(a[1]+b[1])%m)
    def times(a,b):
        return ((a[0]*b[0]-a[1]*b[1])%m,(a[0]*b[1]+a[1]*b[0])%m)
    def scale(a,k):
        return (a[0]*k%m,a[1]*k%m)
    def norm(a):
        return (a[0]**2+a[1]**2)%m
    a=div_exact(mm-ll,26)
    b=div_exact(mm+ll,2)
    d=H*e%m
    v=vp(e,p)
    t=g*(N//p**v)*pow(e//p**v,-1,m)%m
    assert (a*b-A)%m==0 and (d*t-g*H*N)%m==0
    if p==2:
        assert vp(a,2) in (1,3)
    w=(div_exact(3*ll+2*rr,26),div_exact(3*rr-2*ll,26))
    wa=plus(w,(3*a,-2*a))
    wd=plus(w,(2*d,3*d))
    top=plus(wa,(2*d,3*d))
    assert tuple(2*norm(x)%m for x in (w,wa,wd,top))==tuple(
        x%m for x in (rect_U-rect_B,rect_U-rect_C,rect_U+rect_C,rect_U+rect_B))
    neg,pos=scale(times(w,top),2),scale(times(wa,wd),2)
    assert norm(neg)==(rect_U**2-rect_B**2)%m and norm(pos)==(rect_U**2-rect_C**2)%m
    assert plus(pos,scale(neg,-1))==(24*a*d%m,10*a*d%m)

compatible_tests=0
samples=0
for key,rows in sorted(after.items()):
    nlines,extra,h17,expected17,expected19=rows_table[key]
    assert len(rows)==nlines
    places=(2,3,11)+extra+(41,)
    for s,i,j,side,u,v,a,b,count in rows:
        e=F*s*a
        # b is the step in ell, not the right-hand minus factor.
        assert prime_support(b)==places and b%32==0 and e%96==side
        assert b%3**(2*j+1)==0
        assert rad_at(e,3,2*j,2*j)==(1,1)
        rr=trace_at(e,2,5)
        assert rr==12 and ((sigma-rr*rr)%32,(sigma+52*A-rr*rr)%32)==(4,4)
        assert units(rad_at(e,11),11) and units(rad_at(e,41),41)
        if expected17:
            assert vp(e,17)==h17
            assert signature(e,17)==((0,2 if h17==1 else 0),expected17)
            assert units(expected17,17)
        if expected19:
            assert signature(e,19)==((0,0),expected19) and units(expected19,19)
        compatible_tests+=len(places)
    # 13 is an extra control for Gaussian integrality, not one of the step primes.
    first=rows[0]
    e0=F*first[0]*first[-3]
    for pp in (*places,13):
        e_sample=e0
        if pp==13 and e_sample%13==0:
            assert first[-1]>=2
            e_sample+=F*first[0]*first[-2]
        signed_coordinates(e_sample,pp,first[2])
        samples+=1
    print("STRIDE_SATURATION",key,nlines,places,h17,expected17,expected19,0,flush=True)

for pp in (2,3,11,13,17,19,41):
    signed_coordinates(actual_negative,pp,2)
    samples+=1
assert N%actual_negative==0
rr=g*(N//actual_negative)-13*H*actual_negative
assert rr>0
qq=sigma-rr*rr
assert qq>0 and all(isqrt(x)**2!=x for x in (qq,qq+52*A))
print("STRIDE_SATURATION_TOTAL",len(after),sum(map(len,after.values())),compatible_tests,samples,0,flush=True)

assert compatible_tests==22080 and samples==113

def rad_depth(e,p,depth,a,b):
    h=depth+max(a,b)
    m=p**h
    r=trace_at(e,p,h)
    q1=(sigma-r*r)%m
    q2=(sigma+52*A-r*r)%m
    assert q1%p**a==q2%p**b==0
    return (q1//p**a%p**depth,q2//p**b%p**depth)

# Exact projection at the missing order prime.  The old stride must be enlarged.
# Unit leaves need no more lifts.  The only zero leaves here are at 17, with
# one simple zero in the left radicand and a square unit in the right.
def exact_projection(s,pp,rows):
    mmax=max(row[-1] for row in rows)
    aa,bb=signature(F*s,pp)[0]
    divisions=[]
    terminal=[]
    init_units=[]
    init_roots=[]
    for u in range(1,pp):
        pair=rad_depth(F*s*u,pp,1,aa,bb)
        if not all(square0(v,pp) for v in pair):
            continue
        if all(pair):
            init_units.append(u)
            divisions.append((u,pp))
            continue
        assert pp==17 and (aa,bb)==(0,0) and pair==(0,8)
        init_roots.append(u)
        # R = -13 H F s ell modulo 17 here, with a unit coefficient.
        assert (-2*(13*H*F*s)**2*u)%pp
        pwr=pp
        d=1
        root=u
        while pwr<=mmax:
            z=[]
            for j in range(pp):
                r0=root+j*pwr
                L,M=rad_depth(F*s*r0,pp,d+1,0,0)
                assert L%pwr==0 and M%pp==8
                unit=L//pwr
                if not unit:
                    z.append(r0)
                elif d%2==0 and square0(unit,pp):
                    divisions.append((r0,pwr*pp))
            assert len(z)==1
            root=z[0]
            d+=1
            pwr*=pp
        terminal.append((root,pwr))
    kept=0
    labels=0
    final_candidates=0
    accepted_tails=0
    weight=0
    before=sum(row[-1] for row in rows)
    for row in rows:
        a,b,n=row[-3:]
        assert gcd(b,pp)==1
        for u,mm in divisions:
            x=intersect_class(a,b,n,u,mm)
            if x:
                labels+=1
                kept+=x[-1]
                weight+=isqrt(x[-1]-1)+1
        for u,mm in terminal:
            x=intersect_class(a,b,n,u,mm)
            if x:
                ell,_,count=x
                assert count==1 and ell%pp!=0
                final_candidates+=1
                e=F*s*ell
                num=sigma*e**2-(g*N-13*H*e**2)**2
                if num==0 or (vp(num,pp)%2==0 and square0(num//pp**vp(num,pp),pp)):
                    accepted_tails+=1
                    labels+=1
                    kept+=1
                    weight+=1
    return (before,labels,kept,weight,tuple(init_units),tuple(init_roots),
            tuple(terminal),final_candidates,accepted_tails)

exact_ledger={}
for (s,i),rows in sorted(after.items()):
    extras=rows_table[s,i][1]
    absent=set((17,19))-set(extras)
    assert len(absent)<=1
    if not absent:
        n=sum(row[-1] for row in rows)
        w=sum(isqrt(row[-1]-1)+1 for row in rows)
        exact_ledger[s,i]=(0,(n,len(rows),n,w,(),(),(),0,0))
    else:
        pp=next(iter(absent))
        exact_ledger[s,i]=(pp,exact_projection(s,pp,rows))
    print("EXACT_OUTSIDE_STRIDE",s,i,*exact_ledger[s,i],flush=True)
print("EXACT_OUTSIDE_STRIDE_TOTAL",tuple(sum(row[d] for _,row in exact_ledger.values())
      for d in (0,1,2,3,7,8)),flush=True)

expected_projection={
 (17,31):(0,480,722071857395),
 (193,30):(17,11968,192573280318),
 (289,31):(0,480,42474815142),
 (769,29):(19,3360,111738037746),
 (769,30):(17,10992,48331135373),
 (769,31):(0,480,15962576823),
 (769,32):(19,2240,12278905244),
 (769,33):(17,6656,5311113767),
 (769,35):(0,240,7981288411),
 (3281,29):(19,3360,26189134714),
 (3281,32):(19,2240,2877926888),
 (6529,30):(17,9739,5692547561),
 (6529,33):(17,3599,5066992902),
 (13073,29):(19,3360,6572825762),
 (13073,30):(17,2400,4694875547),
 (13073,32):(19,1120,5850537206),
 (13073,33):(17,800,4178955151),
}
assert {key:(p,rec[1],rec[2]) for key,(p,rec) in exact_ledger.items()}==expected_projection
assert tuple(sum(row[d] for _,row in exact_ledger.values()) for d in (0,1,2,3,7,8))==(
    1749609443049,63514,1219846805950,91418232,401,93)
print("QP2_STRIDE_SATURATION_VERIFIED",22080,113,529762637099,flush=True)
