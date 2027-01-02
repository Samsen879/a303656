"""Here: python3 -I -B -S code/flatcap.py 256 246"""
import sys
from fractions import Fraction as F
from functools import cache
from math import ceil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from flatbands import load,pick,cuts
from shifttable import inputs as original
from chargeplan import cap,choose,outer,Z
from bothprice import price
from linecost import cost,root
def name(j,y):return f'{j}_40_{y}_8_16_4_2'
@cache
def grid(j,y):
    n=name(j,y)
    data=(root/('linegrid_'+n+'.txt')).read_text().splitlines()
    return cost(n),data
def partial(j,y,b,finish):
    v,d=grid(j,y)
    w=d[1+(b-18)*8].split()
    assert int(w[0])==8*b and len(w)==58-4*y
    a=v[:b-18]
    a[-1]=[x+ceil(Z*F(float.fromhex(s))) for x,s in zip(a[-1],w[1:],strict=True)]
    return [r[:finish+1-4*y] for r in a]
def moment(j,b,Y,end):
    u=partial(j,5,b,Y[-1])
    assert Y[0]==20 and Y[-1]<=56
    for y in range(6,end+1):
        v=partial(j,y,b,Y[-1])
        for r,p in zip(u,v,strict=True):
            k=4*y-Y[0]
            assert len(r)==k+len(p)
            r[k:]=[min(z,h) for z,h in zip(r[k:],p,strict=True)]
    assert len(u)==b-18 and all(len(r)==len(Y) for r in u)
    return u+[[10**6*Z]*(len(Y)-1)+[0] for _ in range(80-b)]
@cache
def info(j,mode):
    if mode in ('interval','walk'):
        from fullinterval import inputs as get
        def inputs(k):return get(k,mode)
    else:
        assert mode=='flat'
        inputs=original
    Y,B,R,m,late=inputs(j)
    t=20-Y[0]
    assert t==(256-j)//10 and Y[t]==20
    Y,R=Y[t:],R[t:]
    lo,_=outer(j,Y,m)
    return Y,B,R,late,lo
def solve(j,b,sch,end=9,mode='flat'):
    Y,B,R,late,lo=info(j,mode)
    v=moment(j,b,Y,end)
    hi=[0]*(len(Y)-1)+[ceil(sch**2*Z)]
    f,h=choose(j,inputs=(Y,B,R,v,late),outer_prices=(lo,hi),last_price=F(1,10**15))
    assert h<10
    return f,h
def table(j,b,z,end=9,mode='flat',dim=((256,10),(512,4),(1024,9),(2048,9),(2560,9))):
    print('b',b,'norm x1e12',ceil(z*10**12),flush=True)
    f,h=solve(j,b,z,end,mode)
    d=price(j,1000)
    for n,s in dim:
        r=cap(j,n,s,f,h,True)
        print('finite',n,'deduct',d,'x1e8',*(v-d for v in r),flush=True)
if __name__=='__main__':
    prices,unbounded=load(root/'flatbands.txt')
    args=sys.argv[1:]
    mode=args.pop(0) if args[0] in ('interval','walk') else 'flat'
    for j in map(int,args):
        for b in cuts:
            z,groups=pick(prices[b],unbounded)
            assert set(prices[b])==set(map(F,['3/2','5/4','7/4','11/8']))
            table(j,b,z,mode=mode)
