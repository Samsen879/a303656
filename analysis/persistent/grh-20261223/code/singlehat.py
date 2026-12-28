"""Here: python3 -I -B -S code/singlehat.py | cmp - code/receipts/singlehat.txt"""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lineguard import Q,small,large,root,data,sqrt_hi,r,bits
from pairguard import constants,counted
from linegrid import pw
@lru_cache(1)
def support():
    hi=r*bits
    A=[Q]+[0]*hi;B=A[:]
    for p in large():
        j=(p**r).bit_length()-1
        for i in range(hi,j-1,-1):
            A[i]+=A[i-j]
            B[i]+=(p*B[i-j]+p-3)//(p-2)
    return [(F(sum(A[:k*r+1]),Q),F(sum(B[:k*r+1]),Q)) for k in range(5,bits+1)]
@lru_cache(64)
def cost(m):
    v=F(1)
    for k,p in enumerate(small):
        if not (m>>k)&1:
            n=p-1
            v*=min(F(n),4*F(n-1,n)) if p>=7 else F(n)
    return sqrt_hi(v)
def steps(m,j,y,h,bank):
    a,l,b,rho=bank[m,y,j]
    _,mean,table=constants()
    x=mean[m,y,j]
    s=cost(m)
    assert s<=sqrt_hi(rho)+F(1,10**8)
    def gen():
        yield a,F(0)
        yield l,s*sqrt_hi(l)
        for (g,*other),(u,v) in zip(table[:h-4],support()):
            p=(l+x/3)/g
            t=(1+mean[64,y,0]/3)/g
            yield p,s*min(u**2*sqrt_hi(l),u*v*sqrt_hi(p*t))
    return list(gen())
def single(m,y,h,c,unit,T,bank):
    z=10**25
    x=[ceil(pw(-k,unit)*z) for k in range(T+1)]
    use=range(3) if c==4 else (c,)
    v=[]
    for j in use:
        q=[(ceil(a*z*z),ceil(b*z)) for a,b in steps(m,j,y,h,bank)]
        v.append([min(a+b*w for a,b in q) for w in x])
    a=[F(max(t),z*z) for t in zip(*v)]
    assert all(u>=v>0 for u,v in zip(a,a[1:]))
    return a
def main():
    for i,(u,v) in enumerate(support(),5):
        print('support',i,int(u*Q),int(v*Q))
    a=data(True,True)
    for y,b in [(5,14),(6,18),(7,24),(8,28)]:
        T=(2*b+10)*2
        for m in [0,1,2,3,7,15,31,63]:
            f=single(m,y,b,0,2,T,a)
            g=counted(m,y,b,0,2,T,a)
            print('y b mask',y,b,m,'single^2/pair x1e4',*(ceil(10**4*f[t]**2/g[t]) for t in range(0,T+1,10)))
if __name__=='__main__':main()
