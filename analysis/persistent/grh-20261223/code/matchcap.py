"""Here: python3 -I -B -S code/matchcap.py 3072 9 256 246 236 226 -- tap01 tap27 tap284a tap284b"""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from autocap import column,Z,outer,root,cap,choose,load,pick
from matchcells import read
from taprows import better
from tapcap import parameters
from shortcheck import budget

@cache
def fees():
    v={}
    for line in (root/'missingtop_check.txt').read_text().splitlines()[2:]:
        j,b,info,unit,z,*rest=line.split()
        assert (info,unit)==('rate','x1e18') and (int(j),int(b)) not in v
        v[int(j),int(b)]=F(int(z),10**18)
    assert len(v)==4*16
    return v
@cache
def prices(j,t,c,own=False):
    old=column(j,t,9)[:241]
    assert len(old)==241
    new=old[:]
    for s in range(5,min(9,t//4)+1):
        grid=read(j,s,c,5)
        new=[min(x,grid[k][t-4*s]) for k,x in enumerate(new,144)]
        if own and t-4*s<6:
            from ownmany import read as ownread,J
            extra=ownread(s,c,5)
            i=6*J.index(j)+t-4*s
            new=[min(x,extra[k][i]) for k,x in enumerate(new,144)]
    return old,new
def moments(j,Y,c,b0,own=False):
    assert 18<=b0<=48
    ans=[]
    for t in Y:
        a,b=prices(j,t,c,own)
        u=8*b0-143
        row=a[:u]+b[u:]
        ans.append([sum(row[k:k+8+(k==232)]) for k in range(0,240,8)])
        assert sum(row)==sum(ans[-1])
    return list(map(list,zip(*ans)))+[[10**6*Z]*(len(Y)-1)+[0] for _ in range(32)]
def go(n,r,js,files,c=4,own=False):
    vals,high=load(root/'flatbands.txt')
    q,_=pick(vals[48],high)
    for j in js:
        Y,B,R,m,late=better(j,384,files)
        i=Y.index(20)
        Y,R=Y[i:],R[i:]
        lo,_=outer(j,Y,m)
        hi=[0]*(len(Y)-1)+[ceil(q*q*Z)]
        d=budget(j)
        for b0 in range(18,49,2):
            fee=fees()[j,b0]
            print('match J b0 c fee18 schur12',j,b0,c,int(fee*10**18),ceil(q*10**12),flush=True)
            v=moments(j,Y,c,b0,own)
            f,h=choose(j,inputs=(Y,B,R,v,late),outer_prices=(lo,hi),last_price=F(1,10**15))
            assert h<10
            for k,a in parameters(n,r):
                w=cap(j,k,a,f+fee,h,True)
                print('finite',k,'deduct',d,'x1e8',*(z-d for z in w),flush=True)
if __name__=='__main__':
    t=sys.argv.index('--')
    args=sys.argv[t+1:];c=4
    if '--parity' in args:
        assert args[-2]=='--parity'
        c=int(args[-1]);args=args[:-2]
    own=bool(args and args[-1]=='--own')
    if own:args.pop()
    go(int(sys.argv[1]),int(sys.argv[2]),list(map(int,sys.argv[3:t])),tuple(args),c,own)
