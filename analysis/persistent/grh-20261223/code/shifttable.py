"""Here: python3 -I -B -S code/shifttable.py 226
Replays the cumulative rows at 246,236,226 by adding 10 windows per step.
"""
import sys
from pathlib import Path
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parent))
from chargeplan import files,Z
from liftprice import History
from bothprice import constants
from charged import G,constants as get_const
def go(low):
    assert low in (226,236,246)
    constants()
    get_const()
    Y,B,R,m,late=files(256,True,'lift')
    assert G==120 and Y==list(range(20,57)) and m==40
    tab=History()
    print('unit',Z,'G',G,'B',*B)
    for j in range(255,low-1,-1):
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
        if (256-j)%10==0:
            print('J',j,'late',late,'sha256',sha256(repr(R).encode()).hexdigest())
            for r,k in zip(R,Y):
                print('row',k-(256-j)//10,*r,flush=True)
def inputs(j):
    assert j in (226,236,246,256)
    Y,B,R,m,late=files(256,True,'lift')
    if j==256:return Y,B,R,m,late
    data=(Path(__file__).resolve().parent/'receipts'/'shifttable.txt').read_text().splitlines()
    assert data[0:2]==['joint constants PASS','charged constants PASS']
    assert data[2].split()==['unit',str(Z),'G',str(G),'B',*map(str,B)]
    k=next(i for i,v in enumerate(data) if v.startswith('J '+str(j)+' '))
    a,L=data[k].split()[3::2]
    w=[list(map(int,x.split()[1:])) for x in data[k+1:k+37]]
    Q=[r[1:] for r in w]
    assert sha256(repr(Q).encode()).hexdigest()==L
    v=[x-(256-j)//10 for x in Y]
    assert [r[0] for r in w]==v[:-1]
    assert int(a)>late and all(x>=y for r,p in zip(Q,R,strict=True) for x,y in zip(r,p,strict=True))
    return v,B,Q,m,int(a)
if __name__=='__main__':go(int(sys.argv[1]))
