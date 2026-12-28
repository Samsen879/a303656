"""Here: python3 -I -B -S code/primefield.py 32 256"""
import csv,sys
from pathlib import Path
from math import gcd,prod,ceil,isqrt
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairmoment import root
from primeindex import fac,divisors

def constants():
    # All radicals certified by integer comparisons.
    assert 12**9*4<F('.00006')**18*2**287  # 2^(18/12) < 4, used below more tightly
    assert F('.00006')**36>F(12**18*8,2**574)
    assert F(1,2**287)<F('.00006')**18
    assert F(41,16)+F('.00006')==F('2.56256')
    q=F(933032991537,10**12)
    assert q**10>F(1,2)
    for J,G in [(288,10**4),(320,10**5)]:
        f=5*F('2.56256')
        coef=F(96228 if J==288 else 81842,10**(12 if J==288 else 13))
        assert (coef*(1-q)/f)**9>F(2**10,2**J)
        assert (coef*(1-q)/f)**9<F(2**11,2**J)
        t=ceil(coef*G*10**8)
        caps=(root/f'chargeplan{J}.txt').read_text().splitlines()
        print('cost',J,G,'in 1e-8',t,'1e14',ceil(coef*10**14))
        for line in caps:
            row=line.split()
            if row and row[0]=='cap' and row[2]=='2048':
                assert row[4]=='1e8'
                print('cap',J,*[int(b)-t for b in row[5:9]])
    print('constants PASS')

def inflation(t):
    return prod(F(4,3) if l<=31 else F(2) for l in fac(t))
def totals(i,j):
    z=[0]*9
    for row in csv.reader((root/'sel.csv').open()):
        p,q,h,g=map(int,row)
        if not (i<<31)<p<=(j<<31):continue
        M=p//2;A=M//h;B=M//g;c=gcd(A,B)
        s=p.bit_length()-1
        v=set(t for x in (A,B) for t in divisors(x) if t**4*400>M)
        u=set(d for d in divisors(c) if d**6>2**s)
        w=inflation(M)*3**10
        z[0]+=1;z[1]+=int(bool(v));z[2]+=int(bool(u));z[3]+=len(v);z[4]+=len(u)
        z[5]+=sum(v)*w
        z[6]+=sum(d*d*inflation(M//d)*3**10 for d in u)
        z[7]+=max(v,default=0)*w
        if u:z[8]+=c*c*inflation(M//c)*3**10
    return z
def check(i,j):
    f=list(csv.reader((root/f'primefield_{i}_{j}.csv').open()))
    g=list(csv.reader((root/f'moment_{i}_{j}.csv').open()))
    assert f[0]==g[0] and [t[:2] for t in f[1:]]==[t[:2] for t in g[1:]]
    assert f[-1][0]=='0' and list(map(int,f[-1][1:]))==totals(i,j)
    assert sum(map(int,f[0][1:]))==sum(int(r[1]) for r in f[1:-1])
    print('checked',i,j,f[-1][1],'small top')
    for row in f[1:-1]:
        s,n,a,b,da,db,sa,sb,ma,mb=map(int,row)
        assert ma<=sa and mb<=sb and a<=da and b<=db
        yield s,n,a,b,da,db,sa,sb,ma,mb
if __name__=='__main__':
    constants()
    if len(sys.argv)>1:
        z=[]
        i=0
        for j in map(int,sys.argv[1:]):
            z+=list(check(i,j));i=j
        assert [r[0] for r in z]==list(range(23,z[-1][0]+1))
        print('labels',sum(r[1] for r in z))
        print('j count any both one_rows two_rows one two sum largest_sum (ceil x 1e6)')
        for s,n,a,b,da,db,sa,sb,ma,mb in z:
            print(s,n,a,b,da,db,*(ceil(F(t*10**6,(1<<s)*3**10)) for t in (sa,sb,sa+sb,ma+mb)))
