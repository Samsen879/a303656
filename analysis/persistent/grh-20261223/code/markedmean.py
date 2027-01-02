"""Here: python3 -I -B -S code/markedmean.py | cmp - code/receipts/markedmean.txt"""
import sys
from fractions import Fraction as F
from math import ceil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialmean import table,tail,unit,E,T,B,extraction
def run():
    d,k,x,y=table(0,False)[0]
    assert (d,k)==(1,800)
    f=F(x,unit**2)/B**2
    h=tail(F(y,unit)**2,30000000,4,F(2),0)/B**2
    head,Z=extraction('code/receipts/radialcross.csv')
    assert head==(15015,251,8,4)
    U=F(sum(Z[40][1:]),T)+F(3610,10**12)
    mix=E*U/2
    var=F(25133298033554,10**18)*B/F('.5001')
    print('short long all x1e18',*(ceil(v*10**18)for v in (f,h,f+h)))
    for t in (0,1):
        m=(f+h)*(B/(2-B) if t else B*B)
        v=var+t*mix
        print('type mean variances fixed x1e18',t,*(ceil(w*10**18)for w in (m,v,m+v)))
    for i in range(10001):
        z=F(i,10000)
        k=B*B*(1-z)**2+2*B*z*(1-z)
        assert B/(2-B)-k==B*(2-B)*(1-z-1/(2-B))**2
    print('completed square checks',i+1,'PASS')
if __name__=='__main__':run()
