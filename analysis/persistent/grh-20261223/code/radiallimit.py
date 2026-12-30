"""Here after radialgrid.sh for 1,2,3:
python3 -I -B -S code/radiallimit.py |cmp - code/receipts/radiallimit.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys,contextlib,io
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialgrid import ROOT,read,cut,hi,Z
choices=[(24,80,80,136),(24,96,96,160),(24,112,112,176),
         (28,80,80,144),(28,96,96,160),(28,112,112,176),
         (28,120,120,0),(32,128,128,192),(32,144,144,0),
         (40,160,160,0)]
def report(s,base=ROOT):
    with contextlib.redirect_stdout(io.StringIO()):d=read(s,base)
    R=F([0,483639456032706,630413999980905,549283309270499][s],Z)
    print('s n h0 t0 j0 T, charge, R+Q+H+charge x1e18, sqrt(TailT)+sqrt(TailJ) x1e15, norm at 0 10 20 40 60 per mille x1e15')
    for n,h,t,j in choices:
        i={24:5,28:6,32:7,40:8}[n];T=1<<(n//2-1)
        assert 4*T*T==1<<n
        z,a,b,c=cut(d,n,h,t,j)
        U=sum(d['J',40][1:i+1])/T
        w=R+z+a+U;u=hi(b)+hi(c)
        print(s,n,h,t,j,T,ceil(U*Z),ceil(w*Z),ceil(u*10**15),
              *(ceil(hi(w+(u+F(k,1000))**2)*10**15) for k in (0,10,20,40,60)))
if __name__=='__main__':
    for s in range(1,4):report(s)
    print('outward short-modulus prices PASS')
