"""Here: python3 -I -B -S code/schurmix.py 50 52 54 56 58 60 62 64"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from schurprice import tube,top
from bothprice import price
from chargeplan import cap,choose,files,outer,Z
from linecost import cost,root
@lru_cache(None)
def label(y):
    return '256_40_%d_8_16_4_2'%y
@lru_cache(None)
def lines(y):
    q=(root/('linegrid_'+label(y)+'.txt')).read_text().splitlines()
    assert len(q)==(80-18)*8+2
    return q
@lru_cache(None)
def data(y):
    return cost(label(y))
def narrow(y,b):
    # Last hat at 8b is included with the y selected for q<=2^b.
    v=data(y)
    w=lines(y)[1+(b-18)*8].split()
    assert int(w[0])==b*8
    a=v[:b-18]
    a[-1]=[x+ceil(Z*F(float.fromhex(s))) for x,s in zip(a[-1],w[1:],strict=True)]
    a+=[[0]*len(a[-1]) for _ in range(80-b)]
    return a
def parts(b):
    v=narrow(5,b)
    for y in range(6,11):
        rows=narrow(y,b)
        for r,alt in zip(v,rows,strict=True):
            start=4*(y-5)
            r[start:]=[min(x,z) for x,z in zip(r[start:],alt,strict=True)]
    return v
@lru_cache(None)
def inputs():
    Y,B,R,m,late=files(256,True,'lift')
    assert m==40 and Y[0]==20 and Y[-1]==56
    lo,hi=outer(256,Y,m)
    return Y,B,R,late,lo
def mixed(b,sch):
    Y,B,R,late,lo=inputs()
    assert b in B and 32<=b<=64
    v=parts(b)
    hi=[10**6*Z]*(len(Y)-1)+[ceil(sch**2*Z)]
    # Force all groups >b to the full 14 strip. The extra cost is
    # synthetic for the other options; actually chosen options have zero penalty.
    for row in v[b-18:]:
        for i in range(len(row)-1):row[i]=10**6*Z
    f,h=choose(256,inputs=(Y,B,R,v,late),outer_prices=(lo,hi),last_price=F(1,10**15))
    assert h<10
    return f,h
def y(j):
    return j//12 if j<256 else 14+top(j-256,40)
def run(b):
    z=tube(39,768,b,y)
    print('b',b,'norm x1e12',ceil(z*10**12),flush=True)
    f,h=mixed(b,z)
    d=price(256,1000)
    for n,s in [(256,10),(512,4),(1024,9),(2048,9),(2560,9)]:
        r=cap(256,n,s,f,h,True)
        print('finite',n,'deduct',d,'x1e8',*(v-d for v in r),flush=True)
if __name__=='__main__':
    for b in map(int,sys.argv[1:]):run(b)
