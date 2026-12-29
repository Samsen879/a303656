"""Here: python3 -I -B -S code/sievepin.py 48 3/2 | cmp - code/receipts/sievepin48.txt"""
from fractions import Fraction as F
from math import prod,ceil
from pathlib import Path
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from qpin import Pin,setup,t,U,S,N
from flatsum import ew,up,neg,atom,odd
from flataudit import sqrtup,schur

root=Path(__file__).resolve().parent/'receipts'
pr=(3,5,7,11,13,17,19,23,29,31)

def rho(p):
    if p==3:return F(1,3)
    if p<=31:return F(p-1,p)
    return F(1)

@lru_cache(None)
def wheels():
    out=[]
    data=(root/'wheelspan.txt').read_text().splitlines()[1:]
    for p,row in zip(pr[1:],data,strict=True):
        t,m,f,lo,hi,x,y=map(int,row.split())
        assert t==p and 0<=x<m and 0<=y<m and lo<=0<=hi
        q=[r for r in pr if 7<=r<=p]
        assert m==prod(q) and f==prod(r-1 for r in q)
        for a,s in ((x,lo),(y,hi)):
            n=0
            for l in range(1<<len(q)):
                u=prod(r for j,r in enumerate(q) if l>>j&1)
                n+=(-1)**l.bit_count()*(a//u)
            assert s==m*n-f*a
        out.append((p,F(hi-lo,f),prod(rho(r) for r in pr if r>p)))
    return out

def cost(a):
    h=F(odd(a)[0],U)
    y=2**a
    common=prod(rho(p) for p in pr)
    val,p=min(((F('.346574')+15*(1+e)/y)/r,p) for p,e,r in wheels())
    return min(h/common,val+F('.515')*h/(y*common)),p

class Sieve(Pin):
    def initial(self):
        v=[S]+[0]*(8*N)
        E=[tuple(v)]
        rows=list(ew.bins());k=0;q=U
        for i in range(1,145):
            while k<len(rows) and rows[k][0]<=i:
                j,a,p,single=rows[k];k+=1
                if single:
                    c,h=atom(p,self.z)
                    factor=rho(p)
                    h/=factor;c*=factor
                    assert 1<=h and (p<=31 or h<=self.H)
                    ew.step(j,max(F(0),h*neg(p,self.t)-1)*a,F(0),v)
                    q=up(q*c,1)
                else:
                    assert p>31
                    x=max(F(0),self.H*neg(p,self.t)-1)*a
                    ew.step(j,x,x/2,v)
                    delta=2*self.z*F(p-1,p-1-self.z)*a
                    q=up(q*(1+delta/2)/(1-delta/2),1)
            E.append(tuple(v))
        assert k==len(rows)
        self.Q=q
        for i in range(145,641):
            x=v[:]
            r=(self.high[i]-1)*ew.mass(i,1,True)
            ew.step(i,r,r/2,x)
            E.append(tuple(x))
            r=(self.high[i]-1)*ew.mass(i,1,False)
            r+=F(2**18,2**18-1)*(self.high[i]-self.high[i+1])*ew.delta(i,1)
            ew.step(i,r,r/2,v)
        return E

def replay(b,zs):
    assert b==48
    setup(256,768,b)
    print('length',len(t.periods),'cuts',b,'sieve',flush=True)
    print('high',*t.high(),flush=True)
    t.tilts=(1,2,3,4,6,8)
    t.Flat=lambda z,s:Sieve(z,s,b)
    for z in zs:t.run(F(z))

def audit(b,late,pinned,sieved,detail=False):
    assert b==48
    setup(256,768,b)
    def load(path,name):
        assert Path(path).read_text().splitlines()[0]==f'length {len(t.periods)} cuts {b} {name}'
        data,h=t.load(path)
        return data[b],h
    X,h=load(late,'j 256 768')
    P,h1=load(pinned,'pin')
    assert h==h1
    data=[X,P]
    if sieved:
        trees={'sieve':{},'cut':{},'cutsieve':{}}
        for path in (sieved if isinstance(sieved,(list,tuple)) else [sieved]):
            tag=Path(path).read_text().splitlines()[0].split()[-1]
            V=trees[tag]
            add,h2=load(path,tag)
            assert h2==h and add and not V.keys()&add.keys()
            assert all(F(3,4)<=z<=2 for z in add)
            V.update(add)
        data.extend(trees.values())
    def row(a):
        hx,m=odd(a)
        v=F(hx,U)
        w=cost(a)[0] if sieved else v
        orig=v*min(c[a] for c in X.values())
        y,i,z=min(((v if i in (0,1,3) else w)*c[a],i,z)
            for i,A in enumerate(data) for z,c in A.items())
        assert 0<y<=orig
        t=sqrtup(F(m,U**2)*(y+v*h[a]))
        if detail:print(a,cost(a)[1] if sieved else 0,i,z,ceil(y/orig*10**6),ceil(t*10**12))
        return t
    out=ceil(sum(map(row,range(27)))*10**12)
    assert out<=23170184647
    return out

if __name__=='__main__':
    if sys.argv[1]=='audit':
        print('upper x1e12',audit(48,*sys.argv[2:4],sys.argv[4:],True))
    else:replay(int(sys.argv[1]),sys.argv[2:])
