"""Here: python3 -I -B -S code/netdual.py | cmp - code/receipts/netdual.txt"""
from fractions import Fraction as F
from itertools import product
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from powerdual import phi,one

def net(b,G,u,d,x):
    m=b*min(1,u)
    y=x*G
    a=y-y*y/(2*b*u) if y<=m else b*phi(u,F(1))
    return max(F(0),a-d)

def slope(b,G,u,d):
    m=b*min(1,u)
    cap=b*phi(u,F(1))
    if d>=cap:return F(0)
    if not d:return None
    if 2*d<=m:return G*G*(1/(4*d)-1/(2*b*u))
    return (cap-d)*G*G/(m*m)

def test():
    extra=5*F('2.758')*F('1.556693')*(F(1,12)+F('.8079'))/2**31
    total=F('.000054386747083')+extra
    assert total<F('.000054396')<F('.0000544')
    print('additional, with old up x1e18',ceil(10**18*extra),ceil(10**18*total))
    n=win=free=attain=0
    branches=[0]*4
    for b,G,u,sigma in product((F(1,4),F(1),F(2)),(F(1,2),F(1),F(3)),
                             (F(1,11),F(3,4),F(1),F(3,2),F(16)),
                             (F(0),F(1,5),F(1,2),F(3,4),F(1))):
        if G<b:continue
        m=b*min(1,u)
        d=b*phi(u,sigma)
        cap=b*phi(u,F(1))
        for de in {d,d+F(1,31),max(d,m/2),max(d,cap),cap+1}:
            lam=slope(b,G,u,de)
            pt=min(2*de,m)/G
            br=0 if de>=cap else 1 if not de else 2 if 2*de<=m else 3
            branches[br]+=1
            if lam is not None:
                assert 0<=lam<=G*G/(4*de)
                assert 0<pt<=1 and lam*pt*pt==net(b,G,u,de,pt)
                attain+=1
            for x in {F(i,17)for i in range(18)}|{m/G,pt,min(F(1),de/G)}:
                old,_=one(b,G,u,sigma,x)
                v=net(b,G,u,de,x)
                cand={F(0),F(1),min(F(1),1/u),min(F(1),G*x/(b*u)),sigma,F(1,3)}
                assert v==min(max(0,b*phi(u,s)+G*x*(1-s)-de)for s in cand)
                assert 0<=v<=old and (lam is None or v<=lam*x*x)
                n+=1
                win+=v<old
                free+=(v==0<old)
    assert net(F(1),F(1),F(1),F(1,8),F(1,10))==0
    assert one(F(1),F(1),F(1),F(1,2),F(1,10))==(F(1,20),F(1,8))
    print('branches',*branches,'tight finite',attain)
    print('values, strict improvement, now zero',n,win,free)
    assert all(branches) and free
if __name__=='__main__':test()
