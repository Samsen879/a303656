"""Here: python3 -I -B -S code/iidproof.py"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from allowold import phi
from markscheck import rate,ratio
rng=Random(303656)
def positive_bound(A,b):
    # Pair contribution at v=1, or at (v1,v2)=(1,0).
    return A*b*b+2*(1-b),1-b
def check(n):
    v1=v2=0
    for _ in range(n):
        p=rng.choice((101,103,353,401,601,1009,9973,100003,16777213))
        w,lam=rate(p)
        a=F(p,p-1);t=2**rng.randrange(24)
        z=ratio(101,p)
        h=F(rng.randrange(2049),4096)
        A=w*t/p;c=lam*w
        table=[]
        for j in range(rng.randrange(1,8)):
            k=rng.randrange(4)
            v=int(k==0);b=F(rng.randrange(1001),1000)
            table.append((F(1,p**k),v,b))
        y=sum(s for s,_,_ in table)/len(table)
        v=F(sum(v for _,v,_ in table),len(table))
        V=sum(b*i for _,i,b in table)/len(table)
        expr=phi(A*a*y)/A-c*max(0,h-A*a*y)**2/A
        if v:expr-=z*V/v*phi(A*v)/A
        # The two polynomial parameters can be chosen after conditioning on t.
        r=F(rng.randrange(1001),1000);b=min(1,F(rng.randrange(1,5),1)/A)
        rho=r*(2-r)
        cap,single=positive_bound(A,b)
        raw=relaxed=0
        for ((x,i,m),(y,j,l)) in product(table,repeat=2):
            if i+j==2:fee=cap*(1-z*(m+l)/2)
            elif i+j==1:fee=single*(1-z*(m if i else l))
            else:fee=0
            if A<=1:fee+=A*(a*a*x*y-i*j)
            else:fee+=a*(x+y)-i-j
            fee-=c*rho*h*h*(1-x)*(1-y)/A
            rem=c*r*h*(A*a-h)*(x*(1-y)+y*(1-x))/A
            raw+=fee+rem
            paid=c*r*min(A*a*a/4,a/2)*(1 if i!=j else x*(1-y)+y*(1-x))
            assert rem<=paid
            relaxed+=fee+paid
            v2+=1
        assert expr*len(table)**2<=raw<=relaxed
        v1+=1
    print('independent lists pairs',v1,v2,'PASS')
if __name__=='__main__':check(2500)
