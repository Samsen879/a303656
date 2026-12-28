"""Here: python3 -I -B -S code/intervalmass.py
Two endpoints of one virtual distribution. All weights are nonnegative.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from math import ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from edgeweight import fk,S,top,step
from complement import loglo
from linegrid import pw
from charged import G,Edge,exp2
from liftprice import History
R=32
cut=20
uend=256
length=R*uend
def add(v,k,x,single,upper):
    # local virtual series 1+x*z^k/(1-y*z^k), y=0 or x/2
    a,b=x.numerator,x.denominator
    if single:
        if upper:
            for i in reversed(range(len(v))):
                v[i]+=top(a*v[max(i-k,0)],b)
        else:
            for i in reversed(range(len(v))):
                v[i]+=a*v[max(i-k,0)]//b
        return
    assert 0<a<b
    if upper:
        step(k,x,x/2,v)
    else:
        p=[2*a*v[0]//(2*b-a)]
        for i in range(1,len(v)):
            j=max(0,i-k)
            p.append(a*(2*v[j]+p[j])//(2*b))
        for i,w in enumerate(p):v[i]+=w
def shift(i):
    # Max displacement for original bins k>=i. i>=20R+1.
    assert i>R*cut
    return ceil(F(13*R,4)*pw(1-i,4*R))
@lru_cache(1)
def bins():
    ans=Counter()
    for p in fk.primes_upto(2**cut)[2:]:
        assert p>=5
        i=(p**R).bit_length()
        if p<256:ans[(i,p)]=F(1,(3 if p<=31 else 1)*(p-1))
        else:ans[(i,0)]+=F(top(S,p-1),S)
    return [(i,p,s) for (i,p),s in sorted(ans.items())]
def main_table():
    scale=R//8
    V=[S]+[0]*length
    W=V[:]
    def put(i,j,weight,single=False):
        add(V,i,weight,single,True)
        add(W,j,weight,single,False)
    E={}
    c=ceil(pw(-1,R)*S)
    r=(3**R).bit_length()
    sel=[k*R for k in range(uend+1)]
    def save(h):
        assert V[0]>=W[0]>=S
        # x plus x3: g/phi tails above the lower cutoff, without and with 3
        A=[];B=[];D=[];F3=[];M=[]
        y=V[0]
        vel=[y]
        for i in range(1,length+1):
            y=top(c*y+(S-c)*V[i],S)
            vel.append(y)
        for k in sel:
            if k and k<length:
                A.append(V[k+1])
                B.append(top(V[max(k+1-r,0)],6))
            else:
                A.append(V[k])
                B.append(top(V[max(k-r,0)],6))
            D.append(W[k])
            F3.append(W[max(k-r+1,0)]//6)
            M.append(vel[k]+top(vel[max(k-r,0)],6)-D[-1]-F3[-1])
        E[h]=A,B,D,F3,M
    pos=0
    v=bins()
    for i in range(1,cut*R+1):
        while pos<len(v) and v[pos][0]==i:
            j,p,w=v[pos];pos+=1
            put(i,i-1,w,bool(p))
        if i%scale==0:save(i//scale)
    assert pos==len(v)
    m=shift(cut*R+1)
    assert m==4 and F(13,4)*loglo(2)>F(225,100)
    for i in range(cut*R+1-m,64*R+1):
        w=F(1<<cut,((1<<cut)-1)*(i-1))
        put(i+shift(max(i+1,cut*R+1)),i-1,w)
        if i>cut*R and i%scale==0:save(i//scale)
    assert sorted(E)==list(range(1,513))
    return E
@lru_cache(1)
def table():return main_table()
def value(h,t,u):
    assert 0<=t<=u<=uend and 1<=h<=512
    A,B,D,F3,M=table()[h]
    x=A[t]-D[u]
    y=B[t]-F3[u]
    assert x>=0 and y>=0 and M[u]>=0
    return x+y,y,M[u]
class Inter(Edge):
    @lru_cache(180000)
    def coef(self,h,t,u,K):
        p0,q0=super().coef(h,t,u,K)
        if h>512 or u>uend:return p0,q0
        x,w,m=value(h,t,u)
        e=min(top(848*S,1000*K),top(315*m,100*K))
        p=min(p0,top(19*x,20)+e)
        if K>=60:p=min(p,x)
        return p,min(q0,p,top(19*(x+w),40)+e)
class Lifted(History):
    def __init__(self):
        Edge.__init__(self,True)
        self.base=Inter(True)
        self.base.T=self.T
if __name__=='__main__':
    A=Inter(True)
    for h in (18,22,26,28,32,36,40,48,56,64):
        for u in (72,96,120):
            t=max(0,u-h)
            d=A.coef(h*8,t,u,8)
            orig=Edge.coef(A,h*8,t,u,8)
            print(h,u,t,'x1e9 x w m orig new',*(top(y*10**9,S)
                for y in (*value(8*h,t,u),*orig,*d)),flush=True)
