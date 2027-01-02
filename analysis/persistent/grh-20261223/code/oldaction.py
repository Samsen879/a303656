"""Here: python3 -I -B -S code/oldaction.py"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from oldparam import take,sigma
from combinedparam import w,rate,slope
from markscheck import maximum
S=2**48
def pos(t):return max(0,t)
def test():
    checks=samples=merges=both=half=0
    for p in (37,53,71,101,173,223,307,401,503,823,1103,2003,4999,5003):
        k=take(p)
        y=F(k,p)
        wt,lam=rate(p);s=sigma(p);v=slope(p)
        assert wt==w(p) and lam==s/(1+wt*s)
        def direct(z,o):
            return pos(z-o)**2/wt+s*o*pos(o-y)
        def q(z):
            if z<=y:return F(0)
            if z<=(1+wt*s/2)*y:return (z-y)**2/wt
            return lam*(z-y/2)**2-s*y*y/4
        zs=[y,(1+wt*s/2)*y]+[F(i,80) for i in range(-8,41)]
        for z in zs:
            pts=[0,y,pos(z),max(y,(z+wt*s*y/2)/(1+wt*s))]
            assert min(direct(z,o) for o in pts)==q(z)
            for r in (F(1,2),F(3,4),F(1)):
                assert q(z)>=lam*pos(z-r*y)**2-s*(1-r)**2*y*y
                checks+=1
            o=min(pts,key=lambda o:direct(z,o))
            assert q(z)>=0 and o>=0
            for u in (F(i,20) for i in range(21)):
                assert direct(z,u)>=q(z)
                samples+=1
        for m in (0,1,4,9,15,22):
            tau=1<<m
            for j in (0,1,2):
                x=F(j*tau,2*(p-1))
                c=int(S*p*lam/(tau*4096**2))
                for d in (0,1,2**28,2**40,2**44,S,9*S):
                    a=maximum(d,c,ceil(4096*(wt*x+y)),256)
                    b=maximum(d,c,ceil(4096*(wt*x+y/2)),256)+ceil(S*p*s*y*y/(4*tau))
                    if b<a:half+=1
                    elif b==a:both+=1
                    bound=min(a,b)
                    for h in (F(i,64) for i in range(33)):
                        assert d/(1-h)-S*p*q(h-wt*x)/tau<=bound
                        merges+=1
    print('lower penalties, direct evaluations, gains, half uniquely better, tied',checks,samples,merges,half,both)
if __name__=='__main__':test()
