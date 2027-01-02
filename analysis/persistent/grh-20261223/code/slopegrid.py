"""Here: python3 -I -B -S code/slopegrid.py 226 6 0 6 24
The last three arguments are parity (0=10, 1=01, 2=11, 4=all), slope and log support.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linegrid import settings,emit,pw,fk,put,top
def low(g,m0,bits,d):
    assert 0<=d<=32 and g==8 and bits==17
    A=Counter();W=Counter();lo={}
    q=1<<bits
    for p in fk.primes_upto(2**18)[1:]:
        k=(p**g).bit_length()
        R=F(p-1,p-3) if 19<=p<=q else F(1)
        if p<=31:
            r=pw(d*k,64*g)
            assert 1<=r<p
            x=pw(2*k,g*(m0-1))/p
            v=x/r
            assert 0<v<=x<1
            emit(p,k,F(4,3),R,r/(p-r),x,1/(1-x),v,1/(1-v))
        elif p<256:
            print(k)
            w=F(2,p)
            put(g,m0,k,[(w*v,F(1,p)) for v in (R,R*(1-w),1)])
        else:
            A[k]+=top(1<<110,p-1)
            W[k]+=top((p-2)<<110,p*(p-1))
            lo.setdefault(k,p)
    for k in sorted(A):
        a=F(A[k],1<<110);w=F(W[k],1<<110);p=lo[k]
        R=F(p-1,p-3) if p<=q else F(1)
        print(k)
        put(g,m0,k,[(2*v,F(1,p)+v) for v in (a*R,w*R,a)])
    print(0)
def emit_all(j,y,c,d,h,match=0):
    assert 200<=j<=256 and 5<=y<=9 and c in (0,1,2,4)
    assert match in (0,1)
    settings(j,40,y,8,h,c,2,2,lambda g,m0,b:low(g,m0,b,d),bool(match))
if __name__=='__main__':emit_all(*map(int,sys.argv[1:]))
