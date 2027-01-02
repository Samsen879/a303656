"""Here: python3 -I -B -S code/linecost.py 288_40_6_4_16_3_2"""
import sys
from fractions import Fraction as F
from pathlib import Path
from math import ceil,isqrt
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from chargeplan import cap,choose,files,Z
from pairmoment import root
def cost(name,dirname=root):
    j,m,y,g,b,w,u=map(int,name.split('_'))
    lines=(dirname/f'linegrid_{name}.txt').read_text().splitlines()
    header='J m y g level parity unit count'
    assert lines[0].split()[:8]==header.split()
    assert list(map(int,lines[0].split()[8:]))==[j,m,y,g,b,w,u,57-4*y]
    assert len(lines)==(80-18)*g+2
    G=[[F(0)]*(57-4*y) for _ in range(62)]
    for r,k in zip(lines[1:],range(18*g,80*g+1),strict=True):
        t=r.split()
        assert int(t[0])==k and len(t)==58-4*y
        q=min(k//g,79)-18
        for i,s in enumerate(t[1:]):
            x=F(float.fromhex(s))
            assert x>0
            G[q][i]+=x
    return [[ceil(Z*x) for x in v] for v in G]
def compare(name,directory=root,allcaps=True):
    j,m,y,g,b,w,u=map(int,name.split('_'))
    assert j in (288,320) and m==40 and w==3
    Y,B,R,T,late=files(j)
    assert Y[0]==4*y
    V=cost(name,directory)
    print(name,'constant y=8 norm old and new x1e15')
    for M in T,V:
        z=F(sum(r[32-4*y] for r in M),Z)
        print(isqrt((z.numerator*10**30)//z.denominator)+1)
    f,h=choose(j,inputs=(Y,B,R,V,late))
    if allcaps:
        for n in (2048,2560):cap(j,n,9,f,h)
    return f,h
if __name__=='__main__':
    for n in sys.argv[1:]:compare(n)
