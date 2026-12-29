"""Here: python3 -I -B -S code/grantfront.py 12 | cmp - code/receipts/grantfront12.txt"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys,io,contextlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from puregram import items,partial
from fold import sq,factor,root
from polarprice import reprice
from qgrant import read
from cost39 import cuts
from bare import sqrtup
from hashlib import sha256
T=10**21
def cache(sig):
    G=items(256,35)
    early=[partial(256,512,G)[0],partial(512,1024,G)[0]]
    old=[]
    for s in range(35):
        v=sq(sum(G[s][z] for z in ('G0','Gi','Gc'))*factor(s))
        old.append(v+sum(rows[s] for rows in early))
    print('N s P00 P01 P10 P11 Raw x1e21')
    for n in (1024,4608):
        with contextlib.redirect_stdout(io.StringIO()):
            sm,d=reprice(n,[4,sig],'sign')
        for s in range(35):
            v=[sm[i] if s==0 else F(0) if s==1 else d[i][s]**2 for i in range(4)]
            print(n,s,*(ceil(u*T) for u in v),ceil(old[s]**2*T) if n==1024 and s>=8 else 0,flush=True)
def table(sig):
    data=(root/f'grantfront{sig}.txt').read_text().splitlines()
    assert data[0]=='N s P00 P01 P10 P11 Raw x1e21' and len(data)==71
    cols={}
    for n in (1024,4608):
        z=[tuple(F(x,T) for x in map(int,r.split()[2:])) for r in data[1:] if int(r.split()[0])==n]
        assert len(z)==35
        cols[n]=z
    return cols[1024],cols[4608]

def loss(s):
    ls=(root/f'qmatrix_4608_{s}.sha256').read_text().splitlines()
    l=cuts[s]
    out=[0,0]
    for row in ls:
        h,p=row.split();p=Path(p)
        assert sha256(p.read_bytes()).hexdigest()==h
        a,b,c,t=map(int,p.stem.split('_')[1:])
        assert (a,b,c)==(1024,4608,l)
        v=read(p)
        for i,(_,_,_,vals) in enumerate(v):
            out[0]+=vals[0]
            if 1024+2*i>=3072:out[1]+=vals[1]
        l=t
    assert l==cuts[s+1]
    return out

def reduce(sig,active):
    assert active==sorted(set(active))
    raw=(root/f'qjoin_4608_{"-".join(map(str,active))}.txt').read_text().splitlines()
    assert raw[-1]=='PASS' and list(map(int,raw[-4].split()[4:]))==active
    G={int(s.split()[0]):F(int(s.split()[-1]),10**18) for s in raw[2:29]}
    assert sorted(G)==list(range(8,35))
    x,y=table(sig)
    print('s B1 B3 Pre00 Pre01 Pre10 Pre11 x1e21')
    total=[0]*4
    for s in range(35):
        B=loss(s) if s in active else [0,0]
        g=G.get(s,F(0))
        v=g-F(sum(B),2**72)
        assert v>=0
        row=[]
        for c in range(4):
            u=x[s][c]
            p=y[s][c]
            if s>=8:
                p=min(p,u+g+2*sqrtup(u*g),u+g+2*sqrtup(x[s][4]*v))
            row.append(ceil(p*T));total[c]+=row[-1]
        print(s,*B,*row)
    print('old',*(int(sum(z[c] for z in y)*T)for c in range(4)))
    print('total',*total)
if __name__=='__main__':
    sig=int(sys.argv[1])
    if len(sys.argv)==2:cache(sig)
    else:reduce(sig,list(map(int,sys.argv[2:])))
