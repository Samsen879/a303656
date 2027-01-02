"""Here: python3 -I -B -S code/columnprofile.py 288 40 6
Exploratory distribution of the upper weight by length (not the distribution of primes).
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from twosides import *
def main(J,m,y0):
    y=F(8)
    M=powers(m)
    cuts=tuple(range(64,J+1,32))
    costs=[0]*len(cuts);total=0
    print('top end',*cuts)
    for b,V,W in records(y=y0):
        H,Z=norm2prime(M,V,W,b)
        end=top(b,u)
        s=int((J-1-y)*u-b)
        v=float(topp(b)*(2**int(y)+1)**2/4*negative(-2*s,(m-1)*u))
        f=[z*H[max(0,s-d)] for d,z in enumerate(Z)]
        z=(sum(f)/S**7)*v
        for k,c in enumerate(cuts):
            costs[k]+=(sum(f[:max(0,c*u-b)])/S**7)*v
        total+=z
        if b%u==0 and end%4==0:
            print(end,'norm',round(total**.5,7),'mass',*(round(a/total,3) for a in costs),flush=True)
    print('total',total**.5,*(round(a/total,5) for a in costs))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
