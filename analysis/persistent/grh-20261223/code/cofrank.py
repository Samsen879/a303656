"""Here: python3 -I -B -S code/cofrank.py 128 | cmp - code/receipts/cofrank_128.txt"""
from pathlib import Path
import sys
from bisect import bisect_left,insort
from fractions import Fraction as F
from math import ceil,isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from occcheck import readcf,S,T,R
FAR=1<<88
D=1<<62
# Sort only a finite prefix. All remaining values are dominated by the padding.
A=[1,2,3,4,6,8,12,16,20,24,32,40,48,64,80,96,128,160,192,256,320,384,512,640,768,1024,1280,1536,2048,3072,4096,8192]
def up(a,b):return (a+b-1)//b
def grids(b):
    a,w=readcf(20,b)
    n=40*b
    # P is the product entering cellfar after including all primes <2^20.
    h=list((R/'cellfar_32.txt').read_text().splitlines())
    L=int(h[3].split()[-2])
    W=sum(w)
    X=Y=0
    assert L>FAR
    for j,row in enumerate(h[4:],20):
        k,count,x,y,lo,hi,s,t=map(int,row.split())
        assert k==j and 0<x<=y
        for i,v in enumerate(w):
            a[min(n,i+(j+1)*b)]+=up(v*y,FAR)
        r=up(W*(hi*FAR-(L-FAR)*x),L*FAR)
        assert r>0
        a[n]+=r;X+=up(W*y,FAR);Y+=r
    assert j==31
    Q=F(W*t,L)
    z=0
    for j in range(32,49):
        Q*=F(j,j-4)
        z+=Q*F(2,j<<j)*(1 if j<48 else F(5,2))
    a[n]+=ceil(z)
    assert F(32,2*29)<F(3,5)
    print('large grids, x1e18',*(up(t*T,S) for t in (X,Y,ceil(z))))
    return a
def fifth(n):
    # Floor of the fifth root by integer Newton iteration.
    y=1<<((n.bit_length()+4)//5)
    while True:
        x=(4*y+n//y**4)//5
        if x>=y:
            assert y**5<=n<(y+1)**5
            return y
        y=x
def factors(p):
    a=bytearray(p)
    b=bytearray(p)
    for k in range(3,p,2):
        if not(a[k] or b[k]):
            v=a if k<=31 else b
            for i in range(k,p,k+k):v[i]+=1
    for i in range(p-1,0,-2):
        yield i,up(D<<(a[i]*2+b[i]),i*3**a[i])
def upper(l):
    # For f>=2^l.  (43/40)^5 > (4/3)^5/3.
    assert F(43,40)**5>F(4,3)**5/3
    v=fifth((43*D)**5//(40**5<<(4*l)))+1
    assert v**5*(40**5<<(4*l))>=(43*D)**5
    return v
def ranks(b,exp=19,N=A):
    src=factors(1<<exp)
    f,w=next(src)
    cap=max(N)
    h=[]
    for k in range(40*b,-1,-1):
        # f^b>=2^k. For exp*b and higher, no stored f applies.
        if k<exp*b:
            power=1<<k
            padding=upper(exp)
            while f and f**b>=power:
                if w>padding and (len(h)<cap or w>h[0]):
                    insort(h,w)
                    if len(h)>cap:h.pop(0)
                f,w=next(src,(0,0))
        else:
            padding=upper(k//b)
        L=0;v=0;values=[]
        for n in N:
            while L<min(n,len(h)):
                L+=1;v+=h[-L]
            values.append(v+(n-L)*padding)
        yield k,values
    assert f==0 and values[0]==D
def calc(b,N=A,exp=19,logs=(18,24,32,36,38,40)):
    assert N[0]==1 and sorted(set(N))==N
    a=grids(b)
    v=[[0]*len(N) for _ in logs]
    for k,row in ranks(b,exp,N):
        for h,L in enumerate(logs):
            n=L*b-k
            if n<0:continue
            z=a[n] if k else sum(a[n:])
            for i,y in enumerate(row):v[h][i]+=z*y*y
    V=[[F(x,S*D*D) for x in y] for y in v]
    for i,x in enumerate(V):
        assert all(a<=b for a,b in zip(x,x[1:]))
        if i:assert all(a>=b for a,b in zip(V[i-1],x))
    return V
def main(b):
    lg=(18,24,32,36,38,40)
    val=calc(b)
    print('units x1e18',*lg)
    for i,n in enumerate(A):print(n,*(ceil(row[i]*T) for row in val))
if __name__=='__main__':main(int(sys.argv[1]))
