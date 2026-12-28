"""Here: python3 -I -B -S code/liftprice.py table 256 40 5
Then: python3 -I -B -S code/liftprice.py cap 256_40_5_8_16_4_2
"""
import sys
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import Edge,S,mass,out,inv,top,constants,run
from liftcredit import rebategrid
import bothprice
class History(Edge):
    def __init__(self):
        super().__init__(True)
        self.base=Edge(True)
        self.base.T=self.T
    @lru_cache(180000)
    def coef(self,h,t,u,K):
        P,Q=self.base.coef(h,t,u,K)
        d=K.bit_length()-1
        assert 0<=d<=8
        c,e=rebategrid(h,u+d,t)
        assert e<=c<=P and e<=Q
        return max(P-c,Q-e),Q-e
    def row(self,j,l,h,B):
        a,b=mass(l,h)
        if not a:return 0
        P,Q=self.bounds(j,l,h,B)
        f=a*Q+b*(P-Q)
        if j<288:
            p,r=self.base.bounds(j,l,h,B)
            assert p>=P and r>=Q and 2*r>=p
            w=515*inv(l)
            assert 0<w<1000*S
            f=top(f*(1000*S-w)+a*p*w,1000*S)
        return top(f*1845500*out,j*693147*S*S)
if __name__=='__main__':
    if sys.argv[1]=='table':
        constants()
        run(*map(int,sys.argv[2:]),both=True,source=History())
    else:
        assert sys.argv[1]=='cap'
        bothprice.constants()
        for name in sys.argv[2:]:bothprice.run(name,last=10,label='lift')
