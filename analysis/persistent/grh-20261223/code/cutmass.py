"""Here: python3 -I -B -S code/cutmass.py
Use INTERVAL's lower-length histogram to exclude joint length / top regions.
"""
import sys
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from intervalmass import table,Lifted,Inter,Edge,top,G,S,uend
from liftprice import History
from liftcredit import rebategrid
loss=1<<26
@lru_cache(160000)
def missing(h,i,delta,u):
    # delta=ceil(8*(H1-2u)). Remove pieces in [l,l+1) on the lower coordinate.
    total=triple=err=0
    A,B,C,D,M=table()[h]
    for l in range(u-1,max(0,u-top(h,8))-1,-1):
        g=top(delta+8*(u-l+1),i)
        if g>=h:break
        _,_,c,d,_=table()[g]
        z=max(0,C[l]-C[l+1]-c[l]+c[l+1]-2*loss)
        t=max(0,D[l]-D[l+1]-d[l]+d[l+1]-2*loss)
        total+=z+t
        triple+=t
        err+=(z+t)>>(u-l)
    return total,triple,err
class Reduced(Inter):
    def cut(self,h,i,delta,u,K):
        t=max(0,u-top(h,8))
        P,Q=self.coef(h,t,u,K)
        if h>512 or u>uend or i*h<=delta+8:return P,Q
        m0,w0,e0=missing(h,i,delta,u)
        if not m0:return P,Q
        A,B,C,D,M=table()[h]
        w=B[t]-D[u]
        x=A[t]-C[u]+w
        m=M[u]
        assert w>=w0 and x-w>=m0-w0 and m>=e0
        # Leave half the main term to cover a lost history deduction;
        # no such deduction is used on multiples of 3.
        x-=(m0+w0)//2
        w-=w0
        e=min(top(848*S,1000*K),top(315*(m-e0),100*K))
        p=min(P,top(19*x,20)+e)
        if K>=60:p=min(p,x)
        return p,min(p,Q,top(19*(x+w),40)+e)
    def one(self,H0,H1,u,B,K):
        get=self.coef
        assert u>=36 and H0>2*u*G and H1>=H0 and K>=1
        h=B*8 if B else u*8
        x,y=get(h,0,u,K)
        k=max(0,u-B) if B else 0
        p,r=get(h,k,u,K)
        den=H0-(1+2*k+20)*G
        if B and k>=14 and den>0:
            d=top(109*self.T[h][0][0]*G*K*B+600*S*H1,100*K*B)
            x=min(x,p+top((u+20)*p*G+d,den))
            y=min(y,r+top((u+20)*r*G+d,den))
        if B and k>=14 and hasattr(self,'note'):
            x,y=self.note(x,y,p,r,H0,H1,u,B,K)
        x=2*x+2*p
        y=2*y+2*r
        i=2
        delta=top(8*(H1-2*u*G),G)
        while True:
            b=top(delta,i-1)
            if b<=46:break
            b=min(h,b)
            p,r=self.cut(b,i,delta,u,K)
            x+=p<<i
            y+=r<<i
            i+=1
        return x,y
class Tight(History):
    def __init__(self):
        Edge.__init__(self,True)
        self.base=Reduced(True)
        self.base.T=self.T
    def cut(self,h,i,delta,u,K):
        P,Q=self.base.cut(h,i,delta,u,K)
        d=K.bit_length()-1
        assert 0<=d<=8
        c,e=rebategrid(h,u+d,max(0,u-top(h,8)))
        assert e<=c<=P and e<=Q
        return max(P-c,Q-e),Q-e
    one=Reduced.one
if __name__=='__main__':
    from charged import exp2,divisor
    V=Tight()
    points=0
    for j in (236,256,320):
        for b in (22,26,30,34,38,42,46,48,0):
            y=(6 if b and b<=28 else 7 if b and b<=36 else 9 if b else 14)+(j-236)//40
            l=G*y;h=l+30
            H0=G*j-h
            H1=G*j-l
            k,r=divmod(exp2(j)-3*h,G)
            orig=[];new=[]
            for d in (0,1,2,3,4,6,8):
                u=k-d;K=divisor(r,d)
                old=Edge.one(V,H0,H1,u,b,K)
                now=V.one(H0,H1,u,b,K)
                assert all(0<=v<=w for v,w in zip(now,old))
                orig.append(old[1]);new.append(now[1]);points+=1
            print(j,y,b,'x1e6 old new',*(top(min(v)*10**6,S) for v in (orig,new)),
                  'gain ppm',10**6*(min(orig)-min(new))//min(orig),flush=True)
    assert table()[512][0][0]<256*S
    print('points',points,'PASS')
