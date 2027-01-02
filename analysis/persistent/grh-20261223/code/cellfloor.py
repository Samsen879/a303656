"""Here: python3 -I -B -S code/cellfloor.py 4096 | cmp - code/receipts/cellfloor_4096.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cellsharp import R,S,SF,H,sharp,read,cap
from cellbudget import lower
@lru_cache(None)
def low(j,i):
    a,b=cap(j,i)
    return F(max(lower(a),min(1<<64,lower(b)))**2,1<<128)
def price(j,row):return sum(t*low(j,i) for i,t in enumerate(row))/S
def down(b):
    z,w=read(16,b)
    lines=(R/f'cellbudget_16_{b}_lower.txt').read_text().splitlines()
    assert lines[0]==f'common 16 {b} {H} 80' and len(lines)==17
    v=[F(0)]
    for j in range(1,16):
        vals=list(map(int,lines[j].split()[3:]))
        assert len(vals)==H+1 and min(vals)>=0
        v.append(price(j,vals))
    L=list(map(int,lines[-1].split()[1:]))
    assert len(L)==H+1 and min(L)>=0
    W=F(sum(L),S)
    for j,row in enumerate((R/'cellfar_32.txt').read_text().splitlines(),16):
        k,c,x,y,r,t,a,m=map(int,row.split())
        assert j==k
        v.append(F(x,SF)*price(j,L)+F(r,SF)*W*F((j+1)**2,36))
    assert len(v)==32
    return v+[F(0)]*9
def main(b):
    l=down(b);h=sharp(b)
    assert all(0<=x<=y for x,y in zip(l,h,strict=True))
    for a,c in ((1,4),(5,6),(7,9),(10,11),(12,13),(14,15),(16,21),(22,31),(32,40),(1,40)):
        x=sum(l[a:c+1]);y=sum(h[a:c+1])
        print(a,c,int(x*10**18),ceil(y*10**18),ceil((y-x)*10**18))
if __name__=='__main__':main(int(sys.argv[1]))
