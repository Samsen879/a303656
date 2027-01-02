"""Here: python3 -I -B -S code/stoprows.py 226 256
Repeat on 256 288, 288 320, 320 352 and 352 384, then use the "sum" option.
"""
import sys
from pathlib import Path
from itertools import pairwise
from functools import cache
from hashlib import sha256
from time import process_time,monotonic
from resource import getrusage,RUSAGE_SELF
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fullinterval import inputs as old,constants,get_const,files,Z,G
from gapcost import New,Price
from stopping import constants as check
from slackstep import tests
base=Path(__file__).resolve().parent/'receipts'
ranges=[226,256,288,320,352,384]
def go(start,end):
    s0=monotonic()
    assert (start,end) in pairwise(ranges)
    Y,B,_,m,_=files(256,True,'lift')
    assert G==120 and m==40 and Y==list(range(20,57))
    constants();get_const();check();tests()
    print('unit',Z,'range',start,end,'B',*B,flush=True)
    D=[[0]*len(B) for k in Y[:-1]]
    v=New();r=Price()
    for j in reversed(range(start,end)):
        for k,t in zip(Y[:-1],D,strict=True):
            l=k*G//4+(j-256)*(G//m)
            for i,b in enumerate(B):
                if not 18<=b<=48:continue
                # Use the same 1e-28 payer and history in both full prices.
                a=r.row(j,l,l+G//4,b)
                p=v.row(j,l,l+G//4,b)
                assert 0<=p<=a
                t[i]+=a-p
        print('at',j,'wall',round(monotonic()-s0,2),'cpu',round(process_time(),2),
            'rss',getrusage(RUSAGE_SELF).ru_maxrss,flush=True,file=sys.stderr)
        if j==start or j in [236,246]:
            print('from',j,'to',end,'sha256',sha256(repr(D).encode()).hexdigest())
            for y,t in zip(Y,D):print(y,*t)
            print('end',flush=True)
@cache
def gain(start,end,j,B):
    path=base/f'stoprows_{start}_{end}.txt'
    lines=path.read_text().splitlines()
    assert f'unit {Z} range {start} {end} B '+' '.join(map(str,B)) in lines
    index=next(i for i,v in enumerate(lines) if v.startswith(f'from {j} to {end} '))
    v=[list(map(int,s.split())) for s in lines[index+1:index+37]]
    assert [r[0] for r in v]==list(range(20,56))
    D=[r[1:] for r in v]
    assert all(len(t)==len(B) and min(t)>=0 and all(w==0 for w,b in zip(t,B) if b==0 or b>48) for t in D)
    assert lines[index+37]=='end' and lines[index].split()[-1]==sha256(repr(D).encode()).hexdigest()
    return D
@cache
def inputs(j,through=384):
    assert through in ranges[1:]
    Y,B,R,m,late=old(j,'walk')
    P=[w[:] for w in R]
    for start,end in pairwise(ranges):
        if j>=end or end>through:continue
        for t,d in zip(P,gain(start,end,max(start,j),tuple(B)),strict=True):
            for i,v in enumerate(d):t[i]-=v
            assert min(t)>=0
    return Y,B,P,m,late
if __name__=='__main__':
    if sys.argv[1]=='sum':
        for j in (256,246,236,226):
            Y,B,P,m,late=inputs(j)
            print(j,Y[0],late,sha256(repr(P).encode()).hexdigest(),'PASS')
    else:go(*map(int,sys.argv[1:]))
