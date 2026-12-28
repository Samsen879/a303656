"""Here: python3 -I -B -S code/slackcost.py"""
import sys
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from slackstep import recursion,indices,short,table,G,S,top
from rewalk import Moved,Price,note
from charged import exp2,divisor,Edge
from cutmass import Tight
@lru_cache(120000)
def terminal(B,H,E,u0,u,h):
    # t < log2(d) <= u. Admissibility d<=2**u is enforced on lower length.
    A,D,L,R,M=table()[h]
    t=u-top(h,8)
    assert 0<t<u<=u0<=256
    v,w=recursion(B,H,E)
    x=y=c=d=0
    a=0;b=0;e=0;f=0
    for i in range(t+1,u+1):
        k=u0-i
        p,r=v[k],w[k]
        z=min(p,top(19*S,20))
        g=min(r,top(19*S,40))
        m=A[i-1]-L[u];m3=D[i-1]-R[u]
        assert m>=0 and m3>=0
        x+=(p-a)*(m+m3)
        y+=(r-b)*m+(p-a)*m3
        c+=(z-e)*(m+m3)
        d+=(g-f)*m+(z-e)*m3
        a=p;b=r;e=z;f=g
    err=top(315*M[u],100<<(u0-u))
    return min(top(x,S),top(c,S)+err),min(top(y,S),top(d,S)+err)
def one(self,H0,H1,u,B,K):
    assert u>=36 and H0>2*u*G and H1>=H0
    H,E,u0=indices(self.j,H0,u,K)
    if not B or u0>256 or u-B<14:
        return Moved.one(self,H0,H1,u,B,K)
    h=8*B;t=u-B
    x,y=self.coef(h,0,u,K)
    p,r=self.coef(h,t,u,K)
    w,z=terminal(B,H,E,u0,u,h)
    p=min(p,w);r=min(r,z)
    den=H0-(1+2*t+20)*G
    if den>0:
        d=top(109*self.T[h][0][0]*G*K*B+600*S*H1,100*K*B)
        x=min(x,p+top((u+20)*p*G+d,den))
        y=min(y,r+top((u+20)*r*G+d,den))
    x,y=note(self,x,y,p,r,H0,H1,u,B,K)
    v,a=short(B,H,E,u0,t)
    delta=top(8*(H1-2*u*G),G);i=2
    change=getattr(self,'change',None)
    if change:
        self.B=B
        v1,a1=change(1,h,delta,u,K,p,r)
    else:v1,a1=p,r
    x=2*min(x,p+v)+2*v1
    y=2*min(y,r+a)+2*a1
    while True:
        b=top(delta,i-1)
        if b<=46:break
        b=min(h,b)
        v,a=self.cut(b,i,delta,u,K)
        if top(b,8)+u0-u>=B-6:
            w,z=terminal(B,H,E,u0,u,b)
            v=min(v,w);a=min(a,z)
        if change:v,a=change(i,b,delta,u,K,v,a)
        x+=v<<i
        y+=a<<i
        i+=1
    assert y<=x
    return x,y
class Base(Moved):one=one
class Budget(Price):
    one=one
    def __init__(self):
        Edge.__init__(self,True)
        self.base=Base(True)
        self.base.T=self.T
def diag():
    T=Budget()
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
                old=Price.one(T,H0,H1,u,b,K)
                now=T.one(H0,H1,u,b,K)
                upper=T.base.one(H0,H1,u,b,K)
                assert all(0<=v<=min(w,z) for v,w,z in zip(now,old,upper))
                assert 2*upper[1]>=upper[0]
                orig.append(old[1]);new.append(now[1]);points+=1
            print(j,y,b,'x1e6 old new',*(top(min(v)*10**6,S) for v in (orig,new)),
                  'gain ppm',10**6*(min(orig)-min(new))//min(orig),flush=True)
    print('points',points,'PASS')
if __name__=='__main__':diag()
