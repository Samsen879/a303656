"""Here: python3 -I -B -S code/signedweight.py 4096 3 | cmp - code/receipts/signedweight4096_3.txt"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from weightbands import parsefile,root,factor,cuts
K=10**20
C=['00','01','10','11']
def read(n,s):
    files=sorted(root.glob(f'weightbands_{n}_{s}*.csv'))
    assert files
    idx=[];D={}
    for f in files:
        _,E,info=parsefile(n,s,f);idx.append(info)
        x=f.with_suffix('.over.sign').read_text().splitlines()
        assert x.pop()==f.with_suffix('.over').read_text().splitlines()[-1]
        found=set()
        for line in x:
            q,i,m,*values=map(int,line.split())
            a=E[q,i]
            assert (q,i) not in D and len(values)==20 and m==a[0]
            found.add((q,i))
            v=[]
            for k in range(0,20,5):
                b,l,h,r,t=values[k:k+5]
                assert 0<=b<=m and 0<=r<=t<=a[15] and r<=l<=h<=a[13] and t<=h
                v.append((b,l,h,r,t))
            for k in range(1,4):
                assert v[0][2]<=v[k][2] and v[0][4]<=v[k][4]
            D[q,i]=v
        assert found==set(E)
    ps,ns,tot,hits,_=zip(*idx)
    assert sorted(ps)==list(range(len(idx))) and set(ns)=={len(idx)} and set(tot)=={sum(hits)}
    return D
def main(n,k):
    assert n==4096 and 2<=k<=8
    D=[read(n,s) for s in range(k)]
    print('integer x1e20: possible clipped groups, price lo hi, excess lo hi')
    def get(a,b,show):
        result={}
        for i,t in enumerate(C):
            z=[F(0)]*5
            for s in range(a,b):
                r=[sum(x) for x in zip(*(v[i] for v in D[s].values()))]
                for j,x in enumerate(r):z[j]+=x*(K*factor(s) if j else 1)
            w=[ceil(x) if j%2==0 else int(x) for j,x in enumerate(z)]
            if show:print(cuts[a],cuts[b],t,*w)
            result[t]=w
        return result
    small=get(0,2,True)
    a=(root/'unioncap31.txt').read_text().splitlines()
    for c in C:
        r,=[l for l in a if l.startswith(c+' ')]
        b=list(map(int,r.split()[1:]));v=small[c]
        assert b[3]<=v[0] and v[1]<=b[6]<=b[7]<=v[2] and v[3]<=b[10]<=b[11]<=v[4]
    print('PASS small direct, 4 parities')
    for s in range(2,k):get(s,s+1,True)
    get(0,k,True)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
