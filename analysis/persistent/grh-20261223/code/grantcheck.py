"""Here: python3 -I -B -S code/grantcheck.py 12 11 | cmp - code/receipts/grantcheck12_11.txt"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys
root=Path(__file__).resolve().parent/'receipts'
T=10**21
def verify(sig,active):
    key='-'.join(map(str,active))
    prefix=(root/f'grantfront{sig}.txt').read_text().splitlines()[1:]
    assert len(prefix)==70
    z=[list(map(int,l.split())) for l in prefix]
    assert [v[:2] for v in z]==[[n,s] for n in (1024,4608) for s in range(35)]
    for n,part in ((1024,z[:35]),(4608,z[35:])):
        prices=[int(l.split()[1]) for l in (root/f'signprice_{n}_4_{sig}.txt').read_text().splitlines()[-4:]]
        for c in range(4):
            d=prices[c]*10**6-sum(x[c+2]for x in part)
            assert -35<=d<=10**6
    lines=(root/f'grantfront{sig}_{key}.txt').read_text().splitlines()
    hi=(root/f'qjoin_4608_{key}.txt').read_text().splitlines()
    assert hi[-1]=='PASS' and list(map(int,hi[-4].split()[4:]))==active
    assert len(lines)==38
    sums=[0]*4
    taken=[0,0,0];used=0
    for s,(a,b,w) in enumerate(zip(z[:35],z[35:],lines[1:36],strict=True)):
        j,d,e,*u=map(int,w.split())
        assert s==j and len(u)==4 and min(d,e)>=0
        v=hi[s-6].split() if s>=8 else None
        if v:
            assert int(v[0])==s
            g=int(v[-1])*1000
            assert d+e<=sum(int(l.split()[4])for l in (root/f'qmatrix_4608_{s}.txt').read_text().splitlines()) if s in active else d==e==0
        for c,t in enumerate(u):
            sums[c]+=t
            A=a[2+c]
            if t==b[2+c]:taken[0]+=1;continue
            assert v and 0<t<b[2+c]
            diff=t-A-g
            assert diff>=0
            if diff**2>=4*A*g:taken[1]+=1;continue
            f=F(d+e,2**72)*T
            assert g>=f and diff**2>=4*a[-1]*(g-f)
            taken[2]+=1
        used+=d+e
    assert sums==list(map(int,lines[-1].split()[1:]))
    print('self triangle cross',*taken,'marked x2^72',used)
    print('total x1e21',*sums)
    print('PASS')
if __name__=='__main__':verify(int(sys.argv[1]),list(map(int,sys.argv[2:])))
