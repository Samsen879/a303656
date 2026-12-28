"""Here: python3 -I -B -S code/dualcaps.py | cmp - code/receipts/dualcaps.txt"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstcap import up,geom
from ordscale import floorroot
def bounds():
    j=256
    assert 960<1<<10
    assert F(1,2<<j)+F('.35056')<F('.351')
    assert (1+F(1,1<<44))**2/4<F('.251')
    err=F('2.221')*(F(33,64)+F(10,j))*F('.251')
    main=F('.351')*F('.64804')/(j*F('.693'))
    assert main+err<F('.311')
    assert F('5.22')**6>20000
    r=F(5,2)*F('1.296')**3*16*F('5.22')/2
    assert r<228
    high=F('.64804')/2+228*up(-44,3)
    assert high<F(1,3)
    assert 2**(j//2)>20000**2
    assert 2*(F('.311')+F(1,6))*F(1<<j,(1<<j)-1)<F('.957')
    v=floorroot((957**13<<1680)//1000**13,14)
    assert v**14*1000**13<=957**13<<1680<(v+1)**14*1000**13
    z=F(5,2)*up(149,28)*F(v+1,1<<120)*geom(j,33,448)
    b=90*F('.957')*geom(j,5,32)
    c=F('33.3')*F(1<<j,(1<<j)-1)*geom(j,3,32)/6
    assert z+b+c<F('.00407')
    # Every field in the remaining hypothesis is on the high side of the indicated degree cutoff.
    assert 20000**4<2**64 and F(5,8)-F(33,64)==F(7,64)
    assert F(7,64)*j>10
    print('x1e15 main error total',*(ceil(10**15*x) for x in (main,err,main+err)))
    print('Euler coefficient x1e12',ceil(10**12*r),'large main x1e15',ceil(10**15*high))
    print('x1e15 C weighted, C extra, nonzero, total',*(ceil(10**15*x) for x in (z,b,c,z+b+c)))
    q=[floorroot(1<<(11*j),64) for j in range(23,39)]
    assert all(u**64<=1<<(11*j)<(u+1)**64 for j,u in enumerate(q,23))
    src=(Path(__file__).resolve().parent/'dualrows.cpp').read_text()
    assert 'U T[]={'+','.join(map(str,q))+'};' in src
    print('whole-number endpoints',*q)
if __name__=='__main__':bounds()
