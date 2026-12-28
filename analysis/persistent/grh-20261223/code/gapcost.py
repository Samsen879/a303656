"""Here: python3 -I -B -S code/gapcost.py"""
from pathlib import Path
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stopping import credit,constants,top,S
from slackcost import Budget,Base,Edge,Price,Tight,G,table,exp2,divisor
from cutmass import loss
@lru_cache(60000)
def shape(B,i,delta,K,h):
    b=top(h,8)
    a=top(19*S,20);c=top(19*S,40)
    out=[];p=a;r=c
    for y in range(b):
        v,w=credit(B,i,delta,y,K)
        if v<p or w<r:
            out.append((y,p-min(p,v),r-min(r,w)))
            p=min(p,v);r=min(r,w)
    return tuple(out)
@lru_cache(100000)
def holes(h,i,delta,u):
    # Weight excluded by the joint support test at lower length l. Record its *minimum* price.
    A,B,C,D,M=table()[h]
    out=[]
    for l in range(u-1,u-top(h,8)-1,-1):
        g=top(delta+8*(u-l+1),i)
        if g>=h:break
        _,_,c,d,_=table()[g]
        x=max(0,C[l]-C[l+1]-c[l]+c[l+1]-2*loss)
        y=max(0,D[l]-D[l+1]-d[l]+d[l+1]-2*loss)
        if x or y:out.append((u-l-1,x,y))
    return tuple(out)
@lru_cache(190000)
def apply(B,i,delta,u,K,h):
    # Charge s_i+the aggregate Chebotarev error unless the stopping constraint is stronger.
    assert 46<h<=512 and 0<u-top(h,8)<u<=256
    t=u-top(h,8);a=top(19*S,20);c=top(19*S,40)
    A,D,L,R,M=table()[h]
    f=A[t]-L[u];g=D[t]-R[u]
    b=(f+g)*a;d=f*c+g*a
    steps=shape(B,i,delta,K,h)
    for y,p,r in steps:
        z=A[t]-A[u-y]
        w=D[t]-D[u-y]
        b-=p*(z+w);d-=p*w+r*z
    if i>=2 and i*h>delta+8:
        k=0
        for y,z,w in holes(h,i,delta,u):
            while k<len(steps) and steps[k][0]<=y:
                _,p,r=steps[k]
                a-=p;c-=r;k+=1
            b-=a*(z+w);d-=a*w+c*z
    assert 0<=d<=b<=2*d
    # The error contribution is paid even on bins to which we assigned a lower main term.
    err=min(top(848*S,1000*K),top(315*M[u],100*K))
    return top(b,S)+err,top(d,S)+err
def change(self,i,h,delta,u,K,p,r):
    B=self.B
    if u<=256 and u>top(h,8) and B and i<=8:
        v,a=apply(B,i,delta,u,K,h)
        p=min(p,v);r=min(r,a)
    return p,r
class NewBase(Base):
    change=change
class New(Budget):
    change=change
    def __init__(self):
        Edge.__init__(self,True)
        self.base=NewBase(True)
        self.base.T=self.T
def demo():
    constants()
    T=New()
    points=0
    for j in (226,236,256,320):
        T.j=j;T.base.j=j
        for b in (18,22,26,30,34,38,42,46,48,64,0):
            y=(6 if b and b<=28 else 7 if b and b<=36 else 9 if b else 14)+(j-236)//40
            l=G*y;h=l+30
            H0=j*G-h;H1=j*G-l
            k,r=divmod(exp2(j)-3*h,G)
            orig=[];new=[]
            for d in (0,1,2,3,4,6,8):
                u=k-d;K=divisor(r,d)
                T.change=None
                old=T.one(H0,H1,u,b,K)
                del T.change
                now=T.one(H0,H1,u,b,K)
                upper=T.base.one(H0,H1,u,b,K)
                assert all(0<=v<=min(w,z) for v,w,z in zip(now,old,upper))
                assert 2*upper[1]>=upper[0]
                orig.append(old[1]);new.append(now[1]);points+=1
            print(j,y,b,'x1e6 old new',*(top(min(v)*10**6,S) for v in (orig,new)),
                  'gain ppm',10**6*(min(orig)-min(new))//min(orig),flush=True)
    print('points',points,'PASS')
if __name__=='__main__':demo()
