"""Here: python3 -I -B -S code/fineprice.py code/receipts/countcover.txt"""
import sys
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bycount as bc
from countcover import debit,read
from fineslack import R,G,S,top,rec,params
@lru_cache(200)
def table(B,u,r,H,E):
    assert 0<=r<G and 36<=u<=116
    x,y=rec(B,H,E)
    P=[[],[]]
    assert (G*R)%bc.R==0
    for k in range((u+8)*bc.R+1):
        i=k//bc.R-u
        z=top((3150+27*max(0,top(k,bc.R)-u))*bc.ratio(k%bc.R,r),1000)
        z=(z<<i) if i>=0 else top(z,1<<(-i))
        n=((u*G+r)*R-k*(G*R//bc.R))//G
        for t,(m,w) in enumerate(((19,y),(38,x))):
            a=top(m*S,40)+z
            if n>=0:a=min(a,w[n])
            assert not P[t] or a>=P[t][-1]
            P[t].append(a)
    return P
def new(B,u,r,H,E,a,b,ts):
    return bc.costs(B,u,r,H,E,a,b,ts,table=table)
if __name__=='__main__':
    for p in sys.argv[1:]:
        for (j,l,B),(x,y),pair in read(p):
            u,r,H,E=params(j,l,B)
            a,b=debit(B,u,r,H,E,pair,method=new)
            print(j,l,B,'x1e6 old free signed, new free signed',*(top(v*10**6,S) for v in (x,y,a,b)),
                   'gain ppm',10**6*(y-b)//y,flush=True)
