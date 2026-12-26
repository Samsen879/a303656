"""Here: python3 -I -B -S code/part.py code/receipts/fee128_0_3.csv"""
import csv
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import total,read,band
from bill import extra_cells,merge

def check(path):
    n,i,j=map(int,path.stem[3:].split('_'))
    assert n==128 and 0<=i<j<=35
    header,b,t,d=read(path)
    assert header==(10**7,n*2**31,23,2)
    profile=list(csv.DictReader(open('code/receipts/profile128.csv')))
    for k in range(6):
        rows=[r for r in profile[i:j] if band(int(r['q_min']))==k]
        g,x,y=(sum(int(r[h]) for r in rows) for h in ['groups','ordered','labels'])
        assert b[k]==(g,x)
        assert total(d,lambda r:r[0]==k)[0]==y
    # Old table check only for a union of full old top bands.
    if i in (0,1,2,3,8,14) and j in (1,2,3,8,14,35):
        ks={band(int(r['q_min'])) for r in profile[i:j]}
        _,_,u,f=read('code/receipts/dyad.csv')
        x,y=extra_cells()
        merge(u,x);merge(f,y)
        for a,ref in ((t,u),(d,f)):
            sub={k:v for k,v in a.items() if max(k[1:])<=8}
            assert sub.keys()=={k for k in ref if k[0] in ks}
            assert all(ref[k][0]==v[0] and ref[k][1]<=v[2] and ref[k][2]>=v[1] for k,v in sub.items())
    print('slices',i,j,'costs in units of 1e-18')
    for label,(num,a,c) in [('all',total(t)),('new',total(t,lambda k:k[2]>8)),
        ('cross',total(t,lambda k:k[2]>8>=k[1])),('inner',total(t,lambda k:k[1]>8)),
        ('diagonal',total(d))]:
        print(label,num,int(10**18*a),ceil(10**18*c))
if __name__=='__main__': check(Path(sys.argv[1]))
