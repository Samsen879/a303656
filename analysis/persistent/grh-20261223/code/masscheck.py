"""Here: python3 -I -B -S code/masscheck.py 4 1000000 256"""
from pathlib import Path
import sys
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from roundmass import setup,scheme
from oldjoint import tables

def scalar():
    # Cellwise form of (808), sampled on rational u/A including endpoints.
    tests=0
    for T in (0,F(26,10**4),F(5,10**3),F(9,10**3),F(3,100)):
        A=F(1276043,10**9)+T
        B=F(77,10**6)
        scale=F(4,3)
        assert B*B>scale*F(44,10**6)**2
        for m in (1,16,64):
            for i in range(m):
                lo,hi=A*i/m,A*(i+1)/m
                c=F(1,5)/A-1
                v=min(hi,max(lo,B/c))
                cost=F(2,5)*A+2*B*v-c*v*v
                for j in range(33):
                    u=lo+(hi-lo)*j/32
                    assert (cost-2*B*u-u*u)>=0
                    assert (cost-2*B*u-u*u)**2>=F(4,25)*(A*A-u*u)
                    tests+=1
    print('scalar cells',tests,'PASS')
def prove(stop,cap,m):
    assert m==256 and stop>=4
    inputs=setup(stop,cap)
    for c,j,goals in [(2,46,(25,26)),(2,47,(89,90)),(1,38,(50,42))]:
        tag=f'combined_{j}_12_50' if c==2 else 'manyline_38_15_50'
        scheme(inputs,c,j,tag,m,tables(c)[2],dict(zip((0,6),goals)))
if __name__=='__main__':
    scalar()
    prove(*map(int,sys.argv[1:]))
