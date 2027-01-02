# Replay here: python3 -I -B -S code/lowexception_rough.py
# Harmonic allowance for the factor of M outside the primes <= 241.
from math import gcd,prod
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_tail import P,V,S,ceil
A=1<<68
def amounts():
    factors=[F(1)]
    for p in P:factors.append(factors[-1]*F(p-1,p))
    R=prod(P)
    H=[0]
    for k in range(255):
        if k<16:
            n=sum(-(-A//w) for w in range((1<<k)|1,1<<(k+1),2) if gcd(w,R)==1)
        else:
            n=ceil(A*min(F(347,1000),*(F(347,1000)*c+F(1<<i,1<<k)
                      for i,c in enumerate(factors) if i)))
        H.append(H[-1]+n)
        if 16<=k<=19:
            assert sum(-(-A//w) for w in range((1<<k)|1,1<<(k+1),2) if gcd(w,R)==1)<=n
    assert H[1]==A and all(0<x<=y for x,y in zip(H[1:],H[2:]))
    return H
def run(W,H,r):
    Z=[-1]*18;total=0;old=0
    for b in range(18,255):
        def cap(z):
            t=min(255-b,z+(b+3)//3)
            return (1<<z)*H[t] if z>=0 else 0
        z=-1
        while z<255 and (1<<r)*5*W[b]*cap(z+1)<=A*V:z+=1
        y=cap(z)
        total+=max(0,y-old)*5*W[b]
        old=y;Z.append(z)
    assert len(Z)==255
    print("allow",r,ceil(F(total*S,A*V)),sum(t>=0 for t in Z))
    for h in [0,2,4,8,12,16,20,24,32,48,64,80,96,112,128]:
        j=1+max(b for b,v in enumerate(Z) if v<h)
        print("cap",r,h,j)
    cuts=[]
    for t in (F(0),F(1,10),F(23,200),F(1,8),F(1,6),F(1,5),F(1,4)):
        failures=[]
        for j in range(41,256):
            lo=int(3*((1-t)*j-1)/4)
            if min(Z[lo:])<ceil(t*j):failures.append(j)
        cuts.append(max(failures,default=40)+1)
    print("limit",r,*cuts)
    if r==20:print("steps",*Z)
def main():
    W=list(map(int,next(line for line in Path("code/receipts/lowexception_tail.txt").read_text().splitlines()
                         if line.startswith("mass ")).split()[1:]))
    assert len(W)==256
    H=amounts()
    print("scale",A,S)
    print("harmonic",*H)
    for r in (18,20,22,24):run(W,H,r)
if __name__=="__main__":
    assert __debug__
    main()
