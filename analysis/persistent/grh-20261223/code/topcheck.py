"""Here: python3 -I -B -S code/topcheck.py | cmp - code/receipts/topcheck.txt"""
from fractions import Fraction as F
from math import ceil,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from topcut import rows,U,dy
def main():
    w,col,Q,c=rows()
    assert U==1<<80 and len(w)==641 and len(col)==256
    h=384
    r=[];d=[]
    for k in range(h,640):
        x=dy((h-k)*128)
        assert x**8*(1<<(k-h))>=1
        assert x**8*(1<<(k-h))<=1+F(1,10**20)
        r.append(min(F(1),x*F(k+1,384)**5*F(2**47+1,2**47)))
        y=F(1,k)+F(32,k*2**(k//32))
        # Upper bound for the prime reciprocal sum, using log(1+t)<=t.
        assert y>(F(1,k)+F(18000,693*k*2**(k//32)))*F(2**48,2**48-1)
        d.append(y)
    r.append(F())
    assert w[:384]==[U]*384 and w[384:]==[ceil(x*U)for x in r]
    paid=[a*b for a,b in zip(r[:-1],d,strict=True)]
    assert Q==sum(paid) and ceil(F(768*693148,702000)*Q)==c
    left=[sum(paid[i:]) for i in range(257)]
    assert all(x<=Q*y for x,y in zip(left,r))
    gaps=[x-y-z for x,y,z in zip(r[:-1],r[1:],paid,strict=True)]
    relative=min(a/b for a,b in zip(gaps,r))
    assert relative>F(1,20),relative
    assert [(i,ceil(U*x),ceil(U*y))for i,(x,y) in enumerate(zip(paid,gaps),385)]==col
    # Evaluate the upper rectangle sum for every possible smallest and largest bin.
    A=[0];B=[0]
    for k,a,b in col:A.append(A[-1]+a);B.append(B[-1]+b)
    count=mx=0
    for v in range(256):
        known=F()
        for s in range(257):
            bound=(r[v] if s<=v else known+r[s])
            got=A[256]-A[v]+B[256]-B[max(v,s)]
            assert got>=U*bound
            if v<=s<256:known+=paid[s]
            mx=max(mx,got-ceil(U*bound));count+=1
    print('cells',count,'max excess',mx,'min relative gap floor x1e12',int(relative*10**12))
    print('Q ceiling x1e12',ceil(Q*10**12),'A',c,'endpoints',len(col))
    # Small direct divisor sums against the same identity on a rescaled grid.
    # Enumerate all subsets of the small primes, including repeated endpoint powers.
    primes=[3,5,7,11,13,17,19,23,29,31]
    hits=0
    for K in (24,32,40):
        for bits in range(1<<len(primes)):
            sel=[p for j,p in enumerate(primes)if bits>>j&1]
            z=prod(sel)
            for u in (6,10,14,18,22,26,30,34):
                if z>2**u:continue
                idx=max(0,(max(sel,default=1)**8).bit_length()-1-K)
                levels=8*u-((z**8-1).bit_length())-K
                gate=max(0,min(256,levels))
                assert (z**8<<(gate+K)<=1<<(8*u)) or gate==0
                value=sum(x for i,x in enumerate(paid) if i>=idx and z**8<<(i+1+K)<=1<<(8*u))
                value+=r[max(gate,idx)]
                rect=A[256]-A[idx]+B[256]-B[max(gate,idx)]
                assert rect>=U*value
                hits+=1
    print('finite products',hits)
    print('PASS')
if __name__=='__main__':main()
