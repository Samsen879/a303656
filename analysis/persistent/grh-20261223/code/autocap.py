"""Here: python3 -I -B -S code/autocap.py 384 9 256 246 236 226
Use 256 7 236 for the short diagnostic run.
"""
import sys
from pathlib import Path
from functools import cache
from fractions import Fraction as F
from math import ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from flatbands import load,pick,cuts
from flatcap import Z,outer,choose,cap,grid,root
from autocells import read as cells,keys
from stoprows import inputs
from shortcheck import budget
@cache
def column(j,t,s):
    # Keep a fixed common nonnegative term at a single k, before choosing a sieve.
    x=[]
    for y in range(5,min(9,t//4)+1):
        _,r=grid(j,y)
        f=[]
        for k in keys:
            v=r[1+k-144].split()
            assert int(v[0])==k
            f.append(ceil(Z*F(float.fromhex(v[t-4*y+1]))))
        x.append(f)
        if y<=s:
            u=cells(j,y)
            x.append([u[k][t-4*y] for k in keys])
    return [min(r) for r in zip(*x,strict=True)]
def moment(j,b,Y,s):
    f=[column(j,t,s) for t in Y]
    rows=[]
    for i in range(19,b+1):
        lo=8*(i-19)
        rows.append([sum(g[lo:lo+8+(i==b)]) for g in f])
    return rows+[[10**6*Z]*(len(Y)-1)+[0] for _ in range(80-b)]
@cache
def source(j,end):
    Y,B,R,m,late=inputs(j,end)
    k=(256-j)//10
    assert 20-Y[0]==k and Y[k]==20 and m==40
    Y,R=Y[k:],R[k:]
    lo,_=outer(j,Y,m)
    return Y,B,R,late,lo
def go(end,s,js,dim=((256,10),(512,4),(1024,9),(1536,9),(2048,9),(2560,9)),fetch=source):
    vals,unbounded=load(root/'flatbands.txt')
    for j in js:
        Y,B,R,late,lo=fetch(j,end)
        for b in cuts:
            q,_=pick(vals[b],unbounded)
            print('b',b,'through',end,'s',s,'norm x1e12',ceil(q*10**12))
            hi=[0]*(len(Y)-1)+[ceil(q*q*Z)]
            v=moment(j,b,Y,s)
            f,h=choose(j,inputs=(Y,B,R,v,late),outer_prices=(lo,hi),last_price=F(1,10**15))
            assert h<10
            d=budget(j)
            for n,r in dim:
                w=cap(j,n,r,f,h,True)
                print('finite',n,'deduct',d,'x1e8',*(z-d for z in w),flush=True)
if __name__=='__main__':go(int(sys.argv[1]),int(sys.argv[2]),list(map(int,sys.argv[3:])))
