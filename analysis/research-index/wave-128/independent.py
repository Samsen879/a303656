"""Independent split-5 profile, soft stop, and local algebra controls."""
from ast import Assign, Name, literal_eval, parse
from collections import Counter
from fractions import Fraction as F
from itertools import product
from json import loads
from math import comb
from pathlib import Path

t=F(7,5)
for h,v in product((F(0),t/2,t,2*t),(F(0),t/3,t,3*t)):
    f=max(0,1-h/t)
    rhs=(v-h)**2/t**2+f*f-2*f*(v-h)/t
    assert rhs==((1-v/t)**2 if h<t else (v-h)**2/t**2)
    assert int(v==0)<=rhs

def orbit(base,mod):
    seen={}
    x=1
    while x not in seen:
        seen[x]=len(seen)
        x=x*base%mod
    return tuple(seen)[seen[x]:]
def norm(mod):
    counts=Counter(x*x%mod for x in range(mod))
    ans=Counter()
    for a,b in product(counts,repeat=2):
        ans[(a+b)%mod]+=counts[a]*counts[b]
    return ans

K,small7,small5=(norm(n) for n in (216,7,5))
a,b=(orbit(base,7560) for base in (3,5))
for r in (71,179):
    targets=Counter()
    for x,y in product(a,b):
        targets[(x+y)%35]+=K[(r-x-y)%216]
    H=[[sum(F(w*small7[(i-s)%7]*small5[(j-s)%5],7560*len(a)*len(b))
          for s,w in targets.items()) for j in range(5)] for i in range(7)]
    coarse=[sum(row)/5 for row in H]
    assert sorted(coarse[i] for i in (0,2,4))==[F(166,189)]*2+[F(113,126)]
    assert sum((H[i][j]-coarse[i])**2 for i in (0,2,4) for j in range(5))/35==F(335369,16669800)
    assert all(sum(row[j]-c for j in range(5))==0 for row,c in zip(H,coarse))
print("1616 exact common-label high-zone split-5 increment both slices")

w,s=3*2**364,1209
C,x=2**(s-1),2**s
qlog=2*w*w
log2cap=F(7,10)
U0=2**427
raw=F(18480+160000*U0*(1+2*(s-1)*log2cap)+25000*w*U0,C)
raw+=F(50000,U0)*(5+2*427*log2cap)
assert max(100+10*2**257-x//32,7+2*qlog-x//2,6+3*qlog-x)<-500
assert raw+3*F(1,2**500)<F(1,2**400)
U=2**512
mismatch=F(900000*w*U*U,C*C)+F(14416,U)*(5+2*512*log2cap)+F(16384*w,C)
assert mismatch<F(1,2**486)
assert max(10+qlog-x//2,10+2*qlog-x)<-500
assert 217*(F(1,2**243)+2*F(1,2**500))<F(1,2**234)
assert qlog+217-x<-60
z=F(6,5)*2**114
assert z**16>w**5
A=2*F(11,10)*216*12*z
D=217*(F(315*372,w)+F(1,2**400))
tau=F(1,2**155)
soft=A*tau/3+D/tau**2+F(1,2**78)
delta=F(151,10**11)
assert soft<delta
rows=loads(Path("sources/1592/slice-totals.json").read_text())
assert [(row["slice"],row["addresses"]) for row in rows]==[(i,3220063) for i in range(216)]
v=[int(row["score"]) for row in rows]
assert [i for i,x in enumerate(v) if x==max(v)]==[71,179]
assert sum(v)==155940044968311763172
den=3220063*10**15
eps=F(1,10**18)
new=[F(score,den)+eps+delta for score in v]
avg=sum(new)/216+eps
up=lambda x:-(-x.numerator*10**18//x.denominator)
assert tuple(map(up,(max(new[::2]),max(new[1::2]),avg)))==(
    225003356400802,226888475867680,224203537299180)
print("1616 all 216 frozen scores directly reaggregated, independent signed stop")

# Alternate cyclotomic residue calculations use cyclic coefficients.
def mul(a,b):
    values=[0]*7
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            values[(i+j)%7]+=u*v
    return tuple(x%3 for x in values)
def add(a,b,sgn=1):
    return tuple((a[i]+sgn*b[i])%3 for i in range(7))
def fold(a):
    return tuple(sum(x for i,x in enumerate(a) if i%7==j)%3 for j in range(7))
def character(a):
    z=(1,0,0,0,0,0,0)
    n=364
    while n:
        if n&1:z=mul(z,a)
        a=mul(a,a)
        n//=2
    return tuple((v-z[6])%3 for v in z[:6])
rels=([3,2,1,6,3,5,7,0,7],[0,6,6,2,2,4,7,2],[0,6,5,0,4,6,6,1])
a,b,c=map(fold,rels)
d=mul((1,2,0,0,0,0,0),add(mul(b,b),mul(c,c)))
assert character(d)==(2,0,0,0,0,0)
assert character(add(d,mul(a,a),-1))==(1,0,0,0,0,0)
assert character((1,2,1,2,0,0,0))==(1,0,0,0,0,0)
G0=3**540-3**113+7986363
g=lambda u:u**27-u**20+G0
t=5**10
assert [x for x in range(81) if x%3==1 and g(x)%81==0]==[67]
assert (t-67)//9%9==4 and t%27==22
C,rem=divmod(g(t),441*39929)
assert not rem and C%3!=0
print("1612 independent cyclotomic characters, simple root, and literal C mod 3")

def matrix(coords,b):
    cols=[[0]*i+list(f)+[0]*(b-i) for f in coords for i in range(b+1)]
    return list(map(list,zip(*cols)))
def det(A):
    A=[row[:] for row in A]
    prev,sign=1,1
    for k in range(len(A)-1):
        i=next((i for i in range(k,len(A)) if A[i][k]),None)
        if i is None:
            return 0
        if i!=k:
            A[i],A[k]=A[k],A[i]
            sign=-sign
        p=A[k][k]
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                A[i][j],r=divmod(p*A[i][j]-A[i][k]*A[k][j],prev)
                assert not r
            A[i][k]=0
        prev=p
    return sign*A[-1][-1]
def evalshift(f,alpha,mod):
    return [sum(comb(j,i)*f[j]*alpha**(j-i) for j in range(i,len(f)))%mod
            for i in range(len(f))]
src=Path("sources/1617/verify.py").read_text()
for node in parse(src).body:
    if isinstance(node,Assign) and isinstance(node.targets[0],Name) and node.targets[0].id=="fixtures":
        fixtures=literal_eval(node.value)
for sign,corank,word in fixtures:
    values=list(map(int,word))
    u,v=values[:2]
    pp,qq,D=values[2:18],values[18:34],values[34:51]
    coords=[evalshift(f,-67,9) for f in (D,[3*u]+pp,[3*v]+qq)]
    determinant=det(matrix(coords,7))
    assert determinant%3**corank==0 and determinant%3**(corank+1)!=0
print("1617 independent exact determinant valuations for both degenerate mod-9 lifts")
