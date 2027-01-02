"""Here: python3 -I -B -S code/alignsample.py .work/rare0_256.pack >.work/aligndups.csv"""
from pathlib import Path
from itertools import groupby
from math import gcd
from hashlib import sha256
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rarecheck import packed,root

def main(path):
    assert sha256(Path(path).read_bytes()).hexdigest()==(root/'rare0_256.sha256').read_text().split()[0]
    rows=[]
    for p,a,b,q in packed(path):
        c=gcd(a,b);d=p//2//c
        assert 32<c<2**20 and d%q==0 and p==2*c*d+1
        rows.append((d<<20)+c)
    assert len(rows)==3242249
    pairs=orders=0
    rows.sort()
    for d,group in groupby(rows,key=lambda x:x>>20):
        orders+=1
        v=[z-(d<<20) for z in group]
        if len(v)>1:
            assert len(set(v))==len(v)<=3
            print(d,*v,sep=',')
            pairs+=len(v)*(len(v)-1)//2
    assert orders==3240702 and pairs==1548

if __name__=='__main__':main(sys.argv[1])
