"""Here: python3 -I -B -S code/seven.py"""
from pathlib import Path
from math import isqrt,lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from againcheck import parse,fk
_,hits,_=parse(Path(__file__).parent/'receipts'/'again0_256_512_1048576_512.csv')
div=[1673941,1772851,901891,5269111,2923651,9284371]
assert len(hits)==7
for (d,c,p),m in zip(hits,div):
    assert 1<m<p and p%m==0 and pow(9,d,p)==pow(25,d,p)==1
    print(p,m,p//m)
d,c,p=hits[-1]
assert p==581489601571==2*d*c+1
assert all(p%j for j in range(3,isqrt(p)+1,2))
h,g=fk.periods(p)
assert h==g==167383305 and lcm(h,g)*3==d
for x in (9,25):
    assert pow(x,h,p)==1
    t=h
    for m in range(3,isqrt(h)+1,2):
        if t%m==0:
            assert pow(x,h//m,p)!=1
            while t%m==0:t//=m
    assert t==1 or pow(x,h//t,p)!=1
print(p,d,c,h,g,3*c,'PASS')
