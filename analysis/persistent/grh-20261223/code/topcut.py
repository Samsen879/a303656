"""Here: python3 -I -B -S code/topcut.py 48 sample | cmp - code/receipts/topcutsample.txt"""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from qpin import Pin,setup,t,U,S,N,prodceil,dy,top,y,pin
from sievepin import Sieve
B=48
end=640
@lru_cache(None)
def rows():
    col=[]
    r=[F(1)]*(B*8)
    d=[F(0)]*(B*8)
    for k in range(B*8,end):
        bound=(1+F(2,1<<B))*dy((B*8-k)*128)*F(k+1,B*8)**5
        r.append(min(F(1),bound))
        d.append((F(1,8)+F(4,1<<(k//32)))*F(8,k))
    r.append(F(0))
    mass=[F(0)]*(end+1)
    for k in range(end-1,B*8-1,-1):
        mass[k]=mass[k+1]+r[k]*d[k]
    Q=mass[B*8]
    for k in range(B*8,end):
        x=r[k]*d[k]
        z=r[k]-x-r[k+1]
        assert mass[k]<=Q*r[k] and z>=0
        col.append((k+1,ceil(U*x),ceil(U*z)))
    w=[ceil(U*v) for v in r]
    assert w[B*8]==U and all(x>=y for x,y in zip(w,w[1:]))
    c=ceil(768*F('.693148')*Q/(2*F('.351')))
    return w,col,Q,c

class Restrict(Pin):
    def __init__(self,z,t,b):
        assert b==B
        super().__init__(z,t,b)
        self.SW,self.col,self.qsum,self.mult=rows()
        self.basecost=lru_cache(None)(self.basecost)
    def basecost(self,u):
        cost=0
        for h,p,a in self.col:
            E=self.E[min(8*u,h)]
            cost+=p*E[0]+a*E[max(0,8*u-h)]
        return cost
    def harmonic(self,L,u,a):
        assert 1<=u<=N and 0<=L<=512
        h=min(8*u,end)
        w=self.basecost(u)
        if not L:return top(w,U)
        upper=self.risk(8*top(L,8),a)
        raw,_=self.deltas(L)
        last=0
        for i in range(h,0,-1):
            v=raw[i] if raw[i]<upper[i] else upper[i]
            v-=U
            if i>B*8+1:v=prodceil(v,self.SW[i-1])
            if v!=last:
                assert v>last
                w+=(v-last)*self.E[i][8*u-i]
                last=v
        return top(w,U)
    def finish(self):
        self.basecost.cache_clear()
        super().finish()

class RestrictedSieve(Restrict):
    initial=Sieve.initial

def sample():
    w,col,q,c=rows()
    print('grid',len(col),'sum x1e12',ceil(q*10**12),'multiple',c,'excess units',sum(a+b for k,a,b in col)-U)
    assert c<pin(48)[2]
    for cl,old,s,a in [(Restrict,Pin,2,0),(Restrict,Pin,4,8),
                       (RestrictedSieve,Sieve,2,15),(RestrictedSieve,Sieve,6,26)]:
        p=cl(F(3,2),s,B)
        saved=p.mult;p.mult=pin(48)[2]
        p.risk.cache_clear()
        js=[j for j in range(256,768,33) if a<y(j)]+[767]
        p.help=lru_cache(None)(Pin.harmonic.__get__(p))
        v=[p.row(j,a,B,80) for j in js]
        p.mult=saved;p.risk.cache_clear()
        p.help=lru_cache(None)(Restrict.harmonic.__get__(p))
        for j,ref in zip(js,v,strict=True):
            z=p.one(j,a,B,80)
            assert 0<z<=ref
            print(s,a,j,'ppm',top(z*10**6,ref),'new',z,'ref',ref,flush=True)
        p.finish()

def run(b,kind,zs):
    setup(256,768,b)
    assert b==B and kind in ('cut','cutsieve') and zs
    print('length',len(t.periods),'cuts',b,kind,flush=True)
    print('high',*t.high(),flush=True)
    t.tilts=(1,2,3,4,6,8)
    cl=Restrict if kind=='cut' else RestrictedSieve
    t.Flat=lambda z,s:cl(z,s,b)
    for z in zs:t.run(F(z))

if __name__=='__main__':
    b=int(sys.argv[1]);mode=sys.argv[2]
    if mode=='sample':sample()
    else:run(b,mode,sys.argv[3:])
