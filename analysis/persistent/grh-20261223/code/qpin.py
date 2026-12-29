"""Here: python3 -I -B -S code/qpin.py 48 3/2 11/8 | cmp - code/receipts/qpin48.txt"""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from flatsum import Flat,after,dy,top,prodceil,fk,U,S,N,corr,exp2,G,cube,y
from lateflat import setup,t
from flataudit import sqrtup
# Absolute upper masses and probabilities, dyadic exponents in eighths.
V=1<<512
SS=(0,4,8,12,16,24,32,48,64,96,128)
def capC(a):return 1 if a==0 else 6 if a==1 else (2**(a+1)-1)**2

@lru_cache(None)
def pin(b):
    assert 32<=b<80
    def R(B):return min(F(1),F((B+1)**5,2**(B-b)*b**5))
    h=F()
    last=U
    swaps=[]
    for B in range(b,80):
        h+=R(B)*(1+F(4,2**(B//4)))/B
        z=min(last,ceil(U*(h+(R(B+1) if B+1<80 else 0))))
        if z<last:swaps.append((B+1,last-z))
        last=z
    return last,swaps,ceil(F(768)*F('.693148')*h/(2*F('.351'))),h

@lru_cache(None)
def nupower():
    # Each prime p in bin i has p>2^((i-1)/8).
    local=[0]*641
    for p in fk.primes_upto(2**18)[1:]:
        local[(p**8).bit_length()]+=top(V,p)
    table=[]
    for s in SS:
        v=0
        nu=[0]*641
        for i in range(640,0,-1):
            f=dy(-s*(i-1))
            x=local[i] if i<=144 else top(V,i-1)
            v+=top(x*f.numerator,f.denominator)
            if i>=145:
                err=top(6*V*f.numerator,5*(i-1)*f.denominator)
            nu[i]=v+err
        nu[0]=nu[1]
        assert all(a>=b for a,b in zip(nu,nu[1:]))
        table.append(nu)
    out=[]
    for i,k in enumerate(after(512)[:641]):
        row=[[table[0][i]]*len(SS)]
        for m in range(2,k+1):
            row.append([top(w*mass[i],V*m) for w,mass in zip(row[-1],table)])
        out.append(row)
    return out

@lru_cache(None)
def danger(L):
    assert 0<L<=512
    co=[ceil(U*dy(s*L,128)) for s in SS]
    data=[]
    for k,vals in zip(after(L),nupower()):
        data.append(tuple(min(top(n*y,V) for n,y in zip(row,co)) for row in vals[:k]))
    return data

class Pin(Flat):
    def __init__(self,z,t,b):
        super().__init__(z,t)
        self.b=b
        self.base,self.swaps,self.mult,self.qsum=pin(b)
        self.risk=lru_cache(164)(self.weights)
        self.help=lru_cache(120000)(self.harmonic)
    def weights(self,L,a):
        # L rounded up in multiples of 8. Cut at the true m_i in harmonic.
        d=danger(L);M=self.mult*capC(a)
        f=[]
        for i,row in enumerate(d):
            v=self.power[i] if self.t else self.P
            n=U
            for k,t in enumerate(row):
                if M*t>=U:n+=v[k+1]-v[k]
                else:n+=prodceil(M*t,v[k+1]-v[k])
            f.append(n)
        assert all(x>=y for x,y in zip(f,f[1:]))
        return f
    def harmonic(self,L,u,a):
        assert 1<=u<=N and 0<=L<=512
        h=8*min(u,80)
        tail=self.E[h]
        w=self.base*tail[0]
        for B,d in self.swaps:
            w+=d*tail[max(0,8*(u-B))]
        if not L:return top(w,U)
        upper=self.risk(8*top(L,8),a)
        raw,_=self.deltas(L)
        f=[min(v,w) for v,w in zip(raw,upper)]
        w+=(f[h]-U)*tail[8*u-h]
        for i in range(1,h):
            if f[i]!=f[i+1]:w+=(f[i]-f[i+1])*self.E[i][8*u-i]
        return top(w,U)
    def row(self,j,a,b,B):
        assert j>=256 and j<768 and b==self.b and B==80
        H=j-a-b
        k=exp2(j)//G-cube(a)
        c={min(N,H,k-i) for i in (0,1,2,3,4,5,6,8,10)}
        v=min(self.help(H-u,u,a)*corr(j,a,u) for u in c)
        v=top(v*dy(self.t*H,128).numerator,dy(self.t*H,128).denominator)
        return top(2*v*self.product(b)*10**6,S*U*693147*j*2**b)
    def finish(self):
        self.risk.cache_clear()
        super().finish()

def sample(b):
    for s in (2,3,4,6):
        p=Pin(F(3,2),s,b)
        for a in (0,12,19,24):
            for j in (256,384,512,640,767):
                if a>=y(j):continue
                x=p.one(j,a,b,80)
                hp=p.help
                p.help=lru_cache(None)(Flat.harmonic.__get__(p))
                v=Flat.row(p,j,a,b,80)
                p.help=hp
                assert x<=v
                print(s,a,j,'ratio ppm',top(x*10**6,v),'new',x,'old',v,flush=True)
        p.finish()

def replay(b,zs):
    setup(256,768,b)
    print('length',len(t.periods),'cuts',b,'pin',flush=True)
    print('high',*t.high(),flush=True)
    t.Flat=lambda z,s:Pin(z,s,b)
    for z in zs:t.run(F(z))
if __name__=='__main__':
    b=int(sys.argv[1])
    if sys.argv[2]=='sample':sample(b)
    else:replay(b,sys.argv[2:])
