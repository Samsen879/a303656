"""After bash code/rounds.sh 42 2 36, python3 -I -B -S code/rounds.py .work/rounds_42_2_36.txt"""
from collections import defaultdict
from pathlib import Path
from bisect import bisect_left
from math import isfinite
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from slopeparam import cuts,prices
def stats(path,c=2):
    if '_alt' in str(path):from jointparam import prices as sigmas
    else:sigmas=prices
    head,*t=Path(path).read_text().splitlines()
    print('x1e6 cutoff',*head.split()[2:],'old')
    old=[list(map(int,line.split())) for line in Path('code/receipts/past.txt').read_text().splitlines()[6:23]]
    d=defaultdict(lambda:[0.]*13)
    for line in t:
        p,q,*z=map(float,line.split())
        i=bisect_left(cuts,p)
        assert i==bisect_left(cuts,q) and len(z)==13 and all(isfinite(x) for x in z)
        a,b,h,k,e,f,g,r=z[:8]
        assert abs(a-b+h+k)<1e-10 and abs(a-e-f-g-r)<1e-10
        d[i]=[u+v for u,v in zip(d[i],z)]
    total=[0.]*13
    for i in sorted(d):
        z=d[i]
        total=[u+v for u,v in zip(total,z)]
        upper=cuts[i] if i<len(cuts) else 2**24
        price=sum(row[6+c] for row in old if row[0]<upper and (not i or row[1]>cuts[i-1]))/2**148*sigmas[i]/1000
        print(upper,*(round(w*1e6) for w in z),round(price*1e6))
    print('all',*(round(w*1e6) for w in total))
if __name__=='__main__':stats(sys.argv[1])
