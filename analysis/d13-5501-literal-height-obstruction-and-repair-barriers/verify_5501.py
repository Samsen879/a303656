from ast import literal_eval
from bisect import bisect_left
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, log, prod
from pathlib import Path
from runpy import run_path
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
pins={
    "axes.json":"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "verify_axes.py":"f3093ab854e955aa8bd15d6e84f62e4d6536efb47d0397fef4ffb6de5869b364",
    "compact_stock.txt":"5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
    "compact_origin_certificate.py":"5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d"}
for k,v in pins.items():
    assert sha256((root/k).read_bytes()).hexdigest()==v
src=run_path(str(root/"verify_axes.py"))
B,C,A,S,E,F,I=[src[k] for k in "B C A S E F I".split()]
atoms=run_path(str(root/"compact_origin_certificate.py"))["atoms"]
P,Q=F[-2:]
m=22610
V=isqrt(2*B*B+25)
H=26*(V-B)
N=69757
n=38*N
assert Q-1==2*n and gcd(38,N)==1
assert A%Q==0 and A%Q**2 and S%Q==Q-1
assert A%13==0 and A%13**2 and -2*S*pow(3*(A//13),-1,13)%13==5
def logs(g,n,p):
    out={}
    r=1
    for i in range(n):
        out[r]=i
        r=r*g%p
    assert len(out)==n and r==1
    return out
L=logs(pow(4,38,Q),N,Q)
L13=logs(2,12,13)
L16={s*3**i%16:i for i,s in product(range(4),(1,-1))}
trace={13*S*(pow(9,k,Q)+pow(9,-k,Q))%Q for k in range(38)}
cut={(26*s-r)%Q for s,r in product((1,-1),trace)}-{0}
orbit=Counter(pow(t,38,Q) for t in cut)
assert (len(trace),len(cut),len(orbit),set(orbit.values()))==(20,38,19,{2})
assert all(pow(t,(Q-1)//2,Q)==1 for t in cut)
for k,row in enumerate(src["axes"]):
    a=int(row["a_hex"],16)
    b,rem=divmod(A,a)
    assert not rem and (169*a*a+b*b)%Q==(4011147,1241798)[k] and (169*a*a+b*b)%Q not in cut
assert 16*13*73*P*Q*C*prod(q**c for q,c in atoms)==A
assert len(atoms)==168 and all(gcd(q,2*3*13*Q)==1 for q,c in atoms)
total=prod(c+1 for q,c in atoms)
assert total==3*2**167
def log_pair(x):
    x%=Q
    assert pow(x,(Q-1)//2,Q)==1
    return L[pow(x,38,Q)],int(pow(x,(Q-1)//4,Q)==Q-1)
def table(q):
    return L[pow(q,76,Q)], L13[q%13]%4, (int(pow(q,(Q-1)//2,Q)==Q-1)-L16[q%16])%2

stock=[(int(q,16),cap) for q,cap in literal_eval((root/"compact_stock.txt").read_text())]
assert C*prod(q**c for q,c in stock)==S
def comp(i,part):
    z=1
    for q,c in part:
        i,e=divmod(i,c+1)
        z*=q**e
    assert not i
    return z
d=comp(587364,stock[:19])*comp(139218,stock[19:])
t,rem=divmod(S,d)
assert not rem and d%3
W=5501
W2=W*W
R=(169*d*d+t*t)%W2
AR=A%W2
assert (AR,R)==(9091100,30063202)
assert all(W%i for i in range(2,isqrt(W)+1)) and W-1==4*5**3*11
lg=logs(4,2750,W)
assert lg[9]==2375 and gcd(lg[9],2750)==125
bad={}
targets={}
for a0 in range(1,W):
    b0=AR*pow(a0,-1,W2)%W2
    U=(169*a0*a0+b0*b0+R)*pow(26,-1,W2)%W2
    rr=[(pow(U,2,W2)-pow(3,e,W2))%W2 for e in E]
    if [(r%W==0) for r in rr]!=[bool((i&4).bit_count()%2) for i in range(1,8)]:
        continue
    slope=2*(169*a0-AR*AR*pow(a0,-3,W))*pow(26,-1,W)%W
    digits=[-(r//W)*pow(2*U*slope,-1,W)%W for i,r in enumerate(rr,1) if (i&4).bit_count()%2]
    assert len(set(digits))==4 and U%W in (1,W-1)
    bad[a0]=sorted(digits)
    targets[lg[a0*a0%W]]=1 if U%W==1 else -1
assert targets=={853:1,2601:1,1418:-1,2036:-1}
assert bad=={
    513:[150,2019,2965,5141],939:[179,2372,3209,4838],
    2009:[509,1970,2681,4894],2534:[1387,1810,3753,3761],
    2967:[1739,1747,3690,4113],3492:[606,2819,3530,4991],
    4562:[662,2291,3128,5321],4988:[359,2535,3481,5350],
}
assert pow(3,42636,W2)==1+1552*W
print("W5501",targets,sorted(bad.items()))

p=11
assert (A%p,S%p,d%p,t%p)==(2,3,5,5)
assert (169*d*d+t*t)%p==4
sq=(1,3,4,5,9)
bad11={pow(3,e,p) for e in E}
tab={x:(1+x+pow(x,-1,p))%p for x in sq}
assert bad11=={1,3,5} and [x for x in sq if tab[x]**2%p not in bad11]==[1,3,4]
J=42636*W*P*Q
assert all(pow(3,J,w*w)==1 for w in (P,Q,W)) and pow(3,J,13)==1 and J%4==0
assert all(sum(tab[x*pow(9,J*k,p)%p]**2%p not in bad11 for k in range(5))==3 for x in sq)
print("I11",tab,sorted(bad11))

menu=atoms[:44]
extra=atoms[44:48]
free=prod(q**c for q,c in menu)
ext=prod(q**c for q,c in extra)
ref=int(src["axes"][0]["a_hex"],16)
pivot=16*13*73*P*Q
of=ref//gcd(ref,pivot*free)
rf,rem=divmod(A//C,pivot*free*of)
assert not rem
base=rf//gcd(rf,ext)
assert extra==[(54163,1),(61561,1),(68477,1),(78031,1)]
assert (A//C)%(base*pivot*free*ext)==0
def verify(e,mask,i,j,k,sp,sq,sw,tag,fail,digest):
    r=prod(q for j,(q,_) in enumerate(extra) if (mask>>j)&1)
    a=base*(13*2*73**e*P*Q)*r*comp(i,menu[:22])*comp(j,menu[22:])*3**k
    b,rem=divmod(A,a)
    assert not rem and (a&-a)==2 and a%(3**(k+1)) and 0<k<m
    assert all(a%p==0 and a%p**2 and b%p for p in (P,Q))
    L,R=b-13*a,t-13*d
    x,rx=divmod(3*L+2*R,26)
    y,ry=divmod(3*R-2*L,26)
    assert rx==ry==0 and (6*x-4*y,4*x+6*y)==(L,R)
    U=B+2*(x*x+y*y)
    assert 26*U==169*(a*a+d*d)+b*b+t*t and (U%64,U%3)==(27,2)
    assert (U%P,U%Q,U%W)==(sp%P,sq%Q,sw%W)
    assert U>V and U%2**32==tag and sha256(format(U,"x").encode()).hexdigest()==digest
    def mul(x,y,r,s):
        return 2*(x*r-y*s),2*(x*s+y*r)
    G=mul(x,y,x+3*a+2*d,y-2*a+3*d)
    K=mul(x+3*a,y-2*a,x+2*d,y+3*d)
    assert sum(v*v for v in G)==U*U-B*B and sum(v*v for v in K)==U*U-C*C
    assert tuple(v-u for u,v in zip(G,K))==(24*a*d,10*a*d)
    rows=[]
    for j,p in enumerate(F,1):
        rr=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
        if all(r and (r%p==0)==bool((i&j).bit_count()%2) for i,r in enumerate(rr,1)):
            rows.append(p)
    assert rows==[W,P,Q]
    fails=tuple((i,p) for i,e in enumerate(E,1) for p in I if pow(U,2,p)==pow(3,e,p))
    assert fails==fail
    assert (a*a%11 in (1,3,4))==all(p!=11 for i,p in fails)
    print("HEIGHT_REJECT",tag,a%W2,a*a%11,U%11,10**18*(25+U*U)//(25+B*B),fails)
verify(1,11,5732520,4024483,22570,1,-1,-1,42623835,(),
       "652669b3e89c1d097996aca66c0e32f9ef11b6a95f7b584c5f5247c216c508a4")
verify(0,9,2727104,1427926,22582,-1,1,1,3786187035,((1,7),(3,7),(5,7),(7,7)),
       "fd44d5e877192aa5df887ee234fdd8e4a72ed331c560d0c761fab497122c92bb")
verify(1,7,2705827,2184818,22467,-1,-1,-1,2760076507,((1,11),(5,11)),
       "8adf898a6bcbba1d960b9e36ff15c6191309d49bf2645d134a0671e73db8b2c2")
