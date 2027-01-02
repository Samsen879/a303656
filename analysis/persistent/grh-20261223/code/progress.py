"""Here: python3 -I -B -S code/progress.py 17"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bill import merge
from windows import read,total,band
from compare import prefix
def aggregate(stop):
    group=Path('code/receipts')
    end=0;cells={};diag={}
    profile=list(csv.DictReader(open(group/'profile128.csv')))
    for p in sorted(group.glob('fee128_*.csv'),key=lambda x:int(x.stem.split('_')[1])):
        _,u,v=map(int,p.stem[3:].split('_'))
        if u>=stop:break
        assert u==end and v<=stop
        h,b,r,d=read(p)
        assert h==(10**7,2**38,23,2)
        for k in range(6):
            t=[a for a in profile[u:v] if band(int(a['q_min']))==k]
            g,o,n=(sum(int(a[z]) for a in t) for z in ('groups','ordered','labels'))
            assert b[k]==(g,o) and total(d,lambda x:x[0]==k)[0]==n
        merge(cells,r);merge(diag,d)
        end=v
    assert end==stop and sum(prefix(stop))==total(cells)[2]
    assert sum(int(a['ordered']) for a in profile[:end])==total(cells)[0]
    print("end",stop,"q.end",profile[end-1]["q_end"],"labels",total(diag)[0],"ordered",total(cells)[0])
    for name,p in (("all",lambda k:True),("new",lambda k:k[2]>8),
        ("cross",lambda k:k[2]>8>=k[1]),("inner",lambda k:k[1]>8)):
        n,a,b=total(cells,p)
        print(name,n,int(a*10**18),ceil(b*10**18))
if __name__=='__main__':aggregate(int(sys.argv[1]))
