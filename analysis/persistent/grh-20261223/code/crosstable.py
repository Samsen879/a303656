"""Here: python3 -I -B -S code/crosstable.py 128"""
import sys
from pathlib import Path
from fractions import Fraction as F
R=Path(__file__).resolve().parent/'receipts'
def table(n):
    assert n in (128,256,512,1024,2048,4096)
    tbl={};classes={};i=0;total=rare=0
    while i<n:
        k=max(16,2*i)
        pre=R/f'crosssum_{i}_{k}'
        L=pre.with_suffix('.txt').read_text().splitlines()
        end=L[-1].split()
        assert end[0]=='PASS' and list(map(int,end[1:3]))==[i,k]
        total+=int(end[-2])
        for line in L[1:-1]:
            j,a,c,d,z,l,r,u,v,_,gain,rel=map(int,line.split())
            assert j not in tbl and v<l<=r and gain<=10**6*(1-F(v,l))+1
            tbl[j]=(a,c,a-d,z,l,r,u,v,gain,rel)
            rare+=a
        last=0
        for line in pre.with_suffix('.grid.groups').read_text().splitlines():
            j,s,a,w,l,h,u,p=map(int,line.split())
            assert (j,s) not in classes and j>=last
            classes[j,s]=(a,w,l,h,u,p);last=j
        i=k
    assert list(tbl)==list(range(23,n.bit_length()+30))
    print('|窗 $j$|颗数|行数|颗数减列数|$\\Gamma>1$|$\\mathcal M_j$ 下、上界|$N_j^2$ 下、上界|至少省去的百万分数|$10^9N_j^2/X^{3/2}$ 上界|')
    print('|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    for j,(a,c,d,z,l,r,u,v,gain,rel) in tbl.items():
        print(f'|{j}|{a}|{c}|{d}|{z}|{l}–{r}|{u}–{v}|{gain}|{rel}|')
    print()
    print(f'合计 {total} 颗中入表 {rare} 颗。')
    print()
    print('|窗|多颗同阶组的颗数|其中 $\\Gamma>1$|同阶组占权上界|同阶组占矩上界|$\\Gamma>1$ 占矩上界|单颗占矩上界|')
    print('|---:|---:|---:|---:|---:|---:|---:|')
    for j,(a,c,d,z,l,r,u,v,gain,rel) in tbl.items():
        (cnt,w,ml,mh,uh,p)=zip(*(classes[j,s] for s in range(4)))
        def part(x,y):return (x*10**6+y-1)//y
        assert sum(cnt)==a and sum(ml)>>20==l and (sum(mh)+(1<<20)-1)>>20==r
        b=[j,sum(cnt[2:]),cnt[3],part(sum(w[2:]),sum(w)),part(sum(mh[2:]),sum(ml)),
           part(mh[1]+mh[3],sum(ml)),part(max(uh),sum(ml))]
        print('|'+'|'.join(map(str,b))+'|')
if __name__=='__main__':table(int(sys.argv[1]))
