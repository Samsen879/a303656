"""Here: python3 -I -B -S code/pinaudit.py | cmp - code/receipts/pinaudit.txt"""
# Use only plain text and the standard library to check the combination in PINROW §5.
from fractions import Fraction as F
from math import ceil,prod,isqrt
from pathlib import Path
from collections import Counter
import sys
root=Path(__file__).resolve().parent/'receipts'
T=1<<80
def read(table,tag,zs,tilts):
    lines=iter((root/(table+'.txt')).read_text().splitlines())
    assert next(lines)=='length 10691 cuts 48 '+tag
    k,*high=next(lines).split()
    high=list(map(int,high))
    assert k=='high' and len(high)==27 and min(high)>0
    choices={}
    for z in zs:
        assert next(lines)=='z '+z
        for i,t in enumerate(tilts):
            w,l,n=next(lines).split()
            assert w=='tilt' and int(l)==t and 0<=int(n)<=10691 and (i or int(n)==10691)
        w,n,*v=next(lines).split()
        v=list(map(int,v))
        assert w=='band' and n=='48' and len(v)==27 and min(v)>0
        choices[F(z)]=v
    assert not list(lines)
    return high,choices

# Euler's phi via the least factor of every integer and its cofactor.
limit=1<<17
spf=[0]*limit
for k in range(2,isqrt(limit)+1):
    if not spf[k]:
        for v in range(k*k,limit,k):
            if not spf[v]:spf[v]=k
phi=[0,1]
for v in range(2,limit):
    p=spf[v] or v
    m=v//p
    phi.append(phi[m]*(p-int(m%p!=0)))
h=F(346574,10**6)
def odd(a):
    n=1<<a
    if a==0:return F(1),F(1)
    if a>16:
        y=F(162,125)*(h+(1+(a+1)*h)/n)
        return F(ceil(h*T),T),F(ceil(y*T),T)
    return tuple(F(sum((T-1)//(v if k==0 else phi[v])+1
                       for v in range(n+1,2*n,2)),T) for k in range(2))

def wheels():
    t=(root/'wheelspan.txt').read_text().splitlines()
    assert len(t)==10
    rows=[tuple(map(int,line.split())) for line in t[1:]]
    assert [r[0] for r in rows]==[5,7,11,13,17,19,23,29,31]
    M=prod(p for p,*_ in rows)
    L=prod(p-1 for p,*_ in rows)
    W=F(L,3*M)
    R=[]
    for p,m,f,lo,hi,s,b in rows:
        assert m*5*prod(q for q,*_ in rows if q>p)==M
        assert f*4*prod(q-1 for q,*_ in rows if q>p)==L
        assert 0<=s<m and 0<=b<m and lo<=0<=hi
        R.append((p,F(f+hi-lo,f),F(4*M*f,5*L*m)))
    return W,R

A=(0,1,2,3,4,6,8,12)
X,U=read('lateflat256','j 256 768',['3/2','5/4','7/4','11/8'],A)
Y,V=read('qpin48','pin',['3/2','11/8'],A)
Z,W=read('sievepin48','sieve',['3/2'],A[1:-1])
assert X==Y==Z
parts=[U,V,W]
more=[]
if len(sys.argv)>1:
    assert sys.argv[1:] in (['alt'],['cut'])
    H,Z=read('sievealt48','sieve',['11/8','13/8'],A[1:-1])
    assert H==X and not Z.keys()&W.keys()
    more=[(2,'altprice', [U,V,W|Z])]
    if sys.argv[1]=='cut':
        xx,K=read('cut48','cut',['11/8','3/2'],A[1:-1])
        yy,J=read('cutsieve48','cutsieve',['3/2','13/8'],A[1:-1])
        assert xx==yy==X
        more.append((2,'cutprice',[U,V,W|Z,K,J]))
scale,w=wheels()
gt=10**24
for level,price,scope in [(1,'pinprice',parts[:2]),(2,'sieveprice',parts)]+more:
    r=(root/(price+'.txt')).read_text().splitlines()
    assert len(r)==28
    count=Counter()
    total=0
    for a,line in enumerate(r[:27]):
        j,p,i,z,q,b=line.split()
        u,v=odd(a)
        y,ell=min(((h+15*e/(1<<a))*c,x) for x,e,c in w)
        wgt=min(u/scale,y+F(103,200)*u/(scale*(1<<a)))
        assert int(j)==a and (ell if level==2 else 0)==int(p)
        g,idx,f=min((col[a]*(wgt if k in (2,4) else u),k,f)
                    for k,t in enumerate(scope) for f,col in t.items())
        assert (int(i),F(z))==(idx,f)
        count[idx]+=1
        assert int(q)==ceil(10**6*g/(u*min(row[a] for row in U.values())))
        d=(g+u*X[a])*v/T
        t=isqrt((gt*gt*d.numerator)//d.denominator)+1
        assert (t-1)**2<=gt*gt*d<t*t
        assert int(b)==(t+10**12-1)//10**12
        total+=t
    n=(total+10**12-1)//10**12
    assert r[-1]==f'upper x1e12 {n}'
    print(price,'best by table',*(count[j] for j in range(max(3,len(scope)))),'sum x1e24',total,'ceil x1e12',n)
print('PASS')
