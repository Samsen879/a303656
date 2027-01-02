"""Here: python3 -I -B -S code/firstsplit.py 105_105_4_43_2_97_40_251"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstprice import read,S
def run(key):
    l,d,_=read(key)
    path=Path('code/receipts')/('firstsplit_'+key+'.csv')
    if not path.is_file():path=Path('.work')/path.name
    rows=[]
    for r in path.read_text().splitlines():
        s,n,*data=r.split(',')
        assert s=='split' and len(data)==11 and int(n)==len(rows)
        rows.append(list(map(int,data)))
    assert len(rows)==12
    del d[-1,-1]
    for j,v in enumerate(zip(*rows)):
        assert 0<=sum(v)-sum((1+(a!=b))*z[j] for (a,b),z in d.items())<10**9
    def show(a,x):
        print(a,*[ceil(F(i*10**18,S)) for i in (x[1],x[2],x[3],sum(x[4:7]),sum(x[:7]),sum(x))])
    print('id to997 to9973 to2^18 to2^24 sum24 sum64')
    for i,row in enumerate(rows):show(i,row)
    for i in [1,3,5,7,9,10,11]:
        show('from'+str(i),list(map(sum,zip(*rows[i:]))))
if __name__=='__main__':run(sys.argv[1])
