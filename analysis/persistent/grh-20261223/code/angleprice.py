"""Here after ordangle.sh, ordweighted.sh and §5 inputs: python3 -I -B -S code/angleprice.py 32"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import csv, sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordpay import sr,pay,root,ranges,S


def rows(k,u):
    hd,idx,t,*lines=csv.reader(open(root/f'weighted{k}_{u}.csv'))
    assert k in (3,4,5) and hd[:3]==['weighted'+str(k),'0',str(u)]
    assert list(map(int,hd[3:]))==[{8:1134,32:1510}[u],len(ranges)-1,1077870,S]
    assert idx[0]=='J' and t==['cuts',*map(str,ranges)] and len(lines)+1==len(ranges)
    keys=list(map(int,idx[1:]))
    assert keys[0]==0 and keys[-1]==256 and sorted(set(keys))==keys
    tab={j:[] for j in keys}
    for i,r in enumerate(lines):
        assert r[:2]==['fee',str(i)] and len(r)==len(keys)+2
        col=list(map(int,r[2:]))
        assert all(x>=y>=0 for x,y in zip(col,col[1:]))
        for j,t in zip(keys,col):tab[j].append(F(t,S))
    for j,v in tab.items():
        tail=F(1,1<<(118 if k==3 else 54))
        tab[j]=v[:34]+[sum(v[34:])+tail]
    return tab


def main(u,k):
    H,P=rows(3,u),rows(k,u)
    assert H.keys()==P.keys()
    print('grid',u,'method',k,'constants x1e12 up, allowances x1e8 down, totals x1e15 up')
    print('J E^1/2 A^1/2 sum^1/2 allowances(4) totals(4)')
    for j in (0,18,52,54,60,72,80,84,86,88,90,92,94,95,96,97,98,99,100,104,112,128,150,172,192,224,256):
        x=H[j];y=P[j]
        v=[sr(a+b) for a,b in zip(x,y,strict=True)]
        c,z=pay(v,F(0))
        left,right,total=(sr(sum(t)) for t in (x,y,[w*w for w in v]))
        assert max(left,right)<=total<=left+right
        print(j,*(ceil(d*10**12) for d in (left,right,total)),*c[1:],*z[2:])
    print('mean only J norm x1e12 allowances(4) totals(4)')
    for j in P:
        if j>100:break
        v=[sr(y) for y in P[j]]
        c,z=pay(v,F(0))
        print('A',j,ceil(sr(sum(w*w for w in v))*10**12),*c[1:],*z[2:])


if __name__=='__main__':
    for k in (4,5):main(int(sys.argv[1]),k)
