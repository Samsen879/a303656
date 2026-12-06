#!/usr/bin/env python3
"""Independent companion-matrix replay for the normalized full-B ideal.

The proof of the infinite ideal identity is in the accompanying note.
This replay does not decide the original H_B.
"""
from math import gcd
import json

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
P=(-9857,-71)
K=(48227026473197672203951,-53310335939025476975)

def reduce(x,mod):
    return x if mod is None else tuple(t%mod for t in x)
def add(x,y,mod=None):return reduce((x[0]+y[0],x[1]+y[1]),mod)
def sub(x,y,mod=None):return reduce((x[0]-y[0],x[1]-y[1]),mod)
def mul(x,y,mod=None):
    return reduce((x[0]*y[0]-49284*x[1]*y[1],
                   x[0]*y[1]+x[1]*y[0]-356*x[1]*y[1]),mod)
def mm(a,b,mod):
    return tuple(add(mul(a[2*i],b[j],mod),mul(a[2*i+1],b[2+j],mod),mod)
                 for i in range(2) for j in range(2))
def companion(x,n,mod=None):
    a=(reduce(x,mod),reduce((-1,0),mod),(1,0),(0,0))
    out=((1,0),(0,0),(0,0),(1,0))
    while n:
        if n&1:out=mm(out,a,mod)
        a=mm(a,a,mod);n//=2
    return out
def D(n,mod=None):
    a=companion((0,1),abs(n),mod)
    return add(a[0],a[3],mod)
def C(n,x=(0,1),mod=None):
    assert n>0 and n%2
    a=companion(x,(n-1)//2,mod)
    return add(a[0],a[2],mod)
def qstar(B,mod=None):
    assert B%25==0 and B%125 and B%2
    return mul(mul(P,K,mod),C(B//25,D(25,mod),mod),mod)
def pell(n,mod=None):
    def pm(x,y):
        return reduce((x[0]*y[0]+250*x[1]*y[1],
                       x[0]*y[1]+x[1]*y[0]),mod)
    a=(39480499,2496966);out=(1,0)
    while n:
        if n&1:out=pm(out,a)
        a=pm(a,a);n//=2
    return out
def W(z):return 100*z**4+36*z*z+5
def hgen(c,g,mod=None):return sub(D(c,mod),(2*pell(2*g,mod)[0],0),mod)
def columns(f,h,mod=None):return f,mul((0,1),f,mod),h,mul((0,1),h,mod)
def minors(cols,mod=None):
    return [reduce((cols[i][0]*cols[j][1]-cols[i][1]*cols[j][0],0),mod)[0]
            for i in range(4) for j in range(i)]
def vp(n,p):
    assert n
    k=0
    while n%p==0:k+=1;n//=p
    return k
def index_vp(f,h,p,precision):
    md=p**precision
    vals=[vp(x,p) if x else precision for x in minors(columns(f,h,md),md)]
    assert min(vals)<precision
    return min(vals)

# The integer literals in the circuit are checked by ordinary exact arithmetic.
assert C(5)==tuple(5*x for x in P)
assert C(5,D(5))==tuple(5*x for x in K)
assert C(25)==tuple(25*x for x in mul(P,K))
assert reduce(P,5)==(3,4) and reduce(K,5)==(1,0) and D(25,5)==(2,0)

g=gcd(E,S);B=S//g;e=E//g;c=pow(e,-1,B)
assert g==600836544 and B%125==100 and (B//25)%5==4
assert qstar(B,5)==(2,1)
assert (2+2)%5!=0
assert qstar(B,2)[0]==1
assert index_vp(qstar(B,32),hgen(c,g,32),2,5)==0
assert index_vp(qstar(B,3125),hgen(c,g,3125),5,5)==0
assert gcd(W(pell(E,S)[1]),S)==1

# Full exact integer ideal indices on real Pell input controls.
small=[]
for ee,ss in ((2,50),(6,50),(14,150),(22,350),(26,450),(4,575)):
    gg=gcd(ee,ss);bb=ss//gg;cc=pow(ee//gg,-1,bb)
    w=W(pell(ee)[1]);H=gcd(w,pell(ss)[1])
    assert gcd(w,ss)==1
    f=qstar(bb);h=hgen(cc,gg)
    assert C(bb)==tuple(25*x for x in f)
    idx=0
    for d in minors(columns(f,h)):idx=gcd(idx,d)
    assert idx==H
    small.append({'E':ee,'S':ss,'index':idx,'scalar_gcd':H})
assert all(x['index']==1 for x in small[:-1]) and small[-1]['index']==137

# Actual protected 66587 subfamily, with the COMPLETE enlarged B.
ep=E+1725*S;sp=2561*S;gp=gcd(ep,sp);bp=sp//gp
assert gp==g and bp==2561*B
cp=pow(ep//gp,-1,bp);p=66587;md=p**3
assert vp(W(pell(ep,md)[1])%md,p)==1
assert vp(pell(sp,md)[1],p)==1
shifts=(0,61373,61374,61375)
depths=[]
for j in shifts:
    depth=index_vp(qstar(bp,md),hgen(cp+j*bp,gp,md),p,3)
    assert depth==1
    depths.append(depth)

print(json.dumps({'status':'PASS','scope':'exact normalized ideal controls; original H_B UNKNOWN',
                  'original_conductor_index_valuations':{'2':0,'5':0},
                  'exact_small_controls':small,
                  'actual_66587_shifts':shifts,'normalized_depths':depths},indent=2))
