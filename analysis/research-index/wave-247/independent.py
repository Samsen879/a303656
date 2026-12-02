from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
import os

sharp=F(505,1000)*F(198,100)-1
smooth=F(509,1000)*F(196,100)+F(1,600)-1
assert (sharp,smooth)==(-F(1,10000),-F(13,18750))
assert -sharp/2>F(1,25000) and -smooth/2>F(1,4000)
assert F(505,1000)*F(101,100)-F(1,2)<F(1,2)
assert F(509,1000)*F(102,100)-F(1,2)<F(1,2)
assert 2*F(505,1000)-1+sharp/2>0
assert 2*F(509,1000)-1+smooth/2>0
W=216*prod((7,19,31,11,71))
a=1339546211%W
X,Y,q,g=10**15,100000*W,43,65
shifts=[3**c+5**8 for c in (10,12,16)]
def crt(x,A,y,B):
    h=gcd(A,B)
    if (y-x)%h:
        return None
    k=(y-x)//h*pow(A//h,-1,B//h)%(B//h)
    return x+A*k,A*(B//h)
for b,want in ((1,(0,222,7)),(5,(44,22,5)),(13,(12,6,4))):
    count=[0,0,0]
    for u,v in product(shifts,repeat=2):
        if u==v:
            continue
        right=crt(a,W,v,g*q)
        for p in range(500//b+1,1000//b+1):
            if p%4!=3 or gcd(p,W*g*q)!=1 or any(p%d==0 for d in range(2,isqrt(p)+1)):
                continue
            case=crt(*right,u,b*p)
            if case is None:
                assert (v-u)%gcd(g,b)
                count[0]+=1
            else:
                root,period=case
                assert period==W*g*b*p*q//gcd(b,g)
                count[1]+=1
                count[2]+=(X+Y-root)//period-(X-root)//period
    assert tuple(count)==want
    print("native CRT",b,*count)
print("corrected Theta exponents",sharp,smooth)

E=F(291803558458345998,10**24)
beta=F(271012667259755671613,10**24)/(1-E)
t=F(8,225)*F(23,4)*beta/F(123,10)
C=F(2,3)*2**98
phi=F(193,100)*F(2350,36)*(F(25,3)/C+F(1475,216)/C**2)
f=1+F(1,10**18)
room=F(45320038,10**18)*t/(2*f)-3*F(1,2**220)
ratio=room**2/(F(225,10**6)*phi)
assert F(93189,10**7)<ratio<F(93190,10**7)
p,delta=F(1,2048),F(3,2**40)
assert (30*13*W/C)**2+p*(1-p)*delta**2 < phi
assert F(4,3)*p*(1-p)*delta*10**18/t>394000000
print("localized energy ratio lower ticks",ratio.numerator*10**10//ratio.denominator)

os.chdir(Path("sources/2120"))
raw=Path("wave242_opp.py").read_text()
ns={}
exec(raw.split("\ndef join(ps,ls):",1)[0],ns)
splitters=(16417,40801,149873,205633,651169,1155169,1326817,2084833)
flat=[]
for v,e in ns["Q"]:
    q=next((p for p in splitters if v%p==0),None)
    flat.extend([(q,1),(v//q,1)] if q else [(v,e)])
p,q=ns["F"][-2:]
mod=p*q
height=2*ns["V"]-min(v[1] for v in ns["good"].values())
S=ns["S"]
generators=[]
for x,e in flat:
    h=int(x%8 in (3,5))
    while 3**(h+2)<=x:
        h+=2
    k,=(j for j in (h,h+2) if S*(x*x+3**(2*j))<=height*x*3**j)
    generators.append((pow(x,2,mod)*pow(9,-k,mod)%mod,e))
def stock(seq):
    out={1}
    for base,n in seq:
        out={v*pow(base,j,mod)%mod for v in out for j in range(n+1)}
    return out
left=[pow(x,-1,mod) for x in stock(generators[:13])]
right=stock(generators[13:])
visited=checked=upper=0
for _,L,ws in ns["good"].values():
    parity=int(L%128==4)
    for address in range(46182+parity,46195,2):
        visited+=1
        upper+=address>46188
        scale=pow(9,-address,mod)
        for a,b in product(*ws[-2:]):
            target=(b+q*((a-b)*pow(q,-1,p)%p))*scale%mod
            assert all(target*x%mod not in right for x in left)
            checked+=1
assert visited-upper==52
print("full-band native join",visited,checked,"reciprocal representatives",visited-upper)
