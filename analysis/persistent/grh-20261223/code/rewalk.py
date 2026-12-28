"""Here: python3 -I -B -S code/rewalk.py
Apply the additive identity to a corrected divisor weight before estimating large powers.
"""
import sys
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cutmass import Tight,Reduced,G,S,top
from powerwalk import series,constants,levels,last
from charged import Edge,exp2,divisor

@lru_cache(100000)
def candidates(j,H0,H1,u,B,K,E):
    assert 18<=B<=64 and 224<=j<768 and H1>=H0>2*u*G and u>=36
    a=G*j-H0
    t=u-B
    assert 0<a<=j*20-1815 and t>=14
    J,L,_=constants()
    A,W=series()[B]
    m=19*K+63
    if K>=60:m=min(m,20*K)
    # 6.02*1.623*(H1-t)*(10+3h+(u+H1+B)/2)/(j*B*K)
    Z=top(602*1623*(H1-t*G)*((20+u+B)*G+6*a+H1)*S,200000*G**2*j*B*K)
    ans=[]
    for e in levels:
        d=H0-(1+2*t+e)*G
        if d<=0:break
        x,y=L[e]
        # s0 and s1 are the numerator of the remainder, collected in powers of 1/lambda.
        s0=top(m*(x*E+S*W[min(t,last)]),20*K*S)+top(J[B]*E,S)+top(24*Z,100)
        s1=top(m*(y*A+S*(u+e)*W[min(t,last)]),20*K*S)+top(J[B]*W[0],S)+top(106*Z,100)
        ans.append((u+e,d,s0+top(s1*G,d)))
    return ans

def note(self,x,y,p,r,H0,H1,u,B,K):
    for a,d,c in candidates(self.j,H0,H1,u,B,K,self.T[8*B][0][0]):
        x=min(x,p+top((a*p+c)*G,d))
        y=min(y,r+top((a*r+c)*G,d))
    return x,y

class Moved(Reduced):
    def bounds(self,j,l,h,B):
        self.j=j
        return super().bounds(j,l,h,B)
    note=note
class Price(Tight):
    def __init__(self):
        Edge.__init__(self,True)
        self.base=Moved(True)
        self.base.T=self.T
    def bounds(self,j,l,h,B):
        self.j=j
        return super().bounds(j,l,h,B)
    note=note
if __name__=='__main__':
    V=Price()
    points=0
    for j in (236,256,320):
        V.j=j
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
    print('points',points,'PASS')
