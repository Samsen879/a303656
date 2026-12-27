"""Check reported Wronskian finite-cell bounds by power labels and flag maxima."""
from collections import Counter
from math import isqrt
import json
import sys


def check(start,end):
    totals=Counter()
    degrees=Counter()
    for p in range(max(7,start+(3-start)%4),end+1,4):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        h=(p-1)//2
        for m in range(3,h+1,2):
            if h%m:
                continue
            through=min(m,(p-1)//m-1)
            labels=[pow(x,m,p) for x in range(p)]
            cells=Counter((labels[x],labels[p+1-x]) for x in range(2,p))
            by_flags={}
            count=Counter()
            for (u,v),n in cells.items():
                flag=(u==1)+(v==1)+(u+v==p)
                by_flags[flag]=max(n,by_flags.get(flag,0))
                count[flag]+=1
            for flag,peak in by_flags.items():
                bounds=[]
                for d in range(1,through+1):
                    r=d*(d+3)//2
                    cap=(d*m+3*d-d*flag-d*(d+1)*(d+2)//2+r*(r-1)//2)//r
                    assert peak<=cap,(p,m,flag,d,peak,cap)
                    bounds.append((cap,d))
                degrees[min(bounds)[1]]+=count[flag]
            totals.update(orders=1,order_degrees=through,nonempty_coset_pairs=len(cells),
                          degree_cell_checks=len(cells)*through)
    print(json.dumps(dict(start=start,end=end,counts=totals,degrees=degrees)))


if __name__=="__main__":
    check(*map(int,sys.argv[1:]))
