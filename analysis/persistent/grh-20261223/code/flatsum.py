"""Here: python3 -I -B -S code/flatsum.py 39 768 52 1 5/4 3/2 7/4 2"""
import sys
from bisect import bisect_right
from fractions import Fraction as F
from math import isqrt,ceil
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowkernel import fk,pw,ew,S,U,top,I,up,prodceil,loghi,loglo,ehi
from schurprice import odd,cube,corr,N,G,exp2,root
@lru_cache(1)
def cutoffs():
    # Number of factors that can be put after the first missing prime.
    pr=fk.primes_upto(2**16)[1:]
    ix=[(p**8).bit_length() for p in pr]
    a=[]
    for i in range(121):
        m=bisect_right(ix,i-1)+1
        v=[];z=1
        for p in pr[m:]:
            z*=p
            if z>=2**767:break
            v.append(z.bit_length())
        assert z>=2**767
        a.append(tuple(v))
    return a
@lru_cache(None)
def after(L):
    assert 0<=L<=767
    g=cutoffs()
    a=[1+bisect_right(t,L) for t in g]
    a.extend(1+L*8//(k-1) for k in range(len(g),642))
    for k in reversed(range(641)):a[k]=max(a[k],a[k+1])
    return a
def param(p,z):
    return F(p-1,p) if p<=31 else z
def atom(p,z):
    v=param(p,z)
    return (1+I(p)*v/(p-1-v),I(p)*(1+1/v)*(p-1)/(p-1+(I(p)-1)*v))
@lru_cache(None)
def plog(b):
    return loghi(F(b,18))+F(225,100)*pw(-18,4)/(18*loglo(2))
@lru_cache(None)
def dy(x,n=1024):
    assert n in (128,1024)
    a,b=divmod(x,n)
    z=2*U;v=U
    for j in reversed(range(n.bit_length()-1)):
        z=1+isqrt(U*z-1)
        if (b>>j)&1:v=prodceil(v,z)
    assert v>=U
    return F(v*(1<<a),U) if a>=0 else F(v,U<<(-a))
@lru_cache(None)
def neg(p,t):
    if t==0:return F(1)
    v=(U**128-1)//p**t
    for _ in range(7):v=isqrt(v)
    assert v**128*p**t<U**128<=(v+1)**128*p**t
    return F(v+1,U)
class Flat:
    def __init__(self,z,t=0):
        assert F(3,4)<=z<=2
        self.z=z
        assert isinstance(t,int) and 0<=t<=20
        self.t=t
        self.H=2*(1+1/z)
        self.g=self.H-1
        P=[U]
        for _ in range(256):P.append(up(P[-1]*self.H,1))
        self.P=P
        self.high=[max(F(1),self.H*dy(-t*max(12,i-1))) for i in range(642)]
        self.power=[[U] for _ in range(642)]
        for i,row in enumerate(self.power):
            if t==0:continue
            v=up(self.high[i])
            for _ in range(after(767)[i]):row.append(prodceil(v,row[-1]))
        self.E=self.initial()
        self.deltas=lru_cache(810)(self.jump)
        self.one=lru_cache(130000)(self.row)
        self.help=lru_cache(100000)(self.harmonic)
    def initial(self):
        # E_i(k) upper tail for the NEW squarefree divisor coefficient.
        v=[S]+[0]*(8*N)
        E=[tuple(v)]
        rows=list(ew.bins());k=0
        q=U
        for i in range(1,145):
            while k<len(rows) and rows[k][0]<=i:
                j,a,p,single=rows[k];k+=1
                if single:
                    c,h=atom(p,self.z)
                    assert 1<=h<=self.H
                    ew.step(j,max(F(0),h*neg(p,self.t)-1)*a,F(0),v)
                    q=up(q*c,1)
                else:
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
    @lru_cache(None)
    def product(self,b):
        # Includes 1.002 for extension from b to the true top.
        assert 32<=b<=80
        rate=F(2*self.z*2**18,2**18-1-self.z)
        return up(self.Q*F(1002,1000)*ehi(rate*plog(b)),1)
    def jump(self,L):
        # Keep all positive differences and the actual first coefficient.
        power=after(L)
        f=[(p if self.t else self.P)[m] for p,m in zip(self.power,power)]
        assert all(a>=b for a,b in zip(f,f[1:]))
        hits=[(i,f[i]-f[i+1]) for i in range(1,640) if f[i]>f[i+1]]
        return f,hits
    def harmonic(self,L,u,B):
        assert 1<=B<=80 and 0<=u<=N
        if u==0:return (self.power[0] if self.t else self.P)[after(L)[0]]*(S//U)
        h=8*min(u,B)
        if not L:return self.E[h][0]
        f,hits=self.deltas(L)
        w=U*self.E[h][0]+(f[h]-U)*self.E[h][8*u-h]
        for i,diff in hits:
            if i>=h:break
            w+=diff*self.E[i][8*u-i]
        return top(w,U)
    def row(self,j,a,b,B):
        assert j>=39 and j<=767 and 32<=b<B<=80
        H=j-a-b
        if H<=0:return 0
        k=exp2(j)//G-cube(a)
        c={max(0,min(N,H,k-i)) for i in (0,1,2,3,4,5,6,8,10)}
        v=min(self.help(H-u,u,B)*corr(j,a,u) for u in c)
        v=up(v*dy(self.t*H,128),1)
        return top(2*v*self.product(b)*10**6,S*U*693147*j*2**b)
    def tube(self,start,stop,b,y,high=80):
        total=0
        for a in range(max(map(y,range(start,stop)))):
            j0=[j for j in range(start,stop) if a<y(j)]
            h,m=odd(a)
            t=sum(self.one(j,a,b,high) for j in j0)
            total+=root(top(h*m*t,U*U))
        return F(total,U)
    def finish(self):
        self.one.cache_clear()
        self.deltas.cache_clear()
        self.help.cache_clear()
        self.product.cache_clear()
        self.E=None
def y(j):return j//12 if j<256 else 14+top(j-256,40)
if __name__=='__main__':
    st,ed,b=map(int,sys.argv[1:4])
    for key in sys.argv[4:]:
        part,_,s=key.partition(':')
        z=F(part)
        t=Flat(z,int(s or '0'))
        print('flat',st,ed,b,z,t.t,'Q x1e6',top(t.product(b)*10**6,U),
              'norm x1e12',ceil(t.tube(st,ed,b,y)*10**12),flush=True)
        t.finish()
