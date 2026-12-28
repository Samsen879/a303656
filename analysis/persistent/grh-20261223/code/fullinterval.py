"""Here: python3 -I -B -S code/fullinterval.py 226
Also: python3 -I -B -S code/fullinterval.py 226 walk
New short-divisor inputs at J=256,246,236,226. All paths relative to this folder.
"""
import sys
from hashlib import sha256
from pathlib import Path
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shifttable import constants,get_const,inputs as original
from chargeplan import files,Z
from charged import G
from intervalmass import Lifted
def go(low,mode='interval'):
    assert low in (226,236,246,256)
    constants();get_const()
    Y,B,_,m,_=files(256,True,'lift')
    assert G==120 and Y==list(range(20,57)) and m==40
    R=[[0]*len(B) for _ in range(36)]
    late=0
    if mode=='walk':
        from rewalk import Price
        tab=Price()
    else:
        assert mode=='interval'
        tab=Lifted()
    print('unit',Z,'G',G,'B',*B)
    for j in range(767,low-1,-1):
        for r,k in zip(R,Y):
            l=k*G//4+(j-256)*(G//m);h=l+G//4
            for i,b in enumerate(B):
                r[i]+=tab.row(j,l,h,b)
        t=14*G+(j-256)*(G//m)
        stop=j*G//6-1815
        assert t<stop
        while t<stop:
            h=min(stop,t+G//2)
            late+=tab.row(j,t,h,0)
            t=h
        if j%32==0:print('at',j,late,sha256(repr(R).encode()).hexdigest(),file=sys.stderr,flush=True)
        if j<=256 and (256-j)%10==0:
            _,_,prev,_,before=original(j)
            assert late<=before
            assert all(t<=y for v,w in zip(R,prev,strict=True) for t,y in zip(v,w,strict=True))
            print('J',j,'late',late,'sha256',sha256(repr(R).encode()).hexdigest())
            for r,k in zip(R,Y):
                print('row',k-(256-j)//10,*r,flush=True)
@cache
def inputs(j,mode='interval'):
    assert mode in ('interval','walk')
    Y,B,R,m,late=original(j) if mode=='interval' else inputs(j)
    data=(Path(__file__).resolve().parent/'receipts'/('full'+mode+'.txt')).read_text().splitlines()
    assert data[0:2]==['joint constants PASS','charged constants PASS']
    assert data[2].split()==['unit',str(Z),'G',str(G),'B',*map(str,B)]
    k=next(i for i,v in enumerate(data) if v.startswith('J '+str(j)+' '))
    a,L=data[k].split()[3::2]
    w=[list(map(int,x.split()[1:])) for x in data[k+1:k+37]]
    Q=[r[1:] for r in w]
    assert sha256(repr(Q).encode()).hexdigest()==L
    assert [r[0] for r in w]==Y[:-1]
    assert 0<int(a)<=late and all(0<=x<=y for r,p in zip(Q,R,strict=True) for x,y in zip(r,p,strict=True))
    return Y,B,Q,m,int(a)
if __name__=='__main__':go(int(sys.argv[1]),*sys.argv[2:])
